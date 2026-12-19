"""Two-stage routing eval: a high-confidence header gate, then an owned-skill rescue.

The previous header-only router handed a task over when the best reachable
header cosine cleared a threshold and led by a margin. On the eval briefs
that rule at the earlier runtime point hands over
about 16% of briefs and sends about 3% to the wrong agent; blending the strongest
owned-skill cosine into every score can override a confident header match.
This script scores a cascade that preserves those matches:

  stage 1  header   rank by h_a = cos(brief, header_a); fire iff h1 >= T1 and h1 - h2 >= M1
  stage 2  rescue   the briefs stage 1 abstained on: r_a = (1 - w) * h_a + w * s_a, s_a the
                    strongest owned-skill cosine of a (h_a when a owns no skill); fire iff
                    r1 >= T2 and r1 - r2 >= M2 and the restriction holds:
                      none    nothing more
                      agree   the rescue's top-1 is also the header's top-1
                      rank1   the rescue's top-1 is within the header's top-2
                      gap     r1 - max over every other agent of r >= M2 (the margin is measured
                              against every agent, not only the caller's pool)
  else abstain.

Per pool, as the runtime does: s2 is the runner-up inside the caller's pool (0.0 with
one candidate), the constants are the same for the global pool and every caller pool.

Calibration on the CAL half of the brief families only (eval_route_multivector.family_halves):
per candidate, the (T1, M1, T2, M2) with the most handoffs on the global pool's cal rows while
wrong <= --max-wrong and the pooled foreign fire of the restricted pools <= --max-foreign.
Candidates, simplest first (the order breaks ties): header (stage 1 alone),
same-w (one threshold and margin for both stages), then none / agree / rank1 / gap per weight.
The candidate with the most cal handoffs under both caps is chosen on the cal half alone; the
test half, the handwritten challenge and the sibling's route fixture
(tasks_reach_the_agent_of_their_field_and_uncovered_tasks_reach_none, read from the octomind
sources) are scored at every candidate's point after the choice is fixed and never fed back.

  uv run python scripts/eval_route_cascade.py --model checkpoints/route-fix-inputs/incumbent \
      --model checkpoints/route-fix-inputs/trained --briefs checkpoints/route-fix-inputs/agent_briefs.jsonl \
      --challenge checkpoints/route-fix-inputs/handwritten-challenge.jsonl \
      --json-out checkpoints/route-fix-inputs/cascade.json
  uv run python scripts/eval_route_cascade.py --model <dir> --apply checkpoints/route-fix-inputs/cascade.json \
      --briefs <fresh briefs.jsonl>       every recorded point applied, nothing fitted
  uv run python scripts/eval_route_cascade.py --model <dir> --model <dir> --apply checkpoints/route-fix-inputs/cascade.json \
      --apply-index 0 --challenge <challenge.jsonl> --octomind <octomind>
                                           fixed scorer: the chosen point and the configured header recorded for
                                           model 0, applied as they are to every --model, nothing fitted

Importable: rank_pool, decide, decision_rows, outcome, fires, calibrate, evaluate_point,
load_fixture_corpus, score_model, fixed_points, apply_fixed do the parts.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, fields
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eval_route_multivector as mv  # noqa: E402
from eval_route_multivector import (  # noqa: E402
    DEFAULT_MARGINS, DEFAULT_THRESHOLDS, MAX_FOREIGN, MAX_WRONG,
    Corpus, Pool, Vectors, encode_corpus, family_halves, fallback, load_corpus, load_encoder,
    rank_metrics, skill_scores, take,
)
from eval_runtime_gate import _END, _STRING, strip_comments, tuples, unescape  # noqa: E402

REPO = mv.REPO
# w of the rescue score (1 - w) * header + w * strongest owned skill.
DEFAULT_WEIGHTS = "0.5,0.7"
DEFAULT_RESTRICTIONS = "none,agree,rank1,gap"
RANK_CUT = 1  # rank1: the rescue's top-1 is within the header's top-2
Matrix = np.ndarray


# ---------------------------------------------------------------------------
# Candidates
# ---------------------------------------------------------------------------

HEADER, SAME = "header", "same"


@dataclass(frozen=True)
class Candidate:
    name: str
    weight: float  # w of the rescue score, 0 for header
    restriction: str  # header | same | none | agree | rank1 | gap

    def numbers(self) -> dict:
        return {"weight": self.weight, "restriction": self.restriction}


def build_candidates(weights: list[float], restrictions: list[str]) -> list[Candidate]:
    """Simplest first: the order breaks ties in the selection."""
    out = [Candidate(HEADER, 0.0, HEADER)]
    out += [Candidate(f"same-{w:g}", w, SAME) for w in weights]
    out += [Candidate(f"{r}-{w:g}", w, r) for r in restrictions for w in weights]
    return out


@dataclass
class Settings:
    candidates: list[Candidate]
    weights: list[float]
    thresholds: list[float]
    margins: list[float]
    skill_top_k: int
    max_wrong: float
    max_foreign: float
    configured: tuple[float, float]  # eval.route_threshold / route_margin: no fitting


# ---------------------------------------------------------------------------
# Ranking and decision
# ---------------------------------------------------------------------------


@dataclass
class Ranked:
    """Per brief within one pool: the header and the rescue ranking the cascade reads.
    Agents are indices into corpus.agents; ranks are positions inside the pool, -1 outside."""

    inside: np.ndarray  # bool: the brief's agent is a candidate
    gold: np.ndarray  # the brief's agent, -1 when it is not a candidate
    h1: Matrix
    h2: Matrix
    h_top: Matrix  # the header's top-1
    h_rank: Matrix  # the gold's header rank
    r1: Matrix
    r2: Matrix
    r_top: Matrix  # the rescue's top-1
    r_rank: Matrix  # the gold's rescue rank
    h_rank_of_r: Matrix  # header rank of the rescue's top-1
    r_second: Matrix  # best rescue score among every other agent


def sub(rk: Ranked, mask: np.ndarray) -> Ranked:
    return Ranked(**{f.name: getattr(rk, f.name)[mask] for f in fields(Ranked)})


def rank_pool(header: Matrix, rescue: Matrix, corpus: Corpus, pool: Pool) -> Ranked:
    index = {a.tag: i for i, a in enumerate(corpus.agents)}
    cands = np.array([index[t] for t in pool.candidates])
    gold = np.array([index.get(b["agent"], -1) for b in corpus.briefs])
    rows = np.arange(len(gold))

    def order(scores: Matrix) -> Matrix:
        return np.argsort(-scores[:, cands], axis=1, kind="stable")  # runtime keeps candidate order on ties

    def top(scores: Matrix, ord: Matrix) -> tuple[Matrix, Matrix]:
        best = scores[rows, cands[ord[:, 0]]]
        second = scores[rows, cands[ord[:, 1]]] if len(cands) > 1 else np.zeros(len(gold))
        return best, second

    def rank_of(ord: Matrix, agent: Matrix) -> Matrix:
        hit = cands[ord] == agent[:, None]
        return np.where(hit.any(axis=1), hit.argmax(axis=1), -1)

    h_order, r_order = order(header), order(rescue)
    h1, h2 = top(header, h_order)
    r1, r2 = top(rescue, r_order)
    h_top, r_top = cands[h_order[:, 0]], cands[r_order[:, 0]]
    others = rescue.copy()
    others[rows, r_top] = -np.inf
    return Ranked(
        inside=np.isin(gold, cands), gold=gold,
        h1=h1, h2=h2, h_top=h_top, h_rank=rank_of(h_order, gold),
        r1=r1, r2=r2, r_top=r_top, r_rank=rank_of(r_order, gold),
        h_rank_of_r=rank_of(h_order, r_top), r_second=others.max(axis=1),
    )


def grid_fire(s1: Matrix, s2: Matrix, thresholds: list[float], margins: list[float]) -> Matrix:
    """n x (len(thresholds) * len(margins)) bool: fires at every grid point, the margin fastest."""
    over_t = s1[:, None] >= np.asarray(thresholds, dtype=float)[None, :]
    over_m = (s1 - s2)[:, None] >= np.asarray(margins, dtype=float)[None, :]
    return (over_t[:, :, None] & over_m[:, None, :]).reshape(len(s1), -1)


def grid_fire2(rk: Ranked, thresholds: list[float], margins: list[float], restriction: str) -> Matrix:
    """The rescue gate at every grid point, with its restriction; nothing for the header candidate."""
    ok = grid_fire(rk.r1, rk.r2, thresholds, margins)
    if restriction == HEADER:
        ok[:] = False
    elif restriction == "agree":
        ok &= (rk.r_top == rk.h_top)[:, None]
    elif restriction == "rank1":
        ok &= (rk.h_rank_of_r <= RANK_CUT)[:, None]
    elif restriction == "gap":
        ok &= np.tile((rk.r1 - rk.r_second)[:, None] >= np.asarray(margins, dtype=float)[None, :], (1, len(thresholds)))
    return ok


def decide(rk: Ranked, point: "Point") -> np.ndarray:
    """Per brief 0 abstain, 1 a header firing, 2 a rescue firing."""
    fire1 = grid_fire(rk.h1, rk.h2, [point.t1], [point.m1])[:, 0]
    fire2 = grid_fire2(rk, [point.t2], [point.m2], point.candidate.restriction)[:, 0]
    return np.where(fire1, 1, np.where(fire2, 2, 0))


def decision_rows(rk: Ranked, corpus: Corpus, stage: np.ndarray) -> list[dict]:
    """eval_route-like rows of a cascade decision: top1 is the agent handed to (None when
    abstaining), rank the gold's rank in the ranking that decided (header at stage 1, the
    rescue otherwise), header_top the header's top-1 whatever happened."""
    tags = [a.tag for a in corpus.agents]
    rows = []
    for i, brief in enumerate(corpus.briefs):
        if stage[i] == 1:
            top1, rank = tags[rk.h_top[i]], rk.h_rank[i]
        else:
            top1, rank = (tags[rk.r_top[i]] if stage[i] == 2 else None), rk.r_rank[i]
        rows.append({
            "style": brief["style"], "gold": brief["agent"], "top1": top1, "rank": int(rank),
            "stage": int(stage[i]), "header_top": tags[rk.h_top[i]],
        })
    return rows


def outcome(rows: list[dict]) -> dict:
    """handoff / wrong / abstain shares: a row with top1 None abstained."""
    if not rows:
        return {"n": 0, "handoff": 0.0, "wrong": 0.0, "abstain": 0.0}
    fired = [r for r in rows if r["top1"] is not None]
    hand = sum(r["top1"] == r["gold"] for r in fired)
    return {"n": len(rows), "handoff": hand / len(rows), "wrong": (len(fired) - hand) / len(rows),
            "abstain": (len(rows) - len(fired)) / len(rows)}


def fires(rows: list[dict]) -> dict:
    """Briefs outside a pool the gate hands on: every firing is wrong."""
    fired = sum(r["top1"] is not None for r in rows)
    return {"n": len(rows), "fire": fired / len(rows) if rows else 0.0}


def stages(rows: list[dict]) -> dict:
    n = len(rows)
    return {"header": sum(r["stage"] == 1 for r in rows) / n if n else 0.0,
            "rescue": sum(r["stage"] == 2 for r in rows) / n if n else 0.0}


def by_style(rows: list[dict]) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for r in rows:
        out.setdefault(r["style"], []).append(r)
    return out


# ---------------------------------------------------------------------------
# Calibration
# ---------------------------------------------------------------------------


@dataclass
class Point:
    candidate: Candidate
    t1: float
    m1: float
    t2: float
    m2: float
    foreign_cap_met: bool
    cal: dict  # the cal half at the point: n, handoff, wrong, foreign_fire, stage1

    def numbers(self) -> dict:
        return {"t1": self.t1, "m1": self.m1, "t2": self.t2, "m2": self.m2, **self.candidate.numbers()}

    @classmethod
    def from_numbers(cls, recorded: dict, candidate: Candidate) -> "Point":
        keys = ("t1", "m1", "t2", "m2")
        return cls(candidate, *(recorded[k] for k in keys), True, {})


def calibrate(cand: Candidate, pools: dict[str, Ranked], cal: np.ndarray, thresholds: list[float],
              margins: list[float], max_wrong: float, max_foreign: float) -> Point | None:
    """The (T1, M1, T2, M2) with the most handoffs on the global pool's cal rows while wrong <=
    max_wrong and the restricted pools' pooled foreign fire <= max_foreign. Ties: fewer wrong, more
    stage-1 handoffs, the wider M1, the lower T1, the wider M2, the lower T2. When no point keeps
    the foreign cap, the best under the wrong cap alone comes back with foreign_cap_met False; None
    when even that fails."""
    T, M = len(thresholds), len(margins)
    g = sub(pools["global"], cal & pools["global"].inside)
    f1 = grid_fire(g.h1, g.h2, thresholds, margins)
    hit1 = f1 & (g.h_top == g.gold)[:, None]
    hand1, wrong1 = hit1.sum(0), (f1 & ~hit1).sum(0)
    n = max(len(g.gold), 1)
    if cand.restriction == HEADER:
        hand, wrong, stage1 = hand1[:, None], wrong1[:, None], hand1[:, None]
    else:
        f2 = grid_fire2(g, thresholds, margins, cand.restriction)
        hit2 = f2 & (g.r_top == g.gold)[:, None]
        rest = (~f1).astype(np.int64)
        hand = hand1[:, None] + rest.T @ hit2  # the rescue acts only on the briefs stage 1 left
        wrong = wrong1[:, None] + rest.T @ (f2 & ~hit2)
        stage1 = np.repeat(hand1[:, None], T * M, axis=1)
    fire, n_foreign = np.zeros_like(hand, dtype=float), 0
    for name, rk in pools.items():
        if name == "global":
            continue
        foreign = cal & ~rk.inside
        f = sub(rk, foreign)
        n_foreign += int(foreign.sum())
        F1 = grid_fire(f.h1, f.h2, thresholds, margins).astype(np.int64)  # any fire leaves the caller: all count
        F2 = grid_fire2(f, thresholds, margins, cand.restriction).astype(np.int64)
        fire += F1.sum(0)[:, None]
        if cand.restriction != HEADER:
            fire += F2.sum(0)[None, :] - F1.T @ F2  # the rescue on the briefs stage 1 left
    hand, wrong, stage1, foreign = hand / n, wrong / n, stage1 / n, fire / max(n_foreign, 1)
    if cand.restriction == SAME:  # one point for both stages: the diagonal only
        d = np.arange(T * M)
        hand, wrong, stage1, foreign = (x[d, d][:, None] for x in (hand, wrong, stage1, foreign))
        cells = [(k, 0) for k in range(T * M) if wrong[k, 0] <= max_wrong]  # the second index is formal: (t1, m1) twice
    else:
        cells = [(int(i), int(j)) for i, j in np.argwhere(wrong <= max_wrong)]
    best = relaxed = None
    for i, j in cells:
        key = (-hand[i, j], wrong[i, j], -stage1[i, j], -margins[i % M], thresholds[i // M],
               -margins[j % M], thresholds[j // M])
        if relaxed is None or key < relaxed[0]:
            relaxed = (key, i, j)
        if foreign[i, j] <= max_foreign and (best is None or key < best[0]):
            best = (key, i, j)
    if best is None and relaxed is None:
        return None
    _, i, j = best or relaxed
    t1, m1 = thresholds[i // M], margins[i % M]
    t2, m2 = {(HEADER,): (0.0, 0.0), (SAME,): (t1, m1)}.get((cand.restriction,), (thresholds[j // M], margins[j % M]))
    return Point(cand, t1, m1, t2, m2, best is not None, {
        "n": len(g.gold), "handoff": float(hand[i, j]), "wrong": float(wrong[i, j]),
        "foreign_fire": float(foreign[i, j]), "foreign_n": n_foreign, "stage1": float(stage1[i, j]),
    })


def choose(points: dict[str, Point | None], candidates: list[Candidate]) -> str | None:
    """The candidate with the most cal handoffs under both caps; ties go to the simpler candidate,
    then to fewer wrong handoffs."""
    order = {c.name: k for k, c in enumerate(candidates)}
    live = [p for p in points.values() if p and p.foreign_cap_met]
    if not live:
        return None
    return min(live, key=lambda p: (-p.cal["handoff"], order[p.candidate.name], p.cal["wrong"])).candidate.name


# ---------------------------------------------------------------------------
# Evaluation at a point
# ---------------------------------------------------------------------------


def evaluate_point(pools: dict[str, Ranked], corpus: Corpus, halves: dict[str, str] | None, point: Point) -> dict:
    """One point on whatever briefs the corpus holds: the global pool whole, and split by halves
    when there are any; every restricted pool's in and foreign briefs."""
    cal = (np.array([halves[b["family"]] == "cal" for b in corpus.briefs]) if halves
           else np.ones(len(corpus.briefs), dtype=bool))
    g = pools["global"]
    rows = decision_rows(g, corpus, decide(g, point))
    rep: dict = {"all": {**outcome(rows), **rank_metrics(rows)}, "stages": stages(rows)}
    if halves is not None:
        test = take(rows, ~cal)
        hard = [r for r in test if r["header_top"] != r["gold"]]
        rep.update({
            "cal": outcome(take(rows, cal)),
            "test": {**outcome(test), **rank_metrics(test)},
            "styles": {s: {**outcome(r), **rank_metrics(r)} for s, r in by_style(test).items()},
            "hard": {"n": len(hard), "handoff": outcome(hard)["handoff"]},
        })
    pools_out: dict[str, dict] = {}
    pooled_in: list[dict] = []
    pooled_foreign: list[dict] = []
    for name, rk in pools.items():
        if name == "global":
            continue
        r = decision_rows(rk, corpus, decide(rk, point))
        inside, foreign = take(r, rk.inside), take(r, ~rk.inside)
        entry = {"in": outcome(inside), "foreign": fires(foreign)}
        if halves is not None:
            entry["cal"] = {"in": outcome(take(inside, cal[rk.inside])), "foreign": fires(take(foreign, cal[~rk.inside]))}
            inside, foreign = take(inside, ~cal[rk.inside]), take(foreign, ~cal[~rk.inside])
            entry["test"] = {"in": outcome(inside), "foreign": fires(foreign)}
        pools_out[name] = entry
        pooled_in += inside
        pooled_foreign += foreign
    rep["pools"] = pools_out
    rep["pools_pooled"] = {"in": outcome(pooled_in), "foreign": fires(pooled_foreign)}  # the test half
    return rep


def fixture_result(rows: list[dict]) -> dict:
    """The route fixture's own counts: wrong (handed to an agent when the fixture expects
    another one or none) and missed (no agent where it expects one)."""
    wrong = sum(r["top1"] is not None and r["top1"] != r["gold"] for r in rows)
    missed = sum(r["top1"] is None and r["gold"] != "" for r in rows)
    return {"n": len(rows), "wrong": wrong, "missed": missed,
            "notes": [f"{r['task'][:60]!r}: expected {r['gold'] or None}, got {r['top1']}"
                      for r in rows if (r["top1"] or "") != r["gold"]]}


def load_fixture_corpus(octomind: Path, repo: Path) -> tuple[Corpus, int]:
    """The sibling's route fixture as a corpus: the roster with its own header texts and the tap's
    owned skills, the tasks as briefs (agent "" where the fixture expects no agent, so any handoff
    is wrong), one global pool; and MAX_MISSED_AGENT_TASKS."""
    source = strip_comments((octomind / "src" / "mcp" / "orchestration" / "tap_route_tests.rs").read_text())
    roster = tuples(source, "const AGENT_ROSTER", rf"\(\s*{_STRING}\s*,\s*{_STRING}\s*,\s*{_STRING}{_END}")
    tasks = tuples(source, "const AGENT_TASKS", rf"\(\s*{_STRING}\s*,\s*(?:Some\({_STRING}\)|None){_END}")
    max_missed = int(re.search(r"const MAX_MISSED_AGENT_TASKS: usize = (\d+);", source).group(1))
    owned = mv.load_owned_skills(repo)
    agents = [mv.Agent(unescape(tag), f"{unescape(title)}. {unescape(description)}", None, owned.get(unescape(tag), []))
              for tag, title, description in roster]
    briefs = [{"agent": unescape(expected), "style": "fixture", "brief": unescape(task), "family": "fixture", "task": unescape(task)}
              for task, expected in tasks]
    return Corpus(agents, briefs, [Pool("global", "global", [a.tag for a in agents])], {}, {}), max_missed


def load_extras(challenge_path: Path | None, octomind: Path | None, repo: Path) -> tuple[Corpus | None, Corpus | None, int]:
    """The handwritten challenge and the sibling's route fixture with the limit its source declares;
    both are only ever scored at points fixed elsewhere."""
    challenge = fixture = None
    max_missed = 0
    if challenge_path:
        challenge = load_corpus(repo, challenge_path)
        print(f"challenge: {challenge_path} ({len(challenge.briefs)} briefs, scored whole, never fitted on)")
    if octomind:
        fixture, max_missed = load_fixture_corpus(octomind, repo)
        print(f"fixture: {octomind} route test, {len(fixture.briefs)} tasks, {len(fixture.agents)} agents "
              f"on the roster, wrong 0 and missed <= {max_missed} to pass")
    return challenge, fixture, max_missed


# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------


def score_model(name: str, encoder, corpus: Corpus, halves: dict[str, str], st: Settings,
                challenge: Corpus | None, fixture: Corpus | None, max_missed: int) -> dict:
    """Every candidate calibrated on the cal half, the choice made, then every candidate's point
    scored on the test half, the challenge and the fixture."""
    weights = sorted({0.0, *st.weights})
    pools = encode_pools(encoder, corpus, st.skill_top_k, weights)
    cal = np.array([halves[b["family"]] == "cal" for b in corpus.briefs])
    points: dict[str, Point | None] = {
        c.name: calibrate(c, pools[c.weight], cal, st.thresholds, st.margins, st.max_wrong, st.max_foreign)
        for c in st.candidates
    }
    chosen = choose(points, st.candidates)

    extra = {label: (encode_pools(encoder, other, st.skill_top_k, weights), other)  # label -> (pools, corpus)
             for label, other in (("challenge", challenge), ("fixtures", fixture)) if other is not None}

    def scored(label: str, point: Point) -> dict:
        if label not in extra:
            return {}
        opools, other = extra[label]
        return score_extra(label, point, opools[point.candidate.weight], other, max_missed)

    configured = Point(Candidate(HEADER, 0.0, HEADER), *st.configured, 0.0, 0.0, True, {})
    candidates = {}
    for c in st.candidates:
        point = points[c.name]
        if point is None:
            candidates[c.name] = None
            continue
        candidates[c.name] = {
            "point": point.numbers(), "foreign_cap_met": point.foreign_cap_met, "selection": point.cal,
            **evaluate_point(pools[c.weight], corpus, halves, point),
            **{label: scored(label, point) for label in extra},
        }
    return {
        "model": name, "encoder": getattr(encoder, "name", name), "pooling": getattr(encoder, "pooling", None),
        "configured": {"t": st.configured[0], "m": st.configured[1],
                       **evaluate_point(pools[0.0], corpus, halves, configured),
                       **{label: scored(label, configured) for label in extra}},
        "chosen": chosen, "candidates": candidates,
    }


def apply_recorded(name: str, encoder, recorded: dict, corpus: Corpus, index: int = 0) -> dict:
    """Every candidate point recorded for recorded["models"][index], applied to briefs as they
    are: no halves, nothing fitted."""
    spec = recorded["settings"]["candidates"]
    candidates = [Candidate(f["name"], f["weight"], f["restriction"]) for f in spec]
    cands = {c.name: c for c in candidates}
    weights = sorted({0.0, *(c.weight for c in candidates)})
    pools = encode_pools(encoder, corpus, recorded["settings"]["skill_top_k"], weights)
    out = {}
    for cname, f in recorded["models"][index]["candidates"].items():
        if not f:
            continue
        point = Point.from_numbers(f["point"], cands[cname])
        out[cname] = {"point": point.numbers(), **evaluate_point(pools[point.candidate.weight], corpus, None, point)}
    return {"model": name, "chosen": recorded["models"][index]["chosen"], "brief_count": len(corpus.briefs),
            "dropped_briefs": corpus.dropped_briefs, "candidates": out}


def encode_pools(encoder, corpus: Corpus, top_k: int, weights: list[float]) -> dict[float, dict[str, Ranked]]:
    """The corpus encoded by one model; its pools ranked per rescue weight (0 = the header alone)."""
    vecs = encode_corpus(encoder, corpus)
    header = vecs.briefs @ vecs.agents.T
    strongest, _ = skill_scores(vecs, top_k)
    return {w: {p.name: rank_pool(header, fallback((1 - w) * header + w * strongest, header), corpus, p)
                for p in corpus.pools} for w in weights}


def score_extra(label: str, point: Point, opools: dict[str, Ranked], other: Corpus, max_missed: int) -> dict:
    """The challenge scored whole at a point, or the route fixture's counts at it against the limit
    its source declares; nothing here fits anything."""
    if label == "challenge":
        return evaluate_point(opools, other, None, point)
    g = opools["global"]
    rows = decision_rows(g, other, decide(g, point))
    for row, brief in zip(rows, other.briefs):
        row["task"] = brief["task"]
    counts = fixture_result(rows)
    counts["passed"] = counts["wrong"] == 0 and counts["missed"] <= max_missed
    return {"all": {**outcome(rows), **rank_metrics(rows)}, "fixture": counts}


def number(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def fixed_points(recorded: dict, index: int) -> dict:
    """The fixed scorer of a recorded report: the chosen candidate's point of its model `index` and
    the configured header the report recorded. A ValueError names what the report lacks."""
    models = recorded["models"]
    if not 0 <= index < len(models):
        raise ValueError(f"index {index} is outside the report's {len(models)} models")
    settings = recorded["settings"]
    if not isinstance(settings.get("skill_top_k"), int):
        raise ValueError("the report records no skill_top_k")
    spec = {f["name"]: Candidate(f["name"], f["weight"], f["restriction"]) for f in settings["candidates"]}
    model = models[index]
    name = model.get("chosen")
    fitted = model.get("candidates", {}).get(name) if isinstance(name, str) else None
    point = fitted.get("point") if isinstance(fitted, dict) else None
    if name not in spec or not isinstance(point, dict) or not all(number(point.get(k)) for k in ("t1", "m1", "t2", "m2")):
        raise ValueError(f"recorded model {index} has no chosen point to apply (chosen {name!r})")
    configured = settings.get("configured_point")
    if not isinstance(configured, (list, tuple)) or len(configured) != 2 or not all(number(x) for x in configured):
        raise ValueError("the report records no configured header point")
    return {"source_model": model.get("model"), "chosen": name,
            "points": {"header": Point(Candidate(HEADER, 0.0, HEADER), *configured, 0.0, 0.0, True, {}),
                       name: Point.from_numbers(point, spec[name])}}


def pooled_half(pools: dict[str, dict], half: str, kind: str, shares: tuple[str, ...]) -> dict:
    """One half of the restricted pools' `in` (or `foreign`) briefs pooled the way evaluate_point pools
    the test half: every share weighted by its pool's brief count."""
    n = sum(p[half][kind]["n"] for p in pools.values())
    return {"n": n, **{k: sum(p[half][kind]["n"] * p[half][kind][k] for p in pools.values()) / n if n else 0.0
                       for k in shares}}


def apply_fixed(name: str, encoder, points: dict[str, Point], top_k: int, corpus: Corpus, halves: dict[str, str],
                challenge: Corpus | None, fixture: Corpus | None, max_missed: int) -> dict:
    """Every fixed point applied as it is to one model: on the briefs by family halves, then on the
    whole challenge and the route fixture. Nothing is fitted; every model gets the same points."""
    weights = sorted({p.candidate.weight for p in points.values()})
    pools = encode_pools(encoder, corpus, top_k, weights)
    extra = {label: (encode_pools(encoder, other, top_k, weights), other)
             for label, other in (("challenge", challenge), ("fixtures", fixture)) if other is not None}
    branches = {}
    for label, point in points.items():
        scored = evaluate_point(pools[point.candidate.weight], corpus, halves, point)
        scored["pools_pooled_cal"] = {kind: pooled_half(scored["pools"], "cal", kind, shares)  # the cap's half
                                      for kind, shares in (("in", ("handoff", "wrong", "abstain")), ("foreign", ("fire",)))}
        branches[label] = {"point": point.numbers(), **scored,
                           **{name: score_extra(name, point, opools[point.candidate.weight], other, max_missed)
                              for name, (opools, other) in extra.items()}}
    return {"model": name, "encoder": getattr(encoder, "name", name), "pooling": getattr(encoder, "pooling", None),
            "brief_count": len(corpus.briefs), "dropped_briefs": corpus.dropped_briefs, "branches": branches}


# ---------------------------------------------------------------------------
# Console and CLI
# ---------------------------------------------------------------------------


def print_applied(rep: dict) -> None:
    print(f"\nmodel: {rep['model']}  recorded points, no fitting; briefs: {rep['brief_count']} rows")
    print(f"  {'candidate':<14}{'point':>18}{'n':>6}{'handoff':>9}{'wrong':>7}{'abstain':>9}{'top1':>7}{'pools':>7}{'foreign':>8}")
    for name, f in rep["candidates"].items():
        p, a, pooled = f["point"], f["all"], f["pools_pooled"]
        mark = "*" if name == rep["chosen"] else " "
        print(f"  {name:<13}{mark}{p['t1']:>5.2f}/{p['m1']:<5.2f}{p['t2']:>5.2f}/{p['m2']:<5.2f}{a['n']:>6}{a['handoff']:>9.3f}"
              f"{a['wrong']:>9.3f}{a['abstain']:>9.3f}{a['top1']:>7.3f}{pooled['in']['handoff']:>7.3f}{pooled['foreign']['fire']:>8.3f}")


def print_fixed(report: dict) -> None:
    """The fixed scorer's report: the points once, then every model's two branches on the same columns."""
    fixed = report["fixed"]
    head, chosen = fixed["points"]["header"], fixed["points"][fixed["chosen"]]
    print(f"\napply: {report['apply']} --apply-index {report['apply_index']}: the points recorded for model "
          f"{fixed['source_model']}, applied as they are to every --model; nothing fitted")
    print(f"  fixed points: header {head['t1']:.2f}/{head['m1']:.2f}; {fixed['chosen']} {chosen['t1']:.2f}/{chosen['m1']:.2f} "
          f"then {chosen['t2']:.2f}/{chosen['m2']:.2f}, rescue weight {chosen['weight']:g}, restriction {chosen['restriction']}")
    print("  cal / test = the family halves of the briefs at the fixed point; foreign = pooled fire of the restricted "
          "pools on foreign briefs; challenge = every brief; correct = handed to its own agent")
    head, row = "{:<5}" + "{:>8}" * 4, "{:<5}" + "{:>8.3f}" * 4
    print(f"  {'branch':<12}{'T1/M1':>11}{'T2/M2':>11}  " + head.format("cal", "correct", "wrong", "abstain", "foreign")
          + "  " + head.format("test", "correct", "wrong", "abstain", "foreign")
          + f"  {'challenge h/w':>14}  {'fixture wrong/missed':>20}")
    for rep in report["models"]:
        print(f"\nmodel: {rep['model']}  pooling={rep['pooling']}")
        for name, f in rep["branches"].items():
            p, cal, t = f["point"], f["cal"], f["test"]
            mark = "*" if name == fixed["chosen"] else " "
            ch = f"{f['challenge']['all']['handoff']:.3f}/{f['challenge']['all']['wrong']:.3f}" if "challenge" in f else "-"
            fx = (f"{f['fixtures']['fixture']['wrong']}/{f['fixtures']['fixture']['missed']} "
                  + ("pass" if f["fixtures"]["fixture"]["passed"] else "FAIL")) if "fixtures" in f else "-"
            print(f"  {name:<11}{mark}{p['t1']:>5.2f}/{p['m1']:<5.2f}{p['t2']:>5.2f}/{p['m2']:<5.2f}  "
                  + row.format("", cal["handoff"], cal["wrong"], cal["abstain"], f["pools_pooled_cal"]["foreign"]["fire"])
                  + "  " + row.format("", t["handoff"], t["wrong"], t["abstain"], f["pools_pooled"]["foreign"]["fire"])
                  + f"  {ch:>14}  {fx:>20}")
            if "fixtures" in f and f["fixtures"]["fixture"]["notes"]:
                print(f"    fixture notes, {name}: " + "; ".join(f["fixtures"]["fixture"]["notes"]))


def print_model(rep: dict, max_missed: int) -> None:
    c = rep["configured"]
    line = (f"  header at the configured point {c['t']}/{c['m']}, all rows: handoff={c['all']['handoff']:.3f} "
            f"wrong={c['all']['wrong']:.3f} abstain={c['all']['abstain']:.3f} top1={c['all']['top1']:.3f}")
    if "fixtures" in c:
        fx = c["fixtures"]["fixture"]
        line += f"; route fixture wrong {fx['wrong']}, missed {fx['missed']} of {fx['n']}"
    print(f"\nmodel: {rep['model']}  pooling={rep['pooling']}\n{line}")
    print("  cal = the family cal half the point was chosen on (caps there); test = held-out half at that point; "
          "foreign = pooled fire of the restricted pools on foreign briefs; challenge / fixture scored after the choice")
    print(f"  {'candidate':<14}{'T1/M1':>12}{'T2/M2':>12}  {'cal handoff':>11}{'wrong':>7}{'foreign':>8}{'stage1':>7}"
          f"  {'test handoff':>12}{'wrong':>7}{'abstain':>8}{'foreign':>8}  {'challenge h/w':>13}  {'fixture wrong/missed':>20}")
    for name, f in rep["candidates"].items():
        if f is None:
            print(f"  {name:<14} no point keeps the caps on the cal half")
            continue
        p, sel, cal, t = f["point"], f["selection"], f["cal"], f["test"]
        mark = "*" if name == rep["chosen"] else " "
        ch = f"{f['challenge']['all']['handoff']:.3f}/{f['challenge']['all']['wrong']:.3f}" if "challenge" in f else "-"
        fx = (f"{f['fixtures']['fixture']['wrong']}/{f['fixtures']['fixture']['missed']}"
              + ("" if f['fixtures']['fixture']['passed'] else " FAIL")) if "fixtures" in f else "-"
        print(f"  {name:<13}{mark}{p['t1']:>5.2f}/{p['m1']:<5.2f}{p['t2']:>5.2f}/{p['m2']:<5.2f}  "
              f"{cal['handoff']:>11.3f}{cal['wrong']:>7.3f}{sel['foreign_fire']:>8.3f}{sel['stage1']:>7.3f}  "
              f"{t['handoff']:>12.3f}{t['wrong']:>7.3f}{t['abstain']:>8.3f}{f['pools_pooled']['foreign']['fire']:>8.3f}  "
              f"{ch:>13}  {fx:>20}")
    live = [n for n, f in rep["candidates"].items() if f]
    if live:
        best = max(live, key=lambda n: rep["candidates"][n]["test"]["handoff"])
        f = rep["candidates"][best]
        styles = "  ".join(f"{s}={v['top1']:.3f}/{v['handoff']:.3f}" for s, v in f["styles"].items())
        print(f"  per style, {best} on test (top1/handoff): {styles}")
        for name in dict.fromkeys([rep["chosen"], best]):
            if name and name in live:
                fx = rep["candidates"][name]["fixtures"]["fixture"]
                print(f"  fixture notes, {name}: " + ("; ".join(fx["notes"]) or "none"))
    if rep["chosen"] is None:
        print("  no candidate keeps both caps on the cal half: nothing chosen")


def write_json(report: dict, path: Path) -> None:
    if str(path) == "-":
        print(json.dumps(report, indent=2))
    else:
        path.write_text(json.dumps(report, indent=2))
        print(f"\nwrote {path}")


def parse_grid(text: str) -> list[float]:
    return [float(x) for x in text.split(",") if x.strip()]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", action="append", required=True, metavar="DIR",
                    help="dir holding the ONNX graph, tokenizer.json and 1_Pooling/; repeat to score several models")
    ap.add_argument("--onnx-file", action="append", metavar="GRAPH",
                    help="graph inside each --model dir (default model_quantized.onnx for all)")
    ap.add_argument("--repo", type=Path, default=REPO, help="tap checkout with agents/ (default: this one)")
    ap.add_argument("--config", type=Path, default=Path(__file__).resolve().parents[1] / "configs" / "default.yaml")
    ap.add_argument("--briefs", type=Path, default=None,
                    help="eval briefs (default: eval.agent_briefs_path of the config, under model/)")
    ap.add_argument("--challenge", type=Path, default=None, help="handwritten briefs scored whole after the choice")
    ap.add_argument("--octomind", type=Path, default=REPO.parent / "octomind",
                    help="octomind checkout to read the route fixture from (default: beside the tap checkout)")
    ap.add_argument("--max-wrong", type=float, default=MAX_WRONG, help="cap on wrong handoffs, cal half")
    ap.add_argument("--max-foreign", type=float, default=MAX_FOREIGN,
                    help="cap on foreign briefs a restricted pool hands on, cal half")
    ap.add_argument("--threshold-grid", default=DEFAULT_THRESHOLDS)
    ap.add_argument("--margin-grid", default=DEFAULT_MARGINS)
    ap.add_argument("--weights", default=DEFAULT_WEIGHTS, help="w of (1-w)*header + w*skill for the rescue")
    ap.add_argument("--restrictions", default=DEFAULT_RESTRICTIONS, help="rescue restrictions to score")
    ap.add_argument("--skill-top-k", type=int, default=mv.SKILL_TOP_K)
    ap.add_argument("--apply", type=Path, default=None, metavar="REPORT.json",
                    help="a report written with --json-out: apply every recorded point of its models[i] to "
                         "--briefs (one --model per recorded model, in order); nothing is fitted")
    ap.add_argument("--apply-index", type=int, default=None, metavar="I",
                    help="with --apply: the fixed scorer; apply the chosen point and the configured header recorded "
                         "for models[I] to every --model (any number), on the family halves, --challenge and the fixture")
    ap.add_argument("--json-out", type=Path, default=None, help="write the full report; '-' prints it")
    args = ap.parse_args()
    if args.apply_index is not None and args.apply is None:
        ap.error("--apply-index: needs --apply")
    onnx_files = args.onnx_file or ["model_quantized.onnx"]
    if len(onnx_files) == 1:
        onnx_files *= len(args.model)
    if len(onnx_files) != len(args.model):
        ap.error("--onnx-file: give one graph per --model, or none")

    eval_cfg = yaml.safe_load(args.config.read_text())["eval"]
    briefs_path = args.briefs or Path(__file__).resolve().parents[1] / eval_cfg["agent_briefs_path"]
    corpus = load_corpus(args.repo, briefs_path)

    recorded = json.loads(args.apply.read_text()) if args.apply else None
    settings = recorded.get("settings", {}) if recorded is not None else {}
    if recorded is not None and not (
        isinstance(recorded.get("models"), list) and recorded["models"]
        and all(isinstance(f, dict) and {"name", "weight", "restriction"} <= f.keys() for f in settings.get("candidates", []))
        and isinstance(settings.get("thresholds"), list) and isinstance(settings.get("margins"), list)
    ):
        ap.error(f"--apply: {args.apply} is not a report written with --json-out")
    if recorded and args.apply_index is None and len(recorded["models"]) != len(args.model):
        ap.error(f"--apply: the report records {len(recorded['models'])} models; give one --model per recorded model, in order")
    fixed = None
    if recorded and args.apply_index is not None:  # the fixed scorer: its points are validated before anything loads
        try:
            fixed = fixed_points(recorded, args.apply_index)
        except ValueError as e:
            ap.error(f"--apply-index: {e}")

    if fixed:  # the fixed scorer: the recorded points as they are, on every --model
        halves = family_halves(corpus.briefs)
        head = fixed["points"]["header"]
        st = Settings([], [], [], [], int(settings["skill_top_k"]), args.max_wrong, args.max_foreign, (head.t1, head.m1))
        mv.print_corpus(corpus, halves, st)
        challenge, fixture, max_missed = load_extras(args.challenge, args.octomind, args.repo)
        models = [apply_fixed(model, load_encoder(model, onnx_file), fixed["points"], st.skill_top_k, corpus, halves,
                              challenge, fixture, max_missed)
                  for model, onnx_file in zip(args.model, onnx_files)]
        report = {
            "apply": str(args.apply), "apply_index": args.apply_index, "briefs": str(briefs_path),
            "corpus": {
                "repo": str(args.repo), "brief_count": len(corpus.briefs), "families": len(halves),
                "dropped_briefs": corpus.dropped_briefs,
                "pools": {p.name: {"kind": p.kind, "candidates": p.candidates} for p in corpus.pools},
            },
            "fixed": {**fixed, "points": {label: p.numbers() for label, p in fixed["points"].items()},
                      "skill_top_k": st.skill_top_k},
            "challenge": {"briefs": str(args.challenge), "count": len(challenge.briefs)} if challenge else None,
            "fixtures": {"source": str(args.octomind), "max_missed": max_missed, "n": len(fixture.briefs)} if fixture else None,
            "models": models,
        }
        print_fixed(report)
        if args.json_out:
            write_json(report, args.json_out)
        return 0

    if recorded:  # the challenge rows: scored at the recorded points, never fitted on
        st = Settings([], [], [float(x) for x in settings["thresholds"]], [float(x) for x in settings["margins"]],
                      int(settings["skill_top_k"]), args.max_wrong, args.max_foreign,
                      (float(eval_cfg["route_threshold"]), float(eval_cfg["route_margin"])))
        mv.print_corpus(corpus, None, st)
        print(f"\napply: {args.apply}, recorded points, no fitting")
        models = [apply_recorded(model, load_encoder(model, onnx_file), recorded, corpus, i)
                  for i, (model, onnx_file) in enumerate(zip(args.model, onnx_files))]
        for rep in models:
            print_applied(rep)
        if args.json_out:
            write_json({"apply": str(args.apply), "briefs": str(briefs_path), "models": models}, args.json_out)
        return 0

    weights = parse_grid(args.weights)
    restrictions = [r.strip() for r in args.restrictions.split(",") if r.strip()]
    unknown = [r for r in restrictions if r not in ("none", "agree", "rank1", "gap")]
    if unknown:
        ap.error(f"--restrictions: unknown {unknown}")
    candidates = build_candidates(weights, restrictions)
    st = Settings(candidates, weights, parse_grid(args.threshold_grid), parse_grid(args.margin_grid),
                  args.skill_top_k, args.max_wrong, args.max_foreign,
                  (float(eval_cfg["route_threshold"]), float(eval_cfg["route_margin"])))
    halves = family_halves(corpus.briefs)
    mv.print_corpus(corpus, halves, st)
    challenge, fixture, max_missed = load_extras(args.challenge, args.octomind, args.repo)
    print(f"rescue weights {weights}, restrictions {restrictions}; candidates: {', '.join(c.name for c in candidates)}")

    models = []
    for model, onnx_file in zip(args.model, onnx_files):
        models.append(score_model(model, load_encoder(model, onnx_file), corpus, halves, st, challenge, fixture, max_missed))
        print_model(models[-1], max_missed)

    if args.json_out:
        report = {
            "corpus": {
                "repo": str(args.repo), "briefs": str(briefs_path),
                "agents": {a.tag: {"uses": a.uses, "skills": [s.name for s in a.skills]} for a in corpus.agents},
                "brief_count": len(corpus.briefs), "families": len(halves), "dropped_briefs": corpus.dropped_briefs,
                "pools": {p.name: {"kind": p.kind, "candidates": p.candidates} for p in corpus.pools},
                "small_pools": corpus.small_pools,
            },
            "settings": {
                "onnx_files": onnx_files, "thresholds": st.thresholds, "margins": st.margins,
                "weights": weights, "restrictions": restrictions, "skill_top_k": st.skill_top_k,
                "max_wrong": st.max_wrong, "max_foreign": st.max_foreign, "configured_point": list(st.configured),
                "candidates": [{"name": c.name, **c.numbers()} for c in candidates],
                "gate": ("stage 1: h1 >= t1 and h1 - h2 >= m1; stage 2, briefs stage 1 abstained on: "
                         "r1 >= t2 and r1 - r2 >= m2 and the restriction; r = (1 - w) * h + w * strongest owned-skill cosine; "
                         "restrictions: agree = rescue top-1 is the header top-1, rank1 = within the header's top-2, "
                         "gap = r1 - best other agent's r >= m2 over every agent"),
            },
            "challenge": {"briefs": str(args.challenge), "count": len(challenge.briefs)} if challenge else None,
            "fixtures": {"source": str(args.octomind), "max_missed": max_missed, "n": len(fixture.briefs)} if fixture else None,
            "models": models,
        }
        write_json(report, args.json_out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

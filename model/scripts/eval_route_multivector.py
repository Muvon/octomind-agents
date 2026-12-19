"""Routing eval with the agents' owned skills as extra vectors: header-only against multi-vector forms.

`octomind/src/mcp/orchestration/tap_route.rs` ranks a task brief against each
reachable agent's "<title>. <description>" and hands the task over when the best
cosine clears a threshold and leads by a margin. This script scores the same
eval briefs (`data/agent_briefs.jsonl`, eval split) against the same agents —
scanned from `agents/<ns>/default.toml`, never the generated `raw_agents.jsonl`
— with each agent additionally represented by its owned skills: the
"Title. Description" of every `agents/<ns>/skills/*/SKILL.md` frontmatter. A
brief's own `skills` labels are never read, so no eval label becomes a
sf prototype, and a skill counts only for the namespace that owns it. Every scanned
manifest header is a candidate, with or without eval briefs (the live resolver
ranks against any reachable catalog header, plain included); only gold rows need briefs.

Scored forms, each with its own calibrated operating point. Inputs per brief b
and candidate agent a, every vector L2-normalised, so a cosine is a dot product:

  h = cos(b, "<# Title>. <# Description>" of a)        the header, what ships
  s = max over the skills a owns of cos(b, "<title>. <description>")
  t = mean of the top-min(k, skills owned) of those cosines   (k = --skill-top-k)
  s = t = h when a owns no skill

  header            h
  topK              t
  max-blend-w       (1 - w) * h + w * s
  topK-blend-w      (1 - w) * h + w * t
  max-boost-b-cap   h + min(cap, b * max(0, s - h))    never below the header

Gate at a point (eval_route rule, per pool): fire iff s1 >= threshold and
s1 - s2 >= margin, s1 the best candidate's score and s2 the runner-up's (0.0 in a
one-candidate pool); a firing is a handoff when the best candidate is the brief's
agent, wrong otherwise. The JSON carries each form's formula and numbers: settings
forms[] = {name, formula, weight w, boost b, cap, k} and every forms[<name>].point =
{threshold, margin, w, b, cap, k, ...}, so a port is checked number against number.

Pools follow `# Uses:` (octomind `resolver::reachable_agents`): the global pool
(every scanned agent, as a caller outside the tap sees them) and one pool per caller
whose reachable set is nonempty (one candidate uses a runner-up score of 0.0). A brief whose agent is outside
a pool is foreign to it and the gate must not fire (cap --max-foreign). An
explicit `role` starts an agent without matching and is out of scope.

Operating point: per form, the (threshold, margin) with the most handoffs on the
CALIBRATION half of the brief families (`source`: the briefs written in one
call) while wrong <= --max-wrong and foreign fire <= --max-foreign. Every gate
metric reported is on the held-out TEST half at that point; top1 and top16 are
threshold-free and counted on the same test rows. The best of several forms on
the test half is still a selection: confirm a winner on fresh briefs before
changing tap_route.rs. Nothing here writes runtime settings.

  uv run python scripts/eval_route_multivector.py --model checkpoints/<run>/onnx
  uv run python scripts/eval_route_multivector.py \
      --model ~/.cache/huggingface/hub/models--muvon--octomind-embed/snapshots/<rev> --onnx-file onnx/model_quantized.onnx \
      --model checkpoints/<run>/onnx --onnx-file model_quantized.onnx --json-out checkpoints/<run>/route-multivector.json
  (the published model against a retrained one; --onnx-file '' loads that --model with sentence-transformers)

Apply a recorded selection to other briefs without fitting (held-out rows stay out of
calibration that way: calibration reads only --briefs, the config's file by default):
  uv run python scripts/eval_route_multivector.py --model checkpoints/<run>/onnx \
      --briefs checkpoints/<run>/handwritten-challenge.jsonl --apply checkpoints/<run>/route-multivector.json
Importable: score_frozen(model, onnx_file, repo, briefs, report, index) applies every
recorded point of report["models"][index]; apply_point(scored, corpus, threshold, margin)
scores any score matrix at a fixed point; make_form(name, formula, weight, boost, cap, k)
rebuilds a form from a settings.forms[] record; load_corpus, encode_corpus, skill_scores,
pool_rows, gate, fire_rate, rank_metrics, calibrate, evaluate_model do the parts.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import yaml

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tap_paths  # noqa: E402
from build_dataset import load_agents  # noqa: E402
from eval_gate import load_encoder  # noqa: E402
from eval_route import (  # noqa: E402
    DEFAULT_MARGINS,
    DEFAULT_THRESHOLDS,
    MAX_WRONG,
    load_eval_briefs,
    ranking_metrics,
    route_metrics,
)

# tap_route.rs: a brief from another field fires on at most 3%.
MAX_FOREIGN = 0.03
# w of (1-w) * header + w * skill.
DEFAULT_BLENDS = "0.3,0.5,0.7"
# beta:cap pairs of the boost above the header.
DEFAULT_BOOSTS = "0.5:0.05,1.0:0.10"
SKILL_TOP_K = 3
# The runtime also ranks a single reachable candidate; with none it bypasses matching.
MIN_POOL = 1

Matrix = np.ndarray
# (header, strongest skill, top-k skills) -> briefs x agents.
Scorer = Callable[[Matrix, Matrix, Matrix], Matrix]


# ---------------------------------------------------------------------------
# Corpus: scanned manifests, owned skills, eval briefs, reachability
# ---------------------------------------------------------------------------


def parse_uses(manifest: str) -> list[str] | None:
    """The entries of `# Uses:` as octomind's `parse_agent_header` reads them: only
    the header comment block before the first non-comment line, the last line wins.
    None when the agent has no header: it reaches nobody and starts a copy of itself."""
    uses = None
    for line in manifest.splitlines():
        trimmed = line.lstrip()
        if trimmed and not trimmed.startswith("#"):
            break
        if trimmed.startswith("# Uses:"):
            uses = [entry.strip() for entry in trimmed[len("# Uses:"):].split(",")]
    return uses


@dataclass
class Skill:
    name: str
    text: str  # "<title>. <description>" of the frontmatter


@dataclass
class Agent:
    tag: str
    text: str  # "<title>. <description>": what tap_route.rs embeds
    uses: list[str] | None
    skills: list[Skill]  # owned by location: agents/<tag>/skills/<name>/


@dataclass
class Pool:
    name: str  # "global" or the caller's tag
    kind: str  # global | star | uses
    candidates: list[str]


@dataclass
class Corpus:
    agents: list[Agent]
    briefs: list[dict]  # eval rows, each with `family`
    pools: list[Pool]
    small_pools: dict[str, int]  # caller -> candidates, below MIN_POOL
    dropped_briefs: dict[str, int]  # agent -> n, agents no longer in the tap


def reachable(caller: Agent, agents: list[Agent]) -> list[str]:
    """`resolver::reachable_agents` for a base agent of a tap without variants:
    every `# Uses:` entry, `*` being every other agent."""
    tags = {a.tag for a in agents}
    out: set[str] = set()
    for entry in caller.uses or []:
        if entry == "*":
            out.update(tags - {caller.tag})
            continue
        tag = entry.removesuffix(":default")  # registry.rs canonical_tag
        if tag == caller.tag:
            raise SystemExit(f"{caller.tag}: `# Uses:` names itself")
        if tag not in tags:
            raise SystemExit(f"{caller.tag}: `# Uses: {entry}` names no agent")
        out.add(tag)
    return sorted(out)


def build_pools(agents: list[Agent]) -> tuple[list[Pool], dict[str, int]]:
    """The global pool and one pool per caller whose reachable set has at least
    MIN_POOL candidates; callers below that are returned as {tag: candidates}."""
    pools = [Pool("global", "global", [a.tag for a in agents])]
    small: dict[str, int] = {}
    for agent in agents:
        if agent.uses is None:
            continue
        candidates = reachable(agent, agents)
        if len(candidates) < MIN_POOL:
            small[agent.tag] = len(candidates)
            continue
        pools.append(Pool(agent.tag, "star" if "*" in agent.uses else "uses", candidates))
    return pools, small


_FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.S)


def skill_text(skill_dir: Path) -> str:
    """"<title>. <description>" of the SKILL.md frontmatter. The body is not read."""
    path = skill_dir / "SKILL.md"
    match = _FRONTMATTER.search(path.read_text(encoding="utf-8"))
    meta = yaml.safe_load(match.group(1)) if match else None
    title = str((meta or {}).get("title") or "").strip()
    description = str((meta or {}).get("description") or "").strip()
    if not title or not description:
        raise SystemExit(f"{path}: the frontmatter needs a title and a description")
    return f"{title}. {description}"


def load_owned_skills(repo: Path) -> dict[str, list[Skill]]:
    """{namespace: its skills}, by location."""
    by_owner: dict[str, list[Skill]] = defaultdict(list)
    for skill_dir in tap_paths.skill_dirs(repo):
        by_owner[tap_paths.skill_owner(repo, skill_dir)].append(Skill(skill_dir.name, skill_text(skill_dir)))
    return by_owner


def load_corpus(repo: Path, briefs_path: Path) -> Corpus:
    skills = load_owned_skills(repo)
    agents = []
    for row in load_agents(repo):  # the scan raw_agents.jsonl is generated from
        agents.append(Agent(row["tag"], row["text"], parse_uses(row["manifest"]), skills.pop(row["tag"], [])))
    if skills:
        raise SystemExit(f"skills under a namespace without a base agent: {sorted(skills)}")
    tags = {a.tag for a in agents}
    rows = load_eval_briefs(briefs_path)
    dropped = Counter(r["agent"] for r in rows if r["agent"] not in tags)
    briefs = [{**r, "family": r.get("source") or r["agent"]} for r in rows if r["agent"] in tags]
    if not briefs:
        raise SystemExit(f"{briefs_path}: no eval brief for a scanned agent")
    pools, small = build_pools(agents)
    return Corpus(agents, briefs, pools, small, dict(sorted(dropped.items())))


def family_halves(briefs: list[dict]) -> dict[str, str]:
    """cal or test per family. The families of one agent alternate between the
    halves, the first side chosen by the agent's position, so every agent with two
    or more families lands in both halves and the split is the same on every run."""
    by_agent: dict[str, set[str]] = defaultdict(set)
    for row in briefs:
        by_agent[row["agent"]].add(row["family"])
    halves: dict[str, str] = {}
    for position, agent in enumerate(sorted(by_agent)):
        for nth, family in enumerate(sorted(by_agent[agent])):
            halves[family] = "cal" if (position + nth) % 2 == 0 else "test"
    return halves


# ---------------------------------------------------------------------------
# Vectors and forms
# ---------------------------------------------------------------------------


@dataclass
class Vectors:
    agents: Matrix  # A x d, L2-normalised
    skills: Matrix  # K x d
    skill_agent: Matrix  # K: index of the owning agent
    briefs: Matrix  # n x d


def encode(encoder, texts: list[str], batch_size: int = 32) -> Matrix:
    """`encoder.encode` with the texts sorted by length, so one long brief does not
    pad its whole batch to 512 tokens. Rows come back in input order."""
    if not texts:
        return np.zeros((0, 1), dtype=np.float32)
    order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
    sorted_vecs = encoder.encode(
        [texts[i] for i in order], normalize_embeddings=True, convert_to_numpy=True, batch_size=batch_size
    )
    out = np.empty_like(sorted_vecs)
    out[order] = sorted_vecs
    return out


def encode_corpus(encoder, corpus: Corpus) -> Vectors:
    return Vectors(
        agents=encode(encoder, [a.text for a in corpus.agents]),
        skills=encode(encoder, [s.text for a in corpus.agents for s in a.skills]),
        skill_agent=np.array([i for i, a in enumerate(corpus.agents) for _ in a.skills], dtype=np.int64),
        briefs=encode(encoder, [b["brief"] for b in corpus.briefs]),
    )


def skill_scores(vecs: Vectors, top_k: int) -> tuple[Matrix, Matrix]:
    """Per brief and agent: the strongest owned skill's cosine, and the mean of its
    top `top_k`. NaN where the agent owns no skill."""
    n, count = len(vecs.briefs), len(vecs.agents)
    strongest = np.full((n, count), np.nan)
    top = np.full((n, count), np.nan)
    for agent in range(count):
        own = np.flatnonzero(vecs.skill_agent == agent)
        if not len(own):
            continue
        sims = vecs.briefs @ vecs.skills[own].T
        strongest[:, agent] = sims.max(axis=1)
        top[:, agent] = np.sort(sims, axis=1)[:, -min(top_k, len(own)):].mean(axis=1)
    return strongest, top


def fallback(score: Matrix, header: Matrix) -> Matrix:
    """The header score where the agent owns no skill (NaN)."""
    return np.where(np.isnan(score), header, score)


@dataclass(frozen=True)
class Form:
    name: str
    score: Scorer
    formula: str = ""
    weight: float | None = None  # w of the blend forms
    boost: float | None = None  # b of the boost forms
    cap: float | None = None  # cap of the boost forms
    k: int | None = None  # top-k of the topK forms

    def numbers(self) -> dict:
        """The formula's numbers, as the JSON reports them next to the point."""
        return {"weight": self.weight, "boost": self.boost, "cap": self.cap, "k": self.k}


SCORERS: dict[str, Scorer] = {
    "h": lambda h, s, t, w, b, cap: h,
    "t": lambda h, s, t, w, b, cap: fallback(t, h),
    "(1 - w) * h + w * s": lambda h, s, t, w, b, cap: fallback((1 - w) * h + w * s, h),
    "(1 - w) * h + w * t": lambda h, s, t, w, b, cap: fallback((1 - w) * h + w * t, h),
    "h + min(cap, b * max(0, s - h))": lambda h, s, t, w, b, cap: fallback(h + np.minimum(cap, b * np.maximum(0.0, s - h)), h),
}


def make_form(name: str, formula: str, weight: float | None = None, boost: float | None = None,
              cap: float | None = None, k: int | None = None) -> Form:
    """A form from its formula and numbers, the shape of settings.forms[] in the JSON, so a
    recorded selection rebuilds its scorer without the grids it was built from."""
    if formula not in SCORERS:
        raise SystemExit(f"{name}: unknown formula {formula!r}")
    inner = SCORERS[formula]
    return Form(name, lambda h, s, t: inner(h, s, t, weight, boost, cap), formula, weight, boost, cap, k)


def build_forms(blend_weights: list[float], boosts: list[tuple[float, float]], top_k: int) -> list[Form]:
    forms = [make_form("header", "h"), make_form(f"top{top_k}", "t", k=top_k)]
    for w in blend_weights:
        forms.append(make_form(f"max-blend-{w:g}", "(1 - w) * h + w * s", weight=w))
        forms.append(make_form(f"top{top_k}-blend-{w:g}", "(1 - w) * h + w * t", weight=w, k=top_k))
    for beta, cap in boosts:
        forms.append(make_form(f"max-boost-{beta:g}-cap{cap:g}", "h + min(cap, b * max(0, s - h))", boost=beta, cap=cap))
    return forms


# ---------------------------------------------------------------------------
# Rows, metrics, calibration
# ---------------------------------------------------------------------------


def pool_rows(scores: Matrix, corpus: Corpus, pool: Pool) -> tuple[list[dict], Matrix]:
    """eval_route rows ({style, gold, top1, s1, s2, rank}) for every brief ranked
    within `pool`, and which of them have their agent in it. A brief outside the
    pool (foreign to it) ranks -1 and can never be handed over correctly."""
    index = {a.tag: i for i, a in enumerate(corpus.agents)}
    tags = list(pool.candidates)
    candidates = [index[t] for t in tags]
    sub = scores[:, candidates]
    order = np.argsort(-sub, axis=1, kind="stable")  # runtime preserves candidate order on ties
    rows, inside = [], []
    for brief, sims, ranks in zip(corpus.briefs, sub, order):
        in_pool = brief["agent"] in tags
        rows.append({
            "style": brief["style"],
            "gold": brief["agent"],
            "top1": tags[ranks[0]],
            "s1": float(sims[ranks[0]]),
            "s2": float(sims[ranks[1]]) if len(ranks) > 1 else 0.0,
            "rank": int(np.flatnonzero(ranks == tags.index(brief["agent"]))[0]) if in_pool else -1,
        })
        inside.append(in_pool)
    return rows, np.array(inside, dtype=bool)


def take(rows: list[dict], mask) -> list[dict]:
    return [row for row, keep in zip(rows, mask) if keep]


def gate(rows: list[dict], threshold: float, margin: float) -> dict:
    """correct (handoff) / wrong / abstain shares at a point, by eval_route's rule."""
    if not rows:
        return {"n": 0, "handoff": 0.0, "wrong": 0.0, "abstain": 0.0}
    m = route_metrics(rows, threshold, margin)
    return {"n": m["n"], "handoff": m["handoff"], "wrong": m["wrong"], "abstain": 1.0 - m["handoff"] - m["wrong"]}


def fire_rate(rows: list[dict], threshold: float, margin: float) -> dict:
    """Foreign briefs the gate hands to a pool member: every firing is wrong."""
    m = gate(rows, threshold, margin)
    return {"n": m["n"], "fire": m["wrong"]}


def rank_metrics(rows: list[dict]) -> dict:
    if not rows:
        return {"top1": 0.0, "top16": 0.0}
    r = ranking_metrics(rows)
    return {"top1": r["top1_acc"], "top16": r["shortlist_recall"]}


def calibrate(
    rows: list[dict],
    foreign: list[dict],
    thresholds: list[float],
    margins: list[float],
    max_wrong: float,
    max_foreign: float,
) -> dict | None:
    """The point with the most handoffs on `rows` while wrong <= max_wrong and
    foreign fire <= max_foreign. When no point keeps the foreign cap, the best under
    the wrong cap alone is returned with foreign_cap_met False; None when even that
    fails. Ties go to fewer wrong handoffs, then the wider margin, then the lower
    threshold."""
    best = relaxed = None
    for threshold in thresholds:
        for margin in margins:
            met = gate(rows, threshold, margin)
            if met["wrong"] > max_wrong:
                continue
            point = {
                **met,
                "threshold": threshold,
                "margin": margin,
                "foreign_fire": fire_rate(foreign, threshold, margin)["fire"],
            }
            key = (-point["handoff"], point["wrong"], -margin, threshold)
            if relaxed is None or key < relaxed[0]:
                relaxed = (key, point)
            if point["foreign_fire"] <= max_foreign and (best is None or key < best[0]):
                best = (key, point)
    if best is None:
        return None if relaxed is None else {**relaxed[1], "foreign_cap_met": False}
    return {**best[1], "foreign_cap_met": True}


# ---------------------------------------------------------------------------
# Evaluation
# ---------------------------------------------------------------------------


@dataclass
class Settings:
    forms: list[Form]
    thresholds: list[float]
    margins: list[float]
    skill_top_k: int
    max_wrong: float
    max_foreign: float
    configured: tuple[float, float]  # eval.route_threshold / route_margin: no fitting


def evaluate_model(name: str, vecs: Vectors, corpus: Corpus, halves: dict[str, str], st: Settings) -> dict:
    cal = np.array([halves[b["family"]] == "cal" for b in corpus.briefs])
    strongest, top = skill_scores(vecs, st.skill_top_k)
    header = vecs.briefs @ vecs.agents.T
    restricted = [p for p in corpus.pools if p.kind != "global"]
    # Where the shipped rule ranks each brief's agent: the hard briefs a form fixes or breaks.
    header_ranks = np.array([r["rank"] for r in pool_rows(header, corpus, corpus.pools[0])[0]])

    forms: dict[str, dict] = {}
    for form in st.forms:
        scored = form.score(header, strongest, top)
        rows, inside = pool_rows(scored, corpus, corpus.pools[0])
        in_cal, in_test, in_all = take(rows, inside & cal), take(rows, inside & ~cal), take(rows, inside)
        pools: dict[str, tuple[Pool, list[dict], list[dict], list[dict]]] = {}
        for pool in restricted:
            p_rows, p_inside = pool_rows(scored, corpus, pool)
            pools[pool.name] = (
                pool,
                take(p_rows, p_inside & ~cal),
                take(p_rows, ~p_inside & cal),
                take(p_rows, ~p_inside & ~cal),
            )
        point = calibrate(
            in_cal,
            [row for _, _, foreign_cal, _ in pools.values() for row in foreign_cal],
            st.thresholds, st.margins, st.max_wrong, st.max_foreign,
        )
        report: dict = {"point": None}
        forms[form.name] = report
        if form.name == "header":  # the configured point needs no fitting
            report["configured"] = {**gate(in_all, *st.configured), **rank_metrics(in_all)}
        if point is None:
            continue
        threshold, margin = point["threshold"], point["margin"]

        styles = {}
        for style in sorted({r["style"] for r in in_test}):
            style_rows = [r for r in in_test if r["style"] == style]
            styles[style] = {**gate(style_rows, threshold, margin), **rank_metrics(style_rows)}

        pool_in: list[dict] = []
        pool_foreign: list[dict] = []
        pools_out = {}
        for pool_name, (pool, p_in, _, p_foreign) in pools.items():
            pools_out[pool_name] = {
                "kind": pool.kind,
                "candidates": len(pool.candidates),
                "in": gate(p_in, threshold, margin),
                "foreign": fire_rate(p_foreign, threshold, margin),
            }
            pool_in += p_in
            pool_foreign += p_foreign

        ranks = np.array([r["rank"] for r in in_all])
        hard = (header_ranks != 0) & ~cal
        report.update({
            "point": {
                "threshold": threshold,
                "margin": margin,
                **form.numbers(),
                "foreign_cap_met": point["foreign_cap_met"],
                "cal": {"handoff": point["handoff"], "wrong": point["wrong"], "foreign_fire": point["foreign_fire"]},
            },
            "test": {**gate(in_test, threshold, margin), **rank_metrics(in_test)},
            "all": rank_metrics(in_all),
            "vs_header_all": {
                "fixed_top1": int(((header_ranks != 0) & (ranks == 0)).sum()),
                "broken_top1": int(((header_ranks == 0) & (ranks != 0)).sum()),
            },
            "hard": {"n": int(hard.sum()), "top1": float((ranks[hard] == 0).mean()) if hard.any() else 0.0},
            "styles": styles,
            "pools": pools_out,
            "pools_pooled": {"in": gate(pool_in, threshold, margin), "foreign": fire_rate(pool_foreign, threshold, margin)},
        })

    return {"model": name, "configured": forms["header"]["configured"], "forms": forms}


def apply_point(scored: Matrix, corpus: Corpus, threshold: float, margin: float) -> dict:
    """One score matrix at a fixed (threshold, margin) on whatever briefs the corpus holds: the
    measurements of a report's test side, with no halves and nothing fitted."""
    rows, inside = pool_rows(scored, corpus, corpus.pools[0])
    rows = take(rows, inside)  # a brief whose agent is not a candidate can never be handed over
    styles = {}
    for style in sorted({r["style"] for r in rows}):
        style_rows = [r for r in rows if r["style"] == style]
        styles[style] = {**gate(style_rows, threshold, margin), **rank_metrics(style_rows)}
    pool_in: list[dict] = []
    pool_foreign: list[dict] = []
    pools_out = {}
    for pool in corpus.pools:
        if pool.kind == "global":
            continue
        p_rows, p_inside = pool_rows(scored, corpus, pool)
        pools_out[pool.name] = {
            "kind": pool.kind,
            "candidates": len(pool.candidates),
            "in": gate(take(p_rows, p_inside), threshold, margin),
            "foreign": fire_rate(take(p_rows, ~p_inside), threshold, margin),
        }
        pool_in += take(p_rows, p_inside)
        pool_foreign += take(p_rows, ~p_inside)
    return {
        "all": {**gate(rows, threshold, margin), **rank_metrics(rows)},
        "styles": styles,
        "pools": pools_out,
        "pools_pooled": {"in": gate(pool_in, threshold, margin), "foreign": fire_rate(pool_foreign, threshold, margin)},
    }


def score_frozen(model: str, onnx_file: str, repo: Path, briefs: Path, recorded: dict, index: int = 0,
                 corpus: Corpus | None = None) -> dict:
    """Every recorded point of recorded["models"][index] applied to briefs as they are: no
    halves, no calibration. The forms come from the report's own settings.forms[] records, so
    the grids need not be repeated; a report written before formulas were recorded is refused."""
    forms_spec = recorded["settings"]["forms"]
    if any(isinstance(f, str) for f in forms_spec):
        raise SystemExit(f"{model}: the report predates formulas in settings.forms; write it again")
    corpus = corpus or load_corpus(repo, briefs)
    forms = {f["name"]: make_form(**f) for f in forms_spec}
    vecs = encode_corpus(load_encoder(model, onnx_file), corpus)
    strongest, top = skill_scores(vecs, recorded["settings"]["skill_top_k"])
    header = vecs.briefs @ vecs.agents.T
    out = {}
    for name, f in recorded["models"][index]["forms"].items():
        if not f["point"]:
            continue
        threshold, margin = f["point"]["threshold"], f["point"]["margin"]
        scored = forms[name].score(header, strongest, top)
        out[name] = {"point": {"threshold": threshold, "margin": margin, **forms[name].numbers()},
                     **apply_point(scored, corpus, threshold, margin)}
    return {"model": model, "briefs": str(briefs), "brief_count": len(corpus.briefs),
            "dropped_briefs": corpus.dropped_briefs, "forms": out}


# ---------------------------------------------------------------------------
# Console and CLI
# ---------------------------------------------------------------------------


def print_corpus(corpus: Corpus, halves: dict[str, str] | None, st: Settings) -> None:
    """halves None: apply mode, the briefs are scored whole and nothing is calibrated."""
    without = [a.tag for a in corpus.agents if not a.skills]
    if halves is None:
        count = f"{len(corpus.briefs)} eval briefs, no split"
    else:
        n_cal = sum(1 for b in corpus.briefs if halves[b["family"]] == "cal")
        count = f"{len(corpus.briefs)} eval briefs in {len(halves)} families (cal {n_cal} / test {len(corpus.briefs) - n_cal})"
    print(
        f"corpus: {len(corpus.agents)} agents ({len(without)} without skills), "
        f"{sum(len(a.skills) for a in corpus.agents)} owned skills, {count}; "
        f"pools: global + {len(corpus.pools) - 1} callers"
    )
    if without:
        print(f"  agents without skills (header score in every form): {', '.join(without)}")
    gold = {b["agent"] for b in corpus.briefs}
    distractors = [a.tag for a in corpus.agents if a.tag not in gold]
    if distractors:  # every scanned header is a candidate, as in the live resolver; only gold rows need briefs
        print(f"  agents without eval briefs, kept as distractors: {', '.join(distractors)}")
    if corpus.dropped_briefs:
        print(f"  briefs of agents no longer in the tap, left out: {corpus.dropped_briefs}")
    if corpus.small_pools:
        print(f"  callers reaching fewer than {MIN_POOL} agents, no pool: {corpus.small_pools}")
    if halves is not None:
        print(
            f"caps on the calibration half: wrong <= {st.max_wrong}, foreign fire <= {st.max_foreign}; "
            f"configured header-only baseline {st.configured[0]}/{st.configured[1]}"
        )


def print_applied(rep: dict) -> None:
    print(f"\nmodel: {rep['model']}  recorded points, no fitting; briefs: {rep['briefs']} ({rep['brief_count']} rows)")
    print(f"  {'form':<22}{'point':>9}{'n':>6}{'handoff':>9}{'wrong':>7}{'abstain':>9}{'top1':>7}{'pools':>7}{'foreign':>8}")
    for name, f in rep["forms"].items():
        p, a, pooled = f["point"], f["all"], f["pools_pooled"]
        print(
            f"  {name:<22}{p['threshold']:>4.2f}/{p['margin']:<4.2f}{a['n']:>6}{a['handoff']:>9.3f}"
            f"{a['wrong']:>9.3f}{a['abstain']:>9.3f}{a['top1']:>7.3f}"
            f"{pooled['in']['handoff']:>7.3f}{pooled['foreign']['fire']:>8.3f}"
        )
    if rep["forms"]:
        best = max(rep["forms"], key=lambda n: rep["forms"][n]["all"]["handoff"])
        styles = "  ".join(f"{s}={v['top1']:.3f}/{v['handoff']:.3f}" for s, v in rep["forms"][best]["styles"].items())
        print(f"  per style, {best} (top1/handoff): {styles}")


def write_json(report: dict, path: Path) -> None:
    if str(path) == "-":
        print(json.dumps(report, indent=2))
    else:
        path.write_text(json.dumps(report, indent=2))
        print(f"\nwrote {path}")


def print_model(rep: dict) -> None:
    print(f"\nmodel: {rep['model']}")
    c = rep["configured"]
    print(
        f"  header at the configured point, all rows (no fitting): "
        f"handoff={c['handoff']:.3f} wrong={c['wrong']:.3f} abstain={c['abstain']:.3f} top1={c['top1']:.3f}"
    )
    print("  test = held-out half at the point calibrated on the other half; "
          "pools/foreign = restricted caller pools on the test half; fcap = foreign cap kept")
    print(
        f"  {'form':<22}{'point':>9} {'fcap':<4}{'n':>6}{'handoff':>9}{'wrong':>7}{'abstain':>9}"
        f"{'top1':>7}{'top16':>7}{'pools':>7}{'foreign':>8}{'delta':>7}"
    )
    forms = rep["forms"]
    base = forms["header"]["test"]["handoff"] if forms["header"]["point"] else 0.0
    for name, f in forms.items():
        if not f["point"]:
            print(f"  {name:<22} no point keeps wrong under the cap")
            continue
        p, t, pooled = f["point"], f["test"], f["pools_pooled"]
        print(
            f"  {name:<22}{p['threshold']:>4.2f}/{p['margin']:<4.2f} "
            f"{'ok' if p['foreign_cap_met'] else 'REL':<4}{t['n']:>6}{t['handoff']:>9.3f}"
            f"{t['wrong']:>9.3f}{t['abstain']:>9.3f}{t['top1']:>7.3f}{t['top16']:>7.3f}"
            f"{pooled['in']['handoff']:>7.3f}{pooled['foreign']['fire']:>8.3f}{t['handoff'] - base:>+7.3f}"
        )
    scored = [n for n in forms if forms[n]["point"]]
    if not scored:
        return
    best = max(scored, key=lambda n: forms[n]["test"]["handoff"])
    for name in dict.fromkeys(["header", best]):
        if name not in scored:
            continue
        f = forms[name]
        styles = "  ".join(f"{s}={v['top1']:.3f}/{v['handoff']:.3f}" for s, v in f["styles"].items())
        print(f"  per style, {name} (top1/handoff): {styles}")
        print(f"  hard briefs (header top-1 wrong, test half), {name}: n={f['hard']['n']} top1={f['hard']['top1']:.3f}")


def print_comparison(models: list[dict]) -> None:
    print("\ncomparison (test half, each form at its own calibrated point):")
    for rep in models:
        forms = rep["forms"]
        base = forms["header"]["test"] if forms["header"]["point"] else None
        scored = [n for n in forms if forms[n]["point"]]
        if base is None:
            print(f"  {rep['model']:<48} header keeps no point under the caps: no delta to compare")
            continue
        if not scored:
            continue
        best = max(scored, key=lambda n: forms[n]["test"]["handoff"])
        b = forms[best]["test"]
        print(
            f"  {rep['model']:<48} header {base['handoff']:.3f} (wrong {base['wrong']:.3f}, top1 {base['top1']:.3f})"
            f"  ->  {best} {b['handoff']:.3f} (wrong {b['wrong']:.3f}, top1 {b['top1']:.3f})"
        )


def parse_grid(text: str) -> list[float]:
    return [float(x) for x in text.split(",") if x.strip()]


def parse_boosts(text: str) -> list[tuple[float, float]]:
    pairs = []
    for item in text.split(","):
        if item.strip():
            beta, _, cap = item.partition(":")
            pairs.append((float(beta), float(cap)))
    return pairs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", action="append", required=True, metavar="DIR",
                    help="dir holding the ONNX graph, tokenizer.json and 1_Pooling/ (checkpoints/<run>/onnx); "
                         "repeat to score several models on the same corpus")
    ap.add_argument("--onnx-file", action="append", metavar="GRAPH",
                    help="graph inside each --model dir (default model_quantized.onnx for all); give one per --model to "
                         "pair them by position; '' loads that model with sentence-transformers (an HF id such as "
                         "muvon/octomind-embed, the published model)")
    ap.add_argument("--repo", type=Path, default=REPO, help="tap checkout with agents/ (default: this one)")
    ap.add_argument("--config", type=Path, default=Path(__file__).resolve().parents[1] / "configs" / "default.yaml")
    ap.add_argument("--briefs", type=Path, default=None,
                    help="eval briefs (default: eval.agent_briefs_path of the config, under model/)")
    ap.add_argument("--max-wrong", type=float, default=MAX_WRONG, help="cap on wrong handoffs, calibration half")
    ap.add_argument("--max-foreign", type=float, default=MAX_FOREIGN,
                    help="cap on foreign briefs a restricted pool hands on, calibration half")
    ap.add_argument("--threshold-grid", default=DEFAULT_THRESHOLDS)
    ap.add_argument("--margin-grid", default=DEFAULT_MARGINS)
    ap.add_argument("--blend-weights", default=DEFAULT_BLENDS, help="w of (1-w)*header + w*skill")
    ap.add_argument("--boosts", default=DEFAULT_BOOSTS,
                    help="beta:cap pairs of header + min(cap, beta*max(0, skill - header))")
    ap.add_argument("--skill-top-k", type=int, default=SKILL_TOP_K)
    ap.add_argument("--apply", type=Path, default=None, metavar="REPORT.json",
                    help="a report written with --json-out: apply every recorded point of its models[i] to "
                         "--briefs (give one --model per recorded model, in order); nothing is fitted")
    ap.add_argument("--json-out", type=Path, default=None,
                    help="write the full report (corpus, settings, every model); '-' prints it")
    args = ap.parse_args()
    onnx_files = args.onnx_file or ["model_quantized.onnx"]
    if len(onnx_files) == 1:
        onnx_files *= len(args.model)
    if len(onnx_files) != len(args.model):
        ap.error("--onnx-file: give one graph per --model, or none")

    eval_cfg = yaml.safe_load(args.config.read_text())["eval"]
    model_dir = Path(__file__).resolve().parents[1]
    briefs_path = args.briefs or model_dir / eval_cfg["agent_briefs_path"]

    recorded = json.loads(args.apply.read_text()) if args.apply else None
    if recorded is not None and not (
        isinstance(recorded.get("models"), list) and recorded["models"]
        and isinstance(recorded.get("settings", {}).get("forms"), list)
    ):
        ap.error(f"--apply: {args.apply} is not a report written with --json-out")
    if recorded and len(recorded["models"]) != len(args.model):
        ap.error(f"--apply: the report records {len(recorded['models'])} models; give one --model per recorded model, in order")
    corpus = load_corpus(args.repo, briefs_path)
    halves = None if recorded else family_halves(corpus.briefs)
    st = Settings(
        forms=build_forms(parse_grid(args.blend_weights), parse_boosts(args.boosts), args.skill_top_k),
        thresholds=parse_grid(args.threshold_grid),
        margins=parse_grid(args.margin_grid),
        skill_top_k=args.skill_top_k,
        max_wrong=args.max_wrong,
        max_foreign=args.max_foreign,
        configured=(float(eval_cfg["route_threshold"]), float(eval_cfg["route_margin"])),
    )
    print_corpus(corpus, halves, st)

    if recorded:  # the challenge rows: scored at the recorded points, never fitted on
        print(f"\napply: {args.apply}, recorded points, no fitting")
        models = [score_frozen(model, onnx_file, args.repo, briefs_path, recorded, i, corpus)
                  for i, (model, onnx_file) in enumerate(zip(args.model, onnx_files))]
        for rep in models:
            print_applied(rep)
        if args.json_out:
            write_json({"apply": str(args.apply), "briefs": str(briefs_path), "models": models}, args.json_out)
        return 0

    models = []
    for model, onnx_file in zip(args.model, onnx_files):
        vecs = encode_corpus(load_encoder(model, onnx_file), corpus)
        models.append(evaluate_model(model, vecs, corpus, halves, st))
        print_model(models[-1])
    if len(models) > 1:
        print_comparison(models)

    if args.json_out:
        report = {
            "corpus": {
                "repo": str(args.repo),
                "briefs": str(briefs_path),
                "agents": {a.tag: {"uses": a.uses, "skills": [s.name for s in a.skills]} for a in corpus.agents},
                "brief_count": len(corpus.briefs),
                "families": len(halves),
                "dropped_briefs": corpus.dropped_briefs,
                "pools": {p.name: {"kind": p.kind, "candidates": p.candidates} for p in corpus.pools},
                "small_pools": corpus.small_pools,
            },
            "settings": {
                "onnx_files": onnx_files,
                "thresholds": st.thresholds,
                "margins": st.margins,
                "forms": [{"name": f.name, "formula": f.formula, **f.numbers()} for f in st.forms],
                "gate": "s1 >= threshold and s1 - s2 >= margin",
                "skill_top_k": st.skill_top_k,
                "max_wrong": st.max_wrong,
                "max_foreign": st.max_foreign,
                "configured_point": list(st.configured),
            },
            "models": models,
        }
        write_json(report, args.json_out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Checks for eval_route_cascade on synthetic vectors and a scratch tap: no model, no training.

  cd model && uv run python -m unittest tests.test_eval_route_cascade -v
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
import zlib
from pathlib import Path
from unittest import mock

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import eval_route_cascade as c  # noqa: E402
import eval_route_multivector as mv  # noqa: E402

HALVES = {"a": "cal", "b": "cal", "c": "cal", "d": "cal", "e": "test", "f": "test", "g": "test"}
T, M = [0.3, 0.6, 0.8], [0.05, 0.2]
CAL = np.array([HALVES[f] == "cal" for f in "abcdefg"])


def unit(*w: float) -> np.ndarray:
    v = np.array(w, dtype=np.float32)
    return v / np.linalg.norm(v)


def agent(tag: str, uses: list[str] | None = None, skills: tuple[str, ...] = ()) -> mv.Agent:
    owned = [mv.Skill(s, f"{s} title. {s} description.") for s in skills]
    return mv.Agent(tag, f"{tag} title. {tag} description.", uses, owned)


def brief(tag: str, family: str, style: str = "lead") -> dict:
    return {"agent": tag, "style": style, "brief": f"brief {family}", "family": family}


def point(restriction: str, t1=0.6, m1=0.05, t2=0.5, m2=0.05, weight=0.5) -> c.Point:
    return c.Point(c.Candidate("x", weight, restriction), t1, m1, t2, m2, True, {})


ALPHA, BETA, GAMMA, DELTA = agent("alpha", None, ("a1",)), agent("beta", None, ("b1",)), agent("gamma"), agent("delta")
AGENTS = [ALPHA, BETA, GAMMA, DELTA]
# Axes of R^8: headers alpha=e0 beta=e1 gamma=e2 delta=e3; skills a1=e4 b1=e5 d1=e6.
EYE = np.eye(8, dtype=np.float32)
VECTORS = mv.Vectors(
    agents=EYE[:4], skills=EYE[[4, 5]], skill_agent=np.array([0, 1]),
    briefs=np.stack([
        unit(0.9, 0.3, 0, 0, 0, 0, 0, 0.316227766),    # a: alpha's header 0.9: stage 1
        unit(0.4, 0.38, 0, 0, 0, 0.8, 0, 0.23572077),   # b: alpha 0.4 against beta 0.38 by header, beta's skill 0.8 rescues
        unit(0, 0, 1, 0, 0, 0, 0, 0),                   # c: gamma's header 1.0, no skill anywhere
        unit(0, 0, 0, 0.3, 0, 0, 0.9, 0.316227766),    # d: delta 0.3, nothing clears a 0.5 rescue gate
        unit(0.9, 0.3, 0, 0, 0, 0, 0, 0.316227766),    # e: like a, test half
        unit(0.4, 0.38, 0, 0, 0, 0.8, 0, 0.23572077),   # f: like b, test half
        unit(0.45, 0.42, 0, 0, 0, 0, 0, 0.78810768),    # g: header close, no skill signal: abstains
    ]),
)
BRIEFS = [brief("alpha", "a"), brief("beta", "b"), brief("gamma", "c"), brief("delta", "d"),
          brief("alpha", "e"), brief("beta", "f"), brief("alpha", "g")]
CORPUS = mv.Corpus(AGENTS, BRIEFS, [mv.Pool("global", "global", [a.tag for a in AGENTS])], {}, {})
HEADER = VECTORS.briefs @ VECTORS.agents.T
STRONGEST, _ = mv.skill_scores(VECTORS, 3)
RESCUE = mv.fallback(0.5 * HEADER + 0.5 * STRONGEST, HEADER)


def pools(header=HEADER, rescue=RESCUE) -> dict:
    return {"global": c.rank_pool(header, rescue, CORPUS, CORPUS.pools[0])}


def foreign_brief() -> np.ndarray:
    return unit(0, 0.05, 0, 0, 0, 0.7, 0.7, 0.1)


def foreign_case() -> tuple[mv.Corpus, dict]:
    """gamma reaches alpha and beta; a delta brief whose beta skill score leads that pool by 0.38
    but sits 0.025 above delta's own rescue score, so it is a foreign handoff unless the margin is
    measured against every agent."""
    agents = [ALPHA, BETA, agent("gamma", ["alpha", "beta"]), agent("delta", None, ("d1",))]
    corpus = mv.Corpus(agents, [brief("alpha", "a"), brief("delta", "x")], *mv.build_pools(agents), {})
    vecs = mv.Vectors(EYE[[0, 1, 2, 3]], EYE[[4, 5, 6]], np.array([0, 1, 3]),
                      np.stack([VECTORS.briefs[0], foreign_brief()]))
    header = vecs.briefs @ vecs.agents.T
    rescue = mv.fallback(0.5 * header + 0.5 * mv.skill_scores(vecs, 3)[0], header)
    return corpus, {p.name: c.rank_pool(header, rescue, corpus, p) for p in corpus.pools}


class RankAndDecide(unittest.TestCase):
    def test_rank_pool_reads_both_rankings(self):
        rk = pools()["global"]
        tags = [a.tag for a in AGENTS]
        self.assertEqual(tags[rk.h_top[1]], "alpha")  # brief b: alpha leads by the header...
        self.assertEqual(tags[rk.r_top[1]], "beta")  # ...and beta by the rescue score
        self.assertEqual((rk.h_rank_of_r[1], rk.r_rank[1], rk.h_rank[1]), (1, 0, 1))
        self.assertAlmostEqual(float(rk.r1[1]), 0.59, places=2)  # 0.5 * 0.38 + 0.5 * 0.8
        self.assertAlmostEqual(float(rk.r_second[1]), 0.20, places=2)  # alpha's rescue score is the best other one
        self.assertAlmostEqual(float(rk.h2[1]), 0.38, places=2)
        self.assertTrue(rk.inside.all() and (rk.gold == np.arange(4)[[0, 1, 2, 3, 0, 1, 0]]).all())

    def test_decide_stages_and_restrictions(self):
        rk = pools()["global"]
        self.assertEqual(c.decide(rk, point("none")).tolist(), [1, 2, 1, 0, 1, 2, 0])
        self.assertEqual(c.decide(rk, point("agree")).tolist(), [1, 0, 1, 0, 1, 0, 0])  # beta is not the header's top-1
        self.assertEqual(c.decide(rk, point("rank1")).tolist(), [1, 2, 1, 0, 1, 2, 0])  # but its second
        self.assertEqual(c.decide(rk, point("header")).tolist(), [1, 0, 1, 0, 1, 0, 0])
        self.assertEqual(c.decide(rk, point("none", t2=0.3))[3], 2)  # d's 0.3 clears a lower rescue gate
        self.assertEqual(c.decide(rk, point("none", t2=0.5, m2=0.5)).tolist(), [1, 0, 1, 0, 1, 0, 0])  # a 0.5 margin

    def test_rows_and_metrics(self):
        rk = pools()["global"]
        rows = c.decision_rows(rk, CORPUS, c.decide(rk, point("none")))
        self.assertEqual(rows[1], {"style": "lead", "gold": "beta", "top1": "beta", "rank": 0, "stage": 2, "header_top": "alpha"})
        self.assertEqual(rows[3], {"style": "lead", "gold": "delta", "top1": None, "rank": 0, "stage": 0, "header_top": "delta"})
        self.assertEqual(c.outcome(rows), {"n": 7, "handoff": 5 / 7, "wrong": 0.0, "abstain": 2 / 7})
        self.assertEqual(c.stages(rows), {"header": 3 / 7, "rescue": 2 / 7})
        self.assertEqual(c.fires(c.take(rows, CAL)), {"n": 4, "fire": 0.75})
        self.assertEqual(c.outcome([]), {"n": 0, "handoff": 0.0, "wrong": 0.0, "abstain": 0.0})
        self.assertEqual(c.fires([]), {"n": 0, "fire": 0.0})
        wrong = c.decision_rows(rk, CORPUS, c.decide(rk, point("none", t1=0.3, m1=0.02)))
        self.assertEqual(c.outcome(wrong), {"n": 7, "handoff": 5 / 7, "wrong": 2 / 7, "abstain": 0.0})  # b and f: alpha at stage 1

    def test_gap_measures_the_margin_against_every_agent(self):
        corpus, by_name = foreign_case()
        rk = by_name["gamma"]
        self.assertEqual([p.candidates for p in corpus.pools], [[a.tag for a in corpus.agents], ["alpha", "beta"]])
        self.assertEqual(rk.inside.tolist(), [True, False])
        self.assertAlmostEqual(float(rk.r1[1]), 0.3764, places=3)
        self.assertAlmostEqual(float(rk.r_second[1]), 0.3513, places=3)  # delta, outside the pool
        self.assertEqual(c.decide(rk, point("none", t2=0.3)).tolist(), [1, 2])  # a foreign handoff
        self.assertEqual(c.decide(rk, point("gap", t2=0.3)).tolist(), [1, 0])  # 0.025 short of the margin
        self.assertEqual(c.decide(by_name["global"], point("gap", t2=0.3)).tolist(), [1, 0])  # in the global pool too
        self.assertEqual(c.decide(by_name["global"], point("none", t2=0.3)).tolist(), [1, 0])  # beta's score beats delta's own
        self.assertEqual(c.fires(c.take(c.decision_rows(rk, corpus, c.decide(rk, point("none", t2=0.3))), ~rk.inside)),
                         {"n": 1, "fire": 1.0})

    def test_fixture_result(self):
        rows = [{"gold": "alpha", "top1": "alpha", "task": "t1"}, {"gold": "beta", "top1": "alpha", "task": "t2"},
                {"gold": "", "top1": "beta", "task": "t3"}, {"gold": "alpha", "top1": None, "task": "t4"},
                {"gold": "", "top1": None, "task": "t5"}]
        self.assertEqual(c.fixture_result(rows)["wrong"], 2)  # handed to another agent, and handed over where none is expected
        self.assertEqual(c.fixture_result(rows)["missed"], 1)
        self.assertEqual(len(c.fixture_result(rows)["notes"]), 3)


class Calibrate(unittest.TestCase):
    def test_points_and_the_choice(self):
        cands = c.build_candidates([0.5, 0.7], ["none", "agree", "rank1", "gap"])
        self.assertEqual([x.name for x in cands],
                         ["header", "same-0.5", "same-0.7", "none-0.5", "none-0.7", "agree-0.5", "agree-0.7",
                          "rank1-0.5", "rank1-0.7", "gap-0.5", "gap-0.7"])
        pts = {x.name: c.calibrate(x, pools(), CAL, T, M, 0.0, 0.03) for x in cands}
        h = pts["header"]
        self.assertEqual((h.t1, h.m1, h.t2, h.m2), (0.3, 0.2, 0.0, 0.0))  # a, c, d fire at stage 1; b's gap is 0.02
        self.assertEqual((h.cal["n"], h.cal["handoff"], h.cal["wrong"], h.cal["stage1"], h.cal["foreign_fire"]),
                         (4, 0.75, 0.0, 0.75, 0.0))
        same = pts["same-0.5"]
        self.assertEqual(((same.t1, same.m1), (same.t2, same.m2)), ((0.3, 0.2), (0.3, 0.2)))  # ties go to the wider margin
        self.assertEqual((same.cal["handoff"], same.cal["stage1"]), (1.0, 0.75))  # b rescued at stage 2
        self.assertEqual(pts["agree-0.5"].cal["handoff"], 0.75)  # b's rescue pick is not the header's top-1
        self.assertEqual(pts["rank1-0.5"].cal["handoff"], 1.0)
        self.assertEqual(pts["gap-0.5"].cal["handoff"], 1.0)  # b leads every other agent by 0.39
        self.assertEqual(c.choose(pts, cands), "same-0.5")  # every two-stage candidate ties at 1.0: the simplest wins

    def test_wrong_cap_and_no_point(self):
        header, _, none = c.build_candidates([0.5], ["none"])[:3]
        self.assertEqual(c.calibrate(none, pools(), CAL, T, M, 0.0, 0.03).cal["handoff"], 1.0)  # 0 wrong: d at stage 1, b rescued
        self.assertIsNone(c.calibrate(none, pools(), CAL, T, M, -1.0, 0.03))  # nothing keeps a negative cap
        tight = c.calibrate(header, pools(), CAL, T, M, 0.0, 0.03)
        self.assertEqual((tight.t1, tight.m1, tight.cal["handoff"]), (0.3, 0.2, 0.75))

    def test_foreign_cap_and_the_gap_restriction(self):
        corpus, by_name = foreign_case()
        cal = np.ones(2, dtype=bool)
        none, gap = c.build_candidates([0.5], ["none", "gap"])[2:]
        capped = c.calibrate(none, by_name, cal, T, M, 0.0, 0.03)
        self.assertEqual(((capped.t1, capped.m1), (capped.t2, capped.m2), capped.foreign_cap_met), ((0.3, 0.2), (0.6, 0.2), True))
        self.assertEqual((capped.cal["handoff"], capped.cal["foreign_fire"]), (0.5, 0.0))  # the rescue gate must clear 0.37
        relaxed = c.calibrate(none, by_name, cal, T, M, 0.0, 2.0)
        self.assertEqual((relaxed.t2, relaxed.cal["handoff"], relaxed.cal["foreign_fire"], relaxed.foreign_cap_met),
                         (0.3, 0.5, 1.0, True))  # the cap is 2.0: met, with every foreign brief handed on
        kept = c.calibrate(gap, by_name, cal, T, M, 0.0, 0.03)
        self.assertEqual((kept.t2, kept.cal["foreign_fire"], kept.foreign_cap_met), (0.3, 0.0, True))
        self.assertEqual(kept.cal["handoff"], 0.5)  # in the global pool delta's own rescue score is within the margin too
        # a foreign brief that fires at stage 1 under every gate: no point keeps the cap, the best under
        # the wrong cap alone comes back with foreign_cap_met False
        loud = foreign_case()
        corpus, by_name = loud
        corpus.briefs.append(brief("nobody", "y"))  # no such agent: foreign to every pool, so no gate keeps it
        vecs = mv.Vectors(EYE[[0, 1, 2, 3]], EYE[[4, 5, 6]], np.array([0, 1, 3]),
                          np.stack([VECTORS.briefs[0], foreign_brief(), unit(0, 0.9, 0, 0, 0, 0, 0, 0.435889894)]))
        header = vecs.briefs @ vecs.agents.T
        rescue = mv.fallback(0.5 * header + 0.5 * mv.skill_scores(vecs, 3)[0], header)
        by_name = {p.name: c.rank_pool(header, rescue, corpus, p) for p in corpus.pools}
        stuck = c.calibrate(none, by_name, np.ones(3, dtype=bool), T, M, 0.0, 0.03)
        self.assertEqual((stuck.t1, stuck.t2, stuck.foreign_cap_met, stuck.cal["foreign_fire"]), (0.3, 0.3, False, 1.0))
        self.assertEqual(c.choose({"none-0.5": stuck, "header": None}, [none, c.build_candidates([0.5], ["none"])[0]]), None)

    def test_same_keeps_the_wrong_cap(self):
        # h1 and h2 fire right only under the 0.02 margin, where b fires wrong: the diagonal's best
        # handoff sits at a wrong point, so the cap has to bind on the diagonal too
        agents = list(AGENTS)
        briefs = BRIEFS[:4] + [brief("gamma", "h1"), brief("gamma", "h2")]
        vecs = mv.Vectors(VECTORS.agents, VECTORS.skills, VECTORS.skill_agent,
                          np.concatenate([VECTORS.briefs[:4], np.stack([unit(0.29, 0, 0.32, 0, 0, 0, 0, 0.900),
                                                                         unit(0.28, 0, 0.32, 0, 0, 0, 0, 0.903)])]))
        corpus = mv.Corpus(agents, briefs, [mv.Pool("global", "global", [a.tag for a in agents])], {}, {})
        rescue = mv.fallback(0.5 * (vecs.briefs @ vecs.agents.T) + 0.5 * mv.skill_scores(vecs, 3)[0], vecs.briefs @ vecs.agents.T)
        pools_ = {"global": c.rank_pool(vecs.briefs @ vecs.agents.T, rescue, corpus, corpus.pools[0])}
        same = c.build_candidates([0.5], ["none"])[1]
        pt = c.calibrate(same, pools_, np.ones(6, dtype=bool), [0.3, 0.6], [0.02, 0.2], 0.0, 0.03)
        self.assertEqual(((pt.t1, pt.m1), (pt.t2, pt.m2), pt.cal["handoff"], pt.cal["wrong"]), ((0.3, 0.2), (0.3, 0.2), 4 / 6, 0.0))
        self.assertEqual(c.decide(pools_["global"], pt).tolist(), [1, 2, 1, 1, 0, 0])
        loose = c.calibrate(same, pools_, np.ones(6, dtype=bool), [0.3, 0.6], [0.02, 0.2], 0.2, 0.03)
        self.assertEqual(((loose.t1, loose.m1), loose.cal["handoff"], loose.cal["wrong"]), ((0.3, 0.02), 5 / 6, 1 / 6))

    def test_selection_reads_the_cal_half_only(self):
        none = c.build_candidates([0.5], ["none"])[2]
        before = c.calibrate(none, pools(), CAL, T, M, 0.0, 0.03)
        rng = np.random.default_rng(0)
        noisy = HEADER.copy()
        noisy[~CAL] = rng.random((int((~CAL).sum()), 4))  # scramble the test rows
        after = c.calibrate(none, pools(noisy, RESCUE), CAL, T, M, 0.0, 0.03)
        self.assertEqual(before.numbers(), after.numbers())
        self.assertEqual(c.choose({"none-0.5": before, "header": None}, c.build_candidates([0.5], ["none"])), "none-0.5")
        self.assertIsNone(c.choose({"header": None}, [c.build_candidates([0.5], ["none"])[0]]))


class Evaluate(unittest.TestCase):
    def test_test_half_at_the_point(self):
        rep = c.evaluate_point(pools(), CORPUS, HALVES, point("same", t1=0.3, m1=0.2, t2=0.3, m2=0.2))
        self.assertEqual(rep["cal"], {"n": 4, "handoff": 1.0, "wrong": 0.0, "abstain": 0.0})
        self.assertEqual(rep["test"], {"n": 3, "handoff": 2 / 3, "wrong": 0.0, "abstain": 1 / 3, "top1": 1.0, "top16": 1.0})
        self.assertEqual(rep["all"]["handoff"], 6 / 7)
        self.assertEqual(rep["stages"], {"header": 4 / 7, "rescue": 2 / 7})  # d fires at stage 1 under a 0.3 gate
        self.assertEqual(rep["hard"], {"n": 1, "handoff": 1.0})  # f: header top-1 wrong, rescued
        self.assertEqual(rep["styles"]["lead"]["handoff"], 2 / 3)
        self.assertEqual(rep["pools"], {})  # no Uses header: the global pool only
        self.assertEqual(rep["pools_pooled"], {"in": {"n": 0, "handoff": 0.0, "wrong": 0.0, "abstain": 0.0}, "foreign": {"n": 0, "fire": 0.0}})

    def test_restricted_pools_and_apply_agree(self):
        corpus, by_name = foreign_case()
        rep = c.evaluate_point(by_name, corpus, None, point("none", t2=0.3))
        self.assertEqual(rep["pools"]["gamma"], {"in": {"n": 1, "handoff": 1.0, "wrong": 0.0, "abstain": 0.0},
                                                "foreign": {"n": 1, "fire": 1.0}})
        self.assertEqual(rep["pools_pooled"]["foreign"], {"n": 1, "fire": 1.0})
        # in the global pool x abstains: beta's skill score 0.376 beats delta's own 0.351 for the rescue
        self.assertEqual(rep["all"], {"n": 2, "handoff": 0.5, "wrong": 0.0, "abstain": 0.5, "top1": 0.5, "top16": 1.0})
        gapped = c.evaluate_point(by_name, corpus, None, point("gap", t2=0.3))
        self.assertEqual((gapped["pools"]["gamma"]["foreign"], gapped["all"]["handoff"]), ({"n": 1, "fire": 0.0}, 0.5))
        halves = {"a": "cal", "x": "test"}
        split = c.evaluate_point(by_name, corpus, halves, point("none", t2=0.3))
        self.assertEqual(split["test"]["handoff"], 0.0)  # x abstains in the global pool...
        self.assertEqual(split["pools"]["gamma"]["test"]["foreign"], {"n": 1, "fire": 1.0})  # ...and a foreign handoff for gamma


class Fixture(unittest.TestCase):
    RUST = """const AGENT_ROSTER: [(&str, &str, &str); 3] = [
	("alpha", "alpha title", "alpha description."),
	("beta", "beta title", "beta description."),
	("plain", "plain title", "plain description."),
];
const AGENT_TASKS: [(&str, Option<&str>); 4] = [
	("write a parser", Some("alpha")),
	("fix a leak in the pipe", Some("beta")),
	("nothing at all", None),
	("parse csv", Some("alpha")),
];
/// Briefs the cosine stage may refuse before the fixture fails.
const MAX_MISSED_AGENT_TASKS: usize = 1;
"""

    def test_load_fixture_corpus(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = write_tap(Path(tmp))
            octomind = Path(tmp) / "octomind"
            path = octomind / "src" / "mcp" / "orchestration"
            path.mkdir(parents=True)
            (path / "tap_route_tests.rs").write_text(self.RUST)
            corpus, max_missed = c.load_fixture_corpus(octomind, repo)
        self.assertEqual(max_missed, 1)
        self.assertEqual([a.tag for a in corpus.agents], ["alpha", "beta", "plain"])
        self.assertEqual(corpus.agents[0].text, "alpha title. alpha description.")
        self.assertEqual([s.name for s in corpus.agents[0].skills], ["a1", "a2"])  # the tap's owned skills, by tag
        self.assertEqual([(b["agent"], b["brief"]) for b in corpus.briefs],
                         [("alpha", "write a parser"), ("beta", "fix a leak in the pipe"), ("", "nothing at all"), ("alpha", "parse csv")])
        self.assertEqual(corpus.pools[0].candidates, ["alpha", "beta", "plain"])


def write_tap(root: Path) -> Path:
    """alpha (uses beta, owns a1 a2), beta and plain (no header, no skills)."""
    repo = root / "tap"
    for tag, uses, names in (("alpha", "beta", ["a1", "a2"]), ("beta", None, []), ("plain", None, [])):
        folder = repo / "agents" / tag
        folder.mkdir(parents=True)
        header = f"# Agent: {tag}\n# Title: {tag} title\n# Description: {tag} description.\n"
        header += f"# Uses: {uses}\n" if uses else ""
        (folder / "default.toml").write_text(header + f'\ncapabilities = ["core"]\n\n[[roles]]\nsystem = "{tag}"\n')
        for name in names:
            skill = folder / "skills" / name
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                f'---\nname: {name}\ntitle: "{name} title"\ndescription: "{name} description."\n---\n\n# {name}\n'
            )
    return repo


class FakeEncoder:
    """Unit bag-of-hashed-words vectors: deterministic, no model; another `dim` is another model."""

    name = "fake"
    dim = 64

    def encode(self, texts, normalize_embeddings=True, convert_to_numpy=True, batch_size=32):
        out = np.zeros((len(texts), self.dim), dtype=np.float32)
        for i, text in enumerate(texts):
            for word in text.lower().split():
                out[i, zlib.crc32(word.encode()) % self.dim] += 1.0
        return out / np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-9)


class Cli(unittest.TestCase):
    ROWS = [
        {"agent": "alpha", "split": "eval", "style": "lead", "brief": "write a parser for the lexer", "source": "alpha:one"},
        {"agent": "alpha", "split": "eval", "style": "short", "brief": "parse csv", "source": "alpha:two"},
        {"agent": "beta", "split": "eval", "style": "lead", "brief": "fix a leak in the pipe", "source": "beta:one"},
        {"agent": "beta", "split": "eval", "style": "short", "brief": "leak", "source": "beta:two"},
    ]

    def test_calibrate_then_score_without_fitting(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = write_tap(root)
            octomind = root / "octomind"
            (octomind / "src" / "mcp" / "orchestration").mkdir(parents=True)
            (octomind / "src" / "mcp" / "orchestration" / "tap_route_tests.rs").write_text(Fixture.RUST)
            briefs, challenge, report, applied = (root / n for n in ("briefs.jsonl", "challenge.jsonl", "cascade.json", "applied.json"))
            briefs.write_text("\n".join(json.dumps(r) for r in self.ROWS) + "\n")
            challenge.write_text("\n".join(json.dumps({**r, "source": f"handwritten-{i}", "style": "handwritten"})
                                          for i, r in enumerate(self.ROWS)) + "\n")
            argv = ["eval_route_cascade", "--model", str(root / "a"), "--model", str(root / "b"), "--repo", str(repo),
                    "--briefs", str(briefs), "--challenge", str(challenge), "--octomind", str(octomind),
                    "--weights", "0.5", "--restrictions", "none,agree", "--json-out", str(report)]
            with mock.patch.object(c, "load_encoder", lambda *_: FakeEncoder()), mock.patch.object(sys, "argv", argv), \
                    contextlib.redirect_stdout(io.StringIO()) as console:
                self.assertEqual(c.main(), 0)
            text = console.getvalue()
            self.assertIn("4 eval briefs in 4 families (cal 2 / test 2)", text)
            self.assertIn("candidates: header, same-0.5, none-0.5, agree-0.5", text)
            self.assertIn("route fixture", text)
            rep = json.loads(report.read_text())
            self.assertEqual(list(rep), ["corpus", "settings", "challenge", "fixtures", "models"])
            self.assertEqual(rep["fixtures"], {"source": str(octomind), "max_missed": 1, "n": 4})
            self.assertEqual(rep["challenge"], {"briefs": str(challenge), "count": 4})
            self.assertEqual(rep["settings"]["configured_point"], [0.66, 0.05])
            for model in rep["models"]:
                self.assertEqual(list(model["candidates"]), ["header", "same-0.5", "none-0.5", "agree-0.5"])
                self.assertIn(model["chosen"], model["candidates"])
                self.assertEqual(model["configured"]["t"], 0.66)
                self.assertEqual(model["configured"]["fixtures"]["fixture"]["n"], 4)
                for name, f in model["candidates"].items():
                    self.assertEqual(f["point"], {"t1": f["point"]["t1"], "m1": f["point"]["m1"], "t2": f["point"]["t2"],
                                                  "m2": f["point"]["m2"], "weight": f["point"]["weight"], "restriction": f["point"]["restriction"]})
                    self.assertEqual(f["cal"]["n"], 2)
                    self.assertEqual(f["test"]["n"], 2)
                    self.assertEqual(f["challenge"]["all"]["n"], 4)
                    self.assertEqual(f["fixtures"]["fixture"]["n"], 4)
                    self.assertIn("passed", f["fixtures"]["fixture"])
                    self.assertNotIn("cal", f["challenge"])
            # apply: the recorded points on fresh briefs, nothing fitted
            argv = ["eval_route_cascade", "--model", str(root / "a"), "--model", str(root / "b"), "--repo", str(repo),
                    "--briefs", str(challenge), "--apply", str(report), "--json-out", str(applied)]
            with mock.patch.object(c, "load_encoder", lambda *_: FakeEncoder()), mock.patch.object(sys, "argv", argv), \
                    mock.patch.object(c, "calibrate", side_effect=AssertionError("apply must not fit")), \
                    contextlib.redirect_stdout(io.StringIO()) as console:
                self.assertEqual(c.main(), 0)
            self.assertIn("recorded points, no fitting", console.getvalue())
            out = json.loads(applied.read_text())
            self.assertEqual(list(out), ["apply", "briefs", "models"])
            for before, after in zip(rep["models"], out["models"]):
                self.assertEqual(after["chosen"], before["chosen"])
                self.assertEqual(after["brief_count"], 4)
                for name, f in after["candidates"].items():
                    self.assertEqual(f["point"], before["candidates"][name]["point"])
                    self.assertEqual(f["all"]["n"], 4)
                    self.assertNotIn("cal", f)

    def test_apply_refuses_reports_it_cannot_read(self):
        model = ["--model", "x", "--apply"]
        shape = {"settings": {"candidates": [{"name": "header", "weight": 0.0, "restriction": "header"}],
                              "thresholds": [0.3], "margins": [0.05], "skill_top_k": 3}}
        for content, message in (
            ({"models": [{}, {}], **shape}, "one --model per recorded model"),
            ({"settings": shape["settings"]}, "not a report written with --json-out"),
            ({"models": [{}], "settings": {**shape["settings"], "candidates": ["header"]}}, "not a report written with --json-out"),
        ):
            with self.subTest(message=message), tempfile.TemporaryDirectory() as tmp:
                report = Path(tmp) / "cascade.json"
                report.write_text(json.dumps(content))
                with mock.patch.object(sys, "argv", ["eval_route_cascade", *model, str(report)]), \
                        contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err:
                    with self.assertRaises(SystemExit) as raised:
                        c.main()
                self.assertEqual(raised.exception.code, 2)
                self.assertIn(message, err.getvalue())

    FIXED = {
        "settings": {"candidates": [{"name": "header", "weight": 0.0, "restriction": "header"},
                                    {"name": "gap-0.7", "weight": 0.7, "restriction": "gap"}],
                     "thresholds": [0.7], "margins": [0.08], "skill_top_k": 3, "configured_point": [0.66, 0.05]},
        "models": [{"model": "pinned", "chosen": "gap-0.7",
                    "candidates": {"header": {"point": {"t1": 0.67, "m1": 0.05, "t2": 0.0, "m2": 0.0, "weight": 0.0,
                                                        "restriction": "header"}},
                                   "gap-0.7": {"point": {"t1": 0.7, "m1": 0.08, "t2": 0.62, "m2": 0.06, "weight": 0.7,
                                                         "restriction": "gap"}}}},
                   {"model": "other", "chosen": None, "candidates": {"gap-0.7": None}}],
    }
    HEADER_POINT = {"t1": 0.66, "m1": 0.05, "t2": 0.0, "m2": 0.0, "weight": 0.0, "restriction": "header"}
    GAP_POINT = {"t1": 0.7, "m1": 0.08, "t2": 0.62, "m2": 0.06, "weight": 0.7, "restriction": "gap"}
    # The first task is alpha's own header words, alpha weighted: stage 1 reaches alpha on every point. 'zzz qqq'
    # has no signal anywhere and abstains, so the fixture misses exactly one task; 'nothing at all' expects no agent.
    FIXTURE_SOURCE = """const AGENT_ROSTER: [(&str, &str, &str); 3] = [
	("alpha", "alpha title", "alpha description."),
	("beta", "beta title", "beta description."),
	("plain", "plain title", "plain description."),
];
const AGENT_TASKS: [(&str, Option<&str>); 3] = [
	("alpha alpha alpha alpha title. description.", Some("alpha")),
	("zzz qqq", Some("beta")),
	("nothing at all", None),
];
/// Briefs the cosine stage may refuse before the fixture fails.
const MAX_MISSED_AGENT_TASKS: usize = %d;
"""

    def fixed_scorer(self, root: Path, *models: Path, limit: int = 1, extra: list[str] = ()) -> tuple[dict, str]:
        """The fixed scorer on a scratch tap with the recorded report above; a second encoder, so the
        models differ; calibrate must never run."""
        repo, octomind = write_tap(root), root / "octomind"
        source = octomind / "src" / "mcp" / "orchestration" / "tap_route_tests.rs"
        source.parent.mkdir(parents=True)
        source.write_text(self.FIXTURE_SOURCE % limit)
        briefs, challenge, recorded, out = (root / n for n in ("briefs.jsonl", "challenge.jsonl", "cascade.json", "fixed.json"))
        briefs.write_text("\n".join(json.dumps(r) for r in self.ROWS) + "\n")
        challenge.write_text("\n".join(json.dumps({**r, "source": f"handwritten-{i}", "style": "handwritten"})
                                        for i, r in enumerate(self.ROWS)) + "\n")
        recorded.write_text(json.dumps(self.FIXED))
        encoders = [FakeEncoder(), type("Other", (FakeEncoder,), {"name": "other", "dim": 32})()]
        argv = ["eval_route_cascade", *[part for model in models for part in ("--model", str(model))],
                "--repo", str(repo), "--briefs", str(briefs), "--octomind", str(octomind),
                "--apply", str(recorded), "--apply-index", "0", "--json-out", str(out), *extra]
        with mock.patch.object(c, "load_encoder", side_effect=[encoders[i % 2] for i in range(len(models))]), \
                mock.patch.object(sys, "argv", argv), \
                mock.patch.object(c, "calibrate", side_effect=AssertionError("the fixed scorer must not fit")), \
                contextlib.redirect_stdout(io.StringIO()) as console:
            self.assertEqual(c.main(), 0)
        return json.loads(out.read_text()), console.getvalue()

    def test_apply_index_scores_the_fixed_points_on_every_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rep, text = self.fixed_scorer(root, root / "a", root / "b", root / "c", extra=["--challenge", str(root / "challenge.jsonl")])
        self.assertIn("4 eval briefs in 4 families (cal 2 / test 2)", text)
        self.assertIn("fixed points: header 0.66/0.05; gap-0.7 0.70/0.08 then 0.62/0.06, rescue weight 0.7, restriction gap", text)
        columns = next(line for line in text.splitlines() if line.startswith("  branch"))
        self.assertEqual((columns.count("correct"), columns.count("foreign")), (2, 2))  # cal and test, every column
        self.assertEqual((text.count("\nmodel: "), text.count("\n  header ")), (3, 3))
        self.assertEqual(list(rep), ["apply", "apply_index", "briefs", "corpus", "fixed", "challenge", "fixtures", "models"])
        self.assertEqual((rep["apply_index"], rep["fixed"]["source_model"], rep["fixed"]["chosen"]), (0, "pinned", "gap-0.7"))
        self.assertEqual(rep["fixed"]["points"], {"header": self.HEADER_POINT, "gap-0.7": self.GAP_POINT})
        self.assertEqual(rep["fixtures"], {"source": str(root / "octomind"), "max_missed": 1, "n": 3})
        self.assertEqual(rep["challenge"], {"briefs": str(root / "challenge.jsonl"), "count": 4})
        self.assertEqual([m["encoder"] for m in rep["models"]], ["fake", "other", "fake"])
        for model in rep["models"]:
            self.assertEqual(list(model["branches"]), ["header", "gap-0.7"])  # the configured header stays a branch
            for name, f in model["branches"].items():
                self.assertEqual(f["point"], rep["fixed"]["points"][name])  # one fixed point for every model
                self.assertEqual((f["cal"]["n"], f["test"]["n"]), (2, 2))
                # the cal half of the restricted pools, pooled as evaluate_point pools the test half
                cal_foreign = [p["cal"]["foreign"] for p in f["pools"].values()]
                n = sum(p["n"] for p in cal_foreign)
                self.assertEqual(f["pools_pooled_cal"]["foreign"]["n"], n)
                self.assertAlmostEqual(f["pools_pooled_cal"]["foreign"]["fire"],
                                       sum(p["n"] * p["fire"] for p in cal_foreign) / n if n else 0.0)
                self.assertEqual(f["challenge"]["all"]["n"], 4)
                self.assertNotIn("cal", f["challenge"])  # scored whole, never fitted on
                self.assertEqual(f["fixtures"]["fixture"]["n"], 3)
                self.assertIn("passed", f["fixtures"]["fixture"])

    def test_fixed_scorer_reads_the_fixture_limit_from_its_source(self):
        """The fixture misses one task at both points: a limit of 1 passes, the same output under a
        limit of 0 fails, and the limit comes from the sibling's source each time."""
        passed = {}
        for limit in (1, 0):
            with tempfile.TemporaryDirectory() as tmp:
                rep, text = self.fixed_scorer(Path(tmp), Path(tmp) / "a", limit=limit)
            self.assertEqual(rep["fixtures"]["max_missed"], limit)
            self.assertIsNone(rep["challenge"])
            self.assertIn("0/1 " + ("pass" if limit else "FAIL"), text)
            for name, f in rep["models"][0]["branches"].items():
                fx = f["fixtures"]["fixture"]
                self.assertEqual((fx["wrong"], fx["missed"], fx["n"]), (0, 1, 3))
                passed[limit, name] = fx["passed"]
        self.assertEqual(passed, {(1, "header"): True, (1, "gap-0.7"): True, (0, "header"): False, (0, "gap-0.7"): False})

    def test_apply_index_refusals(self):
        """--apply-index needs --apply; the index and the chosen point must be in the report."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo, briefs, report = write_tap(root), root / "briefs.jsonl", root / "cascade.json"
            briefs.write_text("\n".join(json.dumps(r) for r in self.ROWS) + "\n")
            no_point = json.loads(json.dumps(self.FIXED))
            del no_point["models"][0]["candidates"]["gap-0.7"]["point"]["t2"]
            no_header = json.loads(json.dumps(self.FIXED))
            del no_header["settings"]["configured_point"]
            base = ["eval_route_cascade", "--model", "x", "--repo", str(repo), "--briefs", str(briefs)]
            for argv, content, message in (
                ([*base, "--apply-index", "0"], self.FIXED, "needs --apply"),
                ([*base, "--apply", str(report), "--apply-index", "2"], self.FIXED, "index 2 is outside the report's 2 models"),
                ([*base, "--apply", str(report), "--apply-index", "x"], self.FIXED, "invalid int value"),
                ([*base, "--apply", str(report), "--apply-index", "1"], self.FIXED, "has no chosen point to apply (chosen None)"),
                ([*base, "--apply", str(report), "--apply-index", "0"], no_point, "has no chosen point to apply (chosen 'gap-0.7')"),
                ([*base, "--apply", str(report), "--apply-index", "0"], no_header, "the report records no configured header point"),
            ):
                report.write_text(json.dumps(content))
                with self.subTest(message=message), mock.patch.object(sys, "argv", argv), \
                        contextlib.redirect_stdout(io.StringIO()), \
                            contextlib.redirect_stderr(io.StringIO()) as err:
                    with self.assertRaises(SystemExit) as raised:
                        c.main()
                self.assertEqual(raised.exception.code, 2)
                self.assertIn(message, err.getvalue())


if __name__ == "__main__":
    unittest.main()

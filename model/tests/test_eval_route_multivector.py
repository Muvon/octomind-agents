"""Checks for eval_route_multivector on synthetic vectors and a scratch tap: no model, no training.

  cd model && uv run python -m unittest tests.test_eval_route_multivector -v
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
import eval_route_multivector as m  # noqa: E402

HALVES = {"f1": "test", "f2": "test", "f3": "cal", "f4": "cal"}
FORMS = ["header", "top3", "max-blend-0.5", "top3-blend-0.5", "max-boost-1-cap0.6"]
PERFECT = {"n": 2, "handoff": 1.0, "wrong": 0.0, "abstain": 0.0, "top1": 1.0, "top16": 1.0}


def unit(*weights: float) -> np.ndarray:
    vector = np.array(weights, dtype=np.float32)
    return vector / np.linalg.norm(vector)


def agent(tag: str, uses: list[str] | None = None, skills: tuple[str, ...] = ()) -> m.Agent:
    owned = [m.Skill(s, f"{s} title. {s} description.") for s in skills]
    return m.Agent(tag, f"{tag} title. {tag} description.", uses, owned)


def brief(tag: str, family: str, style: str = "lead") -> dict:
    return {"agent": tag, "style": style, "brief": f"brief for {tag} {family}", "family": family}


def settings(**overrides) -> m.Settings:
    base = dict(
        forms=[m.Form("header", lambda h, s, t: h)],
        thresholds=[0.3, 0.6],
        margins=[0.05],
        skill_top_k=3,
        max_wrong=0.0,
        max_foreign=1.0,
        configured=(0.66, 0.05),
    )
    base.update(overrides)
    return m.Settings(**base)


def synthetic() -> tuple[m.Corpus, m.Vectors]:
    """alpha and beta own one skill each, gamma owns none. Vectors are axes of R^6:
    headers alpha=e0 beta=e2 gamma=e4; skills a1=e1 b1=e3."""
    corpus = m.Corpus(
        agents=[agent("alpha", None, ("a1",)), agent("beta", None, ("b1",)), agent("gamma")],
        briefs=[brief("alpha", "f1"), brief("beta", "f2"), brief("gamma", "f3"), brief("alpha", "f4")],
        pools=[m.Pool("global", "global", ["alpha", "beta", "gamma"])],
        small_pools={},
        dropped_briefs={},
    )
    vectors = m.Vectors(
        agents=np.eye(6, dtype=np.float32)[[0, 2, 4]],
        skills=np.eye(6, dtype=np.float32)[[1, 3]],
        skill_agent=np.array([0, 1]),
        briefs=np.stack([
            unit(0, 0.8660254, 0.5, 0, 0, 0),  # f1: alpha's skill 0.866, beta's header 0.5, alpha's header 0
            unit(0.1, 0, 0, 0.99, 0.12, 0),    # f2: beta's skill 0.988, headers alpha 0.10 beta 0 gamma 0.12
            unit(0, 0, 0, 0, 1, 0),            # f3: gamma's header 1.0 and gamma owns no skill
            unit(1, 0, 0, 0, 0, 0),            # f4: alpha's header 1.0 and its skill 0
        ]),
    )
    return corpus, vectors


def write_tap(root: Path) -> Path:
    """alpha (uses beta, owns a1 a2), beta (no header, no skills) and plain (no briefs at all)."""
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
                f'---\nname: {name}\ntitle: "{name} title"\ndescription: "{name} description."\n---\n\n'
                f"# {name}\n\nThe body is never embedded.\n\n---\n\nMore body.\n"
            )
    return repo


class FakeEncoder:
    """Unit bag-of-hashed-words vectors: deterministic, no model."""

    def encode(self, texts, normalize_embeddings=True, convert_to_numpy=True, batch_size=32):
        out = np.zeros((len(texts), 64), dtype=np.float32)
        for i, text in enumerate(texts):
            for word in text.lower().split():
                out[i, zlib.crc32(word.encode()) % 64] += 1.0
        return out / np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-9)


class Forms(unittest.TestCase):
    def setUp(self):
        self.corpus, self.vecs = synthetic()
        forms = m.build_forms([0.5], [(1.0, 0.6)], 3)
        self.rep = m.evaluate_model("synthetic", self.vecs, self.corpus, HALVES, settings(forms=forms))

    def test_form_names(self):
        self.assertEqual([f.name for f in m.build_forms([0.5], [(1.0, 0.6)], 3)], FORMS)
        forms = m.build_forms([0.5], [(1.0, 0.6)], 3)
        blend, boost = forms[2], forms[4]
        self.assertEqual((blend.formula, blend.numbers()), ("(1 - w) * h + w * s", {"weight": 0.5, "boost": None, "cap": None, "k": None}))
        self.assertEqual((boost.formula, boost.numbers()), ("h + min(cap, b * max(0, s - h))", {"weight": None, "boost": 1.0, "cap": 0.6, "k": None}))
        self.assertEqual(m.parse_boosts("0.5:0.05,1:0.10"), [(0.5, 0.05), (1.0, 0.1)])
        self.assertEqual(m.parse_grid("0.3, 0.6"), [0.3, 0.6])

    def test_no_skill_fallback(self):
        strongest, top = m.skill_scores(self.vecs, 3)
        self.assertTrue(np.isnan(strongest[:, 2]).all() and np.isnan(top[:, 2]).all())
        header = self.vecs.briefs @ self.vecs.agents.T
        for form in m.build_forms([0.5], [(1.0, 0.6)], 3):
            np.testing.assert_array_equal(form.score(header, strongest, top)[:, 2], header[:, 2])
        empty = m.Vectors(self.vecs.agents, np.zeros((0, 6)), np.zeros(0, dtype=np.int64), self.vecs.briefs)
        strongest, top = m.skill_scores(empty, 3)
        self.assertTrue(np.isnan(strongest).all())
        np.testing.assert_array_equal(m.Form("x", lambda h, s, t: m.fallback(t, h)).score(header, strongest, top), header)

    def test_header_is_the_shipped_rule(self):
        f = self.rep["forms"]["header"]
        self.assertEqual((f["point"]["threshold"], f["point"]["margin"]), (0.3, 0.05))  # a tie goes to the lower threshold
        self.assertEqual(f["test"], {"n": 2, "handoff": 0.0, "wrong": 0.5, "abstain": 0.5, "top1": 0.0, "top16": 1.0})
        self.assertEqual(f["hard"], {"n": 2, "top1": 0.0})  # f1 and f2: not top-1 under the header
        self.assertEqual(f["vs_header_all"], {"fixed_top1": 0, "broken_top1": 0})
        self.assertEqual(f["pools"], {})  # no Uses header: the global pool only
        self.assertEqual(f["pools_pooled"]["in"]["n"], 0)
        self.assertEqual(f["styles"], {"lead": {**PERFECT, "handoff": 0.0, "wrong": 0.5, "abstain": 0.5, "top1": 0.0}})

    def test_configured_point_needs_no_fitting(self):
        self.assertEqual({k: self.rep["configured"][k] for k in ("n", "handoff", "wrong", "top1")},
                         {"n": 4, "handoff": 0.5, "wrong": 0.0, "top1": 0.5})

    def test_multivector_forms_recover_the_hard_briefs(self):
        for name in FORMS[1:]:
            with self.subTest(form=name):
                f = self.rep["forms"][name]
                self.assertEqual((f["point"]["threshold"], f["point"]["margin"]), (0.3, 0.05))
                self.assertEqual(f["test"], PERFECT)
                self.assertEqual(f["vs_header_all"], {"fixed_top1": 2, "broken_top1": 0})
                self.assertEqual(f["hard"], {"n": 2, "top1": 1.0})
        self.assertEqual(self.rep["forms"]["max-blend-0.5"]["test"]["handoff"]
                         - self.rep["forms"]["header"]["test"]["handoff"], 1.0)

    def test_no_point_under_the_cap(self):
        rep = m.evaluate_model("synthetic", self.vecs, self.corpus, HALVES, settings(max_wrong=-1.0))
        f = rep["forms"]["header"]
        self.assertIsNone(f["point"])
        self.assertNotIn("test", f)
        self.assertEqual(rep["configured"]["n"], 4)  # still reported: nothing is fitted
        with contextlib.redirect_stdout(io.StringIO()) as console:
            m.print_model(rep)
            m.print_comparison([rep])
        self.assertIn("no point keeps wrong under the cap", console.getvalue())
        self.assertIn("header keeps no point under the caps: no delta to compare", console.getvalue())


class Apply(unittest.TestCase):
    def test_recorded_form_rebuilds_the_scorer(self):
        _, vecs = synthetic()
        header = vecs.briefs @ vecs.agents.T
        strongest, top = m.skill_scores(vecs, 3)
        for form in m.build_forms([0.5], [(1.0, 0.6)], 3):
            with self.subTest(form=form.name):
                again = m.make_form(**{"name": form.name, "formula": form.formula, **form.numbers()})
                self.assertEqual(again.numbers(), form.numbers())
                np.testing.assert_array_equal(again.score(header, strongest, top), form.score(header, strongest, top))
        with self.assertRaises(SystemExit):
            m.make_form("x", "h * 2")

    def test_apply_point_at_a_fixed_point(self):
        corpus = m.Corpus(AGENTS, [brief("designer", "a"), brief("lawyer", "b"), brief("seo", "c"), brief("designer", "d", "short")],
                          *m.build_pools(AGENTS), {})
        scores = np.zeros((4, 6))
        scores[0, 2], scores[0, 3] = 0.9, 0.2
        scores[1, 2], scores[1, 5] = 0.4, 0.9
        scores[2, 2], scores[2, 4] = 0.05, 0.3
        scores[3, 2] = 0.1  # below the point: abstains
        rep = m.apply_point(scores, corpus, 0.3, 0.05)  # no halves, no fitting: every row counts
        self.assertEqual(rep["all"], {"n": 4, "handoff": 0.75, "wrong": 0.0, "abstain": 0.25, "top1": 1.0, "top16": 1.0})
        self.assertEqual(rep["styles"]["short"], {"n": 1, "handoff": 0.0, "wrong": 0.0, "abstain": 1.0, "top1": 1.0, "top16": 1.0})
        self.assertEqual(rep["pools"]["developer"]["in"], {"n": 2, "handoff": 0.5, "wrong": 0.0, "abstain": 0.5})
        self.assertEqual(rep["pools"]["developer"]["foreign"], {"n": 2, "fire": 0.5})  # the lawyer brief fires on designer, seo's does not
        self.assertEqual(rep["pools"]["assistant"]["in"], {"n": 4, "handoff": 0.75, "wrong": 0.0, "abstain": 0.25})
        self.assertEqual(rep["pools"]["assistant"]["foreign"], {"n": 0, "fire": 0.0})
        self.assertEqual(rep["pools"]["writer"]["in"], {"n": 1, "handoff": 1.0, "wrong": 0.0, "abstain": 0.0})
        self.assertEqual(rep["pools"]["writer"]["foreign"], {"n": 3, "fire": 0.0})
        pooled = rep["pools_pooled"]
        self.assertEqual((pooled["in"]["n"], pooled["in"]["handoff"], pooled["in"]["wrong"]), (7, 5 / 7, 0.0))
        self.assertAlmostEqual(pooled["in"]["abstain"], 2 / 7)
        self.assertEqual(pooled["foreign"], {"n": 5, "fire": 0.2})
        strict = m.apply_point(scores, corpus, 0.6, 0.05)
        self.assertEqual(strict["pools"]["developer"]["foreign"], {"n": 2, "fire": 0.0})
        self.assertEqual(strict["all"], {"n": 4, "handoff": 0.5, "wrong": 0.0, "abstain": 0.5, "top1": 1.0, "top16": 1.0})

    def test_cli_apply_does_not_fit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = write_tap(root)
            rows = [
                {"agent": "alpha", "split": "eval", "style": "lead", "brief": "write a parser", "source": "alpha:chief"},
                {"agent": "alpha", "split": "eval", "style": "short", "brief": "parse csv", "source": "alpha:short"},
                {"agent": "beta", "split": "eval", "style": "lead", "brief": "fix a leak in the pipe", "source": "beta:lead"},
                {"agent": "beta", "split": "eval", "style": "short", "brief": "leak", "source": "beta"},
            ]
            briefs, report = root / "briefs.jsonl", root / "route.json"
            briefs.write_text("\n".join(json.dumps(r) for r in rows) + "\n")
            argv = ["eval_route_multivector", "--model", str(root / "a"), "--model", str(root / "b"),
                    "--repo", str(repo), "--briefs", str(briefs), "--json-out", str(report)]
            with mock.patch.object(m, "load_encoder", lambda *_: FakeEncoder()), mock.patch.object(sys, "argv", argv), \
                    contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(m.main(), 0)
            recorded = json.loads(report.read_text())
            challenge = root / "challenge.jsonl"  # fresh rows, one family each: never a calibration half
            challenge.write_text("\n".join(json.dumps({**r, "source": f"handwritten-{i}", "style": "handwritten"})
                                          for i, r in enumerate(rows)) + "\n")
            out = root / "applied.json"
            argv = ["eval_route_multivector", "--model", str(root / "a"), "--model", str(root / "b"),
                    "--repo", str(repo), "--briefs", str(challenge), "--apply", str(report), "--json-out", str(out)]
            with mock.patch.object(m, "load_encoder", lambda *_: FakeEncoder()), mock.patch.object(sys, "argv", argv), \
                    mock.patch.object(m, "calibrate", side_effect=AssertionError("apply must not fit")), \
                    contextlib.redirect_stdout(io.StringIO()) as console:
                self.assertEqual(m.main(), 0)
            applied = json.loads(out.read_text())
            self.assertEqual(list(applied), ["apply", "briefs", "models"])
            self.assertIn("recorded points, no fitting", console.getvalue())
            self.assertNotIn("caps on the calibration half", console.getvalue())
            for before, after in zip(recorded["models"], applied["models"]):
                self.assertEqual(list(after["forms"]), [n for n, f in before["forms"].items() if f["point"]])
                self.assertEqual(after["brief_count"], 4)
                for name, f in after["forms"].items():
                    point = before["forms"][name]["point"]
                    self.assertEqual({n: f["point"][n] for n in ("threshold", "margin", "weight", "boost", "cap", "k")},
                                     {n: point[n] for n in ("threshold", "margin", "weight", "boost", "cap", "k")})
                    self.assertEqual(f["all"]["n"], 4)
                    self.assertEqual(list(f["styles"]), ["handwritten"])
                    self.assertNotIn("cal", f["point"])

    def test_apply_refuses_reports_it_cannot_read(self):
        model = ["--model", "x", "--apply"]  # the count check comes before any model is loaded
        shape = {"settings": {"forms": [{"name": "header", "formula": "h"}], "skill_top_k": 3}}
        for content, message in (
            ({"models": [{}, {}], **shape}, "one --model per recorded model"),
            ({"settings": shape["settings"]}, "not a report written with --json-out"),
            ({"models": [], **shape}, "not a report written with --json-out"),
            ({"models": [{}], "settings": {"forms": ["header"], "skill_top_k": 3}}, "predates formulas"),
        ):
            with self.subTest(message=message), tempfile.TemporaryDirectory() as tmp:
                report = Path(tmp) / "route.json"
                report.write_text(json.dumps(content))
                with mock.patch.object(sys, "argv", ["eval_route_multivector", *model, str(report)]), \
                        contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err:
                    with self.assertRaises(SystemExit) as raised:
                        m.main()
                if message == "predates formulas":  # SystemExit(text): exit status 1, the interpreter prints the text
                    self.assertIn(message, str(raised.exception.code))
                else:  # argparse: usage and the error on stderr, exit status 2
                    self.assertEqual(raised.exception.code, 2)
                    self.assertIn(message, err.getvalue())


class Calibrate(unittest.TestCase):
    @staticmethod
    def row(s1: float, s2: float, gold: str, top1: str) -> dict:
        return {"style": "lead", "gold": gold, "top1": top1, "s1": s1, "s2": s2, "rank": 0 if gold == top1 else 1}

    ROWS = [row(0.9, 0.1, "a", "a"), row(0.7, 0.0, "b", "b")]  # correct at any threshold

    def test_foreign_cap_moves_the_point(self):
        foreign = [self.row(0.45, 0.0, "x", "a")]  # fires up to 0.45, and every firing is wrong
        point = m.calibrate(self.ROWS, foreign, [0.3, 0.6], [0.05], 0.0, 0.0)
        self.assertEqual((point["threshold"], point["margin"], point["foreign_cap_met"]), (0.6, 0.05, True))
        self.assertEqual((point["handoff"], point["wrong"], point["foreign_fire"]), (1.0, 0.0, 0.0))
        relaxed = m.calibrate(self.ROWS, foreign, [0.3], [0.05], 0.0, 0.0)
        self.assertEqual((relaxed["threshold"], relaxed["foreign_cap_met"], relaxed["foreign_fire"]), (0.3, False, 1.0))
        self.assertIsNone(m.calibrate(self.ROWS, foreign, [0.3], [0.05], -1.0, 0.0))

    def test_ties(self):
        rows = [self.row(0.9, 0.1, "a", "a"), self.row(0.5, 0.0, "d", "d"), self.row(0.45, 0.0, "c", "x")]
        point = m.calibrate(rows, [], [0.3, 0.6], [0.05, 0.10], 0.34, 1.0)  # 0.3: 2 handed over, 1 wrong; 0.6: 1 and 0
        self.assertEqual((point["threshold"], point["margin"]), (0.3, 0.10))  # most handoffs, then the wider margin
        strict = m.calibrate(rows, [], [0.3, 0.6], [0.05, 0.10], 0.0, 1.0)
        self.assertEqual((strict["threshold"], strict["margin"]), (0.6, 0.10))
        self.assertEqual(m.gate([], 0.3, 0.05), {"n": 0, "handoff": 0.0, "wrong": 0.0, "abstain": 0.0})
        self.assertEqual(m.rank_metrics([]), {"top1": 0.0, "top16": 0.0})


AGENTS = [
    agent("assistant", ["*"]),
    agent("developer", ["designer", "writer:default"]),
    agent("designer"),
    agent("writer", ["seo"]),
    agent("seo"),
    agent("lawyer"),
]


class Reachability(unittest.TestCase):
    def test_pools_follow_uses(self):
        pools, small = m.build_pools(AGENTS)
        self.assertEqual([(p.name, p.kind) for p in pools],
                         [("global", "global"), ("assistant", "star"), ("developer", "uses"), ("writer", "uses")])
        self.assertEqual(pools[1].candidates, ["designer", "developer", "lawyer", "seo", "writer"])
        self.assertEqual(pools[2].candidates, ["designer", "writer"])  # ns:default is ns; seo and lawyer stay unreachable
        self.assertEqual(pools[3].candidates, ["seo"])
        self.assertEqual(small, {})
        self.assertEqual(m.reachable(AGENTS[2], AGENTS), [])  # no header: reaches nobody

    def test_bad_headers_fail(self):
        with self.assertRaises(SystemExit):
            m.reachable(agent("x", ["x"]), AGENTS)
        with self.assertRaises(SystemExit):
            m.reachable(agent("x", ["nobody"]), AGENTS)

    def test_restricted_pool_ranks_only_its_candidates(self):
        corpus = m.Corpus(AGENTS, [brief("designer", "a"), brief("lawyer", "b"), brief("seo", "c")], [], {}, {})
        scores = np.zeros((3, 6))
        scores[0, 2], scores[0, 3] = 0.9, 0.2     # designer 0.9, writer 0.2
        scores[1, 2], scores[1, 5] = 0.4, 0.9     # lawyer 0.9 (foreign), designer 0.4
        scores[2, 2], scores[2, 4] = 0.05, 0.3    # seo 0.3 (foreign), designer 0.05
        rows, inside = m.pool_rows(scores, corpus, m.Pool("developer", "uses", ["designer", "writer"]))
        self.assertEqual(inside.tolist(), [True, False, False])
        self.assertEqual([(r["top1"], r["rank"]) for r in rows], [("designer", 0), ("designer", -1), ("designer", -1)])
        self.assertEqual(rows[0], {"style": "lead", "gold": "designer", "top1": "designer", "s1": 0.9, "s2": 0.2, "rank": 0})
        foreign = m.take(rows, ~inside)
        self.assertEqual(m.fire_rate(foreign, 0.3, 0.05)["fire"], 0.5)  # the lawyer brief fires on designer
        self.assertEqual(m.fire_rate(foreign, 0.6, 0.05)["fire"], 0.0)
        self.assertEqual(m.gate(m.take(rows, inside), 0.3, 0.05), {"n": 1, "handoff": 1.0, "wrong": 0.0, "abstain": 0.0})

    def test_foreign_cap_in_situ(self):
        briefs = [brief("designer", "a"), brief("lawyer", "b"), brief("seo", "c")]
        corpus = m.Corpus(AGENTS, briefs, *m.build_pools(AGENTS), {})
        scores = np.zeros((3, 6))
        scores[0, 2] = 0.9
        scores[1, 2], scores[1, 5] = 0.4, 0.9
        scores[2, 2], scores[2, 4] = 0.05, 0.3
        vectors = m.Vectors(np.eye(6, dtype=np.float32), np.zeros((0, 6)), np.zeros(0, dtype=np.int64), scores)
        halves = {"a": "cal", "b": "cal", "c": "test"}
        rep = m.evaluate_model("identity", vectors, corpus, halves, settings(max_foreign=0.0))
        f = rep["forms"]["header"]
        self.assertEqual((f["point"]["threshold"], f["point"]["foreign_cap_met"]), (0.6, True))  # lawyer fires at 0.3
        self.assertEqual(f["pools"]["developer"], {"kind": "uses", "candidates": 2,
                                                   "in": {"n": 0, "handoff": 0.0, "wrong": 0.0, "abstain": 0.0},
                                                   "foreign": {"n": 1, "fire": 0.0}})
        self.assertEqual(f["pools"]["assistant"]["in"], {"n": 1, "handoff": 0.0, "wrong": 0.0, "abstain": 1.0})
        self.assertEqual(f["pools_pooled"], {"in": {"n": 2, "handoff": 0.0, "wrong": 0.0, "abstain": 1.0},
                                             "foreign": {"n": 1, "fire": 0.0}})
        relaxed = m.evaluate_model("identity", vectors, corpus, halves, settings(max_foreign=0.0, thresholds=[0.3]))
        self.assertEqual((relaxed["forms"]["header"]["point"]["threshold"], relaxed["forms"]["header"]["point"]["foreign_cap_met"]),
                         (0.3, False))


class CorpusLoading(unittest.TestCase):
    def test_parse_uses_reads_the_header_block_only(self):
        manifest = "# Agent: x\n# Title: x\n\n# Uses: a, b:default\n\ncapabilities = []\n# Uses: c\n"
        self.assertEqual(m.parse_uses(manifest), ["a", "b:default"])
        self.assertIsNone(m.parse_uses("# Agent: x\n\ncapabilities = []\n"))

    def test_family_halves_are_deterministic(self):
        briefs = [brief("a", "f1"), brief("a", "f2"), brief("a", "f3"), brief("b", "g1"), brief("b", "g2"), brief("c", "h1")]
        halves = m.family_halves(briefs)
        self.assertEqual(halves, {"f1": "cal", "f2": "test", "f3": "cal", "g1": "test", "g2": "cal", "h1": "cal"})
        self.assertEqual(m.family_halves(list(reversed(briefs))), halves)
        for tag in ("a", "b"):  # an agent with two or more families lands in both halves
            self.assertEqual({halves[b["family"]] for b in briefs if b["agent"] == tag}, {"cal", "test"})
        self.assertEqual({halves[b["family"]] for b in briefs if b["agent"] == "c"}, {"cal"})

    def test_load_corpus(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = write_tap(root)
            briefs = root / "briefs.jsonl"
            briefs.write_text("\n".join(json.dumps(r) for r in [
                {"agent": "alpha", "split": "eval", "style": "lead", "brief": "write a parser", "source": "alpha:chief"},
                {"agent": "alpha", "split": "train", "style": "lead", "brief": "not an eval row"},
                {"agent": "beta", "split": "eval", "style": "short", "brief": "fix a leak"},
                {"agent": "gone", "split": "eval", "style": "lead", "brief": "for an agent that left"},
            ]) + "\n")
            corpus = m.load_corpus(repo, briefs)
        self.assertEqual([a.tag for a in corpus.agents], ["alpha", "beta", "plain"])  # a header without briefs stays a candidate
        self.assertEqual([(s.name, s.text) for s in corpus.agents[0].skills],
                         [("a1", "a1 title. a1 description."), ("a2", "a2 title. a2 description.")])  # body never read
        self.assertEqual((corpus.agents[0].uses, corpus.agents[1].uses), (["beta"], None))
        self.assertEqual(corpus.agents[0].text, "alpha title. alpha description.")
        self.assertEqual([(b["agent"], b["family"]) for b in corpus.briefs], [("alpha", "alpha:chief"), ("beta", "beta")])
        self.assertEqual(corpus.dropped_briefs, {"gone": 1})
        self.assertEqual([(p.name, p.candidates) for p in corpus.pools],
                         [("global", ["alpha", "beta", "plain"]), ("alpha", ["beta"])])
        self.assertEqual(corpus.small_pools, {})

    def test_skill_without_description_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "a1"
            skill.mkdir()
            (skill / "SKILL.md").write_text('---\nname: a1\ntitle: "a1"\n---\n\nbody\n')
            with self.assertRaises(SystemExit):
                m.skill_text(skill)


class Cli(unittest.TestCase):
    def test_main_scores_a_scratch_tap(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = write_tap(root)
            briefs = root / "briefs.jsonl"
            briefs.write_text("\n".join(json.dumps(r) for r in [
                {"agent": "alpha", "split": "eval", "style": "lead", "brief": "write a parser", "source": "alpha:chief"},
                {"agent": "alpha", "split": "eval", "style": "short", "brief": "parse csv", "source": "alpha:short"},
                {"agent": "beta", "split": "eval", "style": "lead", "brief": "fix a leak in the pipe"},
                {"agent": "beta", "split": "eval", "style": "short", "brief": "leak", "source": "beta:lead"},
            ]) + "\n")
            out = root / "report.json"
            argv = ["eval_route_multivector", "--model", str(root / "shipped"), "--model", str(root / "retrained"),
                    "--repo", str(repo), "--briefs", str(briefs), "--json-out", str(out)]
            with mock.patch.object(m, "load_encoder", lambda *_: FakeEncoder()), mock.patch.object(sys, "argv", argv), \
                    contextlib.redirect_stdout(io.StringIO()) as console:
                code = m.main()
            report = json.loads(out.read_text())
        self.assertEqual(code, 0)
        self.assertEqual(sorted(report["corpus"]["agents"]), ["alpha", "beta", "plain"])
        self.assertEqual(report["corpus"]["agents"]["alpha"], {"uses": ["beta"], "skills": ["a1", "a2"]})
        self.assertEqual(report["corpus"]["agents"]["plain"], {"uses": None, "skills": []})
        self.assertIn("kept as distractors: plain", console.getvalue())
        self.assertEqual(report["corpus"]["brief_count"], 4)
        self.assertEqual(report["settings"]["configured_point"], [0.66, 0.05])
        self.assertEqual(len(report["models"]), 2)  # the same corpus, each model on its own
        for model in report["models"]:
            self.assertEqual(list(model["forms"]), [f["name"] for f in report["settings"]["forms"]])
            self.assertEqual(model["configured"]["n"], 4)
            self.assertEqual({f["point"]["k"] for f in model["forms"].values() if f["point"]} , {None, 3})
            blend = model["forms"]["max-blend-0.5"]["point"]  # the numbers a Rust port is checked against
            boost = model["forms"]["max-boost-1-cap0.1"]["point"]
            self.assertEqual({n: blend[n] for n in ("weight", "boost", "cap", "k")}, {"weight": 0.5, "boost": None, "cap": None, "k": None})
            self.assertEqual({n: boost[n] for n in ("weight", "boost", "cap", "k")}, {"weight": None, "boost": 1.0, "cap": 0.1, "k": None})
            self.assertEqual({f["point"]["foreign_cap_met"] for f in model["forms"].values() if f["point"]}, {True})
        self.assertIn("comparison (test half", console.getvalue())
        self.assertIn("agents without skills", console.getvalue())


if __name__ == "__main__":
    unittest.main()

"""Checks for eval_runtime_gate's route on synthetic scores: no model, no octomind checkout.

  cd model && .venv/bin/python -m unittest tests.test_eval_runtime_gate -v
"""

from __future__ import annotations

import contextlib
import io
import math
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import eval_runtime_gate as g  # noqa: E402

# Dyadic fractions: the sums at the inclusive boundaries are exact.
HEADER, RESCUE, WEIGHTS = (0.75, 0.125), (0.5, 0.125), (0.25, 0.75)

CASCADE = """
const HEADER_THRESHOLD: f32 = 0.70;
const HEADER_MARGIN: f32 = 0.08;
const RESCUE_THRESHOLD: f32 = 0.62;
const RESCUE_MARGIN: f32 = 0.06;
const RESCUE_SKILL_WEIGHT: f32 = 0.70;
const RESCUE_HEADER_WEIGHT: f32 = 0.30;
"""
LEGACY = """
const ROUTE_THRESHOLD: f32 = 0.66;
const ROUTE_MARGIN: f32 = 0.05;
"""


def route(rescue=RESCUE, weights=WEIGHTS, header=HEADER) -> g.Route:
    return g.Route(None, header, rescue, weights)


class GateTest(unittest.TestCase):
    def test_floor_and_gap_are_inclusive(self):
        gate = g.Gate(None, *HEADER)
        self.assertEqual(gate.decide([(0.75, "best"), (0.625, "other")])[0], "best")
        self.assertEqual(gate.decide([(0.75, "best")])[0], "best")
        self.assertIsNone(gate.decide([(math.nextafter(0.75, 0), "best")])[0])
        self.assertIsNone(gate.decide([(0.875, "best"), (math.nextafter(0.75, 1), "other")])[0])
        self.assertEqual(gate.decide([])[:2], (None, float("inf")))

    def test_slack_is_the_distance_to_flip(self):
        gate = g.Gate(None, *HEADER)
        # A pick: the smaller of its distances above the two boundaries.
        self.assertEqual(gate.decide([(0.875, "best"), (0.5, "other")])[1], 0.125)
        # An abstain: the larger shortfall, the one to overcome first.
        self.assertEqual(gate.decide([(0.75, "best"), (0.75, "other")])[1], 0.125)


class RouteTest(unittest.TestCase):
    def test_strict_header_decides_first_without_consulting_the_rescue(self):
        # The header clears its gate; the rescue, had it been asked, wanted `other`.
        picked, slack, ranked, stage = route().decide([(0.875, "best"), (0.5, "other")], {"other": 0.99})
        self.assertEqual((picked, stage, slack), ("best", "header", 0.125))
        self.assertEqual([name for _, name in ranked], ["best", "other"])

    def test_header_abstention_reaches_the_rescue(self):
        # On the header's inclusive boundary: still the header's pick.
        picked, _, _, stage = route().decide([(0.75, "best"), (0.625, "other")], {})
        self.assertEqual((picked, stage), ("best", "header"))
        # One step under the floor: the header abstains; the rescue clears on the same scores.
        picked, slack, _, stage = route().decide([(math.nextafter(0.75, 0), "best"), (0.25, "other")], {})
        self.assertEqual((picked, stage), ("best", "rescue"))
        self.assertAlmostEqual(slack, 0.25)
        # One step short of the lead: the header abstains; a strong owned skill turns the rescue.
        picked, _, ranked, stage = route().decide([(0.75, "best"), (math.nextafter(0.625, 1), "other")], {"other": 1.0})
        self.assertEqual((picked, stage), ("other", "rescue"))
        self.assertEqual(ranked[0][1], "other")

    def test_rescue_boundaries_are_inclusive(self):
        # The header abstains far under its floor; with no skills the rescue scores are its scores.
        # Both boundaries at once: 0.5 >= 0.5 and 0.5 >= 0.375 + 0.125.
        picked, slack, _, stage = route().decide([(0.5, "best"), (0.375, "foreign")], {})
        self.assertEqual((picked, stage, slack), ("best", "rescue", 0.0))
        # A step under the floor.
        self.assertIsNone(route().decide([(math.nextafter(0.5, 0), "best"), (0.375, "foreign")], {})[0])
        # A step short of the lead over every agent: nothing routes, the runner-up is no destination.
        picked, _, _, stage = route().decide([(0.5, "best"), (0.375 + 1e-9, "foreign")], {})
        self.assertEqual((picked, stage), (None, "rescue"))
        # Alone the runner-up is 0: the floor is the only boundary.
        picked, _, _, stage = route().decide([(0.5, "best")], {})
        self.assertEqual((picked, stage), ("best", "rescue"))
        self.assertEqual(route().decide([], {})[:2], (None, float("inf")))

    def test_both_abstain_reports_the_closer_stage(self):
        # Header shortfalls: 0.5 and 0.0; rescue shortfalls: 0.25 and 0.0.
        picked, slack, ranked, stage = route().decide([(0.25, "best"), (0.125, "foreign")], {})
        self.assertEqual((picked, stage, slack), (None, "rescue", 0.25))
        self.assertEqual(ranked[0][1], "best")

    def test_rescue_weights_the_strongest_owned_skill_and_falls_back_to_header(self):
        scored = {name: score for score, name in g.rescue_scores([(0.42, "a"), (0.40, "b")], {"b": 0.8}, 0.3, 0.7)}
        self.assertEqual(scored["a"], 0.42)  # owns no skill: the header alone
        self.assertAlmostEqual(scored["b"], 0.68)

    def test_one_stage_gates_the_blend(self):
        picked, slack, _, stage = route(rescue=None, weights=(0.3, 0.7)).decide([(0.75, "best"), (0.625, "other")], {"other": 0.9})
        # 0.3 * 0.625 + 0.7 * 0.9 = 0.8175 beats 0.75; 0.8175 >= 0.75 + 0.125 = 0.875 is false.
        self.assertEqual((picked, stage), (None, "one stage"))
        # 0.3 * 0.25 + 0.7 * 1.0 = 0.775 clears the same gate.
        picked, _, _, _ = route(rescue=None, weights=(0.3, 0.7)).decide([(0.25, "best"), (0.25, "other")], {"other": 1.0})
        self.assertEqual(picked, "other")


class RoutePlanTest(unittest.TestCase):
    def test_the_cascade_by_default(self):
        self.assertEqual(g.route_plan(CASCADE, None, 0.0), ((0.70, 0.08), (0.62, 0.06), (0.30, 0.70)))

    def test_the_runtime_before_the_cascade_is_one_stage(self):
        self.assertEqual(g.route_plan(LEGACY, None, 0.0), ((0.66, 0.05), None, (1.0, 0.0)))
        self.assertEqual(g.route_plan(LEGACY, None, 0.75), ((0.66, 0.05), None, (0.25, 0.75)))

    def test_overrides_are_one_stage(self):
        self.assertEqual(g.route_plan(CASCADE, (0.66, 0.05), 0.0), ((0.66, 0.05), None, (1.0, 0.0)))
        # A weight alone is the rescue stage on its own.
        self.assertEqual(g.route_plan(CASCADE, None, 0.75), ((0.62, 0.06), None, (0.25, 0.75)))
        self.assertEqual(g.route_plan(CASCADE, (0.6, 0.05), 0.5), ((0.6, 0.05), None, (0.5, 0.5)))

    def test_a_comment_naming_the_old_constant_is_not_the_old_runtime(self):
        source = g.strip_comments(CASCADE + "\n// Replaced ROUTE_THRESHOLD / ROUTE_MARGIN.\n")
        self.assertEqual(g.route_plan(source, None, 0.0)[1], (0.62, 0.06))


class FakeEncoder:
    """Embeds a text as the unit vector written for it."""

    def __init__(self, vectors: dict[str, tuple[float, ...]]):
        self.vectors = {text: np.array(v) for text, v in vectors.items()}

    def encode(self, texts, **_):
        return np.array([self.vectors[text] for text in texts])


class FixtureTest(unittest.TestCase):
    """run_route_test over a scratch roster: `dev` owns a skill that matches the
    crash brief at 0.95 where its header matches at 0.65, under the header floor."""

    SOURCE = """const AGENT_ROSTER: [(&str, &str, &str); 2] = [
\t("dev", "Dev title", "Fixes bugs"),
\t("designer", "Design title", "Audits UX"),
];
const AGENT_TASKS: [(&str, Option<&str>); 2] = [
\t("fix the crash", Some("dev")),
\t("hey how are you", None),
];
const MAX_MISSED_AGENT_TASKS: usize = 0;
"""
    # Crash brief: 0.65 to dev's header, 0.5 to designer's; the owned skill: 0.95 to it.
    BRIEF = (0.65, 0.5, math.sqrt(1 - 0.65**2 - 0.5**2), 0.0)
    SKILL = tuple(0.95 * c + (math.sqrt(1 - 0.95**2) if i == 3 else 0.0) for i, c in enumerate(BRIEF))
    ENCODER = FakeEncoder({
        "Dev title. Fixes bugs": (1, 0, 0, 0),
        "Design title. Audits UX": (0, 1, 0, 0),
        "fix the crash": BRIEF,
        "hey how are you": (0, 0, 1, 0),
    })

    def fixture(self, route: g.Route, skill_vecs):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            passed = g.run_route_test(self.SOURCE, route, 1.0, skill_vecs)  # edge 1: every decision is listed
        return passed, out.getvalue()

    def test_the_rescue_hands_the_brief_to_the_agent_of_its_strongest_skill(self):
        skills = {"dev": np.array([self.SKILL, [-c for c in self.SKILL]])}  # the strongest, not the mean
        passed, out = self.fixture(g.Route(self.ENCODER, HEADER, RESCUE, WEIGHTS), skills)
        self.assertTrue(passed, out)
        self.assertIn("wrong 0 (allowed 0), missed 0 (allowed 0) of 2", out)
        self.assertIn("got dev (slack 0.250, rescue; dev=0.875, designer=0.500)", out)
        self.assertIn("got None (slack 0.092, rescue; dev=0.408, designer=0.000)", out)

    def test_one_stage_misses_what_the_rescue_catches(self):
        passed, out = self.fixture(g.Route(self.ENCODER, HEADER), None)
        self.assertFalse(passed)
        self.assertIn("missed 1 (allowed 0) of 2", out)
        self.assertIn("expected dev, got None (slack 0.100, one stage; dev=0.650, designer=0.500)", out)


if __name__ == "__main__":
    unittest.main()

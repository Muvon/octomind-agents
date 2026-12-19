"""Regression cases for standalone match() rules, not semantic or live activation."""
from pathlib import Path
import re
import unittest


AGENTS = Path(__file__).resolve().parents[1] / "agents"


def matches(namespace: str, skill: str, prompt: str) -> bool:
    path = AGENTS / namespace / "skills" / skill / "SKILL.md"
    header = path.read_text(encoding="utf-8").split("---", 2)[1]
    patterns = re.findall(r"^  - match\((.*)\)$", header, re.M)
    return any(re.search(pattern, prompt) for pattern in patterns)


class DecisionRouting(unittest.TestCase):
    def check_routes(
        self, namespace: str, skill: str, cases: tuple[tuple[str, bool], ...]
    ) -> None:
        for prompt, expected in cases:
            with self.subTest(skill=skill, prompt=prompt):
                self.assertEqual(matches(namespace, skill, prompt), expected)

    def test_ad_decisions(self) -> None:
        self.check_routes("marketer", "marketing-experiments", (
            ("Which ad works?", True),
            ("Which ad works better?", True),
            ("Should we scale this ad tomorrow?", True),
            ("Should we scale this ad or wait for more data?", True),
            ("Should we scale the winning Facebook campaign?", True),
            ("Should we scale the Meta campaign after the attribution window closes?", True),
            ("Should we scale creative B or C?", True),
            ("Should we scale our campaign based on ROAS?", True),
            ("Should we scale this campaign given the latest CPA?", True),
            ("Should we kill our spring campaign?", True),
            ("Should we kill our spring sale campaign?", True),
            ("Should we scale this campaign given the latest CPA data?", True),
            ("Should we scale the campaign after the attribution window closes?", True),
            ("Should we scale our spring sale campaign after the conversion window closes?", True),
            ("Scale our spring sale campaign.", True),
            ("Decision: scale our spring sale campaign after the conversion window closes.", True),
            ("Scale campaigns.", True),
            ("Pause X FO far Fox for-profit campaigns.", True),
            ("Should we scale creative B?", True),
            ("Should we scale the campaign after the seven-day click attribution window and reporting lag have both passed?", True),
            ("Should we pause these creatives once we have mature conversion data?", True),
            ("Can we kill the losing variant if the confidence interval includes zero?", True),
            ("Is this result significant?", True),
            ("Which ad should we scale?", True),
            ("Where should tomorrow's ad budget go?", True),
            ("Where should tomorrow’s ad budget go?", True),
            ("Where should I put tomorrow's ad budget?", True),
            ("Which Meta ad should we scale?", True),
            ("Which ad performed best?", True),
            ("### Handoff\nDecide whether to scale creative B or keep control.", True),
            ("Interpret this A/B test.", True),
            ("Which ad works as a square image?", False),
            ("Which ad size should we use?", False),
            ("Scale this ad image to 1080 pixels.", False),
            ("Scale the poster for our spring campaign.", False),
            ("Can we pause the layout for our spring campaign?", False),
            ("Should we scale the poster for our spring campaign?", False),
            ("Pause the layout FOR our spring campaign after the conversion window closes.", False),
            ("Should we scale this ad image tomorrow?", False),
            ("Should we scale our campaign poster based on ROAS?", False),
            ("Should we scale our spring campaign poster given the latest CPA?", False),
            ("Should we scale our spring sale campaign image given the latest CPA data?", False),
            ("Should we scale our spring sale campaign given?", False),
            ("Which ad works better as a square image?", False),
            ("Should we scale the campaign image after the attribution window closes?", False),
            ("Should we scale the campaign to fit a square image?", False),
            ("Should we scale the campaign after image conversion?", False),
            ("Should we scale the campaign after?", False),
            ("Should we scale the campaign after the attribution window closes to fit a square image?", False),
            ("Should we scale creative B to 1080 pixels?", False),
            ("Should we scale creative B or C to 1080 pixels?", False),
            ("Should we scale creative B or?", False),
            ("Should we scale this ad or resize it?", False),
            ("Should we scale the winning Facebook campaign image?", False),
            ("Should we scale the campaign after the seven-day click attribution window and reporting lag have both passed to fit a square image?", False),
            ("After the attribution window closes, scale the campaign image to 1080 pixels.", False),
            ("Resize the image after the conversion window closes. Should we scale this ad to fit?", False),
            ("Is this result significant to our press release?", False),
            ("Write an ad brief under tomorrow's budget.", False),
            ("A significant customer asked for a press release.", False),
        ))
        self.check_routes("marketer", "ad-meta-operations", (
            ("Should we pause this Meta ad?", True),
            ("Which Meta ad should we scale?", True),
            ("### Brief\nMeta ads: Decide where to move budget tomorrow.", True),
            ("Meta ad set is learning limited", True),
            ("Write Meta ad copy about scaling a business.", False),
            ("Should we pause this email sequence?", False),
        ))

    def test_product_decisions(self) -> None:
        self.check_routes("pm", "pm-product-requirements", (
            ("What should we build next?", True),
            ("### Handoff\nDecision: cut bulk export or saved filters from this release?", True),
            ("Rank these feature requests using RICE.", True),
            ("What should we build next in the CI pipeline?", False),
            ("Summarize the Q3 release notes.", False),
            ("Cut the second paragraph from this release announcement.", False),
        ))

    def test_incident_mitigation_decisions(self) -> None:
        self.check_routes("devops", "devops-incident-response", (
            ("Rollback or roll forward in production?", True),
            ("### Brief\nDecision: roll back or disable the flag after this deploy.", True),
            ("Prod is down.", True),
            ("Document how to roll back a local Git commit.", False),
            ("Rollback or roll forward a local Git branch?", False),
            ("Roll back the wording in the release note.", False),
        ))

    def test_analytical_decisions(self) -> None:
        self.check_routes("analyst", "data-analysis-statistics", (
            ("Can we call these two variants equivalent?", True),
            ("### Brief\nDecision: ship or hold based on this experiment's outcome.", True),
            ("Review this A/B test confidence interval.", True),
            ("Replace this word with an equivalent phrase.", False),
            ("Ship the experiment notes to the editor.", False),
        ))

    def test_research_method_decisions(self) -> None:
        self.check_routes("designer", "design-user-research", (
            ("Interviews or usability tests?", True),
            ("### Handoff\nWhich UX research method would answer this?", True),
            ("Plan a usability test for checkout.", True),
            ("Summarize the checkout release notes.", False),
            ("Interview a candidate for a designer position.", False),
        ))

    def test_engineering_approach_not_execution_plan(self) -> None:
        cases = (
            ("Should we use SQLite or Postgres?", True, False),
            ("Which implementation approach should we take?", True, False),
            ("Which approach should we take?", True, False),
            ("Which approach should we take to pricing?", False, False),
            ("### Handoff\nDecision: patch the parser or replace it with the stdlib?", True, False),
            ("Split this spec into parallel tasks and write an implementation plan.", False, True),
            ("Implement the Postgres adapter; the decision is final.", False, False),
            ("Which ad should we scale?", False, False),
            ("Which file should we use for release notes?", False, False),
        )
        self.check_routes("developer", "developer-approach-selection", tuple(
            (prompt, approach) for prompt, approach, _ in cases
        ))
        self.check_routes("developer", "developer-implementation-planning", tuple(
            (prompt, plan) for prompt, _, plan in cases
        ))


if __name__ == "__main__":
    unittest.main()

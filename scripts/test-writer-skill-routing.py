"""Test the deterministic writer routing boundaries and the workflows that preload them."""
from pathlib import Path
import re
import tomllib
import unittest


ROOT = Path(__file__).resolve().parents[1]
WRITER = ROOT / "agents" / "writer" / "skills"


def matches(skill, prompt):
    header = (WRITER / skill / "SKILL.md").read_text().split("---", 2)[1]
    patterns = re.findall(r"^  - match\((.*)\)$", header, re.M)
    return any(re.search(p, prompt) for p in patterns)


class WriterSurfaces(unittest.TestCase):
    def test_requested_surface_not_length_or_subject(self):
        blog, article, social = "content-blog", "content-article", "content-social"
        for prompt, expected in (
            ("Draft a short blog post on mentoring", blog),
            ("Draft a 900-word blog post about release notes", blog),
            ("Write a researched article about LinkedIn posts", article),
            ("Draft a guide to Threads for our website", article),
            ("Write a researched article about how to write a LinkedIn post", article),
            ("Write a researched article explaining a quote tweet", article),
            ("Draft a playful LinkedIn post announcing our launch", social),
            ("I need you to draft a LinkedIn post about the launch.", social),
            ("Draft a technical LinkedIn post about the launch.", social),
            ("Write a 900-word LinkedIn post", social),
            ("Turn our release notes into a long X thread", social),
            ("Write a LinkedIn post from our blog post", social),
            ("Draft a researched article for Medium", article),
            ("Write a 900-word LinkedIn post from our blog post", social),
            ("Draft a carousel for Instagram", social),
            ("Draft a long-form blog post about tides", article),
            ("Turn our blog into a LinkedIn newsletter issue", article),
            ("Write a worker thread in Rust.", None),
            ("Create a background thread in Java.", None),
            ("Which files were changed?", None),
        ):
            with self.subTest(prompt=prompt):
                self.assertEqual([s for s in (blog, article, social) if matches(s, prompt)],
                                 [expected] if expected else [])

    def test_social_formats_are_distinct(self):
        guide = (WRITER / "content-social" / "SKILL.md").read_text()
        for surface in ("Short feed post, caption or bio", "Developed feed post, thread or carousel",
                        "Platform article or newsletter issue"):
            self.assertIn("| " + surface + " |", guide)

    def test_skill_docs_teach_without_external_website_urls(self):
        """Check shipped instructions and reference material, not citations in authored articles."""
        roots = {p.parent for p in WRITER.glob("*/SKILL.md")}
        external = re.compile(r"(?:https?://|(?<![\w.])www\.|\]\(//)", re.I)
        found = [f"{p.relative_to(ROOT)}:{i}" for root in sorted(roots)
                 for p in sorted(root.rglob("*.md"))
                 for i, line in enumerate(p.read_text().splitlines(), 1) if external.search(line)]
        self.assertFalse(found, "External website URLs in writer instructions: " + ", ".join(found))

    def test_workflow_preloads(self):
        def stages(name):
            return tomllib.loads((ROOT / "workflows" / (name + ".toml")).read_text())["steps"]
        web = set(stages("content")[0]["skills"])
        self.assertTrue({"content-blog", "content-article", "content-grounding"} <= web)
        self.assertNotIn("content-social", web)
        self.assertTrue(any("content-social" in s.get("skills", []) for s in stages("promote")))


if __name__ == "__main__":
    unittest.main()

"""Regression cases for website vs. GitHub preview routing (no embeddings or network)."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1] / "agents/developer/skills"


def branches(skill):
    header = (ROOT / skill / "SKILL.md").read_text().split("---", 2)[1]
    return [line.strip()[2:] for line in header.split("rules:\n")[1].splitlines()
            if line.strip().startswith("- ")]


def matches(branch, prompt, semantic=False):
    # Evaluate the message guards actually present in these two skills.
    for expr in re.split(r"(?<=\)) (?=(?:match|content|semantic)\()", branch):
        op, value = expr.removesuffix(")").split("(", 1)
        if op == "match":
            if not re.search(value, prompt):
                return False
        elif op == "content":
            if not re.search(r"\b" + re.escape(value) + r"\b", prompt, re.I):
                return False
        elif op == "semantic":
            if not semantic:
                return False
        else:
            raise AssertionError(op)
    return True


class PreviewRouting(unittest.TestCase):
    def test_guards(self):
        repo, web = "repo-social-preview", "markup-landing-page"
        for prompt, expected in [
            ("Design an Open Graph image for our website", web),
            ("Check the link preview for our GitHub Pages blog post", web),
            ("Fix og:image:alt on this published URL", web),
            ("Change the share card for our GitHub repository", repo),
            ("Set the GitHub social preview", repo),
            ("Replace the OG image on github.com/example/widget", repo),
            ("Make a social preview for a GitLab repository", None),
            ("What does Open Graph mean?", None),
            ("Fix a redirect", None),
        ]:
            for semantic in (False, True):  # even a perfect semantic score may not bypass a guard
                with self.subTest(prompt=prompt, semantic=semantic):
                    self.assertEqual([s for s in (repo, web) if any(
                        matches(b, prompt, semantic) for b in branches(s))], [expected] if expected else [])


if __name__ == "__main__":
    unittest.main()

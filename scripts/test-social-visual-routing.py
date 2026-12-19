"""Regression cases for which designer skill a graphics request loads (no embeddings or network)."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1] / "agents/designer/skills"
POSTS, ADS, BRAND, ART = "design-social-visuals", "html-graphics", "design-graphics-kit", "design-illustrations"


def branches(skill):
    header = (ROOT / skill / "SKILL.md").read_text().split("---", 2)[1]
    return [line.strip()[2:] for line in header.split("rules:\n")[1].splitlines()
            if line.strip().startswith("- ")]


def keyword_match(branch, prompt):
    # Semantic branches need the embedding model, so only the keyword guards are exercised.
    op, value = branch.removesuffix(")").split("(", 1)
    return op == "match" and re.search(value, prompt) is not None


class GraphicsRouting(unittest.TestCase):
    def test_keyword_guards(self):
        for prompt, expected in [
            ("Make an image for my LinkedIn post about cache misses", {POSTS}),
            ("Create a square diagram card to go with this X post", {POSTS}),
            # Art without words needs the post limits and the drawing method.
            ("Produce one finished square PNG artwork for the model-swap post (X, Threads and Bluesky)", {POSTS, ART}),
            ("Draw an illustration for my LinkedIn post about burnout", {POSTS, ART}),
            ("Create one finished original square editorial illustration to accompany a short personal thought", {ART}),
            ("Illustrate this article with an original drawing", {ART}),
            ("I want a drawing that expresses this idea, no text in it", {ART}),
            ("Design an Instagram carousel about our onboarding tips", {POSTS}),
            ("Make a stat card for LinkedIn from this number", {POSTS}),
            ("Make a pic for my X post", {POSTS}),
            ("Make an image I can post on LinkedIn", {POSTS}),
            ("I need an image to go with this LinkedIn post", {POSTS}),
            ("Make a before and after graphic for Twitter", {POSTS}),
            ("Create social media graphics for the launch", {POSTS}),
            ("Make an ad creative in three sizes", {ADS}),
            ("Make an Open Graph image for our blog post", {ADS}),
            ("Make a social card for my blog", {ADS}),
            ("Render this HTML to PNG at stories and feed sizes", {ADS}),
            # A carousel ad needs the placement sizes and the slide structure.
            ("Design a carousel ad for Instagram", {POSTS, ADS}),
            ("Make a logo for my project", {BRAND}),
            ("Design a poster for my event", {BRAND}),
            ("Write a LinkedIn post about illustration trends", set()),
            ("Review the illustrations on our pricing page", set()),
            ("Write a LinkedIn post about our new diagram tool", set()),
            ("Create a post for X with a photo of the team", set()),
            ("Review the checkout flow for usability problems", set()),
            ("Design a hero carousel for the landing page", set()),
            ("Make a stat card for our dashboard", set()),
        ]:
            with self.subTest(prompt=prompt):
                loaded = {skill for skill in (POSTS, ADS, BRAND, ART)
                          if any(keyword_match(branch, prompt) for branch in branches(skill))}
                self.assertEqual(loaded, expected)


if __name__ == "__main__":
    unittest.main()

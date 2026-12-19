"""Exercise actual skill routing and the example's normal-size text colour pairs."""
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class LandingPageDesign(unittest.TestCase):
    def test_routes(self):
        header = (ROOT / "agents/designer/skills/landing-page-design/SKILL.md").read_text().split("---", 2)[1]
        self.assertNotRegex(header, r"(?m)^domains:")
        patterns = [re.compile(p) for p in re.findall(r"(?m)^  - match\((.+)\)$", header)]
        for expected, prompts in [
            (True, ["Build a responsive landing page for my product", "Sketch two editorial sales pages",
                    "Make a beautiful animated landing page", "Animate our product launch site", "Landing-page art direction for a studio",
                    "Marketing site wireframes with mobile states"]),
            (False, ["Design an OG image for our landing page", "Design a native iPhone app",
                     "How many visits did the sales page get?", "Design the database for a marketing site",
                     "Write a title and description for a landing page", "Product brief: sales page",
                     "Animate my logo", "Fix the checkout"]),
        ]:
            for prompt in prompts:
                with self.subTest(prompt=prompt):
                    self.assertEqual(any(p.search(prompt) for p in patterns), expected)

    def test_documented_theme_contrast(self):
        md = (ROOT / "agents/developer/skills/markup-landing-page/SKILL.md").read_text()
        colors = {}

        def luminance(token):
            value = colors[token]
            if value.startswith("var("):
                return luminance(value[4:-1])
            channels = [int(value[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            return sum(w * (s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4)
                       for s, w in zip(channels, (0.2126, 0.7152, 0.0722)))

        for section in ("### Color tokens", "## Automatic Dark/Light Mode"):
            css = md.split(section, 1)[1].split("```css", 1)[1].split("```", 1)[0]
            colors.update(re.findall(r"(--[\w-]+):\s*(#[0-9a-fA-F]{6}|var\(--[\w-]+\));", css))
            for fg, bg in [("--text-muted", "--bg-muted"), ("--on-accent", "--accent-500"),
                           ("--on-accent", "--accent-600")]:
                with self.subTest(section=section, fg=fg, bg=bg):
                    dark, light = sorted((luminance(fg), luminance(bg)))
                    self.assertGreaterEqual((light + 0.05) / (dark + 0.05), 4.5)


if __name__ == "__main__":
    unittest.main()

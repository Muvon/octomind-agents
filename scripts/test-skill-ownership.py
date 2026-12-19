#!/usr/bin/env python3
"""Exercise tap skill ownership without an Octomind session, model, or network."""

import contextlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import tap_paths

ROOT = Path(__file__).resolve().parents[1]
SCAFFOLD = ROOT / "scaffolds/tap/root"
sys.path.insert(0, str(ROOT / "model/scripts"))
import build_dataset
import skill_rules

DESCRIPTION = (
    "Exercise a skill owned by one namespace, with deterministic checks that keep workflow preloads and model "
    "supervision within that same namespace."
)


class SkillOwnership(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name) / "tap"
        shutil.copytree(SCAFFOLD, self.repo, symlinks=True)
        agent = self.repo / "agents/__AGENT_NAME__/default.toml"
        for role in ("designer", "developer"):
            path = self.repo / "agents" / role / "default.toml"
            path.parent.mkdir()
            path.write_text(agent.read_text().replace("__AGENT_NAME__", role))
        self.skill = self.repo / "agents/designer/skills/page-design/SKILL.md"
        self.skill.parent.mkdir(parents=True)
        self.write_skill()
        scripts_dir = self.repo / "scripts"
        for script in ("tap_paths.py", "lint-skills.py", "lint-skills.sh"):
            shutil.copyfile(ROOT / "scripts" / script, scripts_dir / script)

    def write_skill(self, fields=""):
        self.skill.write_text(
            f"---\nname: page-design\ntitle: Page Design\ndescription: {DESCRIPTION}\n"
            f"{fields}rules:\n  - content(landing) semantic(design a landing page, 0.76)\n"
            "---\n\nExplain the page design. The text domains: here is not a frontmatter key.\n"
        )

    def check(self, *args, error=None, env=None):
        result = subprocess.run(args, text=True, capture_output=True, env=env)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, int(error is not None), output)
        if error:
            self.assertIn(error, output)

    def check_skills(self, *, error=None):
        self.check("bash", self.repo / "scripts/lint-skills.sh", error=error)
        self.check(sys.executable, SCAFFOLD / "scripts/check.py", self.repo, "--template", error=error)

    def test_root_material_is_rejected_even_without_a_skill_manifest(self):
        self.check_skills()
        root_skills = self.repo / "skills"
        root_skills.mkdir(exist_ok=True)
        self.check_skills()
        (root_skills / ".stray-reference").touch()
        self.check_skills(error="ROOT_SKILLS_FORBIDDEN")

    def test_legacy_root_skill_is_rejected(self):
        self.check_skills()
        legacy = self.repo / "skills/page-design/SKILL.md"
        legacy.parent.mkdir(parents=True)
        self.skill.rename(legacy)
        self.check_skills(error="ROOT_SKILLS_FORBIDDEN")

    def test_any_domains_field_is_rejected_but_body_text_is_not(self):
        self.check_skills()
        for field in (
            "domains:\n", "domains: []\n", "domains: designer\n",
            "domains: [designer]\n", "domains: developer designer\n", '"domains":\n',
        ):
            with self.subTest(field=field):
                self.write_skill(field)
                self.check_skills(error="OWNED_SKILL_HAS_DOMAINS")

    def test_lookups_never_return_root_skills(self):
        legacy = self.repo / "skills/legacy"
        legacy.mkdir(parents=True)
        (legacy / "SKILL.md").write_text(self.skill.read_text())
        self.assertEqual(tap_paths.find_skill_dirs(self.repo, "page-design"), [self.skill.parent])
        self.assertEqual(tap_paths.find_skill_dirs(self.repo, "legacy"), [])
        self.assertIsNone(tap_paths.skill_owner(self.repo, legacy))

    def test_nested_workflow_preloads_must_use_the_owner(self):
        workflow = self.repo / "workflows/example.toml"
        for role, name, error in (
            ("designer", "page-design", None),
            ("developer", "page-design", "SKILL_OWNER_MISMATCH"),
            ("designer", "missing", "SKILL_NOT_FOUND"),
        ):
            with self.subTest(role=role, skill=name):
                workflow.write_text(
                    f'# Title: Example workflow\nname = "example"\ndescription = "{DESCRIPTION}"\n'
                    '[[steps]]\nname = "batch"\nparallel = true\nsource = "items"\n'
                    f'[[steps.run]]\nname = "example"\nrole = "{role}"\nprompt = "Design a page"\nskills = ["{name}"]\n'
                )
                self.check(sys.executable, ROOT / "scripts/lint-workflows.py", workflow, self.repo, error=error)
                self.check(sys.executable, SCAFFOLD / "scripts/check.py", self.repo, "--template", error=error)

    def test_render_smoke_rejects_legacy_links(self):
        home = self.repo / "fake-home"
        bin_dir = home / ".local/bin"
        bin_dir.mkdir(parents=True)
        for cli, target in (
            ("slide-deck", "agents/writer/skills/slide-decks/scripts/deck.py"),
            ("doc-export", "agents/writer/skills/document-export/scripts/doc_export.py"),
            ("html-render", "agents/designer/skills/html-graphics/scripts/render.mjs"),
        ):
            (bin_dir / cli).symlink_to(ROOT / target)
        args = ("bash", ROOT / "scripts/smoke-render.sh", "--check-links")
        env = {**os.environ, "HOME": str(home)}
        self.check(*args, env=env)

        legacy = self.repo / "skills/document-export/scripts/doc_export.py"
        legacy.parent.mkdir(parents=True)
        shutil.copy2(ROOT / "agents/writer/skills/document-export/scripts/doc_export.py", legacy)
        link = bin_dir / "doc-export"
        link.unlink()
        link.symlink_to(legacy)
        self.check(*args, error="FAIL: doc-export must link to", env=env)

    def test_model_preserves_semantic_phrase_and_omits_non_owner_training_pairs(self):
        skills = skill_rules.load_skills(self.repo)
        self.assertEqual(skills["page-design"].owner, "designer")
        phrases = skill_rules.semantic_phrases(skills)
        self.assertEqual(phrases, {"page-design": ["design a landing page"]})
        rows = [
            {"agent": "developer", "brief": "foreign brief", "split": "train", "skills": ["page-design"]},
            {"agent": "designer", "brief": "owned brief", "split": "train", "skills": ["page-design"]},
        ]
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            foreign, owned = skill_rules.owned_briefs(rows, skills, self.repo / "briefs.jsonl")
        self.assertIn("developer/page-design [train]: 1, delegate to designer", stderr.getvalue())
        self.assertEqual(rows[0]["skills"], ["page-design"])
        self.assertEqual(foreign, {**rows[0], "skills": []})
        self.assertEqual(owned, rows[1])
        out = self.repo / "pairs.jsonl"
        counts = build_dataset.write_skill_brief_pairs(
            {"developer": [foreign], "designer": [owned]}, phrases, out,
        )
        self.assertEqual(counts, (1, {}))
        self.assertEqual(json.loads(out.read_text()), {
            "anchor": "owned brief", "positive": "design a landing page", "label": "page-design",
        })


if __name__ == "__main__":
    unittest.main()

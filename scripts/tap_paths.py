"""Where the tap keeps agents and skills.

Base agent:      agents/<ns>/default.toml  (tag `<ns>`)
Variant:         agents/<ns>/<variant>.toml  (tag `<ns>:<variant>`; private taps only)
Skill:           agents/<ns>/skills/<skill>/SKILL.md  (belongs to namespace <ns> by location)

Import from a script, or list from shell:
  python3 scripts/tap_paths.py agents <repo-root>   # one manifest path per line
  python3 scripts/tap_paths.py skills <repo-root>   # one skill directory per line
"""

import sys
from pathlib import Path

AGENT_MANIFEST = "default.toml"
SKILLS_DIR = "skills"


def agent_manifests(root):
    """Base agent file of every namespace directory under agents/ that has one, sorted."""
    return sorted(root.glob(f"agents/*/{AGENT_MANIFEST}"))


def skill_dirs(root):
    """Every namespace's skill directories, sorted."""
    return sorted(p for p in root.glob(f"agents/*/{SKILLS_DIR}/*") if p.is_dir())


def find_skill_dirs(root, name):
    """Skill directories called `name`; more than one is a lint error."""
    return [p for p in skill_dirs(root) if p.name == name]


def skill_owner(root, skill_dir):
    """Namespace that owns the skill, or None outside the owned layout."""
    try:
        parts = skill_dir.resolve().relative_to(root.resolve()).parts
    except ValueError:
        return None
    if len(parts) == 4 and parts[0] == "agents" and parts[2] == SKILLS_DIR:
        return parts[1]
    return None


if __name__ == "__main__":
    listing, repo_root = sys.argv[1], Path(sys.argv[2])
    paths = agent_manifests(repo_root) if listing == "agents" else skill_dirs(repo_root)
    for path in paths:
        print(path)

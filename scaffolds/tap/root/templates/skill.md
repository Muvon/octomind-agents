---
name: <skill-name>
title: "<Human-readable title, 5–60 characters>"
description: "<What this skill does and when it should activate.>"
license: MIT
compatibility: "<Required tools, operating systems, or network access.>"
# capabilities: core
# Location: agents/<ns>/skills/<name>/SKILL.md. Omit domains; the directory binds the skill.
# rules:
#   - file(Cargo.toml) content(<keyword>)
#   - content(<keyword>)
---

# <Skill Title>

## Overview

Describe the problem, when the skill applies, and the outcome it should produce.

## Mental model

State the principle that makes the instructions cohere. Omit this section for a
small, purely mechanical skill.

## Rules

- Give actionable instructions.
- Explain non-obvious constraints.
- Use a decision table when behavior changes by situation.

## Examples

Show at least one concrete bad-to-good transformation for non-trivial rules.

## Checklist

- [ ] The requested artifact or decision is complete.
- [ ] Every required validation was performed or marked unverified.
- [ ] The output follows the requested format.

## Composition / References

- Point to supporting material when needed. Describe the decision itself; Octomind matches skills to user intent, not to names listed in prompt prose.

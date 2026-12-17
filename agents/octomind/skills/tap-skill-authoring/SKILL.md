---
name: tap-skill-authoring
title: "Tap Skill Authoring"
description: "Create or edit AgentSkills-compliant SKILL.md packs: namespace ownership, frontmatter, activation rules, bundled resources and lint checks."
license: Apache-2.0
compatibility: "Requires: an Octomind tap checkout with scripts/lint-skills.sh."
rules:
  - match((?i)\b(create|write|add|author|review|edit|fix|improve)\b.{0,40}\b(tap|octomind|agent)\s+skills?\b)
  - match((?i)\b(create|write|add|author|review|edit|fix)\b.{0,40}\bSKILL\.md\b)
---

## Overview

A skill is a reusable instruction pack in a directory with a `SKILL.md`. A namespace is an agent directory `agents/<ns>/`. Every tap skill lives at `agents/<ns>/skills/<name>/SKILL.md`, bound to that namespace by location: the base agent `<ns>` and every variant `<ns>:<variant>` get it. When it activates (preloaded, auto-activated by its rules, or loaded with `skill(action="use")` or `/skill <name>`) its body is injected into the session's context. Skills don't define a role or model; they add focused knowledge to the agent they are bound to, and can bring the tools that knowledge needs. Each specialty is owned by the namespace that owns the work. A different namespace can manually load the instructions as `namespace/name`, without gaining its capabilities, resources, or validator. Delegate work that requires the specialist’s tools; do not copy its skill. A variant of the agent is warranted only when it needs its own system prompt and identity, capability set, model, or safety rules. Skills use bare names for workflows and `OCTOMIND_SKILLS`, scoped to the owner namespace. Every skill name still exists only once in this tap.

## Mental model

A skill is a checklist for a model that already knows the field. Every token ships on every activation, so the body carries decisions, conventions, and gates, not textbook background. The directory sets ownership; the frontmatter `rules:` decide when to auto-activate within that namespace.

## Rules

### Directory structure

```
agents/<ns>/skills/<skill-name>/
├── SKILL.md        # required
├── reference/      # long reference files, cited from the body and lint-checked
├── scripts/        # executables the skill tells the agent to run
├── assets/         # templates and resources
└── validate        # optional output validator (chmod +x)
```

On activation the runtime lists every file under `scripts/`, `references/`, and `assets/` with absolute paths. `reference/` (singular, the tap convention) is not listed, so cite those files from the body by path; `lint-skills.sh` fails if a cited `reference/<file>` does not exist. Keep references one level deep.

### Frontmatter

```markdown
---
name: skill-name
title: "Skill Title"
description: "What this skill does, in third person, and when to use it: the task verbs and nouns a request would contain. Between 120 and 155 characters."
license: Apache-2.0
compatibility: "Requires: tool1. macOS/Linux."
capabilities: versioning
rules:
  - content(rust)
  - file(Cargo.toml) match((?i)\b(compil\w+|panic\w*|\w+\.rs)\b)
---
```

| Field | Required | Rules |
|-------|----------|-------|
| `name` | yes | ≤64 chars, lowercase letters, digits, hyphens; no leading/trailing hyphen; equals the directory name |
| `title` | yes (tap lint) | 5–60 chars |
| `description` | yes | needed by the runtime; this registry's lint: 120–155 chars (`DESCRIPTION_TOO_SHORT`, `DESCRIPTION_TOO_LONG`), third person, what it does, when to use it, trigger terms |
| `rules` | for auto-activation | List of rule expressions, below |
| `capabilities` | optional | Capabilities enabled when the skill activates; each must exist under `capabilities/` (lint) |
| `compatibility` | optional | ≤500 chars, environment only (tools, OS, network) |
| `license`, `metadata`, `allowed-tools` | optional | `allowed-tools` is space-separated; missing tools are reported as an incompatibility |

The runtime skips skills without `name` or `description`. Tap skill ownership comes from the directory, not frontmatter. A tap skill without `rules:` cannot activate by a declarative match. Project and user skills outside taps use separate activation scoping.

### Auto-activation rules

Rules are evaluated on fresh user messages when `[skills] auto_activation` is on and the session is in the skill's owner namespace. Each `- ` item is an OR branch; several expressions on one line are ANDed.

| Expression | Matches when |
|------------|--------------|
| `file(<path or glob>)` | Path exists in the workdir, or the glob matches (`*.rs`, `src/**/*.go`) |
| `content(<word>)` | User message contains the word (whole word, case-insensitive) |
| `match(<regex>)` | User message matches the regex (nested parentheses are fine) |
| `grep(<pattern>[, <glob>])` | A gitignore-respecting workdir file contains the pattern; the glob filters by file name only (`*.toml`, not `src/**/*.rs`) |
| `env(<VAR>)` / `env(<VAR>=<value>)` | Variable set and non-empty / equals value |
| `bin(<command>)` | Command found on `PATH` |
| `workdir(<text>)` | Working-directory path contains the text (case-insensitive) |
| `session(<text>)` | Session name contains the text (case-insensitive). Default names are `YYMMDD-<dir>-HHMM-<id>`; `tap run` sessions are `tap-<agent name>-<hex>`, so a session check cannot tell specialties apart. Tap skills use message checks instead |
| `semantic(<phrase>[, <threshold>])` | Embedding cosine between the message and the phrase clears the threshold (default 0.68) |

Deterministic matches activate directly. Semantic-only candidates must also beat the runner-up by a 0.05 margin, so near-ties abstain. Changing `semantic(...)` phrases changes the tap embedding model's training data: rebuild and evaluate the routing model.

A skill loads only when the request shows the work. Every rule line carries at least one check on the message (`content`, `match` or `semantic`); `file`, `grep`, `bin`, `env` and `workdir` only narrow a line, because alone they fire in every session in a matching repo. Lint enforces this (`RULE_NO_INTENT`) and rejects unknown check types (`RULE_UNKNOWN_CHECK`), which the runtime would silently ignore. Single common words (`review`, `cost`, `pdf`, `node`) fire on passing mentions; use a phrase or a `match()` that needs the task verb. A message under 8 non-whitespace characters (`ok`, `fix bug`) never activates a skill, and text inside `<tag>…</tag>` blocks is ignored, so test with realistic requests.

### Validate script

`validate` in the skill directory runs at the end of each assistant turn while the skill is active, only when `[skills] auto_validation = true` (default `false`), and only for skills that come from a tap. Contract: argv[1] is `assistant`, the final assistant message arrives on stdin, cwd is the project workdir. A non-zero exit that prints something counts as a failure and the output (stderr, or stdout when stderr is empty) is fed back to the model; a silent `exit 1` gives no feedback. Retries per skill are capped by `[skills] max_retries`, timeout by `validation_timeout`. Make it executable.

### Body structure

Fixed section order: the opening and closing are read most carefully; the middle relies on headers.

```
## Overview              why and when (2–4 sentences)
## Mental model          governing principles
## Rules                 tables, bullets, decision guides
## Examples              bad → good pairs
## Checklist             verifiable gates before shipping
## Composition / References   sources and local resources, when needed
```

- Overview names the problem, trigger, and outcome.
- Rules: tables for decisions, bullets for sequences, prose only when the why is non-obvious.
- For a recurring judgment, name the decision, the evidence or constraint that decides it, and what would reverse it. Link a primary source to the rule it supports; separate evidence from local heuristics. Use code for decision-relevant arithmetic when useful, and ask only for missing facts that could change the call. Test a short request, a detached brief and a near negative; pair live examples that change one decisive fact. Keep the procedure here, not in the role or a mandatory answer template.
- Examples: two or three bad → good pairs with a one-line caption; more go to `reference/`.
- Checklist: verifiable items only.
- Describe the decision and deliverable, not which sibling skill to load. A prose mention is not an Octomind dependency. Keep literal names in actual commands, preload fields or examples about those identifiers.

### Length and markdown

- Aim under ~2000 words. `lint-skills.sh` warns above 3000 body words and fails above 4500.
- Move long tables, exhaustive option lists, and schema dumps to `reference/*.md`; SKILL.md stays the navigator.
- No `# H1` at the top of the body (`BODY_HAS_REDUNDANT_H1`; frontmatter `title` is the title), no bold, no italics, no `---` rules (`BODY_HAS_BOLD`, `BODY_HAS_BOLD_ITALIC`, `BODY_HAS_ITALIC`, `BODY_HAS_HR`). A `capabilities:` value without a `capabilities/<name>/` directory fails `CAPABILITY_UNKNOWN`, a cited `reference/<file>` that is missing fails `REFERENCE_MISSING`, and a name used twice in the tap fails `SKILL_NAME_DUPLICATE`. Tables and code fences stay.
- Describe the current method only.

### Tone

Use direct language for the action and its condition. Emphasis is not an activation rule.

- `CRITICAL: YOU MUST X` → `X.`
- Stacked `NEVER`/`ALWAYS` bullets → plain `Don't …` / `Do …`
- `MANDATORY:` headers → descriptive section names

Reserve all-caps for one or two genuine safety hard-stops.

### Runs nobody can answer

Octomind tells the model how to behave when nobody can answer: an `<autonomy>` section in piped, JSONL and workflow runs, a `<delegated_run>` section in `tap` children. A skill does not restate it, so it has no "brief marked autonomous or non-interactive: ask nothing, state assumptions" lines. When the procedure has its own default for that case, write it as one sentence starting "When the user cannot be asked, ", for example "When the user cannot be asked, assume PostgreSQL and say so."

### Actions, not tool names

Name the action, not the tool. Agent prompts, skills and workflow step prompts say what to do ("search memory for the site profile", "fetch the page", "hand the design to the `designer` agent", "start a read-only copy of yourself to review the result"). They never name an MCP tool, its call syntax or its parameters (`memory(action="store")`, `role: "x"`, `readonly: true`): one capability can be served by providers whose tools have different names, and each tool's own description already tells the model how to call it. Commands and library code that are the subject of the work (`git diff`, `npx playwright test`) are content, not tool names. The `octomind` agent's skills, which document Octomind itself, are exempt.

### Skills that carry a specialty

A specialty is a procedure for one kind of task in a field, bound to the field's agent.

- `rules:` are message-based: a `match()` on the verbs and nouns of the task, or a `semantic()` phrase, so the skill loads when the request shows the work.
- A workflow step that depends on the specialty preloads it with `skills = [...]`.
- `capabilities:` lists tools only this specialty needs; they load with the skill, so the agent's manifest does not declare them.
- The body holds the full procedure and the output contract: the steps, the decision rules, the shape and file path of the deliverable, and the checks before reporting done.
- Test the rules against intended prompts, close requests that should not load the skill, and a neutral prompt.

### Domain isolation

- Put each skill under the namespace that owns the deliverable; never set `domains:` in a tap skill. Capability `domains` is independent.
- `compatibility:` describes the environment, never pairings with agents.
- The body never names other agents; describe downstream work as owned by another field.

### Creation workflow

1. Identify the knowledge the model lacks: conventions, decision rules, gates.
2. Pick a specific name that is not in the tap yet (`rust-error-handling`, not `rust`).
3. Copy `templates/skill.md`, delete its `# <Skill Title>` line (the frontmatter `title` is the title), set `license: Apache-2.0`, write the frontmatter, then the body in canonical order.
4. Place the skill under the namespace that owns the work. Add `rules` only if it should auto-activate; test that the rules match the intended prompts and nothing broader.
5. Optionally add `validate`.
6. Run `bash scripts/lint-skills.sh <skill dir>`; test with `/skill <name>` in the owner’s session.

## Examples

### Example 1: minimal valid skill

```markdown
---
name: commit-conventions
title: "Commit Conventions"
description: "Commit message conventions and branch naming for the repository. Use when writing a commit message, naming a branch or preparing a pull request title."
license: Apache-2.0
---

## Overview
Encodes Conventional Commits and branch naming.

## Rules
- Prefix commits with `feat:`, `fix:`, `chore:`.
- Branch names: `feat/short-description`, `fix/short-description`.
```

### Example 2: auto-activation

```markdown
---
name: cargo-error-handling
title: "Cargo Error Handling"
description: "Rust idioms, error handling and async patterns for Cargo projects. Loads when a request is about Rust code, a compile error or a panic in a Rust repo."
rules:
  - match((?i)\b(compil\w+|panic\w*|\w+\.rs)\b) file(Cargo.toml)
  - grep(tokio, Cargo.toml) content(async)
  - semantic(write idiomatic rust code)
---
```

### Example 3: common mistakes

❌ `# Git Workflow` as the first body line — lint fails with `BODY_HAS_REDUNDANT_H1`.

❌ `grep(async_trait, src/**/*.rs)` — the glob is matched against file names only, so it never matches. Use `grep(async_trait, *.rs)`.

❌ `domains: developer devops` in a tap skill — move the skill under its owner namespace and remove the field.

❌ `- file(Cargo.toml)` on its own line — loads the skill for every request in a Rust repo; lint fails with `RULE_NO_INTENT`. Add a message check on the same line.

## Checklist

- [ ] Description in third person, says what and when, with concrete trigger terms?
- [ ] `name` equals the directory and exists once in the tap; description 120–155 chars; the tap skill lives under its owner namespace and has no `domains:` field; `capabilities` names existing capabilities?
- [ ] Rules match the intended prompts and nothing broader; every line has a message check; semantic phrases one idea each?
- [ ] Body in canonical order, no H1, bold, italics, or `---`; under ~2000 words?
- [ ] Instructions actionable and specific; examples for non-obvious rules?
- [ ] Tone calibrated: plain directives, all-caps only for real hard-stops?
- [ ] No restated run-mode rules; a procedure's own default for that case starts "When the user cannot be asked, "?
- [ ] Cited `reference/` files exist; `validate` executable if present?
- [ ] `bash scripts/lint-skills.sh <skill dir>` passes?

## Composition / References

- `templates/skill.md` — canonical skill template
- [AgentSkills specification](https://agentskills.io/specification)

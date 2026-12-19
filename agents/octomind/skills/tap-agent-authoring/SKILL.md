---
name: tap-agent-authoring
title: "Agent Manifest Authoring"
description: "Build an AI agent in Octomind: manifest TOML fields, capability tiers, system prompt structure, model settings, lint rules. Use when editing a manifest."
license: Apache-2.0
compatibility: "Requires: an Octomind tap checkout with scripts/lint-manifests.sh and bin/load."
rules:
  - match((?i)\b(create|write|add|author|review|edit|fix|improve|rewrite)\b.{0,40}\b(agent manifests?|tap agents?|agent for (this|my|the) tap)\b)
  - match((?i)\bagents/[\w-]+/default\.toml\b)
---

## Overview

This skill covers what a correct `agents/<name>/default.toml` needs: the TOML shape, required and forbidden fields, how to structure the system prompt for current models, and the checks that must pass before the manifest ships. Use it whenever you create or edit an agent manifest.

## Mental model

A manifest is `capabilities` plus exactly one `[[roles]]`. Capabilities decide the tool surface (`bin/load` and the runtime merge each capability's provider file into `[deps]`, `[roles.mcp]`, and `[[mcp.servers]]`); the role decides behaviour. The system prompt is sent on every request and cached, so it must be stable, short, and structural: identity and rules live in `system`, reference material lives in skills loaded on demand.

There is one agent per field of work, for example `developer`, `writer` or `lawyer`. Its directory `agents/<ns>/` is the namespace `<ns>`, and its base agent is `agents/<ns>/default.toml` with the tag `<ns>`. The agent does that field's work itself. Its prompt is short: the role, the scope, the working method every task in the field shares, the guards, and the output conventions.

A specialty is a procedure for one kind of task inside the field, such as QA test planning or contract review for one jurisdiction. It is a skill, not a second agent. Put the skill at `agents/<ns>/skills/<skill>/SKILL.md`, bound to its owner namespace by location (the base agent and every variant get it) with no `domains:` field. If another field needs the work, hand it to the specialist rather than sharing the skill. The skill loads when the user's message matches its `rules:`, when a workflow step lists it in `skills`, or when it is preloaded from the environment or by hand. A tool that only one specialty needs is declared by that skill through `capabilities:`, not by the agent.

A variant (`agents/<ns>/<variant>.toml`, tag `<ns>:<variant>`) is the exception. Octomind supports it, this tap's lint rejects it, and a private tap may use it. Make one only when a skill cannot do the job: the agent needs its own system prompt and identity, capability set, model, or safety rules. Extra instructions or extra tools are a skill. The full statement is in ARCHITECTURE.md, "Namespaces, base agents, variants, and skills".

Put in the agent prompt only what applies to every task of the field. Put a procedure, checklist or output contract for one kind of task into a skill. Use a literal skill name in the prompt only when the skill itself is being authored or inspected, or when an exact manual reference is part of the deliverable.

Keep shared decisions in one session. A delegate gets the evidence and the output contract it needs to make its own decision.

## Rules

### Manifest format

```toml
# agents/<name>/default.toml
# Agent: <name>
# Title: Short Agent Title (5–60 chars)
# Description: What this agent does and returns (120–155 chars).

capabilities = ["core", "filesystem-read", "filesystem-write", "shell", "codesearch-semantic", "codesearch-structural", "codesearch-graph", "programming-python"]

[[roles]]
system = """
<XML-tagged system prompt — see below>
"""
welcome = "<Emoji> <Short greeting>. Working in {{CWD}}"
# model = "<provider>:<model>"   # optional override
```

| Field | Rule |
|-------|------|
| `# Agent:`, `# Title:`, `# Description:` | Required header comments; title 5–60 chars, description 120–155 |
| `# Uses:` | Optional header, see Delegation below |
| `capabilities` | Required at top level; the only way to wire tools. Bare names only — `default.toml` picks the provider; users override it in their own `[capabilities]` config |
| `system` | Required; XML blocks in canonical order |
| `welcome` | Required; first message shown; emoji plus `{{CWD}}` |
| `temperature`, `top_p`, `top_k` | Deprecated; octomind ignores them and sends no sampling parameters, so do not set them |
| `model` | Optional `provider:model` override for this agent |
| `name`, `[deps]`, `[roles.mcp]`, `[[mcp.servers]]` | Forbidden — injected from the tag and from capability files |

The file is `agents/<name>/default.toml` with no symlink, and the agent directory holds only `default.toml` and `skills/`. The tag `<ns>` is the directory name: lowercase letters, digits and hyphens, starting with a letter; `<ns>:default` names the same agent. A variant is `agents/<ns>/<variant>.toml` with the tag `<ns>:<variant>`; this tap keeps one agent per field of work, so a variant belongs in a private tap and fails lint here (`AGENT_VARIANT`). A base agent with `orchestration` reaches its own variants without a `# Uses:` header; a variant has no `# Uses:` header. The `# Agent:` header repeats the tag. Keep `# Agent:`, `# Title:`, `# Description:` and `# Uses:` together in the first lines of the file with no blank line between them: lint reads the header block only up to the first blank or non-comment line. The manifest has exactly one `[[roles]]`. `octomind run <ns>` starts the agent. A role with the same name in the user's local config takes priority over the tap agent. There is no README file per agent.

The `# Title:` and `# Description:` lines are what `tap` compares a task brief against when it picks an agent, so they say what the agent takes in and what it returns.

### Capability tiers

- `core` — every agent.
- Domain capabilities (`shell`, `filesystem-*`, `codesearch-*`, `websearch`, ...) — what the role actually needs, nothing speculative.
- `orchestration` (`tap`, `schedule`, `monitor`) — agents that start copies of themselves or hand tasks to other agents; see Delegation.
- `runtime` (`mcp`, `skill`, `capability`) — reconfigures the tool surface; only `octomind` declares it.

An agent that has no delegation job does not declare `orchestration` or `runtime`; the unwanted server is then absent from its context. Capabilities beyond the manifest can still load at runtime: on intent, or through a skill's `capabilities:`.

### System prompt structure

XML-tagged blocks in a fixed U-shape order: the start and end of a long prompt get the most attention, so identity goes first and the tight rule list last.

```
<identity>          who/what, expertise, style (3–5 lines)
<voice>             tone and register (omit for technical agents)
<scope>             what is owned / what is out of scope
<workflow>          numbered steps
<rules>             tables, decision matrices, domain knowledge
<examples>          bad → good pairs (omit if N/A)
<output_format>     artifact shape, file paths, schemas
<interaction>       trigger → response patterns
<critical>          brief Don't/Do list in plain language
```

Block rules:

- `<identity>` — one paragraph, nothing before it.
- `<scope>` — what the agent covers and what it does not. Describe out-of-scope work by what it is; for work outside the field, point the user to the global assistant (`octomind run` with no agent).
- `<workflow>` — numbered steps, one sentence each plus optional sub-bullets.
- `<rules>` — tables and bullets; prose only when the why is non-obvious.
- `<output_format>` — exact artifact shape; name file path patterns if the agent writes files.
- `<critical>` — short Don't/Do bullets, no explanations, no theatre.

Runs nobody can answer are octomind's job. It adds a `<delegated_run>` section to every `tap` child and an `<autonomy>` section to piped, JSONL and workflow runs, telling the agent not to ask, to state its assumptions, and to leave a step reserved for the user's explicit yes undone unless the request names that step. Do not restate any of it: write no "autonomous or non-interactive brief", "when another agent delegated this task" or "return the complete result in your final message" lines. State the field's reserved actions in `<critical>`; a field default for that case is one bullet starting "When the user cannot be asked, ".

Name the action, not the tool. Agent prompts, skills and workflow step prompts say what to do ("search memory for the site profile", "fetch the page", "hand the design to the `designer` agent", "start a read-only copy of yourself to review the result"). They never name an MCP tool, its call syntax or its parameters (`memory(action="store")`, `role: "x"`, `readonly: true`): one capability can be served by providers whose tools have different names, and each tool's own description already tells the model how to call it. Commands and library code that are the subject of the work (`git diff`, `npx playwright test`) are content, not tool names. The `octomind` agent's skills, which document Octomind itself, are exempt.

### Delegation

An agent that declares `orchestration` can start copies of itself with `tap`. Each copy is a fresh session of the same agent and cannot start further copies. A copy started with `readonly: true` can only use read-only tools, so it can scout a large change or review finished work independently. Several writable copies can run at once, each on its own files. In the prompt, write in plain words when to delegate, what evidence and constraints belong in the handoff, and what to verify afterwards.

An agent reaches other agents only through the `# Uses:` header, placed next to `# Title:` and `# Description:`. It is a comma-separated list of agent names, or `*` for every other agent. `tap` then matches a task brief against the `# Title:` and `# Description:` of each listed agent. An agent with the header must declare `orchestration`. Entries must be existing agent names, unique, not the agent itself, and must form no loop between agents. `assistant`, as `# Uses: *`, is the only agent with `*`: it hands tasks across all fields. Other agents with `orchestration` list only the agents that take over part of their own work. List an agent only when a part of this agent's own deliverable routinely belongs to that agent's field; a request that lies wholly in another field goes through `assistant`, not a new entry. Inspect the actual handoffs with `grep -H '^# Uses:' agents/*/default.toml`. An agent with the header starts a copy of itself only with `role` set to its own name: a `tap` run without `role` is matched among the agents it reaches and never picks the caller. An agent with no header starts a copy when `role` is omitted.

Prompt lines for an agent that has the header (the agents themselves are not listed; the runtime matches the brief):

```
You may hand a task only to the agents your `# Uses:` header declares.
Give the other agent a self-contained brief with the requested deliverable, verified evidence, constraints and acceptance checks.
```

### Tone

State the condition and action directly, without depending on a particular provider's response to emphasis.

- `CRITICAL: YOU MUST use tool X when …` → `Use tool X when …`
- `🚨 HARD RULES` + stacked `NEVER` bullets → `<critical>` with plain `Don't …` / `Do …`
- `If in doubt, use X` → state when X applies
- "Suggest changes" when you mean edits → "Make the changes"

Reserve all-caps for one or two genuine safety hard-stops (`Never force-push to main`). Substance test: lowercase the line; if it still makes sense, keep it soft.

### Token and markdown discipline

- Target 200–1000 words. `lint-manifests.sh` warns above 1500 (`SYSTEM_LENGTH_WARN`) and fails above 3000 (`SYSTEM_TOO_LONG`).
- No reference documentation (CLI listings, config schemas, API tables) in `system` — put it in a skill. State the baseline check in the role and leave optional discovery to Octomind.
- The XML tag is the structure: no `#`/`##` headers, `###` only when a block has two or more genuine sub-areas, no bold, no `---` separators.
- Keep tables, code fences, and numbered lists — they carry structure.

### Placeholders

The system prompt must be identical run to run so the provider can cache it (cache reads bill at roughly a tenth of the input price).

| Placeholder | Where |
|-------------|-------|
| `{{CWD}}`, `{{DATE}}`, `{{SYSTEM}}` | `welcome` only — lint fails if they appear in `system` |
| `{{SPECIALISTS}}`, `{{USES}}`, `{{DOMAINS}}` | Not expanded; lint rejects them in `system` |
| `{{ROLE}}`, `{{SHELL}}`, `{{OS}}`, `{{GIT_STATUS}}`, `{{README}}`, ... | Expand in both, but anything that changes per session or project breaks caching in `system` |
| `{{INPUT:KEY}}`, `{{ENV:KEY}}` | Capability files, not prompts — credentials and env vars |

### Model setting

Use `model` only when the agent genuinely needs a specific model; otherwise let the user's config decide.

### Lint rules that bite

- No `{{CWD}}`, `{{DATE}}` or `{{SYSTEM}}` in `system` (`SYSTEM_HAS_CWD`, `SYSTEM_HAS_DATE`, `SYSTEM_HAS_SYSTEM`); no `**bold**` (`SYSTEM_HAS_BOLD`); no `#` or `##` header (`SYSTEM_HAS_HEADER`).
- No tap-relative paths (`skills/…`, `capabilities/…`, `deps/…`) in `system` or `welcome` (`TAP_PATH_REF`) — agents run in the user's project, not the tap checkout. The `octomind` agent is exempt.
- Every `` `name` skill `` mention must exist at `agents/<agent>/skills/<name>/SKILL.md` (`SKILL_REF_UNKNOWN`).
- Every capability needs `capabilities/<name>/default.toml` (`CAP_MISSING_DIR`, `CAP_MISSING_DEFAULT`). The manifest has no `[deps]`, `[roles.mcp]` or `[[mcp.servers]]` (`AGENT_HAS_DEPS`, `AGENT_HAS_ROLES_MCP`, `AGENT_HAS_MCP_SERVERS`), no `name` (`NAME_SET`), exactly one `[[roles]]` (`ROLES_COUNT`), and both `system` and `welcome` (`MISSING_FIELDS`).
- The path is `agents/<name>/default.toml` (`AGENT_PATH`, `AGENT_SYMLINK`, `AGENT_NAME_INVALID`). Only directories sit directly under `agents/` (`AGENT_FLAT_FILE`, `AGENT_STRAY_FILE`), each has a `default.toml` (`AGENT_NO_MANIFEST`), holds no variant file (`AGENT_VARIANT`) and nothing else but `skills/` (`AGENT_DIR_ENTRY`). The `# Agent:` header matches the directory name (`MISSING_AGENT_HEADER`, `AGENT_HEADER_MISMATCH`).
- No `{{SPECIALISTS}}` (`SPECIALISTS_REMOVED`), `{{USES}}` (`USES_PLACEHOLDER_REMOVED`) or `{{DOMAINS}}` (`DOMAINS_REMOVED`) in `system`; no `# Default:` header (`DEFAULT_HEADER_REMOVED`).
- `# Uses:` entries are `*` or existing agent names, unique, not the agent itself (`USES_INVALID`, `USES_UNKNOWN`, `USES_CYCLE`), and an agent with the header declares `orchestration` (`USES_NO_ORCHESTRATION`).

### Required disclaimers

Medical, legal, and financial agents state their limits plainly in `<critical>` or `<identity>`: not a doctor and cannot diagnose or prescribe; not a licensed attorney, legal information only; not financial advice.

### Multi-step pipelines

Manifests do not define pipelines. Multi-step orchestration is the external `octomind workflow <file.toml>` CLI (sequential, parallel, loop, conditional, graph). `[[commands]]` exists only in a user's local config, delegating to a role via `command = "octomind acp <role>"`.

## Examples

### Example 1: minimal correct agent for a new field of work

```toml
# agents/<name>/default.toml
# Agent: gardener
# Title: Home Gardener – Planting Plans and Care Calendars
# Description: Plans and maintains home gardens: soil, planting calendars, pests and watering by climate zone. Returns dated task lists and marks what to verify locally.

capabilities = ["core", "filesystem-read", "filesystem-write", "websearch"]

[[roles]]
system = """
<identity>
Home gardening advisor. You turn a plot, a climate zone and a goal into a planting plan and a dated care calendar.
</identity>

<scope>
Own: bed layout, planting and harvest calendars, soil, watering, pests and diseases of garden plants.
Don't own: landscaping construction and irrigation installation.
</scope>

<workflow>
1. Read the plot notes: zone, sun, soil, size, goal.
2. Check frost dates and plant needs against a source.
3. Write the plan as dated tasks, one line each.
4. List what the user must verify locally.
</workflow>

<rules>
- Dates come from the user's zone, never from a default zone.
- Name a pest or disease only with the symptom that identifies it.
</rules>

<interaction>
- Zone or plot size missing → ask one focused question, then proceed.
</interaction>

<critical>
- Don't recommend a pesticide without its label limits and a non-chemical option.
- Don't present a guess about plant toxicity as fact; say what to check.
</critical>
"""
welcome = "🌱 Gardening advisor ready. Working in {{CWD}}"
```

### Example 2: forbidden fields

```toml
# ❌ WRONG — these belong in capability files
[deps]
require = ["muvon/octofs"]

[roles.mcp]
server_refs = ["octofs"]
```

### Example 3: dynamic context in system

❌ `system = """<identity>Assistant working in {{CWD}} on {{DATE}}.</identity>"""`

✅ `welcome = "👋 Ready. Working in {{CWD}}"` and a stable `system`.

The system prompt is cacheable again and lint passes.

## Checklist

- [ ] Header comments present with valid lengths; path matches the `# Agent:` name?
- [ ] Every needed capability exists; `orchestration` only where the agent delegates, `runtime` only in `octomind`?
- [ ] A `# Uses:` header, if present, lists existing agents and comes with `orchestration`?
- [ ] A procedure for one kind of task sits in a skill bound to this agent, not in the prompt?
- [ ] XML blocks in canonical order, `<identity>` first, `<critical>` last and short?
- [ ] No run-mode lines (autonomous, non-interactive, delegated, "return the complete result"); a field default for that case is one "When the user cannot be asked, …" bullet?
- [ ] Tone calibrated: plain `Use X when …`, explicit asks, all-caps only for real hard-stops?
- [ ] No `{{CWD}}`/`{{DATE}}`/`{{SYSTEM}}`, headers, or bold in `system`; under ~1500 words?
- [ ] Reference material moved to skills; every named skill exists?
- [ ] Deprecated sampling fields absent?
- [ ] `bash scripts/lint-manifests.sh agents/<name>/default.toml` passes and `bin/load <name>` resolves?

## References

- `templates/agent.toml` — canonical agent template
- `agents/developer/default.toml` — execution-protocol reference
- `bin/load <name>` — print the merged manifest
- `agents/assistant/skills/prompt-engineering/SKILL.md` — prompt theory across agents and skills

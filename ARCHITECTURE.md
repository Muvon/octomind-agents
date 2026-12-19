# Octomind Tap — Architecture & Design Decisions

This document captures the canonical design of the tap registry. Read this before making any changes.

---

## Core Principle: Capability-Based Manifests

**Agents declare capabilities, not MCP servers. This is mandatory. There is no other way.**

Forbidden:
```toml
[roles.mcp]
server_refs = ["core", "octofs", "octocode"]
allowed_tools = ["core:*", "octofs:*", "octocode:*"]
```

Required:
```toml
capabilities = ["core", "filesystem-read", "filesystem-write", "shell", "codesearch-semantic", "codesearch-structural", "codesearch-graph"]
```

`bin/load <name>` resolves capabilities at runtime and injects the full `[roles.mcp]` block automatically. Never write `[roles.mcp]` by hand in any manifest.

---

## How Capabilities Work

A **capability** is something an agent can do, achievable by different tools (providers).
Agents declare capabilities; the runtime resolves providers and injects dependencies.

Each capability name maps to `capabilities/<name>/default.toml` (a symlink to the active provider).
Users can override providers via `[capabilities]` in their config (e.g. `websearch = "brave"`).

Use prefix naming to group related capabilities: `programming-python`, `programming-rust`, etc.

```
agents/developer/default.toml
  └── capabilities = ["core", "filesystem-read", "filesystem-write", "shell", "codesearch-semantic", "codesearch-structural", "codesearch-graph", "programming-rust"]
           │
           ▼
  bin/load developer
           │
           ├── capabilities/core/default.toml              (built-in)
           ├── capabilities/filesystem/default.toml        → octofs.toml
           ├── capabilities/codesearch/default.toml        → octocode.toml
           └── capabilities/programming-rust/default.toml  → cargo.toml
           │
           ▼
  Merged manifest with [deps], [roles.mcp], [[mcp.servers]] injected
```

Each `capabilities/<name>/default.toml` is either:
- A **real file** (built-ins: `core`, `orchestration`) — no symlink needed
- A **symlink** pointing to the active provider (e.g. `default.toml → duckduckgo.toml`)

Symlinks are managed by `scripts/setup-symlinks.sh` which **always force-creates** them (`ln -sf`).

---

## Available Capabilities

| Capability     | Providers              | What it provides                                      |
|----------------|------------------------|-------------------------------------------------------|
| `core`         | default (built-in)     | `recall` (folded-context recall; offered while `[compression.attention]` or its governance is enabled, and governance is on by default); planning is not a tool: a plugin sets the plan — every agent declares it |
| `orchestration`| default (built-in)     | `tap` (run copies, delegate to other agents, create session variants, or persist them with explicit user approval) + `schedule` (defer/recur loops) + `monitor` — **deliberate grant** |
| `runtime`      | octomind (built-in)    | `mcp` · `skill` · `capability` — runtime tool-surface config (**high-trust**; only `octomind` declares it) |
| `filesystem-read`  | octofs                 | read files, list directories, search file contents (read-only) |
| `filesystem-write` | octofs                 | create, edit and delete files; several changes to one file in one call; copy line ranges |
| `shell`            | octofs                 | run shell commands                        |
| `codesearch-semantic`   | octocode               | `semantic_search` (natural-language code search) |
| `codesearch-structural` | octofs (also octocode) | file outlines, AST pattern search, symbol definitions and references (structural code search) |
| `codesearch-graph`      | octofs (also octocode) | a symbol's callers, callees, imports and type hierarchies (code relationship search) |
| `memory-read` / `memory-write` | besydr (also octobrain) | `memory` (octobrain: `remember` / `memorize`, `forget`) |
| `webfetch`     | besydr (also octobrain, fetch) | `fetch` — read URLs and local documents       |
| `board`        | besydr                 | `board` — shared boards of tasks, notes and questions for work in progress; every agent of the project sees the same entries |
| `websearch`    | duckduckgo (also brave, deepseek, exa, tavily) | `search` — web search                     |
| `versioning`   | git (default: octofs shell; alternate: `git.toml` MCP git server) | git operations                                        |
| `programming-python`  | uv               | Python runtime (uv, uvx)                              |
| `programming-rust`    | cargo            | Rust toolchain (cargo, rustc, clippy, rustfmt)        |
| `programming-nodejs`  | node             | Node.js runtime (node, npm, npx)                      |
| `docker`              | docker           | Docker CLI (docker, docker-compose)                   |
| `kubernetes`          | kubernetes       | Kubernetes CLI (kubectl, helm)                        |
| `svelte`              | svelte           | Svelte/SvelteKit documentation MCP server             |
| `medical-reference`   | medical          | medical references (PubMed, FDA, WHO, RxNorm)         |
| `producthunt-research` / `uneed-research` / `devhunt-research` | official hosted MCPs | Public launch listings, competitors and channel evidence; the launch workflow preloads the research skill |
| `publish-producthunt` | Product Hunt | Account draft edits and approved submission; separate from launch research and never preloaded by the launch workflow |
| `market-data`         | yfinance         | financial data (Yahoo Finance)                        |

---

## Capability Access Tiers (least privilege)

Capabilities are grouped by **who needs the tool**. Each tier is its own built-in server with its own code module, so capability ⟷ server ⟷ module map 1:1 — `core` (`recall`), `orchestration` (`tap`, `schedule`, `monitor`), `runtime` (the tool-surface controls). An agent only gets the tiers its role declares.

| Tier | Capability | Tools | Who declares it |
|------|-----------|-------|-----------------|
| self-management | `core` | `recall` (offered while compression attention or its governance is enabled; `code`, `search_tools` and `context` appear only under runtime conditions; a plugin sets the plan) | **every** agent |
| do the work | domain caps | `shell`, `filesystem-*`, `websearch`, `codesearch-*`, `legal-*`, … | per agent |
| **orchestration** | `orchestration` | `tap`, `schedule`, `monitor` | agents that start copies of themselves; agents with a `# Uses:` header, which also hand tasks to other agents |
| runtime config | `runtime` | `mcp`, `skill`, `capability` | **high-trust only**; `octomind` |

**The rule — orchestration is for agents that intend to delegate.** An agent declares `core` + the tools its field needs. It declares `orchestration` only to start copies of itself (to scout or review read-only, or to split independent parts) or, with a `# Uses:` header, to hand tasks to other agents. Consult-style agents (a question in, an answer out) work in one session and do not declare it. `runtime` is declared only by `octomind`. This is enforced **structurally** — an undeclared tool is physically absent from the agent's context, not merely discouraged in the prompt. `tap`, `schedule` and `monitor` live on a separate built-in **`orchestration` server**, so an agent that declares `core` + `orchestration` resolves to `core:*` (`recall`) + `orchestration:*` (`tap`, `schedule`, `monitor`), while an agent that declares only `core` resolves to `core:*` (`recall`) alone — the orchestration server never enters its tool surface.

Agents that carry `orchestration` are listed by `grep -l orchestration agents/*/default.toml`. `grep '^# Uses' agents/*/default.toml` lists the agents that carry a `# Uses:` header (see [Agents, Skills, and Delegation](#agents-skills-and-delegation)).

> `orchestration` (and `runtime`) may still **auto-activate** on intent — e.g. a request that clearly needs delegation or a recurring loop — via `capabilities/orchestration/config.toml` triggers. Auto-activation is request-driven and temporary; it never becomes part of an agent's standing grant.

---

## Agents, Skills, and Delegation

The tap has one agent per field of work, plus two special ones. A field agent does that field's work itself: `developer`, `writer`, `lawyer`, `doctor`, `producer`, and so on. `assistant` is the global assistant that hands tasks across fields. `plain` is a baseline with a one-line system prompt and no persona, used for prompt testing. Each agent has a namespace, the directory `agents/<ns>/`, which holds the agent's base manifest `default.toml` and its skills under `skills/`. The base agent has the tag `<ns>`; `<ns>:default` names the same agent, and `<ns>` is its canonical form. An agent's prompt is short: role, scope, the common working method, guards and output conventions. [Namespaces, base agents, variants, and skills](#namespaces-base-agents-variants-and-skills) defines the terms and says when work becomes a skill and when it becomes a variant.

| Command | Runs |
|---------|------|
| `octomind run` | the config `default`, which is `assistant` |
| `octomind run developer` | the `developer` agent |
| `octomind run <name> --readonly` | that agent in a read-only session (see below) |

A role in the user's local Octomind config with the same name as a tap agent takes priority over the tap agent. `octomind run <ns>:<variant>` starts a variant in a tap that has one.

```mermaid
flowchart TD
    user([You])
    global["assistant"]
    dev["developer"]
    doc["doctor"]
    copies["copies of developer<br/>scout, review, parallel parts"]
    skills["skills<br/>qa-test-planning, spec-authoring, ..."]

    user -->|octomind run| global
    user -->|octomind run developer| dev
    user -->|octomind run doctor| doc
    global -->|hands a task to the agent that fits| dev
    global -->|hands a task to the agent that fits| doc
    dev -->|starts copies of itself| copies
    dev -.->|loads when the request matches| skills
```

### Skills carry the specialties

Each specialty procedure (QA test planning, contract review for one jurisdiction, lifecycle email) is a skill of one [namespace](#namespaces-base-agents-variants-and-skills). Its location under the namespace binds it; tap skill frontmatter has no `domains:` field. The separate `domains` gate in capability configuration is unchanged. A skill is addressed by its bare name, which is unique in this tap. Within the owner namespace, a skill loads in four ways:

- automatically, when the user's message matches its `rules:`;
- from a workflow step that lists it in `skills = [...]`;
- from the environment: `OCTOMIND_SKILLS=a,b octomind run <name>`;
- by hand: `/skill <name>`.

A skill can bring tools with it: `capabilities:` in its frontmatter loads them on activation. A tool that only one specialty needs is declared by that skill, not by the agent.

For example, `designer` owns `design-apple-apps` for native interaction design; `developer` owns `programming-ios`, `programming-osx` and `programming-swift` for implementation. Both base agents already have `webfetch` for primary sources. Only the engineering skills request the Swift toolchain; it does not supply a full Xcode installation, Apple SDKs or a simulator. For independent design review, check the caller’s `# Uses:` header and delegate to the design specialist where permitted; do not create a second Apple agent or import its skills.

`session(<word>)` rule checks exist in Octomind, but a tap-run session is named `tap-<agent name>-<hex>`, so they cannot tell specialties apart. Tap skills use message checks.

### Delegation

An agent that declares the `orchestration` capability can delegate with the `tap` tool.

- Copies. The agent can start copies of itself: `role` set to its own tag. An agent with a `# Uses:` header starts a copy only with `role` set to its own tag: a `tap` run without `role` is matched among the agents it reaches and never picks the caller. An agent with no header starts a copy when `role` is omitted. A base agent that declares `orchestration` also reaches its own variants without a header. Each copy is a fresh session of the same agent. `readonly: true` starts a read-only copy that scouts before a large change or reviews finished work independently. Several writable copies can run at once for independent parts, each on its own files. A copy cannot start further copies.
- Session variants. Create a session variant with `tap(action="create", name=slug, description=description, system=system, tools=tools)`. Use a variant slug for `name`, list exact tool names (no wildcards) in `tools`, and pass `model` only to override the model. Run it with `tap(action="run", role=returned_tag, prompt=task)`. Only after the user explicitly approves saving that variant, call `tap(action="persist", role=returned_tag)`.
- Other agents. The `# Uses:` header is a header comment next to `# Title:` and `# Description:`: `# Uses: <entry>[, <entry>…]`. The header exists only on a base agent; a variant has none. An entry is `<ns>`, `<ns>:<variant>` or `*` for every other agent. The header sets which other agents this agent's `tap` runs can be matched to. An agent with the header declares `orchestration`. `assistant` is the only agent with `# Uses: *`: it is the main entry point and hands tasks across all fields. Every other agent with the header lists only the agents that take over a part of its own work: an entry needs a part of this agent's deliverable that routinely belongs to that agent's field, and a request that lies wholly in another field goes through `assistant` instead. An agent with orchestration and no header starts copies of itself. Hand-offs must not form a cycle (`USES_CYCLE`). Inspect the current graph with `grep -H '^# Uses:' agents/*/default.toml`.
- Matching. `tap` matches a task to an agent by comparing the brief with each reachable agent's `# Title:` and `# Description:`, so those headers must say the kind of work and the deliverable in the words a task brief would use.
- What the delegate is told. Octomind adds a `<delegated_run>` section to every `tap` child: nobody can answer it mid-run, so it does not ask, takes the most reasonable reading, states its assumptions, leaves a step reserved for the user's explicit yes undone unless the brief names that step, and leads its final message with the outcome. Piped, JSONL and workflow runs get the same no-ask rules in `<autonomy>`. The brief carries the task, evidence, constraints and acceptance checks. Neither the brief nor the agent prompt repeats these rules; see "Runs nobody can answer are octomind's job" in `AGENTS.md`.

```toml
# agents/assistant/default.toml
# Uses: *
```

The delegation tool describes matching, invocation, continuation, and asynchronous delivery in its tool definition. Use an agent's prompt for routing boundaries, work worth delegating, what the brief must carry, and how to verify the result. A 2026 MCP study found that compact tool descriptions can retain behavioral reliability in its evaluation. Evaluate the complete prompt and tool together on Octomind tasks. [MCP tool-description study](https://arxiv.org/abs/2602.14878v3) · [Joint tool and prompt optimization](https://arxiv.org/abs/2604.19821)

`{{CWD}}` and `{{DATE}}` change every session, which is why they stay banned from `system`.

### Read-only runs

`octomind run <name> --readonly` (also `octomind acp <name> --readonly`, and `readonly: true` on a `tap` run) starts a session in which only tools whose MCP `readOnlyHint` annotation is true are offered and executed. A tool with no hint counts as mutable. Shell runners declare `readOnlyHint: false`, so a read-only session has no shell. A read-only session cannot delegate.

### Namespaces, base agents, variants, and skills

These words mean the same thing in every document of this tap.

- A namespace is the directory `agents/<ns>/`. Its name is lowercase letters, digits and hyphens.
- The base agent of a namespace is `agents/<ns>/default.toml`, tag `<ns>`.
- A variant is `agents/<ns>/<variant>.toml`, tag `<ns>:<variant>`.
- An owned skill is `agents/<ns>/skills/<skill>/SKILL.md`. One namespace uses it, and the base agent and every variant of that namespace get it.

How the tap is built:

1. An agent covers a whole field of work and does the work itself. Its tag is `<ns>` and its file is `agents/<ns>/default.toml`.
2. A specialty inside a field (a procedure, a format, a jurisdiction, a platform) is a skill of that namespace. For work belonging to another field, delegate to its specialist through `tap(action="run")` where authorized, or run that agent directly. Skills are the default: this tap has 34 base agents and no variants.
3. A variant is the exception. Octomind supports variants. This tap's lint rejects them (`AGENT_VARIANT`); a private tap may use them.
4. A base agent that declares `orchestration` reaches the variants of its own namespace without a header. The `# Uses:` header exists only on a base agent. In this tap `assistant` hands tasks across all fields; other agents with the header list only the agents that take over part of their own work.

Skill or variant. Make a variant only when a skill cannot do the job, that is, when the agent needs one of these:

- its own system prompt and identity;
- its own capability set: fewer or different tools than the base agent, such as a reviewer with no shell;
- its own model;
- its own safety rules.

When the work needs only extra instructions, or extra tools on top of the base agent, write a skill: a skill brings tools with `capabilities:` in its frontmatter. When the work is a new field with its own deliverables and approval boundary, add a new base agent, which is a new namespace.

Keep work that depends on the same evidence in one session. Give a delegate the relevant source, constraints, authority, and acceptance checks. Split work at an independently verifiable boundary or an independent review.

### Built-in tap setting

In the Octomind config, the `[registry]` section names the built-in tap and the revision to serve: `tap = "muvon/tap"` is the built-in tap (always loaded last, after taps the user added) and `ref` names the branch, tag or commit of it to serve. Taps added with `octomind tap <user/repo>` follow their default branch.

### Model per agent

In the user's Octomind config, `[taps]` sets the model for one agent:

```toml
[taps]
"developer" = "openai:gpt-4o"
```

### Lint rules for agents

| Code | Fails when |
|------|------------|
| `AGENT_PATH` | the manifest is not at `agents/<name>/default.toml` |
| `AGENT_FLAT_FILE` | a `<name>.toml` file sits directly under `agents/`; the manifest belongs at `agents/<name>/default.toml` |
| `AGENT_STRAY_FILE` | a file that is not a `.toml` manifest sits directly under `agents/`; only agent directories belong there |
| `AGENT_NO_MANIFEST` | an agent directory has no `default.toml` |
| `AGENT_VARIANT` | an agent directory holds a variant file `<variant>.toml`; this tap keeps one agent per field of work, and a variant belongs in a private tap |
| `AGENT_DIR_ENTRY` | an agent directory holds something besides `default.toml` and `skills/`, or `skills` is not a directory |
| `AGENT_SYMLINK` | an agent file or directory is a symlink |
| `AGENT_NAME_INVALID` | the directory name does not start with a lowercase letter or is not lowercase letters, digits and hyphens |
| `MISSING_AGENT_HEADER` | the `# Agent: <name>` header is missing |
| `AGENT_HEADER_MISMATCH` | the `# Agent:` header differs from the directory name |
| `DEFAULT_HEADER_REMOVED` | a manifest carries a `# Default:` header comment |
| `SPECIALISTS_REMOVED` | `{{SPECIALISTS}}` appears in `system` |
| `USES_PLACEHOLDER_REMOVED` | `{{USES}}` appears in `system` |
| `DOMAINS_REMOVED` | `{{DOMAINS}}` appears in `system` |
| `USES_INVALID` | a `# Uses:` entry is empty, malformed, repeated, or the agent itself |
| `USES_UNKNOWN` | a `# Uses:` entry has no `agents/<name>/default.toml` |
| `SKILL_REF_UNKNOWN` | a prompt names a skill that has no `SKILL.md` under `agents/<namespace>/skills/<name>/` |
| `USES_CYCLE` | agents use each other in a loop; the message shows the loop |
| `USES_NO_ORCHESTRATION` | an agent with a `# Uses:` header does not declare `orchestration` |

`lint-skills` rejects tap skills outside a namespace directory (`SKILL_PATH`), a `domains:` field in tap skill frontmatter (`OWNED_SKILL_HAS_DOMAINS`), and duplicate skill names (`SKILL_NAME_DUPLICATE`). `lint-workflows` fails with `ROLE_FORMAT` when a step `role` is not a base agent name (this tap has no variants), and with `ROLE_NOT_FOUND` when it names no agent. It fails with `SKILL_NOT_FOUND` when a step preloads a skill that has no `SKILL.md`, and with `SKILL_OWNER_MISMATCH` when the step's role is not in the owner's namespace. `lint-workflows` also fails with `READONLY_INVALID` when a step sets `readonly` to anything but `true` or `false`; `readonly = true` starts that step's agent with `--readonly`.

---

## Capability File Format

```toml
# capabilities/<name>/<provider>.toml
# Capability: <name>
# Provider: <provider-name>
# Title: <Short Capability Title (5–60 chars)>
# Description: <What this capability provides (20–160 chars; 120–155 for the default provider)>

[deps]
require = ["muvon/octocode"]

[roles.mcp]
server_refs = ["octocode"]
allowed_tools = ["octocode:*"]

# Optional: [[mcp.servers]] if the provider needs a custom MCP server
[[mcp.servers]]
name = "octocode"
type = "stdio"
command = "octocode"
args = ["mcp"]
```

---

## Manifest Rules (non-negotiable)

1. **`capabilities = [...]` is mandatory** — every manifest must have it at the top level.
2. **Never write `[roles.mcp]`** in an agent — injected by `bin/load` from capabilities.
3. **Never write `[deps]`** in an agent — deps belong in capability files only.
4. **Never write `[[mcp.servers]]`** in an agent — MCP servers belong in capability files.
5. **Never set `name`** in `[[roles]]` — injected from the tag at runtime.
6. **One `[[roles]]` per file** — no multi-role manifests.
7. **File path is `agents/<name>/default.toml`** — no symlinks, no other files directly under `agents/`, and nothing in the agent directory but `default.toml` and `skills/`; the `# Agent:` header equals the directory name.
8. **A `# Uses:` header needs `orchestration`** — an agent that lists other agents declares the capability that lets it delegate.

---

## Switching a Capability Provider

```bash
# Switch websearch from DuckDuckGo to Brave
ln -sf brave.toml capabilities/websearch/default.toml

# Reset all defaults
bash scripts/setup-symlinks.sh
```

`setup-symlinks.sh` behavior:
- Always **force-creates** symlinks (`ln -sf`) — never skips
- Reports `MISSING` + exits 1 if a provider `.toml` file doesn't exist
- Reports `WARN` for capability dirs with no mapping declared in the script

---

## Adding a New Capability

1. Create `capabilities/<name>/<provider>.toml` with `[deps]`, `[roles.mcp]`, optional `[[mcp.servers]]`
2. Add a `link "<name>" "<provider>.toml"` line to `scripts/setup-symlinks.sh`
3. Run `bash scripts/setup-symlinks.sh` to create the default symlink
4. Use `"<name>"` in any agent

To add an alternative provider to an existing capability:
1. Create `capabilities/<name>/<new-provider>.toml`
2. Users select it with `[capabilities] <name> = "<new-provider>"` in their Octomind config; manifests never name a provider

---

## bin/load

`bin/load <name>` (Python 3, no external deps):

1. Reads `agents/<ns>/default.toml` for the tag `<ns>` (or `<ns>:default`), or `agents/<ns>/<variant>.toml` for `<ns>:<variant>`
2. Extracts `capabilities = [...]`
3. For each capability, loads `capabilities/<name>/default.toml` (users switch providers in their own `[capabilities]` config, which `bin/load` does not read)
4. Merges: `[deps].require`, `server_refs`, `allowed_tools`, `[[mcp.servers]]` (deduplicated by name)
5. Strips `capabilities =` line from agent file
6. Injects merged `[roles.mcp]` (creates section if absent)
7. Outputs final TOML to stdout

---

## Skills

Skills are reusable instruction packs stored in the tap. They follow the [AgentSkills specification](https://agentskills.io/specification).

### Directory layout

```
agents/<ns>/skills/<skill-name>/      # owned skill: rule activation and preloads scoped to this namespace
  SKILL.md        # Required: YAML frontmatter + instruction body
  validate        # Optional: executable script — validates LLM output quality
  scripts/        # Optional: executable scripts the skill references
  references/     # Optional: supplementary docs (REFERENCE.md, etc.)
  assets/         # Optional: templates, config files, resources
```

Put a new skill under the namespace that owns the deliverable. Other namespaces can manually load its instructions by `namespace/name`, without its capabilities, resources, or validator. Work that requires the owner’s tools is still delegated to that specialist; do not copy the skill or preload it across namespaces.

### SKILL.md frontmatter

| Field | Required | Constraints |
|-------|----------|-------------|
| `name` | ✅ | Max 64 chars. Lowercase letters, numbers, hyphens. No leading/trailing hyphen. Must match directory name. |
| `title` | ✅ | 5–60 chars. Short human-readable label for the skill. |
| `description` | ✅ | 120–155 chars. What the skill does and when to use it. |
| `capabilities` | optional | Capabilities to auto-load when skill activates. Space-delimited or array: `versioning memory-read` or `["versioning", "memory-read"]`. Names must match `capabilities/<name>/` directories. |
| `rules` | optional | Auto-activation rules — list of expressions evaluated against the project and conversation. See [Auto-activation rules](#auto-activation-rules). |
| `license` | optional | License name or path to bundled license file. |
| `compatibility` | optional | Max 500 chars. Environment requirements (tools, OS, network). |
| `metadata` | optional | Arbitrary key-value mapping (author, version, tags). |
| `allowed-tools` | optional | Space-delimited pre-approved tools (experimental). |

### Activation: four methods

**Environment variable** — preload skills at session start:
```bash
OCTOMIND_SKILLS=programming-rust,spec-authoring octomind run developer
```
Comma-delimited skill names. Activated permanently, no rules evaluated.

**Workflow step** — a step lists the skills it depends on with `skills = ["spec-authoring"]`; they load when the step starts.

**Auto-activation** — on conversation events, Octomind evaluates the current namespace’s tap skills that have `rules:` and activates matching skills. Already-active skills (including env-loaded) are skipped.

**Manual activation** — the AI calls the `skill` MCP tool or user runs `/skill` command:

- `skill(action="use", name="<name>")` — inject skill into context
- `skill(action="forget", name="<name>")` — remove skill
- `skill(action="list")` — discover available skills
- `/skill <name>` — load the skill, or remove it when it is active
- `/skill`, `/skill <page>`, `/skill <glob>` — list skills, by page or filtered by a pattern

### Auto-activation rules

The `rules:` frontmatter field declares a list of expressions that determine when a skill should auto-activate. Rules are evaluated against the project working directory and the current conversation.

#### Logic: OR between items, AND within a single item

Each list item (`- ...`) is an **OR branch** — if any item matches, the skill activates.
Multiple expressions on the **same line** (space-separated) act as **AND** — all must match.

```yaml
rules:
  - content(rust)                 # OR: activates if user message contains "rust"
  - content(cargo)                # OR: activates if user message contains "cargo"
  - file(Cargo.toml) content(async)  # OR: activates if BOTH conditions are true
```

#### Rule expressions

| Expression | Matches when |
|------------|-------------|
| `file(<glob>)` | A file matching the glob pattern exists in the working directory. Supports `*` and `**`. Examples: `file(Cargo.toml)`, `file(*.rs)`, `file(src/**/*.go)` |
| `content(<word>)` | The user's message contains the word as a whole-word match (word-boundary aware, case-insensitive). Example: `content(rust)` matches "Rust" but not "rusty" |
| `match(<pattern>)` | The user's message matches the regular expression pattern. Example: `match(fix.*bug)` |
| `grep(<pattern>, <glob>)` | A file matching the glob contains a line matching the pattern. Example: `grep(tokio, Cargo.toml)`, `grep(use async_trait, src/**/*.rs)` |
| `env(<VAR>)` | The environment variable `VAR` is set (non-empty). Example: `env(CI)` |
| `env(<VAR>=<value>)` | The environment variable `VAR` equals `value`. Example: `env(NODE_ENV=production)` |
| `bin(<command>)` | The command is available in `$PATH`. Use to detect installed runtimes or tools. Example: `bin(cargo)`, `bin(docker)`, `bin(kubectl)` |
| `workdir(<pattern>)` | The current working directory path contains the pattern (substring match). Example: `workdir(projects/backend)`, `workdir(monorepo)` |
| `session(<word>)` | The current session name contains the word (case-insensitive substring). Default names are `YYMMDD-<dir>-HHMM-<id>`; sessions started by `tap run` are `tap-<agent name>-<hex>`, so the check cannot tell specialties of one agent apart. Tap skills use message checks. |

#### Full example

```yaml
rules:
  - content(rust) file(Cargo.toml)          # user mentions "rust" AND the project has a Cargo.toml
  - content(rust) content(async)            # user mentions both "rust" AND "async"
  - content(async) grep(tokio, Cargo.toml)  # user mentions "async" AND the project uses tokio
  - match(rewrite.*in rust)                 # user asks to rewrite something in Rust
  - content(compile) bin(cargo)             # user mentions "compile" AND cargo is installed
  - content(rustup) env(RUSTUP_HOME)        # user mentions "rustup" AND rustup is configured
  - content(backend) workdir(rust-projects) # user mentions "backend" AND the path contains "rust-projects"
```

Skills without `rules:` cannot activate by a declarative match.

### validate script

An executable file named `validate` in the skill directory, next to `SKILL.md`. Checks LLM output quality deterministically.

- `argv[1]` = event type: `user` | `assistant` | `turn`
- `stdin` = event content (user message, assistant response, or turn summary with tool names)
- **exit 0** = output is valid
- **exit non-zero** = invalid. stderr (or stdout if stderr empty) is captured and fed back to the LLM as an error message for correction.

### Capabilities auto-loading

When a skill declares `capabilities: versioning memory-read`, activating the skill resolves each capability from tap files (`capabilities/<name>/<provider>.toml`) and automatically loads the backing MCP servers.

### Agent binding

A tap skill belongs to the namespace whose directory holds it. Omit `domains:` in tap skills. For example, a skill in `agents/developer/skills/` is available to `developer` and its variants, not to other namespaces. The legacy top-level tap `skills/` directory is not discovered by Octomind, and the tap lints reject it. This migration does not change local `.agents/skills/`, Agent Plugin skills, Skills over MCP, or the capability `domains` gate.

### Validation

```bash
# Lint all skills
bash scripts/lint-skills.sh

# Lint specific skills, by directory
bash scripts/lint-skills.sh agents/developer/skills/spec-authoring
```

The lint script validates:
- Valid YAML frontmatter (delimited by `---`)
- Required fields: `name`, `title`, `description`
- `name` format and length constraints
- `name` matches directory name and exists once in the tap
- every skill is under its owner namespace and has no `domains:` field
- `title` length (5–60 chars)
- `description` length (120–155 chars) and `compatibility` length limits
- Non-empty body after frontmatter
- Every `reference/<file>` cited in the body exists
- `validate` script is executable if it exists

### Skill vs Agent

Skills and agents serve different purposes:

| | Skill | Agent |
|---|---|---|
| **File** | `agents/<agent>/skills/<name>/SKILL.md` | `agents/<name>/default.toml` |
| **Activation** | Manual via `skill` tool, or auto via `rules:` frontmatter field | `octomind run <name>` |
| **What it provides** | Domain knowledge + capabilities + validation | Full role: model, tools, system prompt |
| **Composable** | Yes — multiple skills per session | No — one role per session |
| **Tool access** | Can request capabilities when activated | Declares baseline capabilities. The runtime can activate additional capabilities on intent. |

The agent column means a base agent. A variant of a namespace is the exception that [Namespaces, base agents, variants, and skills](#namespaces-base-agents-variants-and-skills) describes.

### Choosing a role, skill, or workflow

Keep a role focused on a recognizable deliverable, its authority to act, and its baseline capabilities. Put reusable procedures, decision rules, examples, and output constraints in focused skills. Use a workflow to bind the input, skills, output, and checks for a repeatable job. Declare the required skills in the workflow step's `skills` field so activation has an explicit input.

Describe the work in the role prompt. Octomind takes a tap skill’s namespace from `agents/<ns>/skills/`. Its `rules:` match requests within that scope. Keep the role's essential output and permission checks in the prompt so a direct run remains useful when discovery abstains or is disabled. Mention an exact skill name in the prompt when the skill itself is the subject of the work or when an exact manual reference is part of the role's contract. Keep workflow skill dependencies in `skills`. In step prompts and skill bodies, state the choice, evidence or output required instead of listing which skills to use. Retain literal identifiers in executable examples, resource paths and operator instructions that need them.

Before adding an agent, compare its authority, deliverables, callers, and behavior when no skill activates with those of an existing agent plus a skill. Name workflow roles and routing declarations by agent name. Check near-miss and unrelated inputs alongside intended activations. SkillRet finds that retrieval completeness drops as the number of required skills rises on its benchmark. Keep activation narrow and measure each required procedure's availability on representative tap tasks. [SkillRet, §5.3](https://arxiv.org/html/2605.05726v3#S5.SS3)

SkillsBench measures curated access and reports a mean gain of 16.6 percentage points across 87 tasks and 18 model–harness configurations. SkillRouter shows that name and description alone can omit routing information on its large-catalog retrieval benchmark. SkillBuffBench v2 separates automatic selection from curated access and presents the evaluation protocol. Measure discovery separately on tap workloads, including short direct requests, detached briefs, unrelated near-matches, and workflows with explicit preloads. [SkillsBench v4](https://arxiv.org/html/2602.12670v4) · [SkillRouter](https://arxiv.org/html/2603.22455) · [SkillBuffBench v2](https://arxiv.org/html/2611.22017v2)

The `promote` workflow shows the pattern: its `brief` step runs the `writer` agent with the `source-to-draft` skill, and its `draft` step runs the same agent with the `content-social` skill, so one agent covers both specialties.

Keep decisions that depend on the same evidence in one session. The `document` workflow derives one verified change list and uses it for the README, changelog, and release notes. Reserve separate sessions for independently verifiable work or an independent review with a concrete acceptance check. Give each delegate the relevant source evidence, shared decisions, and output contract, plus an authorized way to resolve missing inputs. Preserve valid early exits.

Use capability declarations for the tools a role needs to deliver its baseline job. As task-specific tooling becomes available, attach optional MCP access through capability-backed skills or explicit step capabilities. Keep the capability scope tied to the task and surface unavailable required tools before making decisions that depend on them.

Measure changes to an agent or skill on paired tasks with the model and inputs held fixed. Compare output correctness, missing or fabricated fields, tokens, wall time, and tool availability. Include failed and incomplete runs in the denominator. Measure explicit skill preload separately from automatic activation so discovery misses are visible.

Controlled enterprise SOP experiments show sensitivity to missing decision context, output contracts, and tool access, with substantial coordination costs. SkillsBench reports that results vary by task and that focused guidance outperformed comprehensive documentation in its observed length buckets. These results motivate the design and its evaluation on tap workloads. [Enterprise SOP study, §4](https://arxiv.org/html/2611.12953v1#S4) · [SkillsBench, Appendix F](https://arxiv.org/html/2602.12670v4#A6) · [Agent Systems Scaling](https://arxiv.org/abs/2512.08296)

### Agent Binding (skills do not reach across agents)

A tap skill belongs to the namespace that holds it and stays inside that field. Concretely:

- **Give the skill to the namespace that owns the deliverable.** If another field needs that deliverable, hand off the task, not the instructions. In workflows, put the work in a step whose `role` belongs to the owner namespace.
- **`compatibility:` describes environment only.** Tools, OS, network requirements. Not "Pairs with X agent" — pairing is the delegating agent's responsibility.
- **The body does not name other agents.** If the work needs to continue elsewhere, describe it as a downstream concern owned by another field — without pinning a specific agent.

The reason: a skill that names downstream agents bakes routing decisions into instruction content, and those names go stale when composition changes. Keeping skills free of agent names lets the agent layer compose them freely without rewriting skill bodies. This is the same separation as capabilities — agents declare *what they need*, capabilities provide *how it's delivered*; skills encode *what to know inside one field*, and the agent decides *which skills to load*.

---

## CI / Validation

```bash
# Lint all manifests (TOML validity, required fields, title/description, no name= set)
bash scripts/lint-manifests.sh

# Lint all capabilities (TOML validity, title/description, MCP server description)
bash scripts/lint-capabilities.sh

# Lint all skills (frontmatter validity, required fields incl. title)
bash scripts/lint-skills.sh

# Validate capability resolution for all agents
bash scripts/validate-capabilities.sh

# Lint all dep scripts (headers + companion docs)
bash scripts/lint-deps.sh

# All five run in .github/workflows/lint.yml on every push/PR
```

The lint script skips the `server_refs` cross-check for capability-driven agents (those with `capabilities =` at top level), since MCP wiring is resolved at runtime.

---

## User-Tap Scaffold (`scaffolds/tap/`)

`octomind tap init <owner/name>` bootstraps a new user tap from `scaffolds/tap/`
in this repository (read from the installed default tap on the user's machine).
`scaffold.toml` is the render contract; everything under `root/` is copied after
`__TOKEN__` substitution in paths and contents, then validated with the
generated repo's own `scripts/check.sh`, git-initialized, and registered as a
local tap. See `scaffolds/tap/README.md` for the token table and renderer rules.

To avoid drift, shared files exist once: the repository's `templates/*` and
`deps/lib/platform.sh` are relative symlinks into `scaffolds/tap/root/`. The
renderer reads through symlinks, so generated taps always receive real files.

---

## Metadata Comments

All agents and capabilities require `# Title:` and `# Description:` comment lines:

| Entity | Field | Constraints |
|--------|-------|-------------|
| Agent | `# Title:` | 5–60 chars. Short human-readable label. |
| Agent | `# Description:` | 120–155 chars. What the agent does. |
| Capability | `# Title:` | 5–60 chars. Short capability label. |
| Capability | `# Description:` | 20–160 chars; 120–155 for the default provider. What the capability provides. |

---

## Canonical Manifest Template

```toml
# agents/<name>/default.toml
# Agent: <name>
# Title: Short Agent Title
# Description: What this agent does, in 120–155 characters.

capabilities = ["core", "filesystem-read", "filesystem-write", "shell", "programming-python"]   # REQUIRED

[[roles]]
system = """
<identity>
You are a <persona> assistant.
</identity>
"""
welcome = """🔧 <Short greeting>.
<system>
Working dir: {{CWD}}
Current date: {{DATE}}
</system>"""   # {{CWD}}/{{DATE}} only here — in `system` they break prompt caching

# Optional: model override
# model = "<provider>:<model>"
```

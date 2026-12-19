---
name: octomind-cli
title: "Octomind CLI & Session Commands"
description: "Octomind CLI reference: run, server, acp, config, tap, workflow commands, flags, slash commands, API-key env vars. Use to find what a flag or command does."
license: Apache-2.0
compatibility: "Requires: octomind binary on PATH. macOS/Linux/Windows."
rules:
  - match((?i)\boctomind (run|server|acp|login|config|configure|tap|untap|vars|send|workflow|completion)\b)
  - match((?i)\b(install|installing|uninstall|update|upgrade)\b.{0,40}\boctomind\b)
  - match((?i)\boctomind\b.{0,40}\b(install|installation|installer)\b)
  - match((?i)\bslash command\b)
  - match((?i)/(done|list|model|effort|mcp|skill|loglevel|status|reply|rename|usage|workflow)\b)
  - semantic(which octomind command or flag do I use)
metadata:
  version: "1.1"
  tags: "octomind cli session-commands environment"
---

## Overview

This skill covers how to drive Octomind from the outside: the subcommands and flags of the `octomind` binary, the slash commands inside a running session, and the environment variables that select providers and redirect state.

Answer from this reference rather than guessing flag names. When a user reports behaviour that contradicts it, check `octomind --version` and `octomind <command> --help` first — they are the ground truth.

## Mental model

Three surfaces, three lifetimes:

- CLI flags — per invocation, never persisted (`--model`, `--schema`, `--sandbox`, and the global `-c KEY=VALUE`, repeatable, which overrides a key that already exists in the loaded config by dotted path (an unknown path fails with `Unknown config override path`); it is rejected with `config` and `configure`).
- Slash commands — per session; `/model` and `/effort` save to the session file, `/loglevel` is runtime-only.
- Config and environment — durable across sessions.

A change belongs on the narrowest surface that survives long enough. Never edit config for a one-off run.

## Rules

### Subcommands

Bare `octomind` behaves like `octomind run` with the default role.

Install: `curl -fsSL https://octomind.run/install.sh | bash` on Linux and on macOS with Apple Silicon (`OCTOMIND_INSTALL_DIR` sets the folder, default `~/.local/bin`; `OCTOMIND_VERSION` pins a release), or `irm https://raw.githubusercontent.com/muvon/octomind/master/install.ps1 | iex` in Windows PowerShell. Intel Macs are not supported. Then run `octomind login` or `octomind configure`.

| Command | Purpose |
|---------|---------|
| `run [TAG]` | Interactive or non-interactive session — the main command |
| `server [TAG]` | WebSocket server for remote sessions (`--host` default `127.0.0.1`, `--port`/`-p` default `8080`, `--sandbox`, repeatable `--allow-origin`) |
| `acp [TAG]` | Agent Client Protocol agent over stdio for editors (`-n`, `-r`, `--resume-recent`, `-m`, `--sandbox`) |
| `login [chatgpt]` | Sign in to an Octomind account (stores the hub key as `OCTOHUB_API_KEY`; `--force` signs in again, `--no-browser` prints the URL); `login chatgpt` lets `chatgpt:<model>` run on a ChatGPT plan |
| `configure` | Interactive setup: pick the Octomind hub or your own provider key, then the main and compression models. Needs a terminal; keys go to the user-scope `.env`, never `config.toml`. Starts by itself on the first interactive launch when no config exists |
| `config` | Create, validate, display, or upgrade configuration |
| `tap [TAP] [PATH]` | Add a tap (`user/repo` clones `github.com/user/octomind-repo`; with PATH it links a local directory); bare lists taps |
| `tap init <user/repo>` | Scaffold a new tap from the default tap's scaffold, validate it, git-init it, register it (`--agent <name>` sets the starter agent's name, `--dir`) |
| `untap <TAP>` | Remove a tap |
| `vars` | Placeholder variables and resolved values (`-p/--preview`, `-e/--expand`) |
| `send --name <NAME> [MESSAGE]` | Inject a message into a running named session; message from stdin when omitted |
| `workflow [NAME\|FILE]` | Run a multi-step workflow; bare lists tap workflows (`--dry-run`, `--format jsonl`) |
| `completion <SHELL>` | bash, zsh, fish, elvish, or powershell completions |

Hidden helpers: `octomind complete run` prints every runnable tag (tap agents plus config roles), `octomind complete workflow` every tap workflow name — handy for scripting and discovery.

### TAG resolution

`run`, `server`, and `acp` take an optional TAG: a plain role name matched against `[[roles]]` in config, or a tap agent tag resolved through installed taps, which is `<ns>` for the base agent `agents/<ns>/default.toml`, such as `developer`, or `<ns>:<variant>` for a variant `agents/<ns>/<variant>.toml`; `<ns>:default` names the same agent as `<ns>`. A name is looked up as a local role first; if no role has that name, it starts the tap agent of that name. Omitted, the TAG uses `default` from config (`assistant` out of the box) — except when resuming, where the session's own role is restored. Model priority, highest first: `--model`, the role's model, a `[taps]` entry for that tag, then the main `[model]` profile.

### `octomind run` flags

| Flag | Effect |
|------|--------|
| `--name` / `-n` | Named session: created if new, resumed if it exists |
| `--resume` / `-r [SESSION]` | Resume by name; bare `--resume` opens the interactive picker (error when non-interactive) |
| `--resume-recent` | Resume the most recent session for this directory |
| `--format` | `plain` or `jsonl`; setting it makes the run non-interactive |
| `--model` / `-m` | Override model, `provider:model` |
| `--daemon` | Keep the session alive for messages delivered with `octomind send` |
| `--sandbox` | Restrict filesystem writes to the working directory |
| `--hook` | Activate a `[[hooks]]` webhook by name; repeatable |
| `--schema` | JSON Schema file constraining the final reply |
| `--readonly` | Offer and execute only tools whose MCP `readOnlyHint` is true (a tool with no hint counts as mutable); the session has no shell, cannot delegate, and refuses `/run` and `/workflow`. Also available on `octomind acp` |

Interactivity: with `--format` unset and stdin a TTY, the session is interactive, with or without `--daemon`. Otherwise input is read from stdin, and empty stdin is an error. `--daemon --format jsonl` on a terminal starts with empty input and waits for `octomind send`; without a terminal, pipe a first message. A run that reaches a spending threshold exits `75` with the session saved; resume it with `--resume`.

`--schema` constrains the final reply for the session's lifetime; tool calls still flow underneath. Models without structured-output support fail fast. It is not persisted — pass it again on resume.

### `octomind config` flags

Mutating (saved to the config file): `--model`, `--log-level none|info|debug`, `--mcp-providers` (replaces the whole server list), `--mcp-server name,url=X|command=Y,args=Z`, `--system` (`default` resets; it writes a legacy root field no session reads, so edit `[[roles]].system` instead), `--markdown-enable`, `--markdown-theme`.

Inspect or maintain, each alone (clap rejects it with any other flag): `--show`, `--validate`, `--list-themes`, `--upgrade`.

`--api-key` parses but is always rejected at runtime — keys live in the environment, never in config. Bare `octomind config` creates a default config only when none exists.

### Session slash commands

| Group | Commands |
|-------|----------|
| Session | `/help`, `/exit` (`/quit`), `/clear`, `/list [PAGE]`, `/new [TITLE]`, `/rename [TITLE]` |
| Output | `/copy [last\|assistant\|user\|all]`, `/reply [N\|words]` (quote an earlier reply into the prompt) |
| Monitoring | `/info`, `/status [agents [id]\|monitors\|jobs]`, `/report [day\|week\|month] [here]`, `/usage`, `/share`, `/analyze` |
| Runtime switches | `/model [MODEL]`, `/role [ROLE]`, `/effort [none\|low\|medium\|high\|xhigh\|max]`, `/loglevel [none\|info\|debug]` |
| Context | `/context [all\|assistant\|user\|tool\|large]`, `/done [INSTRUCTIONS]` |
| Media | `/image [PATH]`, `/video [PATH]` |
| Tools | `/mcp [list\|info\|full\|health\|dump\|validate]`, `/skill [NAME\|PAGE\|PATTERN]` |
| Config-driven | `/run [COMMAND]`, `/prompt [NAME]` |
| State | `/plan`, `/schedule [list\|add\|edit\|remove]`, `/learning [list\|show\|delete\|clear\|evolution]`, `/workflow [NAME [INPUT]]` |
| Account | `/login` |

Behaviour worth knowing:

- `/model` and `/effort` save to the session file, not global config. `/loglevel` is runtime-only.
- `/role` accepts a config role name or a tap agent tag, with the same local-role-first rule as TAG.
- `/done` force-compresses context, bypassing threshold and cost guards; with the Besydr plugin connected, Besydr then extracts lessons in the background.
- `/mcp` is read-only. Runtime server management is the `mcp` tool of the `runtime` server.
- `/plan` only displays the plan a plugin set; with no plugin there is no plan, and nothing in the session can edit it.
- `/learning` is registered by the Besydr plugin; without the plugin the command does not exist.
- `/workflow` lists tap workflows, `/workflow <name>` shows the definition, `/workflow <name> <input>` runs it (blocking).
- `/share` uploads the session and prints a URL. `/analyze` uploads nothing — it serves a token-gated local bridge for the web viewer.
- `/?` is an alias of `/help`, as `/quit` is of `/exit`.

### Provider environment variables

Most providers read `<PREFIX>_API_KEY` for their model prefix — `groq:` reads `GROQ_API_KEY`, `openrouter:` reads `OPENROUTER_API_KEY`. It is a per-provider contract, not a universal rule. Exceptions worth knowing: `google-vertex:` uses `GOOGLE_VERTEX_CREDENTIAL_FILE` (or `GOOGLE_APPLICATION_CREDENTIALS`) plus optional `GOOGLE_VERTEX_PROJECT_ID`/`GOOGLE_VERTEX_LOCATION`; `amazon:` uses `AWS_BEARER_TOKEN_BEDROCK` (a Bedrock API key, not SigV4 keys) plus `AWS_BEDROCK_REGION`; `cloudflare:` needs `CLOUDFLARE_API_KEY` and `CLOUDFLARE_ACCOUNT_ID`; `moonshot:`/`kimi:` share `MOONSHOT_API_KEY`; `opencode-zen:`/`opencode-go:` share `OPENCODE_API_KEY`; `octohub:` reads `OCTOHUB_API_KEY`, which `octomind login` writes.

Many providers accept a `<PREFIX>_API_URL` endpoint override; `local:` with `LOCAL_API_URL` targets any self-hosted OpenAI-compatible server. The `cli:BACKEND/MODEL` meta-provider runs an installed coding CLI and needs no key.

### Octomind environment variables

| Variable | Effect |
|----------|--------|
| `OCTOMIND_DATA_DIR` | Redirect durable state: config, sessions, logs, cache, taps, saved inputs, plugin installs |
| `OCTOMIND_CONFIG_PATH` | Primary config file; its parent becomes the config dir for multi-file merge |
| `OCTOMIND_SKILLS` | Comma-separated exact skill names preloaded at session start |
| `OCTOMIND_CAPABILITIES` | Comma-separated capabilities force-enabled at start; domain and env gates still apply |
| `OCTOMIND_TELEMETRY` | `0`/`false`/`off`/`no` disables telemetry for the run |
| `DO_NOT_TRACK` | Cross-tool opt-out, honoured before `OCTOMIND_TELEMETRY` and config |
| `OCTOMIND_SHARE_URL` | Web viewer base for `/share` and `/analyze` |
| `OCTOMIND_SERVER_TOKEN` | Shared secret every `octomind server` WebSocket handshake must send as `Authorization: Bearer <token>`; unset means no authentication |
| `RUST_LOG` | Tracing filter; in CLI mode it enables the stderr subscriber |

### .env precedence

Two files load, later winning: user-scope `<config_dir>/.env`, then project-local `./.env`. Both override the system environment.

## Examples

### Example 1: one-off model change

❌ Bad:
```bash
octomind config --model openai:gpt-5   # rewrites global config for one task
```

✅ Good:
```bash
octomind run developer -m openai:gpt-5
```

What changed: the narrowest surface that survives long enough — a flag, not a persisted setting.

### Example 2: non-interactive with structured output

```bash
echo "List the top 3 TODOs" | octomind run developer \
  --format jsonl --schema todos.schema.json
```

Piped stdin already forces non-interactive mode; `--format jsonl` makes the stream machine-readable.

### Example 3: daemon plus webhook

```bash
echo "Watch for build events" | octomind run --name ci-watcher --daemon --format jsonl --hook github-push
echo "status?" | octomind send --name ci-watcher
```

A headless daemon needs `--format jsonl`, a `--name`, and a first message on stdin when there is no terminal.

## Checklist

- [ ] Flag or slash command named exactly as `--help` and the tables above show?
- [ ] One-off change expressed as a CLI flag rather than a config edit?
- [ ] Headless `--daemon` paired with `--format jsonl` and a `--name`?
- [ ] API key set via environment or `.env`, never suggested for config.toml?
- [ ] Provider variable is the exact name that provider reads, including the documented exceptions?
- [ ] Session-scoped answers use slash commands; persistent changes use the corresponding config field?

## Composition / References

- Octomind docs: `doc/reference/01-cli-reference.md`, `doc/reference/02-session-commands.md`, `doc/reference/04-environment-variables.md`; the same pages are served at https://octomind.run/docs/.

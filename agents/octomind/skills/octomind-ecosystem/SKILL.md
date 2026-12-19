---
name: octomind-ecosystem
title: "Octomind Ecosystem: MCP Servers, Tools, Install"
description: "What each public Octomind part is: octofs, octocode and octobrain MCP servers, octohub, octoweb, Action, install channels, Cloud, and how they connect."
license: Apache-2.0
compatibility: "Environment-independent reference. Verify versions with each program's --version."
rules:
  - match((?i)\b(what is|install|brew|cargo|docker|mcp server|how does)\b.{0,60}\b(octofs|octocode|octobrain)\b)
  - content(octohub)
  - content(octolib)
  - content(octoweb)
  - content(octobench)
  - match((?i)octocode\.nvim)
  - match((?i)\boctomind[ -](cloud|action)\b)
  - match((?i)\b(claude code|codex)\b.*\boctomind\b.*\bplugin\b)
  - match((?i)\boctomind\b.*\bplugin\b.*\b(claude code|codex)\b)
  - match((?i)\b(brew|homebrew|scoop|cargo install|docker|ghcr)\b.*\boctomind\b)
  - match((?i)\boctomind\b.*\b(brew|homebrew|scoop|cargo install|docker|ghcr|install script)\b)
  - match((?i)\bmuvon/tap\b)
  - match((?i)octomind\.run)
---

## Overview

Octomind is one program, `octomind`. Around it sit separate programs, libraries, install channels and a hosted product, all from the same publisher. This skill answers what each public part is, how to get it, how it connects to Octomind (capability in the tap, MCP server command, config key, environment variable) and where its documentation is.

Versions change often. Never quote one from memory: run `<tool> --version` or read the project's releases page. The same applies to plans and prices: send the user to https://octomind.run.

Distinguish installing Besydr from configuring its behavior inside a session.

## Mental model

Octomind does not contain its tools. It starts MCP servers as separate processes, and a tap capability names which server and which of its tools an agent gets. The chain is: agent manifest lists capability names, the capability's `default.toml` points to a provider file, the provider file holds the `[[mcp.servers]]` command, and a dependency script under `deps/muvon/` installs the program on first use.

Parts fall into five groups:

- Tools Octomind starts as MCP servers: octofs, octocode, octobrain, octoweb, and the Besydr plugin's own `besydr mcp`.
- The model layer: octolib (library) and octohub (gateway).
- A companion program: Besydr.
- Ways to run or reach Octomind: GitHub Action, Claude Code and Codex plugin, Neovim plugin, install channels, container images.
- The registry, the website and the hosted product.

## Rules

### Parts at a glance

| Part | What it is | Wired to Octomind by |
|------|------------|----------------------|
| octofs | MCP server for files, shell, SSH and code outline/symbol search | Capabilities `filesystem-read`, `filesystem-write`, `shell`, `versioning`, `codesearch-structural`, `codesearch-graph` (default provider `octofs.toml`) |
| octocode | Code search CLI and MCP server: semantic, structural, graph | Capability `codesearch-semantic` (default `octocode.toml`); also an alternate provider for `codesearch-structural` and `codesearch-graph` |
| octobrain | Memory and knowledge MCP server | Alternate provider (`octobrain.toml`) for the capabilities `memory-read`, `memory-write`, `knowledge`, `webfetch`. Their default provider is `besydr.toml`: `besydr mcp`, with the tools `memory` and `fetch`; the `board` capability has only this provider and uses the tool `board` |
| octohub | LLM gateway with one OpenAI-style API | Provider prefix `octohub:`, default model `octohub:auto`, `OCTOHUB_API_KEY`, `OCTOHUB_API_URL` |
| octolib | Rust library for AI providers | Inside Octomind's provider layer; used as a crate |
| Besydr | Program that runs beside a coding agent | `plugins` entry named `besydr` in `config.toml` |
| octoweb | macOS browser with an Octomind sidebar and an MCP server | Optional provider `octoweb.toml` of capability `browser` |
| octomind-action | GitHub Actions that run Octomind | `uses: muvon/octomind-action@v2` |
| octomind-plugin | Claude Code and Codex plugin about Octomind | Plugin marketplace `muvon/octomind-plugin` |
| octocode.nvim | Neovim search UI over octocode | Needs the `octocode` binary |
| octobench | Benchmark framework | Compares Octomind with other agents |

### octofs and octocode are separate programs

Both are standalone programs that Octomind starts as MCP servers. Neither is part of the Octomind binary, and Octomind's own docs say filesystem tools come from external servers such as octofs. Each capability provider file defines the server in an `[[mcp.servers]]` block with `type = "stdio"`. Octomind's own built-in servers are `core`, `orchestration` and `runtime`, plus the auto-found `local` tools.

octofs:
- Install with `cargo install octofs`, `brew install muvon/tap/octofs`, Scoop, or the releases page. It runs as `octofs mcp` over stdio, or Streamable HTTP (a non-loopback bind needs a bearer token).
- Tools: `view` (read, list, search, outline with `flags: "s"`, syntax-tree search with `ast: true`), `text_edit`, `batch_edit`, `shell`, `symbol` (definition, references, callers, callees, supertypes, subtypes, imports, imported_by, path).
- Remote files work over SSH/SFTP with the user's OpenSSH config; `shell` always runs locally.
- Docs: the repository README and its `doc/` folder (tools, code exploration, remote).

octocode:
- Install with `curl -fsSL https://raw.githubusercontent.com/Muvon/octocode/master/install.sh | sh`, `brew install muvon/tap/octocode`, or `cargo install octocode`.
- Run `octocode index` then `octocode search "query"` in a project; semantic search needs the index, structural search and the graph read current source. Default embeddings are local and need no API key.
- MCP server: `octocode mcp --path=.`. Tools: `semantic_search`, `structural_search`, `view_signatures`, `graphrag`, and `lsp_*` when a language server is set up.
- `codesearch-structural` and `codesearch-graph` use octofs by default. `[capabilities] codesearch-structural = "octocode"` in `config.toml` switches one to octocode.
- Docs: the repository README and `doc/` (commands, configuration, MCP integration, LSP integration).

### octobrain

- Gives agents memory across sessions and a knowledge base. CLI groups: `memory`, `knowledge`, `box`, `mcp`.
- Install with `cargo install octobrain`, `brew install muvon/tap/octobrain` (the README notes macOS builds are Apple Silicon only), or `docker pull ghcr.io/muvon/octobrain:latest`.
- MCP server: `octobrain mcp`. Tools: `memorize`, `remember`, `forget`, `knowledge` (commands `search`, `store`, `delete`, `read`, `match`, `sync`).
- Capability split with the `octobrain.toml` provider, chosen with `[capabilities] <name> = "octobrain"`: `memory-read` gives `remember`; `memory-write` gives `memorize` and `forget`; `knowledge` gives the `knowledge` tool for project docs; `webfetch` uses the same tool to fetch URLs and files. The default provider of these four is Besydr, with one `memory` tool and one `fetch` tool. The `board` capability (shared boards of tasks, notes and questions for work in progress) is also Besydr, with one `board` tool.
- Knowledge boxes are git-backed Markdown under `<repo>/.box/` plus subscribed remote boxes (`octobrain box import <git-url>`, `box sync`). Memories are scoped by the project's normalized Git remote URL. Data lives under `~/.local/share/octobrain/` (Windows `%APPDATA%\octobrain\`).

### octohub and octolib

- octohub is an LLM gateway: one OpenAI-style API in front of many providers, with per-client keys, request logging and usage statistics. It can be self-hosted from release binaries, `brew install muvon/tap/octohub` or Scoop, configured with an `octohub.toml`.
- Octomind's default model is `octohub:auto`. `octomind login` or the hub choice in `octomind configure` stores `OCTOHUB_API_KEY` in `<data-dir>/config/.env`. For another deployment set `OCTOHUB_API_URL` and `OCTOHUB_API_KEY`, then `octomind run -m octohub:auto`. Octomind sends an `X-Model-Purpose` header so a gateway can route `auto` per purpose.
- The hosted gateway is `https://hub.octomind.run/v1`, with a hub key that is separate from the Cloud developer key.
- octolib is the Rust library under the provider layer: one `provider:model` string, many providers, built-in price tables so responses carry cost, tool calling, structured output, embeddings, reranking and media. Use it with `cargo add octolib`; docs are on docs.rs. Users meet it only through Octomind's provider list.

### Besydr

- A program that runs beside a coding agent. It is proprietary software (terms at besydr.com/terms), free with Octomind.
- Octomind lists it as a plugin in a new config and downloads it on first use. Elsewhere install with `curl -fsSL https://cdn.besydr.com/install.sh | sh` (Windows: `irm https://cdn.besydr.com/install.ps1 | iex`), then `besydr install claude` (or `codex`, `opencode`, `pi`) and `besydr configure`.
- It also works with Claude Code, Codex, OpenCode and pi, with features that differ by client. With those clients it needs a licence after a trial period; see https://besydr.com/pricing. Windows supports Octomind only.

### octoweb

- A macOS-only browser (Apple Silicon) built on WebKit and Rust, keyboard-first, with an AI sidebar. Install with `brew install --cask muvon/tap/octoweb` or the notarized DMG from octoweb.xyz/download.
- It starts its own local `octomind server` and ships its own tap with the `octoweb` agent and its variants.
- It exposes an MCP server at `http://localhost:3434/mcp`. In this tap that is the optional provider `octoweb.toml` of the `browser` capability; the default provider is Playwright.

### Running Octomind from elsewhere

- GitHub Action: `muvon/octomind-action@v2` runs `octomind run`; `muvon/octomind-action/workflow@v2` runs `octomind workflow`. Key inputs: `prompt`, `role`, `model`, `tap`, `config`, `sandbox`, `max_cost`, `comment`, `workflow_file`, `input`. The provider key goes in the step `env`. `max_cost` is a stop threshold, not a hard billing cap.
- Claude Code and Codex plugin: `/plugin marketplace add muvon/octomind-plugin` then `/plugin install octomind@octomind`; in Codex `codex plugin marketplace add muvon/octomind-plugin` then `codex plugin add octomind@octomind`. It adds three skills: `octomind:cli`, `octomind:customize`, `octomind:cloud`. It is not an Octomind Agent Plugin and not the Besydr plugin.
- Neovim: octocode.nvim (`Muvon/octocode.nvim` in lazy.nvim or packer). It needs the `octocode` binary on PATH, starts `octocode watch`, and opens with `:Octocode`.
- Editors: `octomind acp` serves editors over ACP; `octomind server` serves WebSocket clients.
- octobench: Apache-2.0 benchmark framework (cases from merged pull requests, a judge, one provider per tool). It is marked work in progress; the Octomind README links its published results.

### Install channels and taps

- Octomind: `curl -fsSL https://octomind.run/install.sh | bash` (Linux, and macOS on Apple Silicon; `OCTOMIND_INSTALL_DIR` or `--install-dir` changes the folder); Windows `irm https://raw.githubusercontent.com/muvon/octomind/master/install.ps1 | iex`; `brew install muvon/tap/octomind` (Apple Silicon); Scoop; `cargo install octomind`; `docker run --rm ghcr.io/muvon/octomind --help`.
- Homebrew tap: `brew tap muvon/tap` adds formulae for octomind, octocode, octobrain, octofs, octohub and the cask octoweb.
- Scoop bucket (Windows): `scoop bucket add muvon https://github.com/Muvon/scoop-bucket`, then `scoop install muvon/<app>`.
- Containers: the READMEs of octomind and octobrain name `ghcr.io/muvon/octomind` and `ghcr.io/muvon/octobrain`. Do not name other image names or tags.
- Two different things are called `muvon/tap`. The Homebrew tap `muvon/tap` (repository homebrew-tap) installs programs with `brew`. The registry tap `muvon/tap` (repository octomind-tap) is Octomind's built-in agent registry, named by `[registry] tap` in `config.toml`, listed by `octomind tap`. They share nothing but the name.
- The registry holds agents, capabilities, skills, dependency scripts and workflows.

### Octomind Cloud and the site

- https://octomind.run is the project site: open-source docs at https://octomind.run/docs/.
- Octomind Cloud (https://octomind.run/cloud, panel https://octomind.run/app) runs the same engine on managed machines. A user creates octos, each an agent for one workstream with its own workspace, sessions and routines, and talks to them in the panel. Routines run on a schedule, by webhook or by hand. A machine is suspended when idle (octo state `asleep`).
- One account covers the hub and the cloud, and `octomind login` signs in to it. Current plans and limits are on https://octomind.run/pricing; do not quote them.
- Developer API: base `https://api.octomind.run/api/v1`, a bearer key starting `om_` created at https://octomind.run/app/keys, OpenAPI description at `/openapi` of that base. Model calls use a separate hub key. Never ask a user to paste a key into chat.

## Examples

Bad: "octofs is built into Octomind, so no setup is needed."
Good: "octofs is a separate program. The tap's `filesystem-read` capability starts it with `octofs mcp` and the dependency script installs it on first use. You can also install it with `brew install muvon/tap/octofs`."

Bad: "Run `brew tap muvon/tap` to add the Octomind agent registry."
Good: "That command adds the Homebrew tap, which installs programs. The agent registry is a different `muvon/tap`; `octomind tap` lists it."

## Checklist

- [ ] Named the part, its install command, and the capability, MCP command, config key or variable that connects it?
- [ ] No version, price, plan limit, benchmark number or tool count stated?
- [ ] octofs and octocode described as separate programs, with the capability names that use them?
- [ ] The two `muvon/tap` names kept apart when either came up?
- [ ] Docs location given: https://octomind.run/docs/ or the tool's own README?
- [ ] Anything not in this skill answered from `<tool> --help` or marked unverified; a disagreement with the installed program settled in the program's favour?

## References

- Octomind: https://octomind.run/docs/, https://github.com/muvon/octomind
- octofs, octocode, octobrain, octohub, octolib, octoweb, octobench, octomind-action, octomind-plugin, octocode.nvim: the repository of the same name under github.com/muvon (README and `doc/`)
- Besydr: https://besydr.com (terms at https://besydr.com/terms)

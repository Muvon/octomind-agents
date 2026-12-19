---
name: tap-deps-authoring
title: "Tap Dep Script Authoring"
description: "Write dep scripts for the octomind-tap registry: header comments, platform.sh, mcp vs dep types, npx/uvx pattern. Use when editing deps/<org>/<tool>.sh."
license: Apache-2.0
compatibility: "Requires: octomind-tap repo. Run scripts/lint-deps.sh for validation."
rules:
  - match((?i)\bdep\s+script\b)
  - match((?i)\bdeps/[\w./-]+)
  - match((?i)\bplatform\.sh\b)
  - match((?i)\binstall\s+script\b)
  - match((?i)\bpkg_check\b|\bpkg_install\b|\binstall_dep\b)
  - match((?i)\b(mcp|dep)\s+manifest\b)
---

## Overview

A dep script is a `deps/<org>/<tool>.sh` bash script that installs a tool or MCP server runtime. Octomind runs every `[deps] require` entry of a manifest's capabilities before MCP initialisation, and a capability's deps again when it is activated at runtime. Every script must be idempotent and handle macOS and the major Linux package managers.

Runtime contract: Octomind invokes `bash <script>` (Git Bash on Windows), so the executable bit is not required. stdin is closed, stdout is discarded, stderr is captured and shown only when the script fails; exit 0 means ready, non-zero aborts the session start or the activation with that stderr.

Each dep script must have a matching `deps/<org>/<tool>.md` companion doc.

## Rules

### Required Header Comments

Every dep script starts with these header comments, exactly on lines 1–6 in this order (`lint-deps.sh` checks them by line number):

```bash
#!/usr/bin/env bash
# dep: <org>/<tool>
# type: mcp|dep
# description: <Name> - <what it does and what it needs>
# check: <command-to-verify-installation>
# https://homepage-url
```

- `# dep:` — must equal the file path (`deps/<org>/<tool>.sh` → `<org>/<tool>`) and the `require` entry in the capability file
- `# type: mcp` — script ensures an MCP server runtime is runnable (e.g. `npx`, `uvx`, `docker`)
- `# type: dep` — script installs a standalone CLI tool used directly (e.g. `cargo`, `kubectl`, `octofs`)
- `# description:` — `<Name> - <what it does>; <details>`, 120–155 chars. octomind.run uses the whole line as its search snippet, so name the concrete actions and data, the runtime, and any required API key env var in the details
- `# check:` — the command that proves the tool is installed
- line 6 — homepage URL starting with `# https://`

### Type Classification

`type: mcp` — the dep exists to make an MCP server launchable. Most MCP servers run via `npx -y <package>` or `uvx <package>`. The dep script just ensures the runtime is present:

```bash
#!/usr/bin/env bash
# dep: tavily-ai/tavily
# type: mcp
# description: Tavily MCP Server - web search, page extraction, crawling and site maps through the Tavily API; runs with npx and needs TAVILY_API_KEY
# check: npx
# https://github.com/tavily-ai/tavily-mcp

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

if pkg_check npx; then exit 0; fi
install_dep nodejs/node
```

`type: dep` — the dep installs a real CLI tool that agents use directly (not via MCP):

```bash
#!/usr/bin/env bash
# dep: hashicorp/terraform
# type: dep
# description: Terraform - HashiCorp infrastructure-as-code CLI for planning and applying cloud resources; installed from the package manager or the HashiCorp releases
# check: terraform
# https://developer.hashicorp.com/terraform

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

if pkg_check terraform; then exit 0; fi

info "terraform not found — installing..."

case "$OS" in
  macos)
    brew_install terraform
    ;;
  linux)
    case "$PKG_MANAGER" in
      apt) apt_install terraform ;;
      dnf) dnf_install terraform ;;
      pacman) pkg_install terraform ;;
      zypper) pkg_install terraform ;;
      apk) pkg_install terraform ;;
      *)
        die "No supported package manager found. Install terraform from https://developer.hashicorp.com/terraform/install"
        ;;
    esac
    ;;
esac

pkg_check terraform || die "terraform not found after install"
info "terraform installed successfully."
```

### Full Script Structure

```bash
#!/usr/bin/env bash
# dep: <org>/<tool>
# type: mcp|dep
# description: Brief description
# check: <command>
# https://homepage

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# Fast path — already installed
if pkg_check "<command>"; then exit 0; fi

info "<tool> not found — installing..."

case "$OS" in
  macos)
    brew_install <formula>
    ;;
  linux)
    if ! is_root; then
      # Not root: no sudo. The tool's own per-user installer, or conda-forge
      user_install <tool> <conda-forge-package> -- <command>
    else
      case "$PKG_MANAGER" in
        apt) apt_install <pkg> ;;
        dnf) dnf_install <pkg> ;;
        pacman | zypper | apk) pkg_install <pkg> ;;
        *) user_install <tool> <conda-forge-package> -- <command> ;;
      esac
    fi
    ;;
  windows)
    if pkg_check winget; then
      winget install <Id> --accept-package-agreements --accept-source-agreements
    else
      die "winget not found. Install <tool> manually: https://example.com"
    fi
    ;;
esac

pkg_check "<command>" || die "<tool> not found after install"
info "<tool> installed successfully."
```

### Platform Variables (from `deps/lib/platform.sh`)

| Variable | Values |
|----------|--------|
| `$OS` | `macos`, `linux`, or `windows` (Git Bash/MSYS) |
| `$ARCH` | `x86_64` or `arm64` |
| `$PKG_MANAGER` | `brew`, `apt`, `dnf`, `pacman`, `zypper`, `apk`, `unknown` |
| `$IS_MACOS` | `1` or `0` |
| `$IS_LINUX` / `$IS_WINDOWS` | `1` or `0` |
| `$IS_ARM64` | `1` or `0` |
| `$IS_X86_64` | `1` or `0` |

### Platform Functions (from `deps/lib/platform.sh`)

| Function | Purpose |
|----------|---------|
| `pkg_check <cmd>` | Returns 0 if command exists — use for fast-path and post-install verify |
| `pkg_install <pkg>` | Install via the detected package manager (same name everywhere); dies when none is found |
| `brew_install <formula>` | macOS only, no-op elsewhere |
| `apt_install <pkg>` | Debian/Ubuntu only, no-op elsewhere |
| `dnf_install <pkg>` | Fedora/RHEL only, no-op elsewhere |
| `is_root` | Returns 0 when running as root. Only then use the system package manager; any other user gets a per-user install, so nothing asks for a password |
| `can_root` | Returns 0 for root or passwordless sudo. Only for a tool with no per-user install, such as Docker |
| `as_root <cmd...>` | Run as root directly or via `sudo -n`; dies instead of prompting |
| `user_install <name> <package>... -- <command>...` | Install conda-forge packages with no root into `~/.local/share/octomind/pkgs/<name>` (micromamba, pinned by checksum) and link the commands into `~/.local/bin`. Works on Linux and macOS, x86_64 and arm64 |
| `user_packages <name> <package>...` | The same install without linked commands, for shared libraries a tool loads |
| `ensure_python3` | Make python3 available: system package for root, otherwise `user_install` |
| `sha256_of <file>` | Print the SHA-256 of a file, to compare a download with a pinned value |
| `install_dep <org/tool>` | Run another dep script as a prerequisite; sources PATH after |
| `info <msg>` | Print informational message to stderr |
| `warn <msg>` | Print warning to stderr |
| `die <msg>` | Print error to stderr and exit 1 |

Never re-implement platform detection — always source `deps/lib/platform.sh` (it also sets `set -euo pipefail`).

### Companion Documentation

Every `.sh` must have a matching `.md` at the same path (`deps/<org>/<tool>.md`).

For MCP servers (`type: mcp`) — copy `templates/dep-mcp.md`, must include:
- `## MCP Server` — package name, transport, launch command
- `## Authentication` — required env vars and how to obtain them
- `## Available Tools` — list of tools the MCP server exposes
- `## Configuration Example` — example `[[mcp.servers]]` TOML block

For plain deps (`type: dep`) — copy `templates/dep-tool.md`, must include:
- `## Key Commands` — most important CLI commands
- `## Common Usage` — typical usage patterns with examples

### Validation

```bash
bash scripts/lint-deps.sh deps/<org>/<tool>.sh
```

Checks, with the code each failure prints: the six header lines in order (`HEADER_SHORT` for fewer than six header lines, `HEADER_DEP`, `HEADER_TYPE`, `HEADER_DESC`, `HEADER_CHECK`, `HEADER_URL`); `# dep:` equals the file path (`HEADER_DEP_MISMATCH`); the description is 120–155 chars and reads `<Name> - <what it does>` (`HEADER_DESC_SHORT`, `HEADER_DESC_LONG`, `HEADER_DESC_NAME`); the path is exactly `deps/<org>/<tool>.sh`; the companion `.md` exists (`COMPANION_MISSING`), its H1 equals `<org>/<tool>` (`COMPANION_H1_MISMATCH`) and it has the `##` sections for its type (`COMPANION_MCP_SECTION`, `COMPANION_DEP_SECTION`). It does not check platform coverage or the executable bit — test the script on an installed and a clean machine. A line that calls `sudo` fails with `SUDO_CALL`; `sudo` inside a message is not a call.

Format the script with `shfmt -w -s -i 2 -ci deps/<org>/<tool>.sh`; the pre-commit hook runs the same command, and `lint-deps.sh` is not part of pre-commit, so run it by hand.

## Examples

### Example 1: MCP server via npx (minimal)

```bash
#!/usr/bin/env bash
# dep: modelcontextprotocol/filesystem
# type: mcp
# description: MCP Filesystem Server - read, write, search and list files in allowed directories through the official MCP server; runs with npx and needs no API key
# check: npx
# https://github.com/modelcontextprotocol/servers

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

if pkg_check npx; then exit 0; fi
install_dep nodejs/node
```

### Example 2: MCP server via uvx (Python)

```bash
#!/usr/bin/env bash
# dep: myorg/mcp-server
# type: mcp
# description: My Python MCP Server - exposes the example service as MCP tools for search and lookup; runs with uvx and needs EXAMPLE_API_KEY in the environment
# check: uvx
# https://github.com/myorg/mcp-server

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

if pkg_check uvx; then exit 0; fi
install_dep astral-sh/uv
```

### Example 3: GitHub release binary install (macOS and Linux arms; add a `windows` arm as in Full Script Structure)

```bash
#!/usr/bin/env bash
# dep: muvon/octofs
# type: dep
# description: octofs - Muvon command-line tool for viewing and editing files; installed from GitHub releases or the muvon/tap Homebrew formula
# check: octofs
# https://github.com/muvon/octofs

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

if pkg_check octofs; then exit 0; fi

case "$OS" in
  macos)
    brew_install muvon/tap/octofs
    ;;
  linux)
    INSTALL_DIR="$HOME/.local/bin"
    mkdir -p "$INSTALL_DIR"
    VERSION=$(curl -fsSL "https://api.github.com/repos/muvon/octofs/releases" \
      | grep '"tag_name":' | head -1 | sed -E 's/.*"([^"]+)".*/\1/')
    case "$ARCH" in
      x86_64) TARGET="x86_64-unknown-linux-musl" ;;
      arm64) TARGET="aarch64-unknown-linux-musl" ;;
      *) die "Unsupported architecture: $ARCH" ;;
    esac
    curl -fsSL "https://github.com/muvon/octofs/releases/download/$VERSION/octofs-$VERSION-$TARGET.tar.gz" \
      | tar xz -C "$INSTALL_DIR"
    chmod +x "$INSTALL_DIR/octofs"
    export PATH="$INSTALL_DIR:$PATH"
    ;;
esac

pkg_check octofs || die "octofs not found after install"
```

### Example 4: Common mistake — re-implementing platform detection

```bash
# WRONG — never do this
if [[ "$(uname)" == "Darwin" ]]; then
  brew install something
fi

# RIGHT — source platform.sh and use its functions
DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"
brew_install something
```

## Checklist

- [ ] No sudo and no password prompt: system packages only behind `is_root`, a per-user install for every other user?
- [ ] File at `deps/<org>/<tool>.sh` (org matches GitHub org or tool namespace)
- [ ] Header comments on lines 2–6 in order: `# dep:`, `# type:`, `# description:`, `# check:`, URL
- [ ] Sources `deps/lib/platform.sh` — never re-implements platform detection
- [ ] Fast-path `pkg_check` exit at top; idempotent on an installed machine
- [ ] Handles `macos`, every Linux package manager, a universal fallback and `windows` (CI runs each changed script on Ubuntu, macOS and Windows); where a platform has no installer, `die` with the manual link
- [ ] Post-install `pkg_check` verify with `die` on failure
- [ ] Companion `deps/<org>/<tool>.md` exists, its H1 is `<org>/<tool>`, and it has the sections for its type
- [ ] `bash scripts/lint-deps.sh deps/<org>/<tool>.sh` passes clean

## References

- `templates/dep.sh` — canonical dep script template (copy to start)
- `templates/dep-mcp.md` — companion doc template for MCP servers
- `templates/dep-tool.md` — companion doc template for plain deps
- `deps/lib/platform.sh` — platform detection library (source in all dep scripts)
- `bash scripts/lint-deps.sh` — validates dep scripts

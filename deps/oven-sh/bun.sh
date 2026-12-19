#!/usr/bin/env bash
# dep: oven-sh/bun
# type: dep
# description: Bun - fast all-in-one JS/TS runtime and package manager; includes a bundler and test runner, replaces node, npm, npx, yarn and pnpm with bun commands
# check: bun
# https://bun.sh

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# Fast path — already installed
if pkg_check bun; then
  exit 0
fi

info "bun not found — installing..."

case "$OS" in
  macos)
    if pkg_check brew; then
      brew install oven-sh/bun/bun
    else
      curl -fsSL https://bun.sh/install | bash
    fi
    ;;
  linux)
    # The official installer puts bun in ~/.bun with no root. It works on all
    # glibc-based distros (apk needs gcompat) and needs unzip.
    if ! pkg_check unzip; then
      if is_root && [[ $PKG_MANAGER != "unknown" ]]; then
        pkg_install unzip
      else
        user_install unzip unzip -- unzip
      fi
    fi
    if pkg_check curl; then
      curl -fsSL https://bun.sh/install | bash
    elif pkg_check wget; then
      wget -qO- https://bun.sh/install | bash
    else
      die "No curl or wget found. Install bun manually: https://bun.sh"
    fi
    ;;
  windows)
    # Official PowerShell installer — installs to %USERPROFILE%\.bun\bin\bun.exe
    powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "irm bun.sh/install.ps1 | iex"
    ;;
esac

# Ensure ~/.bun/bin is on PATH for verification
if [[ -d "$HOME/.bun/bin" ]]; then
  export PATH="$HOME/.bun/bin:$PATH"
fi

if ! pkg_check bun; then
  die 'bun installed but not in PATH. Add $HOME/.bun/bin to PATH or restart your shell.'
fi

info "bun installed successfully."

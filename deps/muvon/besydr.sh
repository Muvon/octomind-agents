#!/usr/bin/env bash
# dep: muvon/besydr
# type: mcp
# description: besydr - Muvon CLI and MCP server for AI agent memory and file or URL fetching; installed with Besydr's own signed installer
# check: besydr
# https://besydr.com

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# Fast path — already installed
if pkg_check besydr; then
  exit 0
fi

INSTALLER_URL="https://cdn.besydr.com/install"

info "besydr not found — running the Besydr installer..."

if [[ $IS_WINDOWS == "1" ]]; then
  # Documented in install.ps1; it adds its folder to the user PATH.
  powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "irm ${INSTALLER_URL}.ps1 | iex"
  if [[ -n ${LOCALAPPDATA:-} ]] && pkg_check cygpath; then
    export PATH="$(cygpath -u "$LOCALAPPDATA")/besydr/bin:$PATH"
  fi
else
  # Documented in install.sh; it verifies a signed manifest and installs to ~/.local/bin.
  curl -fsSL "${INSTALLER_URL}.sh" | sh
  export PATH="${BESYDR_INSTALL_DIR:-$HOME/.local/bin}:$PATH"
fi

pkg_check besydr || die "besydr installed but not found in PATH"

info "besydr installed"

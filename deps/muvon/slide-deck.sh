#!/usr/bin/env bash
# dep: muvon/slide-deck
# type: dep
# description: slide-deck - Marp slide deck CLI with PDF, HTML and PPTX export; PNG export, lint, overflow check, octo theme, shipped with this tap, runs Marp via npx
# check: slide-deck
# https://github.com/muvon/octomind-tap

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# The CLI is the slide-decks skill's bundled script; linking it onto PATH makes it
# callable whether or not the skill is active in the session. It runs a pinned
# Marp CLI through npx and renders with a local Chromium-family browser or Firefox.
SCRIPT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../agents/writer/skills/slide-decks/scripts" && pwd)/deck.py"
BIN_DIR="${HOME}/.local/bin"
LINK="${BIN_DIR}/slide-deck"
# Written by the microsoft/playwright-chromium dep on a Linux machine that lacks Chromium's shared libraries.
CHROMIUM_LAUNCHER="${OCTOMIND_PLAYWRIGHT_DIR:-${HOME}/.local/share/octomind/playwright}/chromium"

have_browser() {
  [[ -n ${CHROME_PATH:-} && -x ${CHROME_PATH:-} ]] && return 0
  local p
  for p in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" \
    "/Applications/Chromium.app/Contents/MacOS/Chromium" \
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" \
    "/Applications/Firefox.app/Contents/MacOS/firefox" \
    "/c/Program Files/Google/Chrome/Application/chrome.exe" \
    "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" \
    "/c/Program Files/Microsoft/Edge/Application/msedge.exe"; do
    [[ -x $p ]] && return 0
  done
  for p in google-chrome google-chrome-stable chromium chromium-browser microsoft-edge firefox; do
    pkg_check "$p" && return 0
  done
  [[ -x $CHROMIUM_LAUNCHER ]] && return 0
  compgen -G "${HOME}/.cache/puppeteer/chrome-headless-shell/*/*/chrome-headless-shell" >/dev/null && return 0
  compgen -G "${HOME}/.cache/ms-playwright/chromium-*/chrome-*/chrome" >/dev/null && return 0
  compgen -G "${HOME}/Library/Caches/ms-playwright/chromium-*/chrome-mac*/*.app/Contents/MacOS/*" >/dev/null && return 0
  compgen -G "${LOCALAPPDATA:-/nonexistent}/ms-playwright/chromium-*/chrome-win*/chrome.exe" >/dev/null && return 0
  return 1
}

# Fast path — linked to this tap's script, Node available, a browser present
if pkg_check slide-deck && [[ "$(readlink "$LINK" 2>/dev/null)" == "$SCRIPT" ]] && pkg_check npx && have_browser; then
  exit 0
fi

[[ -f $SCRIPT ]] || die "Slide deck script not found: $SCRIPT"

ensure_python3

if ! pkg_check npx; then
  install_dep nodejs/node
fi

if ! have_browser; then
  info "No Chrome, Edge, Chromium, or Firefox found — installing Playwright's Chromium for PDF/PNG export..."
  install_dep microsoft/playwright-chromium
fi

# The script ships executable; chmod only if a checkout lost the bit (read-only mounts fail on chmod).
[[ -x $SCRIPT ]] || chmod +x "$SCRIPT"
mkdir -p "$BIN_DIR"
ln -sf "$SCRIPT" "$LINK"
export PATH="${BIN_DIR}:$PATH"

if ! pkg_check slide-deck; then
  die "slide-deck linked but not in PATH. Add ~/.local/bin to PATH."
fi

info "slide-deck installed: $LINK -> $SCRIPT"

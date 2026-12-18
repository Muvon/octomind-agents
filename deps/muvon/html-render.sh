#!/usr/bin/env bash
# dep: muvon/html-render
# type: dep
# description: html-render - renders HTML to PNG or JPEG at several platform sizes in headless Chromium, with layout checks; shipped with this tap, needs Node
# check: html-render
# https://github.com/muvon/octomind-tap

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# The renderer is the html-graphics skill's bundled script; linking it onto
# PATH makes it callable whether or not the skill is active in the session.
SCRIPT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../agents/designer/skills/html-graphics/scripts" && pwd)/render.mjs"
BIN_DIR="${HOME}/.local/bin"
LINK="${BIN_DIR}/html-render"

install_dep microsoft/playwright-chromium

[[ -f $SCRIPT ]] || die "html-render script not found: $SCRIPT"

mkdir -p "$BIN_DIR"
if [[ $OS == "windows" ]]; then
  # Git Bash can copy files instead of creating symlinks. Keep executing the
  # original renderer, and give native Node the same prefix as the installer.
  NATIVE_SCRIPT="$(native_path "$SCRIPT")"
  TMP_LINK="$(mktemp "${LINK}.XXXXXX")"
  trap 'rm -f "$TMP_LINK"' EXIT
  {
    printf '%s\n' '#!/usr/bin/env bash'
    printf '%s\n' 'OCTOMIND_PLAYWRIGHT_DIR="$(cygpath -am "${OCTOMIND_PLAYWRIGHT_DIR:-$HOME/.local/share/octomind/playwright}")" || exit 1'
    printf '%s\n' 'export OCTOMIND_PLAYWRIGHT_DIR'
    printf 'exec node %q "$@"\n' "$NATIVE_SCRIPT"
  } >"$TMP_LINK"
  chmod 755 "$TMP_LINK"
  if ! cmp -s "$TMP_LINK" "$LINK"; then
    mv -f "$TMP_LINK" "$LINK"
  fi
else
  # The script ships executable; chmod only if a checkout lost the bit (read-only mounts fail on chmod).
  [[ -x $SCRIPT ]] || chmod +x "$SCRIPT"
  ln -sf "$SCRIPT" "$LINK"
fi
export PATH="${BIN_DIR}:$PATH"

if ! pkg_check html-render; then
  die "html-render linked but not in PATH. Add ~/.local/bin to PATH."
fi

info "html-render installed: $LINK -> $SCRIPT"

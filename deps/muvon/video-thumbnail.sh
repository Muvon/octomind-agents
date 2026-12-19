#!/usr/bin/env bash
# dep: muvon/video-thumbnail
# type: dep
# description: video-thumbnail - YouTube thumbnail and TikTok cover renderer CLI; fitted text, subject cut-outs and feed preview, needs python3 3.9+
# check: video-thumbnail
# https://github.com/muvon/octomind-tap

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# The renderer is the video-thumbnails skill's bundled script; linking it onto
# PATH makes it callable whether or not the skill is active in the session.
SCRIPT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../agents/producer/skills/video-thumbnails/scripts" && pwd)/thumbnail.py"
BIN_DIR="${HOME}/.local/bin"
LINK="${BIN_DIR}/video-thumbnail"

# Fast path — already linked to this tap's script
if pkg_check video-thumbnail && [[ "$(readlink "$LINK" 2>/dev/null)" == "$SCRIPT" ]]; then
  exit 0
fi

[[ -f $SCRIPT ]] || die "Thumbnail script not found: $SCRIPT"

ensure_python3

# The script ships executable; chmod only if a checkout lost the bit (read-only mounts fail on chmod).
[[ -x $SCRIPT ]] || chmod +x "$SCRIPT"
mkdir -p "$BIN_DIR"
ln -sf "$SCRIPT" "$LINK"
export PATH="${BIN_DIR}:$PATH"

if ! pkg_check video-thumbnail; then
  die "video-thumbnail linked but not in PATH. Add ~/.local/bin to PATH."
fi

info "video-thumbnail installed: $LINK -> $SCRIPT"

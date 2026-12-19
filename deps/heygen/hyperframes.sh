#!/usr/bin/env bash
# dep: heygen/hyperframes
# type: dep
# description: HyperFrames - render HTML and CSS compositions to MP4, WebM, GIF or transparent video with npx; needs Node.js 22.19+ and ffmpeg
# check: npx
# https://hyperframes.heygen.com

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# HyperFrames runs from npx (`npx hyperframes@<version> render`) and finds a
# headless Chrome itself; the machine needs Node.js 22.19 or newer and ffmpeg.
NODE_MIN_MAJOR=22
NODE_MIN_MINOR=19

node_ok() {
  pkg_check node && pkg_check npx || return 1
  local major minor
  major="$(node -p 'process.versions.node.split(".")[0]')"
  minor="$(node -p 'process.versions.node.split(".")[1]')"
  ((major > NODE_MIN_MAJOR || (major == NODE_MIN_MAJOR && minor >= NODE_MIN_MINOR)))
}

node_ok || NODE_MIN_MAJOR="$NODE_MIN_MAJOR" install_dep nodejs/node
node_ok || die "HyperFrames needs Node.js ${NODE_MIN_MAJOR}.${NODE_MIN_MINOR} or newer; $(node -v 2>/dev/null || echo 'no node') is on PATH. Upgrade Node.js: https://nodejs.org"

pkg_check ffmpeg || install_dep ffmpeg/ffmpeg
pkg_check ffmpeg || die "ffmpeg not found after install. Install it manually: https://ffmpeg.org/download.html"

info "HyperFrames ready — Node.js $(node -v) and ffmpeg are available; run it with npx hyperframes@<version>"

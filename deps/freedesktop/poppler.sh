#!/usr/bin/env bash
# dep: freedesktop/poppler
# type: dep
# description: poppler-utils - PDF text extraction and inspection; pdftotext, pdfinfo and pdffonts read a PDF's text layer, page count and size and check embedded fonts
# check: pdftotext
# https://poppler.freedesktop.org

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# Windows: prebuilt poppler from the conda-forge-based poppler-windows release, pinned.
WIN_RELEASE="v26.09.0-0"
WIN_SHA="7a6f256a0ddf7536182246a5733331bf4677cbcc34f4663774947ad34556c8d0"

install_windows() {
  local bin pdftotext
  POPPLER_TMP="$(mktemp -d)"
  trap 'rm -rf "$POPPLER_TMP"' EXIT
  curl -fsSL --retry 3 -o "$POPPLER_TMP/poppler.zip" \
    "https://github.com/oschwartz10612/poppler-windows/releases/download/${WIN_RELEASE}/Release-${WIN_RELEASE#v}.zip"
  [[ "$(sha256_of "$POPPLER_TMP/poppler.zip")" == "$WIN_SHA" ]] || die "poppler download failed its checksum"
  extract_zip "$POPPLER_TMP/poppler.zip" "$POPPLER_TMP"
  pdftotext="$(find "$POPPLER_TMP" -type f -name pdftotext.exe -print -quit)"
  [[ -n $pdftotext && -f ${pdftotext%/*}/pdfinfo.exe ]] ||
    die "pdftotext.exe or pdfinfo.exe not found in the poppler archive"
  bin="${pdftotext%/*}"
  # The tools need the DLLs next to them.
  mkdir -p "$HOME/.local/bin"
  cp "$bin"/*.exe "$bin"/*.dll "$HOME/.local/bin/"
  export PATH="$HOME/.local/bin:$PATH"
}

# Fast path — already installed
if pkg_check pdftotext && pkg_check pdfinfo; then
  exit 0
fi

info "poppler utilities not found — installing..."
# Any user but root, and a machine with no package manager, gets a per-user install.
install_user() {
  user_install poppler poppler -- pdftotext pdfinfo pdffonts pdftoppm pdfimages
}

if [[ $OS == "windows" ]]; then
  install_windows
elif [[ $OS == "macos" ]]; then
  if pkg_check brew; then
    brew install poppler
  else
    install_user
  fi
elif ! is_root; then
  install_user
else
  case "$PKG_MANAGER" in
    apt) as_root apt-get install -y poppler-utils ;;
    dnf) as_root dnf install -y poppler-utils ;;
    pacman) as_root pacman -S --noconfirm poppler ;;
    zypper) as_root zypper --non-interactive install poppler-tools ;;
    apk) as_root apk add --no-cache poppler-utils ;;
    *) install_user ;;
  esac
fi

if ! pkg_check pdftotext; then
  die "poppler installed but pdftotext is not in PATH"
fi

info "poppler utilities installed successfully."

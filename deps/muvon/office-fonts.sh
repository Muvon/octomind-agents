#!/usr/bin/env bash
# dep: muvon/office-fonts
# type: dep
# description: office-fonts - metric-compatible Office fonts; Carlito, Caladea, and Liberation match Calibri, Cambria, Arial, Times New Roman, and Courier New
# check: fc-list
# https://github.com/liberationfonts/liberation-fonts

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# A document set in Calibri or Times New Roman keeps its line breaks and page count when it
# renders with a metric-compatible clone: Typst PDFs and LibreOffice page counts use these.
FONT_DIRS=(/usr/share/fonts /usr/local/share/fonts "$HOME/.local/share/fonts" "$HOME/.fonts"
  "$HOME/Library/Fonts" /Library/Fonts /System/Library/Fonts)

has_font() {
  local dir
  for dir in "${FONT_DIRS[@]}"; do
    [[ -d $dir ]] && [[ -n "$(find "$dir" -iname "$1" -print -quit 2>/dev/null)" ]] && return 0
  done
  return 1
}

fonts_ok() {
  has_font 'Carlito-Regular.ttf' && { has_font 'LiberationSerif-Regular.ttf' || has_font 'Times New Roman.ttf'; }
}

# Windows ships the original fonts.
if [[ $OS == "windows" ]] || fonts_ok; then
  exit 0
fi

info "Installing metric-compatible office fonts..."
# The upstream font archives, each with its SHA-256.
FONT_ARCHIVES=(
  "https://github.com/liberationfonts/liberation-fonts/files/7261482/liberation-fonts-ttf-2.1.5.tar.gz 7191c669bf38899f73a2094ed00f7b800553364f90e2637010a69c0e268f25d0"
  "https://commondatastorage.googleapis.com/chromeos-localmirror/distfiles/crosextrafonts-carlito-20130920.tar.gz 4bd12b6cbc321c1cf16da76e2c585c925ce956a08067ae6f6c64eff6ccfdaf5a"
  "https://commondatastorage.googleapis.com/chromeos-localmirror/distfiles/crosextrafonts-20130214.tar.gz c48d1c2fd613c9c06c959c34da7b8388059e2408d2bb19845dc3ed35f76e4d09"
)

# Any user but root, and a machine with no package manager: unpack the fonts into the user's own font folder.
install_user_fonts() {
  local dir tmp entry url
  if [[ $OS == "macos" ]]; then
    dir="$HOME/Library/Fonts"
  else
    dir="$HOME/.local/share/fonts"
  fi
  pkg_check curl || die "curl not found. Install curl first, then re-run."
  tmp="$(mktemp -d)"
  mkdir -p "$dir"
  for entry in "${FONT_ARCHIVES[@]}"; do
    url="${entry%% *}"
    curl -fsSL --retry 3 -o "$tmp/fonts.tar.gz" "$url"
    [[ "$(sha256_of "$tmp/fonts.tar.gz")" == "${entry##* }" ]] || die "font download failed its checksum: $url"
    tar -xzf "$tmp/fonts.tar.gz" -C "$tmp"
  done
  find "$tmp" -name '*.ttf' -exec cp {} "$dir/" \;
  rm -rf "$tmp"
  if pkg_check fc-cache; then
    fc-cache -f "$dir" >/dev/null 2>&1 || true
  fi
}

if [[ $OS == "macos" ]]; then
  # macOS ships Arial, Times New Roman, and Courier New; Calibri and Cambria come only with Office.
  if pkg_check brew; then
    brew install --cask font-carlito font-caladea
  else
    install_user_fonts
  fi
elif ! is_root; then
  install_user_fonts
else
  case "$PKG_MANAGER" in
    apt) as_root apt-get install -y fonts-crosextra-carlito fonts-crosextra-caladea fonts-liberation ;;
    dnf) as_root dnf install -y google-carlito-fonts google-crosextra-caladea-fonts liberation-sans-fonts liberation-serif-fonts liberation-mono-fonts ;;
    pacman) as_root pacman -S --noconfirm ttf-carlito ttf-caladea ttf-liberation ;;
    zypper) as_root zypper --non-interactive install google-carlito-fonts google-caladea-fonts liberation-fonts ;;
    apk) as_root apk add --no-cache font-carlito font-liberation ;;
    *) install_user_fonts ;;
  esac
fi

if ! fonts_ok; then
  die "office fonts installed but Carlito or Liberation Serif was not found in the font directories"
fi

info "office fonts installed."

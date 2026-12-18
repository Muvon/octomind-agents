#!/usr/bin/env bash
# dep: microsoft/playwright-chromium
# type: dep
# description: Playwright Chromium - Playwright 1.65.1 Node library and its browser in a private prefix; the html-render command loads it from there
# check: node
# https://playwright.dev

set -euo pipefail

DEPS_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../lib" && pwd)"
source "$DEPS_LIB/platform.sh"

# Other deps reuse this prefix and pin; change both only together with them.
PLAYWRIGHT_VERSION="1.65.1"
PREFIX="${OCTOMIND_PLAYWRIGHT_DIR:-${HOME}/.local/share/octomind/playwright}"
NODE_PREFIX="$(native_path "$PREFIX")"
PLAYWRIGHT_CLI="${NODE_PREFIX}/node_modules/playwright/cli.js"

installed_version() {
  node -p 'require(require("node:path").resolve(process.argv[1], "node_modules/playwright/package.json")).version' \
    -- "$NODE_PREFIX" 2>/dev/null || true
}

# The package knows which Chromium revision it needs; ask it where that browser lives.
have_chromium() {
  node -e '
    const { chromium } = require(require("node:path").resolve(process.argv[1], "node_modules/playwright"));
    process.exit(require("node:fs").existsSync(chromium.executablePath()) ? 0 : 1);
  ' -- "$NODE_PREFIX" 2>/dev/null
}

# Chromium loads shared libraries (NSS, ATK, X11 and others) that a Linux server or
# container image often lacks, and such a machine has no fonts either. Root on apt
# gets both from Playwright. Any other user gets the libraries from conda-forge and
# the fonts from muvon/office-fonts, with a launcher that starts Chromium with them.
CHROMIUM_LIBS_ROOT="$USER_PKG_ROOT/chromium-libs"
CHROMIUM_LIBS=(nss nspr atk-1.0 at-spi2-atk at-spi2-core cairo libcups dbus libexpat libgbm glib pango alsa-lib
  libxkbcommon xorg-libx11 xorg-libxcomposite xorg-libxdamage xorg-libxext xorg-libxfixes xorg-libxrandr libxcb
  fontconfig)
LAUNCHER="${PREFIX}/chromium"

chromium_path() {
  node -p 'require(require("node:path").resolve(process.argv[1], "node_modules/playwright")).chromium.executablePath()' \
    -- "$NODE_PREFIX" 2>/dev/null
}

missing_libraries() {
  local report
  [[ $OS == "linux" ]] || return 1
  report="$(LD_LIBRARY_PATH="$CHROMIUM_LIBS_ROOT/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" ldd "$(chromium_path)" 2>/dev/null || true)"
  [[ $report == *"not found"* ]]
}

# The launcher names one Chromium build, so a new build needs a new launcher.
launcher_current() {
  [[ ! -d $CHROMIUM_LIBS_ROOT ]] || grep -qF "\"$(chromium_path)\"" "$LAUNCHER" 2>/dev/null
}

if ! pkg_check node || ! pkg_check npm; then
  install_dep nodejs/node
fi

# Fast path — pinned package, its Chromium and the libraries it loads are present
if [[ "$(installed_version)" == "$PLAYWRIGHT_VERSION" ]] && have_chromium && ! missing_libraries && launcher_current; then
  exit 0
fi

if [[ "$(installed_version)" != "$PLAYWRIGHT_VERSION" ]]; then
  info "Installing playwright@${PLAYWRIGHT_VERSION} into ${PREFIX}..."
  mkdir -p "$PREFIX"
  npm install --prefix "$NODE_PREFIX" --no-audit --no-fund --loglevel=error "playwright@${PLAYWRIGHT_VERSION}" >/dev/null ||
    die "npm install of playwright@${PLAYWRIGHT_VERSION} failed"
fi

if ! have_chromium; then
  info "Installing Playwright's Chromium..."
  node "$PLAYWRIGHT_CLI" install chromium >/dev/null ||
    die "Chromium install failed"
fi

have_chromium || die "Chromium is still missing after install"

if missing_libraries; then
  # Playwright installs the system packages itself, on apt only.
  if is_root && [[ $PKG_MANAGER == "apt" ]]; then
    node "$PLAYWRIGHT_CLI" install-deps chromium >/dev/null ||
      warn "Playwright could not install Chromium's system libraries"
  fi
  if missing_libraries; then
    user_packages chromium-libs "${CHROMIUM_LIBS[@]}"
    # Chromium's default sans, serif and monospace are Arial, Times New Roman and
    # Courier New; it accepts only fonts with the same metrics in their place.
    install_dep muvon/office-fonts
  fi
fi

if [[ -d $CHROMIUM_LIBS_ROOT ]]; then
  {
    printf '#!/bin/sh\n'
    printf '[ -e /etc/fonts/fonts.conf ] || export FONTCONFIG_PATH="%s"\n' "$CHROMIUM_LIBS_ROOT/etc/fonts"
    printf 'LD_LIBRARY_PATH="%s${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" exec "%s" "$@"\n' "$CHROMIUM_LIBS_ROOT/lib" "$(chromium_path)"
  } >"$LAUNCHER"
  chmod 755 "$LAUNCHER"
fi

if missing_libraries; then
  warn "Chromium still misses shared libraries; list them with: ldd $(chromium_path)"
fi

info "playwright@${PLAYWRIGHT_VERSION} with Chromium installed in ${PREFIX}"

#!/usr/bin/env bash
# Shared platform detection for dependency installers in this tap.
# Source this file from every deps/<org>/<tool>.sh script.

set -euo pipefail

case "$(uname -s)" in
  Darwin)
    OS="macos"
    IS_MACOS="1"
    IS_LINUX="0"
    IS_WINDOWS="0"
    ;;
  Linux)
    OS="linux"
    IS_MACOS="0"
    IS_LINUX="1"
    IS_WINDOWS="0"
    ;;
  MINGW* | MSYS* | CYGWIN* | Windows_NT)
    OS="windows"
    IS_MACOS="0"
    IS_LINUX="0"
    IS_WINDOWS="1"
    ;;
  *)
    echo "Unsupported OS: $(uname -s)" >&2
    exit 1
    ;;
esac

case "$(uname -m)" in
  x86_64 | amd64)
    ARCH="x86_64"
    IS_X86_64="1"
    IS_ARM64="0"
    ;;
  arm64 | aarch64)
    ARCH="arm64"
    IS_X86_64="0"
    IS_ARM64="1"
    ;;
  *)
    ARCH="$(uname -m)"
    IS_X86_64="0"
    IS_ARM64="0"
    ;;
esac

if [[ $IS_MACOS == "1" ]]; then
  PKG_MANAGER="brew"
  if ! command -v brew &>/dev/null; then
    if [[ -x /opt/homebrew/bin/brew ]]; then
      eval "$(/opt/homebrew/bin/brew shellenv)"
    elif [[ -x /usr/local/bin/brew ]]; then
      eval "$(/usr/local/bin/brew shellenv)"
    fi
  fi
elif [[ $IS_LINUX == "1" ]]; then
  if command -v apt-get &>/dev/null; then
    PKG_MANAGER="apt"
  elif command -v dnf &>/dev/null; then
    PKG_MANAGER="dnf"
  elif command -v pacman &>/dev/null; then
    PKG_MANAGER="pacman"
  elif command -v zypper &>/dev/null; then
    PKG_MANAGER="zypper"
  elif command -v apk &>/dev/null; then
    PKG_MANAGER="apk"
  else
    PKG_MANAGER="unknown"
  fi
else
  PKG_MANAGER="unknown"
fi

readonly OS ARCH PKG_MANAGER IS_MACOS IS_LINUX IS_WINDOWS IS_X86_64 IS_ARM64

die() {
  echo "ERROR: $*" >&2
  exit 1
}

info() {
  echo "  -> $*" >&2
}

warn() {
  echo "  WARN: $*" >&2
}

pkg_check() {
  command -v "$1" &>/dev/null
}

# Convert paths at the boundary between Bash and native Windows executables.
native_path() {
  if [[ $OS == "windows" ]]; then
    cygpath -am "$1"
  else
    printf '%s\n' "$1"
  fi
}

# Windows ships PowerShell even when Git Bash has no unzip. Pass paths as
# data (not PowerShell source), and propagate extraction errors to Bash.
extract_zip() {
  local archive="$1" destination="$2"
  if [[ $OS == "windows" ]]; then
    archive="$(native_path "$archive")" || return
    destination="$(native_path "$destination")" || return
    OCTOMIND_ZIP_ARCHIVE="$archive" OCTOMIND_ZIP_DESTINATION="$destination" \
      powershell.exe -NoProfile -NonInteractive -Command \
      "\$ErrorActionPreference = 'Stop'; Expand-Archive -LiteralPath \$env:OCTOMIND_ZIP_ARCHIVE -DestinationPath \$env:OCTOMIND_ZIP_DESTINATION -Force"
  else
    unzip -qo "$archive" -d "$destination"
  fi
}

sha256_of() {
  if pkg_check sha256sum; then
    sha256sum "$1" | cut -d' ' -f1
  else
    shasum -a 256 "$1" | cut -d' ' -f1
  fi
}

# True when running as root. Only then does a dep script use the system package
# manager: any other user gets a per-user install, so nothing asks for a password.
is_root() {
  [[ "$(id -u)" -eq 0 ]]
}

# True when a command can run as root without a prompt: running as root, or sudo
# that asks for no password. For tools that cannot be installed per user.
can_root() {
  [[ "$(id -u)" -eq 0 ]] && return 0
  pkg_check sudo && sudo -n true 2>/dev/null
}

as_root() {
  if [[ "$(id -u)" -eq 0 ]]; then
    "$@"
  elif can_root; then
    sudo -n "$@"
  else
    die "Root is needed and sudo would ask for a password. Run it yourself: sudo $*"
  fi
}

# Tools with no official static build are installed for this user from conda-forge
# by micromamba, one static binary, pinned here by version and checksum.
MICROMAMBA_VERSION="2.10.0-0"
USER_PKG_ROOT="$HOME/.local/share/octomind/pkgs"
USER_INSTALL_WAIT_SECONDS=900
# What flock and lockf exit with when the wait for a lock ran out (EX_TEMPFAIL of sysexits).
LOCK_WAIT_EXPIRED=75
# This file, for the process that installs while it holds the install lock.
PLATFORM_LIB="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/platform.sh"

micromamba_ready() {
  local platform sha tmp
  MICROMAMBA_BIN="$USER_PKG_ROOT/bin/micromamba-$MICROMAMBA_VERSION"
  [[ -x $MICROMAMBA_BIN ]] && return 0
  case "$OS-$ARCH" in
    linux-x86_64)
      platform="linux-64"
      sha="701f39c06f8e6a670a0e186c8479b9e5c0502a2f0cda6cef65d83bdd2875e8bd"
      ;;
    linux-arm64)
      platform="linux-aarch64"
      sha="3bb56786e21b9b24024f599fe9185b4a59dc3f9f59937a42311ee583adbbb23c"
      ;;
    macos-arm64)
      platform="osx-arm64"
      sha="c547639f5caf742236641c362746abb4a3505774753ecd08fe341643670c4c01"
      ;;
    macos-x86_64)
      platform="osx-64"
      sha="8421462a1ef1df9f7acd114f9e2a24c1332ce4f4e29f44465b4acb44e2755172"
      ;;
    *) die "No user-level package install for $OS $ARCH." ;;
  esac
  pkg_check curl || die "curl not found. Install curl first, then re-run."
  mkdir -p "$USER_PKG_ROOT/bin" || die "cannot create $USER_PKG_ROOT/bin"
  tmp="$(mktemp "$USER_PKG_ROOT/bin/.micromamba.XXXXXX")" || die "cannot write to $USER_PKG_ROOT/bin"
  if ! curl -fsSL --retry 3 -o "$tmp" \
    "https://github.com/mamba-org/micromamba-releases/releases/download/${MICROMAMBA_VERSION}/micromamba-${platform}"; then
    rm -f "$tmp"
    die "micromamba download failed"
  fi
  if [[ "$(sha256_of "$tmp")" != "$sha" ]]; then
    rm -f "$tmp"
    die "micromamba download failed its checksum"
  fi
  chmod 755 "$tmp"
  mv -f "$tmp" "$MICROMAMBA_BIN"
}

# install_packages <name> <package>...
# The install itself. user_packages runs it in a process of its own, which holds the
# install lock.
install_packages() {
  local name="$1" prefix
  shift
  prefix="$USER_PKG_ROOT/$name"
  # The marker is written last, so a folder without it is an interrupted install.
  [[ ! -f "$prefix/.installed" ]] || return 0
  micromamba_ready
  info "Installing $* for this user from conda-forge (no root needed)..."
  rm -rf "$prefix"
  MAMBA_ROOT_PREFIX="$USER_PKG_ROOT/mamba" "$MICROMAMBA_BIN" create -y -q --no-rc \
    -p "$prefix" -c conda-forge --override-channels "$@" >&2 ||
    die "conda-forge install of $* failed"
  # The installed files stay; the download cache is no longer needed.
  MAMBA_ROOT_PREFIX="$USER_PKG_ROOT/mamba" "$MICROMAMBA_BIN" clean -a -y -q --no-rc >&2 || true
  : >"$prefix/.installed" || die "cannot write to $prefix"
}

# user_packages <name> <package>...
# Installs conda-forge packages with no root, into their own directory,
# ~/.local/share/octomind/pkgs/<name>.
user_packages() {
  local lock="$USER_PKG_ROOT/.install.lock" status=0
  local install=("$BASH" -c 'source "$1" && shift && install_packages "$@"' bash "$PLATFORM_LIB" "$@")
  [[ $# -gt 1 ]] || die "user_packages: give a name, then the packages"
  mkdir -p "$USER_PKG_ROOT" || die "cannot create $USER_PKG_ROOT"
  # Sessions that start together run the same installers: one installs at a time, the others
  # wait. The kernel keeps this lock for the processes that install and drops it when they
  # end, however they end, so an install that was killed cannot block the next one.
  if pkg_check flock; then
    flock -w "$USER_INSTALL_WAIT_SECONDS" -E "$LOCK_WAIT_EXPIRED" "$lock" "${install[@]}" || status=$?
  elif pkg_check lockf; then
    lockf -k -s -t "$USER_INSTALL_WAIT_SECONDS" "$lock" "${install[@]}" || status=$?
  else
    die "flock or lockf not found: one of them is needed so that one install runs at a time"
  fi
  [[ $status -ne $LOCK_WAIT_EXPIRED ]] ||
    die "another install has been running for $USER_INSTALL_WAIT_SECONDS s; re-run when it has finished"
  [[ $status -eq 0 ]] || exit "$status"
}

# user_install <name> <package>... -- <command>...
# user_packages for command-line tools: it also links the named commands into ~/.local/bin.
user_install() {
  local name="$1" packages=() cmd
  shift
  while [[ $# -gt 0 && $1 != "--" ]]; do
    packages+=("$1")
    shift
  done
  [[ ${#packages[@]} -gt 0 && $# -gt 1 ]] ||
    die "user_install: give a name, the packages, then -- and the commands"
  shift
  user_packages "$name" "${packages[@]}"
  mkdir -p "$HOME/.local/bin" || die "cannot create $HOME/.local/bin"
  for cmd in "$@"; do
    [[ -x "$USER_PKG_ROOT/$name/bin/$cmd" ]] || die "$cmd is missing from the ${packages[*]} install"
    ln -sfn "$USER_PKG_ROOT/$name/bin/$cmd" "$HOME/.local/bin/$cmd" || die "cannot link $HOME/.local/bin/$cmd"
  done
  export PATH="$HOME/.local/bin:$PATH"
}

# Makes python3 available: the system package for root, a per-user install for
# anyone else.
ensure_python3() {
  pkg_check python3 && return 0
  info "python3 not found — installing..."
  if [[ $OS == "windows" ]]; then
    die "Install Python 3.9+ manually: https://www.python.org/downloads/"
  elif [[ $OS == "macos" ]] && pkg_check brew; then
    brew install python
  elif [[ $OS == "linux" && $PKG_MANAGER != "unknown" ]] && is_root; then
    pkg_install python3
  else
    user_install python python -- python3
  fi
  pkg_check python3 || die "python3 installed but not in PATH. Add ~/.local/bin to PATH."
}

pkg_install() {
  local package="$1"
  info "Installing $package with $PKG_MANAGER..."
  case "$PKG_MANAGER" in
    brew) brew install "$package" ;;
    apt) as_root apt-get install -y "$package" ;;
    dnf) as_root dnf install -y "$package" ;;
    pacman) as_root pacman -S --noconfirm "$package" ;;
    zypper) as_root zypper install -y "$package" ;;
    apk) as_root apk add "$package" ;;
    *) die "No supported package manager found. Install $package manually." ;;
  esac
}

brew_install() {
  [[ $IS_MACOS == "1" ]] && brew install "$1" || true
}

apt_install() {
  [[ $PKG_MANAGER == "apt" ]] && as_root apt-get install -y "$1" || true
}

dnf_install() {
  [[ $PKG_MANAGER == "dnf" ]] && as_root dnf install -y "$1" || true
}

install_dep() {
  local dependency="$1"
  local deps_root
  deps_root="$(cd "$(dirname "${BASH_SOURCE[1]}")/.." && pwd)"

  [[ -f "$deps_root/$dependency.sh" ]] ||
    die "Dependency script not found: $deps_root/$dependency.sh"

  info "Installing dependency: $dependency"
  bash "$deps_root/$dependency.sh" ||
    die "Dependency installer failed: $dependency"

  if [[ -f "$HOME/.cargo/env" ]]; then
    # shellcheck source=/dev/null
    source "$HOME/.cargo/env"
  fi
  if [[ -d "$HOME/.local/bin" ]]; then
    export PATH="$HOME/.local/bin:$PATH"
  fi
}

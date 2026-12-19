#!/usr/bin/env bash
# Regression test for user_packages in deps/lib/platform.sh: one install runs at a time, and an
# install that was killed does not block the next one.
#
# Every session of an agent runs its dep scripts, so several can ask for the same no-root install
# at once, and a session that is stopped takes its installer down with it. The lock used to be a
# directory the installer removed when it finished: an installer that was killed left it behind,
# and every later install waited for it until it gave up. The test runs the real user_packages with
# a stand-in for micromamba, in a temporary HOME, with no network. Needs flock (Linux) or lockf
# (macOS).
#
# Usage: bash scripts/test-user-packages-lock.sh

set -euo pipefail
# Background jobs get a process group of their own, so a whole installer can be killed at once.
set -m

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PLATFORM="$REPO_ROOT/deps/lib/platform.sh"
INSTALL_SECONDS=2
# Longer than the test waits for anything: an install that must still be running when it is killed.
NEVER_ENDS_SECONDS=600
# Enough for an install that starts at once, far less than a blocked one would wait.
WAIT_SECONDS=20

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
export HOME="$TMP/home"
mkdir -p "$HOME"

fail() {
  echo "FAIL: $*" >&2
  exit 1
}

# user_packages <name> pkg in a process of its own, waiting at most $2 seconds for the lock.
install() {
  bash -c 'source "$1"; USER_INSTALL_WAIT_SECONDS="$3"; user_packages "$2" pkg' bash "$PLATFORM" "$1" "$2"
}

# Wait until the stand-in has started its n-th install.
wait_for_start() {
  local n="$1" i
  for ((i = 0; i < 100; i++)); do
    [[ -f "$HOME/creates" && $(grep -c '^start ' "$HOME/creates") -ge $n ]] && return 0
    sleep 0.1
  done
  fail "install $n never started"
}

# The stand-in: `create` logs when it starts and ends, and takes as long as $HOME/create-seconds says.
micromamba="$(
  source "$PLATFORM"
  echo "$USER_PKG_ROOT/bin/micromamba-$MICROMAMBA_VERSION"
)"
mkdir -p "$(dirname "$micromamba")"
cat >"$micromamba" <<'STAND_IN'
#!/usr/bin/env bash
[[ $1 == create ]] || exit 0
while [[ $# -gt 0 ]]; do
  [[ $1 == -p ]] && prefix="$2"
  shift
done
echo "start $prefix" >>"$HOME/creates"
sleep "$(cat "$HOME/create-seconds")"
mkdir -p "$prefix/bin"
echo "end $prefix" >>"$HOME/creates"
STAND_IN
chmod 755 "$micromamba"

echo "== two installs that start together run one after the other"
echo "$INSTALL_SECONDS" >"$HOME/create-seconds"
install first "$WAIT_SECONDS" 2>"$TMP/first.err" &
first=$!
install second "$WAIT_SECONDS" 2>"$TMP/second.err" &
second=$!
wait "$first" || fail "first install failed: $(cat "$TMP/first.err")"
wait "$second" || fail "second install failed: $(cat "$TMP/second.err")"
order="$(cut -d' ' -f1 "$HOME/creates" | paste -sd' ' -)"
[[ $order == "start end start end" ]] || fail "installs overlapped: $order"
[[ -f "$HOME/.local/share/octomind/pkgs/first/.installed" && -f "$HOME/.local/share/octomind/pkgs/second/.installed" ]] ||
  fail "an install did not finish"

echo "== an install that was killed does not block the next one"
rm -f "$HOME/creates"
echo "$NEVER_ENDS_SECONDS" >"$HOME/create-seconds"
install killed "$WAIT_SECONDS" 2>/dev/null &
killed=$!
wait_for_start 1
kill -KILL -- "-$killed"
wait "$killed" 2>/dev/null || true
echo 0 >"$HOME/create-seconds"
install killed "$WAIT_SECONDS" 2>"$TMP/after-kill.err" ||
  fail "the install after a killed one failed: $(cat "$TMP/after-kill.err")"
[[ -f "$HOME/.local/share/octomind/pkgs/killed/.installed" ]] || fail "the install after a killed one did not finish"

echo "== an install gives up after its wait and says why"
rm -f "$HOME/creates"
echo "$NEVER_ENDS_SECONDS" >"$HOME/create-seconds"
install holder "$WAIT_SECONDS" 2>/dev/null &
holder=$!
wait_for_start 1
if install waiter 1 2>"$TMP/waiter.err"; then
  fail "an install ran while another held the lock"
fi
grep -qF "another install has been running for 1 s" "$TMP/waiter.err" || fail "waiter said: $(cat "$TMP/waiter.err")"
kill -KILL -- "-$holder"
wait "$holder" 2>/dev/null || true

echo "PASS: user_packages installs one at a time and survives a killed installer"

#!/usr/bin/env bash
# Tests for md-i18n.sh, the translation checker bundled with the
# markdown-translation skill. Runs in a throwaway git repository.

set -euo pipefail

TOOL="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/agents/writer/skills/markdown-translation/scripts/md-i18n.sh"
WORK=$(mktemp -d "${TMPDIR:-/tmp}/md-i18n-test.XXXXXX")
trap 'rm -rf "$WORK"' EXIT
FAILED=0

expect() { # name, expected exit code, text the output must contain, arguments
  local name=$1 want=$2 text=$3 out code=0
  shift 3
  out=$("${SHELL_UNDER_TEST:-bash}" "$TOOL" "$@" 2>&1) || code=$?
  if [ "$code" -eq "$want" ] && printf '%s' "$out" | grep -qF -- "$text"; then
    echo "ok    $name"
  else
    echo "FAIL  $name (exit $code, wanted $want and '$text')"
    printf '%s\n' "$out" | sed 's/^/      /'
    FAILED=1
  fi
}

commit() {
  git add -A
  git -c user.name=test -c user.email=test@example.com commit -qm "$1"
}

cd "$WORK"
git init -q .
mkdir "my docs"
FENCE='```'

source_page() {
  printf '%s\n' '---' 'title: Install' '---' '' '# Install' '' \
    'Run `tool init` first, see [setup](#set-up) and [FAQ](faq.md).' '' \
    '## Set up' '' '| Key | Value |' '|---|---|' '| a | b |' '' '- one' '- two' '' \
    "$FENCE"'bash' '# Start it' 'tool run --token <your token>' "$FENCE" '' 'The end.'
}
german_page() {
  printf '%s\n' '---' 'title: Installation' 'aiTranslated: true' '---' '' '# Installation' '' \
    'Zuerst `tool init`, siehe [Einrichtung](#einrichtung) und [FAQ](faq.de.md).' '' \
    '## Einrichtung' '' '| Taste | Wert |' '|---|---|' '| a | b |' '' '- eins' '- zwei' '' \
    "$FENCE"'bash' '# Starten' 'tool run --token <dein Token>' "$FENCE" '' 'Ende.'
}
change() { # sed expression applied to a fresh German page
  german_page | sed "$1" >"my docs/install.de.md"
}

source_page >"my docs/install.md"
german_page >"my docs/install.de.md"
echo '# FAQ' >"my docs/faq.md"
echo '# Fragen' >"my docs/faq.de.md"
echo '# Not a translation' >"my docs/vue.js.md"

expect "aligned files pass" 0 "2 checked, 0 failed" check
expect "directory scope" 0 "2 checked" check "my docs"
expect "source path selects its translations" 0 "1 checked" check "my docs/install.md"
expect "untracked before the first stamp" 1 "untracked  my docs/install.de.md" status
expect "missing language" 1 "missing    my docs/install.ru.md" status --langs de,ru

change '/^- zwei$/d'
expect "dropped line" 1 "install.de.md:17: error: structure differs" check
expect "stamp refuses a broken file" 1 "0 stamped, 1 not stamped" stamp "my docs/install.de.md"
change 's/^## E/### E/'
expect "heading level" 1 "expected heading level 2" check
change 's/| a | b |/| a |/'
expect "table cells" 1 "table row with 2 cells" check
change 's/^|---|---|$/|---|---:|/'
expect "table alignment" 1 "expected table alignment |-|-|" check
change 's/tool init/tool start/'
expect "code span" 1 "code spans differ" check
change 's/tool run/tool start/'
expect "code line" 1 "code differs" check
change 's/(faq.de.md)/(help.md)/'
expect "link target" 1 "links differ" check
change 's/(faq.de.md)/(faq.md)/'
expect "link leaves the language" 0 "warn: links to faq.md" check
change 's/#einrichtung/#set-up/'
expect "source anchor" 0 "#set-up is the source heading" check
expect "strict fails on warnings" 1 "1 failed" check --strict

change ''
expect "stamp" 0 "2 stamped, 0 not stamped" stamp .
expect "status clean" 0 "2 ok, 0 need attention" status
commit first
sed 's/^The end\.$/The very end./' "my docs/install.md" >tmp && mv tmp "my docs/install.md"
expect "stale after a source edit" 1 "stale      my docs/install.de.md" status
expect "diff shows the source change" 0 "+The very end." diff "my docs/install.de.md"
expect "restamp one file" 0 "1 stamped" stamp "my docs/install.de.md"
expect "clean again" 0 "2 ok" status
rm "my docs/faq.md"
expect "orphan" 1 "orphan     my docs/faq.de.md" status
echo '# FAQ' >"my docs/faq.md"

rm translations.lock
commit second
echo 'New.' >>"my docs/install.md"
expect "adopt from history" 0 "2 stamped" stamp --from-history .
expect "adopted file is stale" 1 "stale      my docs/install.de.md" status
expect "adopted diff" 0 "+New." diff "my docs/install.de.md"

printf '%s\n' '# Wrapped' '' 'One sentence that' 'wraps `here`.' '' '- item' '  goes on' >wrap.md
printf '%s\n' '# Umbruch' '' 'Ein Satz, der' 'an anderer Stelle' 'umbricht `here`.' '' '- Punkt' >wrap.de.md
expect "wrapped needs its flag" 1 "structure differs" check wrap.md
expect "wrapped paragraphs" 0 "1 checked, 0 failed" check --wrapped wrap.md

expect "unknown option" 2 "unknown option" check --nope
expect "unknown path" 2 "no such path" check nowhere.md

if [ "$FAILED" -ne 0 ]; then
  echo "md-i18n tests failed"
  exit 1
fi
echo "md-i18n tests passed"

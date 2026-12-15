#!/usr/bin/env bash
# md-i18n.sh: keep name.<lang>.md translations aligned with name.md.
#
#   check   compare structure, code, links and code spans with the source
#   status  list translations as ok, stale, untracked, missing or orphan
#   diff    show what changed in the source since a translation was stamped
#   stamp   record that translations match the current source
#
# The record is translations.lock at the repository root: one line per
# translation with the git blob id of the source it was made from.
# Needs bash 3.2+, git and any POSIX awk. Copy it into a repository as is.

set -euo pipefail
export LC_ALL=C

LOCK=translations.lock
LANG_RE='[a-z][a-z](-[A-Za-z0-9]+)*'

die() {
  echo "md-i18n: $*" >&2
  exit 2
}

usage() {
  echo "usage: md-i18n.sh check  [--wrapped] [--strict] [path...]"
  echo "       md-i18n.sh status [--langs de,ru] [path...]"
  echo "       md-i18n.sh diff   name.<lang>.md"
  echo "       md-i18n.sh stamp  [--wrapped] [--from-history] path..."
  echo
  echo "path          a source, a translation or a directory (default: all)"
  echo "--wrapped     compare paragraphs, not lines: for hard-wrapped files"
  echo "--strict      warnings fail the check too"
  echo "--langs       languages every source must have"
  echo "--from-history  first adoption: record the source as it was when the"
  echo "              translation was last committed, without checking it"
  echo
  echo "exit codes: 0 clean, 1 findings, 2 usage or environment error"
}

# ── Pairing ────────────────────────────────────────────────────────────────

# Prints "lang<TAB>source<TAB>translation" for every translation in scope.
# A language suffix counts when name.md exists next to it, or when the same
# suffix already has a real pair elsewhere (then the file is an orphan).
pairs() {
  printf '%s\n' "$FILES" | awk -v lang_re="$LANG_RE" '
    /\.md$/ { have[$0] = 1; order[++n] = $0 }
    END {
      for (i = 1; i <= n; i++) {
        stem = substr(order[i], 1, length(order[i]) - 3)
        if (!match(stem, "\\." lang_re "$")) continue
        lang[i] = substr(stem, RSTART + 1)
        src[i] = substr(stem, 1, RSTART - 1) ".md"
        if (src[i] in have) known[lang[i]] = 1
      }
      for (i = 1; i <= n; i++)
        if (i in src && lang[i] in known)
          print lang[i] "\t" src[i] "\t" order[i]
    }'
}

in_scope() { # source translation
  local p
  [ "${#SCOPE[@]}" -eq 0 ] && return 0
  for p in "${SCOPE[@]}"; do
    case "$p" in .) return 0 ;; esac
    if [ "$1" = "$p" ] || [ "$2" = "$p" ]; then return 0; fi
    case "$2" in "$p"/*) return 0 ;; esac
  done
  return 1
}

# Turns user paths into repository-root paths and leaves the shell at the root.
enter_root() {
  local prefix p
  prefix=$(git rev-parse --show-prefix 2>/dev/null) || die "not inside a git repository"
  SCOPE=()
  for p in "$@"; do
    [ -e "$p" ] || die "no such path: $p"
    p=${p#./}
    p=${p%/}
    case "$p" in
      /* | ../* | ..) die "use a path below the current directory: $p" ;;
      .) p=${prefix%/} && p=${p:-.} ;;
      *) p=$prefix$p ;;
    esac
    SCOPE+=("$p")
  done
  if [ $# -eq 0 ] && [ -n "$prefix" ]; then SCOPE=("${prefix%/}"); fi
  cd "$(git rev-parse --show-toplevel)"
  FILES=$(git -c core.quotePath=false ls-files --cached --others --exclude-standard |
    while IFS= read -r p; do [ -f "$p" ] && printf '%s\n' "$p"; done | sort -u)
}

# ── Lock file ──────────────────────────────────────────────────────────────

locked_blob() { # translation
  [ -f "$LOCK" ] || return 0
  awk -v want="$1" '!/^#/ { id = $1; sub(/^[^ ]+ /, ""); if ($0 == want) print id }' "$LOCK"
}

# Reads "blob path" lines, replaces those entries and drops deleted files.
write_lock() {
  local updates tmp
  updates=$(cat)
  tmp=$(mktemp "${TMPDIR:-/tmp}/md-i18n.XXXXXX")
  echo "# Written by md-i18n.sh stamp: <source blob id> <translation>" >"$tmp"
  {
    printf '%s\n' "$updates"
    if [ -f "$LOCK" ]; then cat "$LOCK"; fi
  } | awk 'NF && !/^#/ { id = $1; sub(/^[^ ]+ /, ""); if (!seen[$0]++) print $0 "\t" id }' |
    sort | while IFS=$'\t' read -r path id; do
    if [ -f "$path" ]; then printf '%s %s\n' "$id" "$path"; fi
  done >>"$tmp"
  cat "$tmp" >"$LOCK"
  rm -f "$tmp"
}

# ── Comparison ─────────────────────────────────────────────────────────────

# Prints "error|warn<TAB>line<TAB>message" for one pair.
compare() { # lang source translation
  awk -v lang="$1" -v src="$2" -v dst="$3" -v wrapped="$WRAPPED" '
    function say(level, line, msg) { print level "\t" line "\t" msg }

    function clip(s) {
      sub(/^[ \t]+/, "", s)
      return length(s) > 60 ? substr(s, 1, 57) "..." : s
    }

    # Kind of a Markdown line plus the detail that has to match.
    function kind(s,   t, n, indent) {
      if (s ~ /^[ \t]*$/) return "blank"
      t = s
      match(t, /^[ \t]*/)
      indent = RLENGTH
      t = substr(t, indent + 1)
      if (indent < 4 && match(t, /^#+[ \t]/) && RLENGTH <= 7) return "heading level " (RLENGTH - 1)
      if (t ~ /^\|/) {
        if (t ~ /^[|: \t-]+$/ && t ~ /-/) {
          gsub(/[ \t]/, "", t)
          gsub(/-+/, "-", t)
          return "table alignment " t
        }
        gsub(/\\\|/, "", t)
        return "table row with " (gsub(/\|/, "", t) - 1) " cells"
      }
      if (t ~ /^([-*_][ \t]*)+$/ && t !~ /^[-*_][ \t]*$/ && t !~ /^[-*_][-*_]$/) return "rule"
      if (t ~ /^[-*+][ \t]/) return "bullet at indent " indent
      if (t ~ /^[0-9]+[.)][ \t]/) return "numbered item at indent " indent
      if (t ~ /^>/) return "quote"
      if (t ~ /^<[!\/A-Za-z]/ && t !~ /^<https?:/) return "html"
      return "paragraph"
    }

    function joins(prev, cur) {
      if (cur == "quote") return prev == "quote"
      return cur ~ /^(paragraph|html)$/ && prev ~ /^(paragraph|quote|bullet|numbered)/
    }

    # Loads a file into K (kind), T (text) and L (line number), indexed f,i.
    function load(f, path,   s, no, i, first, front, fence, mark, info, k, key) {
      first = 1
      while ((getline s < path) > 0) {
        no++
        sub(/\r$/, "", s)
        if (no == 1 && (s == "---" || s == "+++")) { front = s; continue }
        if (front != "") {
          if (s == front) { front = ""; continue }
          if (match(s, /^[A-Za-z_][A-Za-z0-9_-]*[ \t]*[:=]/)) {
            key = substr(s, 1, RLENGTH - 1)
            sub(/[ \t]+$/, "", key)
            FM[f, key] = 1
            if (f == 1) keys[++nkeys] = key
          }
          continue
        }
        if (first && s ~ /^[ \t]*$/) continue
        first = 0
        if (fence != "") {
          info = s
          sub(/^[ \t]*/, "", info)
          sub(/[ \t]+$/, "", info)
          if (substr(info, 1, length(fence)) == fence && info ~ /^(`+|~+)$/) {
            k = "end of code block"
            fence = ""
          } else k = "code"
        } else if (match(s, /^[ \t]*(```+|~~~+)/) && substr(s, RLENGTH + 1) !~ /`/) {
          mark = substr(s, 1, RLENGTH)
          info = substr(s, RLENGTH + 1)
          gsub(/^[ \t]+|[ \t]+$/, "", info)
          sub(/^[ \t]+/, "", mark)
          fence = mark
          k = "code block \"" info "\""
        } else k = kind(s)
        if (wrapped && i && joins(K[f, i], k)) {
          sub(/^[ \t]*>?[ \t]*/, "", s)
          T[f, i] = T[f, i] " " s
          continue
        }
        i++
        K[f, i] = k
        T[f, i] = s
        L[f, i] = no
      }
      close(path)
      while (i && K[f, i] == "blank") i--
      return i
    }

    function sorted(a, n,   i, j, v, out) {
      for (i = 2; i <= n; i++) {
        v = a[i]
        for (j = i - 1; j && a[j] > v; j--) a[j + 1] = a[j]
        a[j + 1] = v
      }
      for (i = 1; i <= n; i++) out = out (i > 1 ? "  " : "") a[i]
      return out
    }

    # Distinct code spans of a line, sorted; leaves the line without them in REST.
    function spans(s,   a, n, tick, p, body, seen) {
      REST = ""
      while (match(s, /`+/)) {
        tick = substr(s, RSTART, RLENGTH)
        REST = REST substr(s, 1, RSTART - 1)
        s = substr(s, RSTART + RLENGTH)
        p = index(s, tick)
        if (!p) { REST = REST tick; continue }
        body = substr(s, 1, p - 1)
        gsub(/^ +| +$/, "", body)
        body = holes(body)
        if (!seen[body]++) a[++n] = body
        s = substr(s, p + length(tick))
      }
      REST = REST s
      return sorted(a, n)
    }

    # Distinct link destinations of a line, sorted, with the language part removed.
    function links(s,   a, n, u, seen) {
      while (match(s, /\]\([^) \t]+|^\[[^]]+\]:[ \t]*[^ \t]+|<https?:[^>]+/)) {
        u = substr(s, RSTART, RLENGTH)
        s = substr(s, RSTART + RLENGTH)
        sub(/^\]\(|^\[[^]]+\]:[ \t]*|^</, "", u)
        u = neutral(u)
        if (!seen[u]++) a[++n] = u
      }
      return sorted(a, n)
    }

    function neutral(u,   p) {
      if (u ~ /^[a-z]+:/) return u
      p = index(u, "#")
      if (p) u = substr(u, 1, p - 1)
      if (substr(u, length(u) - length(lang) - 3) == "." lang ".md")
        u = substr(u, 1, length(u) - length(lang) - 4) ".md"
      if (index(u, "/" lang "/") == 1) u = substr(u, length(lang) + 2)
      return p ? u "#" : u
    }

    function slug(s) {
      sub(/^[ \t]*#+[ \t]+/, "", s)
      sub(/[ \t]+#*[ \t]*$/, "", s)
      s = tolower(s)
      gsub(/[^a-z0-9 _-]/, "", s)
      gsub(/ /, "-", s)
      return s
    }

    function heading_id(s) {
      return match(s, /\{#[^}]+\}/) ? substr(s, RSTART + 2, RLENGTH - 3) : ""
    }

    # True when an entry of the source list is absent from the other list.
    function lost(x, y,   a, n, i) {
      n = split(x, a, "  ")
      for (i = 1; i <= n; i++) if (!index("  " y "  ", "  " a[i] "  ")) return 1
      return 0
    }

    # Blanks out multi-word placeholders such as <your token>.
    function holes(s) {
      gsub(/<[^<>=\/&|() ]+( [^<>=\/&|() ]+)+>/, "<>", s)
      return s
    }

    # Code without its comment, so translated comments pass.
    function code(s) {
      sub(/(^|[ \t]+)(#|\/\/|--|\/\*|<!--|;)[ \t].*$/, "", s)
      sub(/[ \t]+$/, "", s)
      return holes(s)
    }

    # Text blocks may be translated; a fence without a language may hold
    # either, so a difference there is only a warning.
    function code_level(k) {
      if (k ~ /"(text|txt|markdown|md|mdx)[^"]*"$/) return ""
      return k ~ /""$/ ? "warn" : "error"
    }

    function words(s) {
      gsub(/\]\([^)]*\)|https?:[^ ]*/, " ", s)
      gsub(/[^A-Za-z ]/, "", s)
      return split(s, W, / +/)
    }

    # A relative link to name.md while name.<lang>.md exists.
    function own_language(s, line,   u, p, dir, try) {
      dir = dst
      if (!sub(/\/[^\/]*$/, "/", dir)) dir = ""
      while (match(s, /\]\([^) \t#]+\.md/)) {
        u = substr(s, RSTART + 2, RLENGTH - 2)
        s = substr(s, RSTART + RLENGTH)
        if (u ~ /^[a-z]+:|^\// || u ~ ("\\." lang "\\.md$")) continue
        try = substr(u, 1, length(u) - 2) lang ".md"
        if ((getline p < (dir try)) >= 0) {
          close(dir try)
          say("warn", line, "links to " u " although " try " exists")
        }
      }
    }

    BEGIN {
      a = load(1, src)
      b = load(2, dst)
      for (i = 1; i <= nkeys; i++)
        if (!((2, keys[i]) in FM)) say("warn", 1, "front matter key missing: " keys[i])

      same = a < b ? a : b
      for (i = 1; i <= same; i++)
        if (K[1, i] != K[2, i]) break
      if (i <= same || a != b) {
        unit = wrapped ? "blocks" : "lines"
        say("error", i <= b ? L[2, i] : L[2, b], \
          "structure differs from " src ":" (i <= a ? L[1, i] : L[1, a]) \
          ": expected " (i <= a ? K[1, i] " (" clip(T[1, i]) ")" : "end of file") \
          ", found " (i <= b ? K[2, i] " (" clip(T[2, i]) ")" : "end of file") \
          "; " b " " unit " against " a " in the source")
      }
      same = i - 1

      for (i = 1; i <= same; i++) {
        if (K[1, i] ~ /^heading/) {
          s = slug(T[1, i])
          anchor[s] = i
          id = heading_id(T[1, i])
          if (id != heading_id(T[2, i])) say("error", L[2, i], "heading id differs: expected {#" id "}")
          if (heading_id(T[2, i]) == "" && slug(T[2, i]) != s) moved[s] = 1
        }
        if (T[2, i] ~ /<a (id|name)=/) explicit = 1
      }

      for (i = 1; i <= same; i++) {
        s = T[1, i]
        t = T[2, i]
        line = L[2, i]
        if (K[1, i] == "code") {
          if (level != "" && code(s) != code(t)) {
            say(level, line, "code differs: expected " clip(s))
            level = "" # one finding per block
          }
          continue
        }
        if (K[1, i] ~ /^code block/) level = code_level(K[1, i])
        if (K[1, i] ~ /^(blank|code block|end of)/) continue
        x = spans(s)
        srest = REST
        y = spans(t)
        trest = REST
        if (x != y) say(lost(x, y) ? "error" : "warn", line, "code spans differ: expected [" x "], found [" y "]")
        x = links(srest)
        y = links(trest)
        if (x != y) say("error", line, "links differ: expected [" x "], found [" y "]")
        if (s == t && K[1, i] !~ /^(table|html)/ && words(srest) >= 6) say("warn", line, "same text as the source: " clip(t))
        own_language(trest, line)
        while (match(trest, /\]\(#[^) \t]+/)) {
          u = substr(trest, RSTART + 3, RLENGTH - 3)
          trest = substr(trest, RSTART + RLENGTH)
          if (u in moved && !explicit) say("warn", line, "#" u " is the source heading; the translated heading has another anchor")
        }
      }
    }'
}

# ── Commands ───────────────────────────────────────────────────────────────

# Prints findings for one pair; returns 1 when the pair fails.
check_pair() { # lang source translation
  local out
  out=$(compare "$1" "$2" "$3")
  [ -n "$out" ] || return 0
  printf '%s\n' "$out" | awk -F '\t' -v f="$3" '{ print f ":" $2 ": " $1 ": " $3 }'
  case "$out" in error* | *$'\n'error*) return 1 ;; esac
  [ "$STRICT" -eq 0 ]
}

cmd_check() {
  local lang src dst total=0 bad=0
  while IFS=$'\t' read -r lang src dst; do
    [ -n "$lang" ] && in_scope "$src" "$dst" && [ -f "$src" ] || continue
    total=$((total + 1))
    check_pair "$lang" "$src" "$dst" || bad=$((bad + 1))
  done <<<"$(pairs)"
  echo "$total checked, $bad failed"
  [ "$bad" -eq 0 ]
}

cmd_status() {
  local lang src dst id ok=0 found=0 state
  while IFS=$'\t' read -r lang src dst; do
    [ -n "$lang" ] && in_scope "$src" "$dst" || continue
    if [ ! -f "$src" ]; then
      state=orphan
    else
      id=$(locked_blob "$dst")
      if [ -z "$id" ]; then
        state=untracked
      elif [ "$id" = "$(git hash-object -- "$src")" ]; then
        ok=$((ok + 1))
        continue
      else
        state=stale
      fi
    fi
    found=$((found + 1))
    printf '%-9s  %s\n' "$state" "$dst"
  done <<<"$(pairs)"
  while IFS= read -r dst; do
    [ -n "$dst" ] && in_scope "$dst" "$dst" || continue
    found=$((found + 1))
    printf '%-9s  %s\n' missing "$dst"
  done <<<"$(missing)"
  echo "$ok ok, $found need attention"
  [ "$found" -eq 0 ]
}

# Translations that --langs asks for and that do not exist.
missing() {
  [ -n "$LANGS" ] || return 0
  printf '%s\n' "$FILES" | awk -v langs="$LANGS" -v lang_re="$LANG_RE" '
    BEGIN { n = split(langs, want, /[, ]+/) }
    /\.md$/ { have[$0] = 1 }
    END {
      for (f in have) {
        stem = substr(f, 1, length(f) - 3)
        if (match(stem, "\\." lang_re "$") && (substr(stem, 1, RSTART - 1) ".md") in have) continue
        for (i = 1; i <= n; i++)
          if (match(stem, "\\." want[i] "$")) break
        if (i <= n) continue
        for (i = 1; i <= n; i++)
          if (!((stem "." want[i] ".md") in have)) print stem "." want[i] ".md"
      }
    }' | sort
}

cmd_diff() {
  local lang src dst id now
  [ "${#SCOPE[@]}" -eq 1 ] || die "diff takes one translation"
  while IFS=$'\t' read -r lang src dst; do
    [ "$dst" = "${SCOPE[0]}" ] || continue
    [ -f "$src" ] || die "$src does not exist"
    id=$(locked_blob "$dst")
    [ -n "$id" ] || die "$dst has no entry in $LOCK"
    now=$(git hash-object -w -- "$src")
    git cat-file -e "$id" 2>/dev/null ||
      die "source version $id is not in this clone; fetch the full history, or compare the whole file"
    echo "# $src since $dst was stamped"
    git --no-pager diff --no-color "$id" "$now"
    return 0
  done <<<"$(pairs)"
  die "not a translation: ${SCOPE[0]}"
}

cmd_stamp() {
  local lang src dst commit id updates="" count=0 bad=0
  [ "${#SCOPE[@]}" -gt 0 ] || die "stamp needs a path"
  while IFS=$'\t' read -r lang src dst; do
    [ -n "$lang" ] && in_scope "$src" "$dst" && [ -f "$src" ] || continue
    if [ "$HISTORY" -eq 1 ]; then
      [ -z "$(locked_blob "$dst")" ] || continue
      commit=$(git log -1 --format=%H -- "$dst")
      id=$(git rev-parse -q --verify "$commit:$src" 2>/dev/null) || id=""
      if [ -z "$commit" ] || [ -z "$id" ]; then
        echo "skipped (no committed source to record): $dst"
        bad=$((bad + 1))
        continue
      fi
    elif check_pair "$lang" "$src" "$dst"; then
      id=$(git hash-object -w -- "$src")
    else
      bad=$((bad + 1))
      continue
    fi
    updates="$updates$id $dst"$'\n'
    count=$((count + 1))
  done <<<"$(pairs)"
  printf '%s' "$updates" | write_lock
  echo "$count stamped, $bad not stamped"
  [ "$bad" -eq 0 ]
}

# ── Arguments ──────────────────────────────────────────────────────────────

WRAPPED=0
STRICT=0
HISTORY=0
LANGS=""
ARGS=()
CMD=${1:-}
[ $# -gt 0 ] && shift
while [ $# -gt 0 ]; do
  case "$1" in
    --wrapped) WRAPPED=1 ;;
    --strict) STRICT=1 ;;
    --from-history) HISTORY=1 ;;
    --langs)
      [ $# -gt 1 ] || die "--langs needs a value"
      LANGS=$2
      shift
      ;;
    -h | --help)
      usage
      exit 0
      ;;
    -*) die "unknown option: $1" ;;
    *) ARGS+=("$1") ;;
  esac
  shift
done

case "$CMD" in
  check | status | diff | stamp)
    enter_root ${ARGS[@]+"${ARGS[@]}"}
    "cmd_$CMD"
    ;;
  -h | --help | help) usage ;;
  *)
    usage >&2
    exit 2
    ;;
esac

#!/usr/bin/env bash
# scripts/smoke-render.sh
# End-to-end check of the artifact CLIs the tap ships. Installs their deps with
# the dep scripts, then renders a slide deck, a PDF and DOCX, an ATS resume, a
# thumbnail, burned-in captions, a GitHub social preview, and HTML cards as PNG.
# Fails on any missing output or failed check.
#
# Usage: bash scripts/smoke-render.sh [workdir]   # default: a fresh temp dir
#        bash scripts/smoke-render.sh --check-links  # installed links only; no installs or renders

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
FIXTURES="$REPO_ROOT/scripts/fixtures/smoke-render"
DEPS=(muvon/slide-deck muvon/doc-export jgm/pandoc typst/typst freedesktop/poppler muvon/office-fonts
  rendercv/rendercv ffmpeg/ffmpeg muvon/video-fonts muvon/video-thumbnail muvon/video-captions
  muvon/ui-fonts muvon/social-preview muvon/html-render)

# Dep scripts link CLIs into ~/.local/bin; later steps need it on PATH too.
export PATH="$HOME/.local/bin:$PATH"

# Don't exercise a stale link from another checkout or the legacy root layout.
check_skill_cli() {
  local cli="$1" target="$REPO_ROOT/$2" link
  link="$(command -v "$cli" || true)"
  if [[ ! -L $link || ! -x $link || $(readlink "$link") != "$target" ]]; then
    echo "FAIL: $cli must link to $target (found ${link:-no command on PATH})" >&2
    return 1
  fi
}

check_skill_links() {
  check_skill_cli slide-deck agents/writer/skills/slide-decks/scripts/deck.py
  check_skill_cli doc-export agents/writer/skills/document-export/scripts/doc_export.py
  check_skill_cli html-render agents/designer/skills/html-graphics/scripts/render.mjs
}

if [[ ${1:-} == --check-links ]]; then
  check_skill_links
  echo "ARTIFACT CLI LINKS OK"
  exit 0
fi

for dep in "${DEPS[@]}"; do
  echo "== dep $dep"
  bash "$REPO_ROOT/deps/$dep.sh"
done
check_skill_links

WORK="${1:-$(mktemp -d)}"
mkdir -p "$WORK"
cd "$WORK"
echo "== working in $WORK"

need_file() {
  [[ -s $1 ]] || {
    echo "FAIL: $1 missing or empty" >&2
    exit 1
  }
}

echo "== slide-deck"
slide-deck new deck.md --title "Churn concentrates in month two"
slide-deck render deck.md --png --pptx
need_file deck.pdf
need_file deck.pptx
compgen -G "deck-png/*.png" >/dev/null || {
  echo "FAIL: no PNG previews" >&2
  exit 1
}

echo "== doc-export"
cp "$FIXTURES/proposal.md" .
doc-export pdf proposal.md -o proposal.pdf --max-pages 2 2>pdf.log
cat pdf.log
# The default Calibri must render as Calibri or its metric clone, never Typst's fallback serif.
if grep -q "fall back" pdf.log; then
  echo "FAIL: PDF fell back to the default font" >&2
  exit 1
fi
doc-export docx proposal.md -o proposal.docx
need_file proposal.docx
doc-export check proposal.pdf --max-pages 2 --text 5

echo "== rendercv"
cp "$FIXTURES/Jane_Doe_CV.yaml" .
rendercv render Jane_Doe_CV.yaml --pdf-path resume.pdf -nohtml -nopng
doc-export check resume.pdf --max-pages 1 --text 4
# Each date must follow its entry in the text layer, not drift to the page end.
pdftotext resume.pdf - | grep -A1 'TU Munich' | grep -q 'Oct 2014' || {
  echo "FAIL: education date detached from its entry in the text layer" >&2
  exit 1
}

echo "== video-thumbnail"
ffmpeg -v error -y -f lavfi -i "testsrc2=s=1920x1080" -frames:v 1 bg.png
video-thumbnail render bg.png -o thumb.jpg --text "I quit my job" --highlight quit --preview thumb-preview.png
need_file thumb.jpg
need_file thumb-preview.png

echo "== video-captions"
ffmpeg -v error -y -f lavfi -i "testsrc2=s=1080x1920:d=3" -f lavfi -i "sine=d=3" -shortest \
  -c:v libx264 -pix_fmt yuv420p -c:a aac clip.mp4
cp "$FIXTURES/words.json" .
video-captions words.json -o captions.ass --video clip.mp4 --burn captioned.mp4
need_file captioned.mp4

echo "== social-preview"
cp "$FIXTURES/mark.svg" .
social-preview -o card.png --preview card-preview.png --name acme --tagline "Two-way sync for Postgres" \
  --badge "Open source · Go · MIT" --install "go install acme.dev/acme@latest" --url github.com/acme/acme \
  --logo mark.svg --accent "#0969da"
need_file card.png
need_file card-preview.png

echo "== html-render"
cp "$FIXTURES/card.html" .
html-render shot card.html -o cards --size 1080x1350 --size 1200x630
need_file cards/card-1080x1350.png
need_file cards/card-1200x630.png
# White text on a dark slide below the first viewport must not be reported as low contrast.
cp "$FIXTURES/carousel.html" .
html-render shot carousel.html -o cards --size 1080x1350 --each .slide | tee carousel.log
need_file cards/carousel-1080x1350-03.png
if grep -q 'low-contrast' carousel.log; then
  echo "FAIL: html-render reported low contrast on the carousel fixture" >&2
  exit 1
fi

echo
echo "ALL RENDERS OK"

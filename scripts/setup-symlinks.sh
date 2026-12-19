#!/usr/bin/env bash
# scripts/setup-symlinks.sh
# Sets up capability default.toml symlinks (always force — this is the canonical default).
# Run after cloning or adding new capabilities. Safe to re-run.
#
# Reports MISSING if the target provider file doesn't exist yet.
# Reports WARN  if a capability dir has no default mapping declared here.

set -euo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CAP_ROOT="$REPO_ROOT/capabilities"

MISSING=0

# link <capability> <provider-file>
# Always force-creates the symlink. Warns if the provider file is absent.
link() {
  local cap="$1"
  local target="$2"
  local dir="$CAP_ROOT/$cap"
  local link="$dir/default.toml"

  if [[ ! -f "$dir/$target" ]]; then
    echo "  MISSING  capabilities/$cap/$target  (provider file not found — create it first)"
    MISSING=$((MISSING + 1))
    return
  fi

  ln -sf "$target" "$link"
  echo "  link     capabilities/$cap/default.toml -> $target"
}

echo "Setting up capability symlinks..."
echo ""

# ── Default provider mappings ─────────────────────────────────────────────────
# core and orchestration use default.toml directly (no provider variants)
link "filesystem-read" "octofs.toml"
link "filesystem-write" "octofs.toml"
link "shell" "octofs.toml"
link "codesearch-semantic" "octocode.toml"
link "codesearch-structural" "octofs.toml"
link "codesearch-graph" "octofs.toml"
link "memory-read" "besydr.toml"
link "memory-write" "besydr.toml"
link "websearch" "duckduckgo.toml"
link "seo-data" "public.toml"
link "versioning" "octofs.toml"
link "programming-python" "uv.toml"
link "programming-rust" "cargo.toml"
link "programming-nodejs" "bun.toml"
link "programming-swift" "swift.toml"
link "docker" "docker.toml"
link "kubernetes" "kubernetes.toml"
link "svelte" "svelte.toml"
link "medical-reference" "medical.toml"
link "market-data" "yfinance.toml"
link "legal-ca" "ansvar.toml"
link "legal-de" "german-law.toml"
link "legal-fr" "ansvar.toml"
link "legal-uk" "legislation-gov-uk.toml"
link "legal-us" "stare.toml"
link "browser" "playwright.toml"
link "messaging-slack" "slack.toml"
link "messaging-discord" "discord.toml"
link "messaging-telegram" "iflow-mcp.toml"
link "messaging-whatsapp" "iflow-mcp.toml"
link "messaging-instagram" "mcpware.toml"
link "messaging-email" "codefuturist.toml"
link "messaging-sms" "twilio.toml"
# ── New capabilities (PR #5) ──────────────────────────────────────────────────
link "calendar" "google-calendar.toml"
link "customer-management" "hubspot.toml"
link "database-postgres" "postgres.toml"
link "database-sqlite" "sqlite.toml"
link "devdocs" "context7.toml"
link "ecommerce" "shopify.toml"
link "edge-hosting" "cloudflare.toml"
link "error-tracking" "sentry.toml"
link "highlights" "readwise.toml"
link "maps" "google-maps.toml"
link "payments" "stripe.toml"
link "scraping" "firecrawl.toml"
link "task-management" "linear.toml"
link "webfetch" "besydr.toml"
link "knowledge" "besydr.toml"
link "board" "besydr.toml"
# ── Video / media production capabilities ────────────────────────────────────
link "video-gen" "fal.toml"
link "voice" "elevenlabs.toml"
link "avatar" "heygen.toml"
link "lipsync" "sync.toml"
link "music" "elevenlabs.toml"
link "composition" "remotion.toml"
link "captions" "faster-whisper.toml"
link "video-editing" "auto-editor.toml"
link "thumbnails" "libass.toml"
link "html-render" "playwright.toml"
link "motion-graphics" "hyperframes.toml"
link "screen-recording" "playwright.toml"
link "social-preview" "typst.toml"
link "stock" "pexels.toml"
link "image-gen" "gpt-image.toml"
link "slides" "marp.toml"
link "documents" "pandoc.toml"
link "resume-render" "rendercv.toml"
link "publish-tiktok" "tiktok-posting.toml"
link "publish-instagram" "meta-instagram.toml"
link "publish-youtube" "upload-post.toml"
link "publish-x" "xdevplatform.toml"
link "producthunt-research" "producthunt.toml"
link "uneed-research" "uneed.toml"
link "devhunt-research" "devhunt.toml"
link "publish-producthunt" "producthunt.toml"
# ── Device automation capabilities ────────────────────────────────────────────
link "device-mobile" "mobile-mcp.toml"
link "device-computer" "desktop-automation.toml"
# ── Octomind runtime capabilities ─────────────────────────────────────────────
link "runtime" "octomind.toml"
# ── Trading capabilities ──────────────────────────────────────────────────────
link "trading-crypto" "binance-futures.toml"
# ── Sales outreach capabilities ───────────────────────────────────────────────
link "lead-enrichment" "apollo.toml"
link "email-sequencer" "instantly.toml"
link "variety" "mcp-variety.toml"
# ─────────────────────────────────────────────────────────────────────────────

# Detect capability dirs that have NO mapping declared above
echo ""
DECLARED=("filesystem-read" "filesystem-write" "shell" "codesearch-semantic" "codesearch-structural" "codesearch-graph" "memory-read" "memory-write" "websearch" "seo-data" "versioning" "core" "orchestration" "runtime" "programming-python" "programming-rust" "programming-nodejs" "programming-swift" "docker" "kubernetes" "svelte" "medical-reference" "market-data" "trading-crypto" "legal-ca" "legal-de" "legal-fr" "legal-uk" "legal-us" "browser" "messaging-slack" "messaging-discord" "messaging-telegram" "messaging-whatsapp" "messaging-instagram" "messaging-email" "messaging-sms" "calendar" "customer-management" "database-postgres" "database-sqlite" "devdocs" "ecommerce" "edge-hosting" "error-tracking" "highlights" "maps" "payments" "scraping" "task-management" "translation" "webfetch" "knowledge" "board" "video-gen" "voice" "avatar" "lipsync" "music" "composition" "captions" "video-editing" "thumbnails" "html-render" "motion-graphics" "screen-recording" "social-preview" "stock" "image-gen" "slides" "documents" "resume-render" "publish-tiktok" "publish-instagram" "publish-youtube" "publish-x" "producthunt-research" "uneed-research" "devhunt-research" "publish-producthunt" "device-mobile" "device-computer" "lead-enrichment" "email-sequencer" "variety")
for dir in "$CAP_ROOT"/*/; do
  cap="$(basename "$dir")"
  found=0
  for d in "${DECLARED[@]}"; do
    [[ $d == "$cap" ]] && found=1 && break
  done
  if [[ $found -eq 0 ]]; then
    echo "  WARN     capabilities/$cap/ has no default mapping in setup-symlinks.sh"
  fi
done

echo ""
if [[ $MISSING -gt 0 ]]; then
  echo "⚠️  $MISSING provider file(s) missing — add them before running bin/load."
  exit 1
fi

echo "✅ All symlinks set. To switch a provider:"
echo "   ln -sf <provider>.toml capabilities/<name>/default.toml"

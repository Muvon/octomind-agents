# SEO MCP Providers: Keyword Data, Public Research and Search Console

The default is `public.toml`: it adds no server, so SEO work uses the agent's own `websearch` and `webfetch` providers (keyless DuckDuckGo search and public-page inspection unless the user picked others). It does not supply monthly volume, keyword difficulty, backlink metrics, DR, or observed AI answers. Both SEO agents and the GEO/keyword-research skills use this baseline without credentials. A second search server here would collide with any websearch provider other than DuckDuckGo.

## Choose a provider

Users select one provider with `[capabilities] seo-data = "<provider>"` in their own Octomind configuration. Manifests only name `seo-data`. No provider is chosen just because a credential exists. Missing variables withhold the provider that needs them; separately declared websearch/webfetch remain available.

| Provider | Evidence | Authentication and access |
|---|---|---|
| `public` (default) | Public pages and search discovery | Keyless; upstream search may rate-limit |
| `dataforseo` / `dataforseo-key` | Keyword, SERP, competitor, backlink API data, and API-captured AI answers with citations | OAuth or `DATAFORSEO_AUTH`; pay-per-use |
| `ahrefs` / `ahrefs-key` | Ahrefs keywords, backlinks and actual Ahrefs DR | OAuth or `AHREFS_MCP_TOKEN`; eligible paid plan/units; check client eligibility |
| `semrush` / `semrush-key` | Keyword, domain and backlink reports | OAuth or `SEMRUSH_API_KEY`; eligible subscription and API units |
| `seranking` / `seranking-key` | Keywords, SERPs, backlinks and domain data | OAuth or `SERANKING_API_KEY`; SE Ranking/SE Visible API entitlement |
| `serpstat` | Keyword, domain and backlink research | `SERPSTAT_API_TOKEN`; official npm MCP, API-enabled plan (documented Team+); research categories only |
| `serpstat-oauth` | Keyword metrics and suggestions, domain keywords and competitors, backlink summaries, referring domains, and credit balance | Hosted OAuth; explicit read-only tool list; API credits may apply |
| `search-console` | Authorized first-party performance and URL inspection | `GOOGLE_APPLICATION_CREDENTIALS`: absolute path to private service-account JSON; enable API and grant property access |
| `free-seo` (experimental) | Autocomplete suggestions and relative Trends | Keyless for exposed tools; third-party Git-pinned server, Python 3.11 via uv; unofficial endpoints, no volume guarantee |

Search Console is a community MCP wrapper around Google's API, not a Google-published MCP server. Its credential file must remain outside version control. The registry exposes only read tools and excludes `submit_sitemap`; Google's `webmasters.readonly` OAuth scope is used upstream. It is complementary to competitor data, not an equivalent replacement. Search Console's Generative AI performance report shows impressions, not clicks, for AI Overviews and AI Mode, and Web totals also include these features; don't infer AI-specific clicks from either.

The experimental free-seo profile exposes `suggest`, `trends_compare`, and `trends_related`, not Bing tools, volume estimates, storage helpers, or crawl expansion. Upstream Bing support requires `FREE_SEO_BING_API_KEY` but is not enabled here. Trends is relative interest, not monthly demand. Autocomplete/Trends can fail or rate-limit; do not solve CAPTCHAs or treat unavailable data as zero. The full Git commit is pinned; transitive dependencies follow upstream constraints.

## Authentication and safety

The hosted providers use Octomind's native HTTP MCP OAuth discovery. On first connection, sign in and review the account and permissions in your browser. For integrations that already inject a credential, choose the matching `-key` provider in your Octomind config (for example, `seo-data = "semrush-key"` under `[capabilities]`). Do not add auth headers to the OAuth providers.

The `-key` variants retain the vendor's documented headers:

- Ahrefs: `Authorization: Bearer <MCP token>` at `https://api.ahrefs.com/mcp/mcp`. Generate an MCP-scoped key in Ahrefs account settings; its external endpoint is for permitted AI clients, not custom API scripts/bridges. Confirm Octomind client eligibility with Ahrefs before use.
- Semrush: `Authorization: Apikey <API key>` at `https://mcp.semrush.com/v2/mcp`.
- SE Ranking: `X-Api-Key: <API key>` at `https://api.seranking.com/mcp`. Only `Authorization` suppresses Octomind's OAuth discovery; this legacy header does not guarantee a headless connection.
- DataForSEO: `Authorization: Basic <token>` at `https://mcp.dataforseo.com/v3/mcp`. The token is the base64 of the API login and password, shown on the API Access page.
`serpstat` remains the local npm provider and reads `SERPSTAT_API_TOKEN`, not `SERPSTAT_API_KEY`. Select `serpstat-oauth` for browser sign-in without an API token or a local install; its tool list is narrower than the local provider's research categories.

Secrets are injected through `env`/`headers`, never arguments. Offline resolution preserves placeholders; it does not authenticate. Hosted providers need no local dep scripts.

Inspect the connected tool schemas and endpoint docs, confirm report scope/budget before billable calls, and record provider, endpoint, locale, retrieval time, and returned cost. No publishing, project mutations, sitemap submission, profile claims, or paid scan starts without separate explicit authorization. Serpstat excludes non-research categories. Only Ahrefs supplies Ahrefs DR; other authority/difficulty scores are provider-specific. Provider data is not an observed ChatGPT/AI Overview/UI answer unless the exact surface and capture method establish it.

## Validation

Run `bash scripts/setup-symlinks.sh`, `bash scripts/lint-capabilities.sh capabilities/seo-data`, `python3 scripts/test-seo-providers.py`, `bash scripts/validate-capabilities.sh`, and `scripts/mcp-versions.sh test seo-data`.

MCP initialization and tools/list do not prove authenticated data access, current API entitlements, endpoint reliability, or successful paid calls. Hosted endpoints require an authorized native client smoke test with the user's credentials; do not issue billable requests just to validate wiring.

## Sources

- Ahrefs: https://docs.ahrefs.com/mcp/docs/introduction.md and https://docs.ahrefs.com/mcp/docs/manus.md
- Semrush: https://developer.semrush.com/api/v4/semrush-mcp/server-setup/
- SE Ranking: https://seranking.com/api/integrations/mcp
- DataForSEO: https://dataforseo.com/help-center/connecting-the-remote-dataforseo-mcp-server-using-oauth
- Serpstat: https://github.com/SerpstatGlobal/serpstat-mcp-server-js and https://api-docs.serpstat.com/mcp/tools-reference.md
- Search Console wrapper: https://www.npmjs.com/package/mcp-server-gsc
- Search Console authorization: https://developers.google.com/webmaster-tools/v1/how-tos/authorizing
- Experimental source: https://github.com/JohnWayneeee/free-seo-mcp

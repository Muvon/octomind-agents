# firecrawl/firecrawl

Firecrawl web scraping and data extraction MCP server. Scrape pages, crawl sites, search the web, and extract structured data.

## MCP Server

- **Package**: `firecrawl-mcp`
- **Transport**: stdio
- **Command**: `npx -y firecrawl-mcp`

## Authentication

API key

| Variable | Required | Description |
|----------|----------|-------------|
| `FIRECRAWL_API_KEY` | Yes | API key from firecrawl.dev/app/api-keys |
| `FIRECRAWL_API_URL` | No | Custom endpoint for self-hosted |

## Available Tools

| Tool | Description |
|------|-------------|
| `firecrawl_scrape` | Scrape single URL |
| `firecrawl_batch_scrape` | Scrape multiple URLs |
| `firecrawl_map` | Discover site URLs |
| `firecrawl_crawl` | Multi-page crawl |
| `firecrawl_search` | Web search |
| `firecrawl_credit_usage` | Remaining API credits |

## Configuration Example

Select the hosted provider in your Octomind config and sign in with browser OAuth:

```toml
[capabilities]
scraping = "firecrawl"
```

Use `firecrawl-key` to keep the pinned stdio server and `FIRECRAWL_API_KEY`. The hosted provider exposes scrape, crawl, crawl status, mapping, and search.

**Notes:** Paid service with credit system. Supports JSON schema for structured extraction.

## Links

- [Homepage](https://github.com/firecrawl/firecrawl-mcp-server)

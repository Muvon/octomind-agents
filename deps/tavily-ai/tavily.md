# tavily-ai/tavily

Tavily AI-powered web search MCP server. Real-time search, content extraction, site mapping, and systematic crawling.

## MCP Server

- **Package**: `tavily-mcp`
- **Transport**: stdio
- **Command**: `npx -y tavily-mcp`

## Authentication

API key

| Variable | Required | Description |
|----------|----------|-------------|
| `TAVILY_API_KEY` | Yes | API key from tavily.com |

## Available Tools

| Tool | Description |
|------|-------------|
| `tavily_search` | Web search |
| `tavily_extract` | Extract page content |
| `tavily_map` | Map site URLs |
| `tavily_crawl` | Systematic crawl |

## Configuration Example

Select the hosted provider in your Octomind config and sign in with browser OAuth:

```toml
[capabilities]
websearch = "tavily"
```

Use `tavily-key` to keep the pinned stdio server and `TAVILY_API_KEY`. DuckDuckGo remains the default for `websearch`.

## Links

- [Homepage](https://github.com/tavily-ai/tavily-mcp)

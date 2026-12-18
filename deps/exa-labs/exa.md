# exa-labs/exa

Exa AI-powered web search MCP server. Semantic search, code search, company research, and webpage content extraction.

## MCP Server

- **Package**: `exa-mcp-server`
- **Transport**: stdio
- **Command**: `npx -y exa-mcp-server`

## Authentication

API key

| Variable | Required | Description |
|----------|----------|-------------|
| `EXA_API_KEY` | Yes | API key from dashboard.exa.ai/api-keys |

## Available Tools

| Tool | Description |
|------|-------------|
| `web_search_exa` | Web search |
| `get_code_context_exa` | Code search (GitHub/StackOverflow) |
| `crawling_exa` | Extract webpage content |
| `web_search_advanced_exa` | Advanced filtered search (disabled by default) |

## Configuration Example

Select the hosted provider in your Octomind config and sign in with browser OAuth:

```toml
[capabilities]
websearch = "exa"
```

Use `exa-key` to keep the pinned stdio server and `EXA_API_KEY`. Both tap providers expose only `web_search_exa`; DuckDuckGo remains the default for `websearch`.

## Links

- [Homepage](https://github.com/exa-labs/exa-mcp-server)

# readwise/readwise

Readwise MCP server. Access reading highlights, books, articles, and documents.

## MCP Server

- **Package**: `readwise-mcp-enhanced`
- **Transport**: stdio
- **Command**: `npx -y readwise-mcp-enhanced`

## Authentication

API key

| Variable | Required | Description |
|----------|----------|-------------|
| `READWISE_TOKEN` | Yes | Access token from readwise.io |

## Available Tools

| Tool | Description |
|------|-------------|
| `search_highlights` | Search reading highlights |
| `get_books` | List books and articles |
| `get_documents` | Access documents |

## Configuration Example

Select the hosted provider in your Octomind config and sign in with browser OAuth:

```toml
[capabilities]
highlights = "readwise-oauth"
```

The default `readwise` provider still uses `READWISE_TOKEN` and the existing stdio tools. The hosted option only searches and lists highlights; it does not expose Reader tools or write access.

## Links

- [Homepage](https://github.com/IAmAlexander/readwise-mcp)

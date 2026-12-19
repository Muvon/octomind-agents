# upstash/context7

Context7 MCP server. Access up-to-date library documentation and code examples for any programming library.

## MCP Server

- **Package**: `@upstash/context7-mcp`
- **Transport**: stdio
- **Command**: `npx -y @upstash/context7-mcp`

## Authentication

None for basic use (API key for higher rate limits via context7.com/dashboard)

| Variable | Required | Description |
|----------|----------|-------------|
| — | — | No environment variables required |

## Available Tools

| Tool | Description |
|------|-------------|
| `resolve-library-id` | Find library by name |
| `query-docs` | Query library documentation |

## Configuration Example

Select the hosted provider in your Octomind config and sign in with browser OAuth:

```toml
[capabilities]
devdocs = "context7-oauth"
```

The default `context7` provider still runs locally without signing in. The hosted OAuth option exposes the same core documentation tools.

**Notes:** Setup: npx ctx7 setup. Free tier available.

## Links

- [Homepage](https://github.com/upstash/context7-mcp)

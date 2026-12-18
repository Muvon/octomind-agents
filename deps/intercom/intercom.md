# intercom/intercom

Intercom customer support MCP server. Manage support tickets and customer conversations.

## MCP Server

The companion dependency script supports the local stdio package below, not the hosted endpoint.

- **Package**: `@iflow-mcp/mcp-intercom`
- **Transport**: stdio
- **Command**: `npx -y @iflow-mcp/mcp-intercom`

## Authentication

Access token

| Variable | Required | Description |
|----------|----------|-------------|
| `INTERCOM_ACCESS_TOKEN` | Yes | Intercom access token |

## Available Tools

| Tool | Description |
|------|-------------|
| `*Auto-discovered*` | Customer support ticket management |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official Intercom endpoint](https://developers.intercom.com/docs/guides/mcp) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed. EU workspaces use `https://mcp.eu.intercom.com/mcp`.

```toml
[[mcp.servers]]
name = "intercom-oauth"
type = "http"
url = "https://mcp.intercom.com/mcp"
timeout_seconds = 60
tools = []
```

### Local stdio

```toml
[[mcp.servers]]
name = "intercom"
type = "stdio"
command = "npx"
args = ["-y", "@iflow-mcp/mcp-intercom"]
timeout_seconds = 60
env = { INTERCOM_ACCESS_TOKEN = "your-value" }
tools = []
```

## Links

- [Homepage](https://www.npmjs.com/package/@iflow-mcp/mcp-intercom)

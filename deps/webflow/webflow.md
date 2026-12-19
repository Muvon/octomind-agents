# webflow/webflow

Official Webflow CMS MCP server. Manage sites, pages, collections, and CMS content.

## MCP Server

The companion dependency script supports the local stdio package below, not the hosted endpoint.

- **Package**: `webflow-mcp-server`
- **Transport**: stdio
- **Command**: `npx -y webflow-mcp-server@latest`

## Authentication

The local server uses an API token.

| Variable | Required | Description |
|----------|----------|-------------|
| `WEBFLOW_TOKEN` | Yes | API token from Webflow API Playground |

## Available Tools

| Tool | Description |
|------|-------------|
| `*Auto-discovered*` | Webflow Data API — sites, pages, collections, CMS |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official Webflow endpoint](https://developers.webflow.com/mcp/reference/getting-started) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed. EU workspaces use `https://mcp.eu.webflow.com/mcp`.

```toml
[[mcp.servers]]
name = "webflow-oauth"
type = "http"
url = "https://mcp.webflow.com/mcp"
timeout_seconds = 60
tools = []
```

### Local stdio

```toml
[[mcp.servers]]
name = "webflow"
type = "stdio"
command = "npx"
args = ["-y", "webflow-mcp-server"]
timeout_seconds = 60
env = { WEBFLOW_TOKEN = "your-value" }
tools = []
```

**Notes:** Official Webflow package. Requires Node.js 22.3.0+.

## Links

- [Homepage](https://www.npmjs.com/package/webflow-mcp-server)

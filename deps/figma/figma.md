# figma/figma

Figma design system MCP server. Read Figma files, access components, variables, and design tokens for design-to-code workflows.

## MCP Server

The companion dependency script supports the local stdio package below, not the hosted endpoint.

- **Package**: `figma-developer-mcp`
- **Transport**: stdio
- **Command**: `npx -y figma-developer-mcp`

## Authentication

Figma Personal Access Token

| Variable | Required | Description |
|----------|----------|-------------|
| `FIGMA_API_TOKEN` | Yes | Personal access token from Figma |

## Available Tools

| Tool | Description |
|------|-------------|
| `get_file` | Read Figma file |
| `get_components` | List components |
| `get_variables` | Get design variables |
| `get_styles` | Get design styles |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official Figma endpoint](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed. Figma restricts connections to clients in its MCP catalog; Octomind access is not confirmed.

```toml
[[mcp.servers]]
name = "figma-oauth"
type = "http"
url = "https://mcp.figma.com/mcp"
timeout_seconds = 60
tools = []
```

### Local stdio

```toml
[[mcp.servers]]
name = "figma"
type = "stdio"
command = "npx"
args = ["-y", "figma-developer-mcp"]
timeout_seconds = 60
env = { FIGMA_API_TOKEN = "your-value" }
tools = []
```

**Notes:** Rate limited by Figma API.

## Links

- [Homepage](https://www.npmjs.com/package/figma-developer-mcp)

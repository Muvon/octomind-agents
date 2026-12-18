# vercel/vercel

Vercel deployment and project management MCP server.

## MCP Server

The companion dependency script supports the local stdio package below, not the hosted endpoint.

- **Package**: `vercel-mcp` (community package)
- **Transport**: stdio
- **Command**: `npx -y vercel-mcp@0.0.7` plus a `VERCEL_API_KEY=…` argument

## Authentication

The community package only reads `VERCEL_API_KEY=…` from its command-line arguments, not `VERCEL_TOKEN` from the environment. That can expose the token in the process list; prefer hosted OAuth.

## Available Tools

| Tool | Description |
|------|-------------|
| `*Auto-discovered*` | Deployment, project management tools |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official Vercel endpoint](https://vercel.com/docs/agent-resources/vercel-mcp) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed.

```toml
[[mcp.servers]]
name = "vercel-oauth"
type = "http"
url = "https://mcp.vercel.com/"
timeout_seconds = 60
tools = []
```

## Links

- [Homepage](https://www.npmjs.com/package/vercel-mcp)

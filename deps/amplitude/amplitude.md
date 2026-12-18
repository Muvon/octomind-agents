# amplitude/amplitude

Amplitude product analytics MCP server. Query charts, dashboards, cohorts, experiments, and user feedback insights.

## MCP Server

Amplitude hosts this server over Streamable HTTP. The companion script only provides `npx`; it is not needed for this endpoint.

## Authentication

Sign in with your Amplitude account via OAuth; no API token or environment variable is needed.

## Available Tools

| Tool | Description |
|------|-------------|
| `search` | Discovery search |
| `query_chart` | Query chart data |
| `get_dashboard` | Get dashboard |
| `get_cohorts` | Get cohorts |
| `create_chart` | Create charts |
| `get_feedback_insights` | Feedback insights |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official Amplitude endpoint](https://amplitude.com/docs/amplitude-ai/amplitude-mcp) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed. EU organizations use `https://mcp.eu.amplitude.com/mcp`.

```toml
[[mcp.servers]]
name = "amplitude-oauth"
type = "http"
url = "https://mcp.amplitude.com/mcp"
timeout_seconds = 60
tools = []
```

## Links

- [Homepage](https://amplitude.com/docs/amplitude-ai/amplitude-mcp)

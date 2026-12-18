# datadog/datadog

Datadog monitoring and observability MCP server. Query metrics, logs, incidents, hosts, downtimes, and RUM data.

## MCP Server

The companion dependency script supports the local stdio package below, not the hosted endpoint.

- **Package**: `@winor30/mcp-server-datadog`
- **Transport**: stdio
- **Command**: `npx -y @winor30/mcp-server-datadog`

## Authentication

API key + Application key

| Variable | Required | Description |
|----------|----------|-------------|
| `DATADOG_API_KEY` | Yes | Datadog API key |
| `DATADOG_APP_KEY` | Yes | Datadog Application key |
| `DATADOG_SITE` | No | Site endpoint (e.g. datadoghq.eu) |

## Available Tools

| Tool | Description |
|------|-------------|
| `list_incidents` | List incidents |
| `get_monitors` | Get monitors |
| `query_metrics` | Query metrics |
| `get_logs` | Get logs |
| `list_dashboards` | List dashboards |
| `list_hosts` | List hosts |
| `schedule_downtime` | Schedule downtime |
| `get_rum_events` | RUM events |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official Datadog endpoint](https://docs.datadoghq.com/mcp_server/setup/) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed. This example is for US1; use the endpoint for your Datadog site.

```toml
[[mcp.servers]]
name = "datadog-oauth"
type = "http"
url = "https://mcp.datadoghq.com/api/unstable/mcp-server/mcp"
timeout_seconds = 60
tools = []
```

### Local stdio

```toml
[[mcp.servers]]
name = "datadog"
type = "stdio"
command = "npx"
args = ["-y", "@winor30/mcp-server-datadog"]
timeout_seconds = 60
env = { DATADOG_API_KEY = "your-value", DATADOG_APP_KEY = "your-value", DATADOG_SITE = "your-value" }
tools = []
```

**Notes:** 20 tools including RUM (Real User Monitoring).

## Links

- [Homepage](https://www.npmjs.com/package/@winor30/mcp-server-datadog)

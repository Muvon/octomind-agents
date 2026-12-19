# atlassian/jira

Jira Data Center MCP server. Issue tracking, project management, comments, and workflow operations.

## MCP Server

The companion dependency script supports the local stdio package below, not the hosted endpoint.

- **Package**: `@atlassian-dc-mcp/jira`
- **Transport**: stdio
- **Command**: `npx -y @atlassian-dc-mcp/jira`

## Authentication

API token

| Variable | Required | Description |
|----------|----------|-------------|
| `JIRA_URL` | Yes | Jira instance URL |
| `JIRA_EMAIL` | Yes | User email |
| `JIRA_API_TOKEN` | Yes | API token |

## Available Tools

| Tool | Description |
|------|-------------|
| `*Auto-discovered*` | Issue tracking, projects, workflows tools |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official Atlassian endpoint](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed. This is for Jira Cloud, not Jira Data Center.

```toml
[[mcp.servers]]
name = "jira-cloud-oauth"
type = "http"
url = "https://mcp.atlassian.com/v2/mcp"
timeout_seconds = 60
tools = []
```

### Local stdio

```toml
[[mcp.servers]]
name = "jira"
type = "stdio"
command = "npx"
args = ["-y", "@atlassian-dc-mcp/jira"]
timeout_seconds = 60
env = { JIRA_URL = "your-value", JIRA_EMAIL = "your-value", JIRA_API_TOKEN = "your-value" }
tools = []
```

**Notes:** The local package is specifically for Jira Data Center.

## Links

- [Homepage](https://www.npmjs.com/package/@atlassian-dc-mcp/jira)

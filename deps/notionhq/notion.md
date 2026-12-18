# notionhq/notion

Official Notion MCP server. Query data sources, manage pages, edit content in Markdown, search, and manage comments.

## MCP Server

The companion dependency script supports the local stdio package below, not the hosted endpoint.

- **Package**: `@notionhq/notion-mcp-server`
- **Transport**: stdio
- **Command**: `npx @notionhq/notion-mcp-server`

## Authentication

Notion integration token (Bearer)

| Variable | Required | Description |
|----------|----------|-------------|
| `NOTION_TOKEN` | Yes | Integration token (ntn_****) |

## Available Tools

| Tool | Description |
|------|-------------|
| `query` | Query data sources |
| `retrieve_page` | Get page |
| `create_page` | Create page |
| `update_page` | Update page |
| `search` | Search by title/ID |
| `create_comment` | Add comment |
| `list_templates` | List templates |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official Notion endpoint](https://developers.notion.com/guides/mcp/get-started-with-mcp) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed.

```toml
[[mcp.servers]]
name = "notion-oauth"
type = "http"
url = "https://mcp.notion.com/mcp"
timeout_seconds = 60
tools = []
```

### Local stdio

```toml
[[mcp.servers]]
name = "notion"
type = "stdio"
command = "npx"
args = ["-y", "@notionhq/notion-mcp-server"]
timeout_seconds = 60
env = { NOTION_TOKEN = "your-value" }
tools = []
```

**Notes:** Official Notion package. 22 tools. HTTP transport: --transport http. May sunset in favor of remote Notion MCP.

## Links

- [Homepage](https://www.npmjs.com/package/@notionhq/notion-mcp-server)

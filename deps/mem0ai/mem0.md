# mem0ai/mem0

Mem0 persistent AI memory MCP server. Store, search, update, and manage memories with graph support.

## MCP Server

The companion dependency script supports the local stdio package below, not the hosted endpoint.

- **Package**: `mem0-mcp-server` (PyPI)
- **Transport**: stdio
- **Command**: `uvx mem0-mcp-server==0.2.1`

## Authentication

API key

| Variable | Required | Description |
|----------|----------|-------------|
| `MEM0_API_KEY` | Yes | Mem0 platform API key |

## Available Tools

| Tool | Description |
|------|-------------|
| `add_memory` | Store memory |
| `search_memories` | Search memories |
| `get_memories` | List memories |
| `update_memory` | Update memory |
| `delete_memory` | Delete memory |
| `list_entities` | List entities |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official Mem0 endpoint](https://docs.mem0.ai/platform/mem0-mcp) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed.

```toml
[[mcp.servers]]
name = "mem0-oauth"
type = "http"
url = "https://mcp.mem0.ai/mcp/"
timeout_seconds = 60
tools = []
```

### Local stdio

```toml
[[mcp.servers]]
name = "mem0"
type = "stdio"
command = "uvx"
args = ["mem0-mcp-server==0.2.1"]
timeout_seconds = 60
env = { MEM0_API_KEY = "your-value" }
tools = []
```

**Notes:** Python-based. Repository archived — Mem0 now offers official cloud-hosted MCP server.

## Links

- [Homepage](https://github.com/mem0ai/mem0-mcp)

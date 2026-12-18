# deepl/deepl

Official DeepL translation MCP server. Text and document translation supporting 30+ languages.

## MCP Server

The companion dependency script supports the local stdio package below, not the hosted endpoint.

- **Package**: `deepl-mcp-server`
- **Transport**: stdio
- **Command**: `npx -y deepl-mcp-server`

## Authentication

API key

| Variable | Required | Description |
|----------|----------|-------------|
| `DEEPL_API_KEY` | Yes | API key from deepl.com |

## Available Tools

| Tool | Description |
|------|-------------|
| `translate_text` | Translate text between languages |
| `translate_document` | Translate documents (PDF, DOCX, PPTX) |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official DeepL endpoint](https://developers.deepl.com/docs/mcp) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed.

```toml
[[mcp.servers]]
name = "deepl-oauth"
type = "http"
url = "https://mcp.deepl.com/v1/mcp"
timeout_seconds = 60
tools = []
```

### Local stdio

```toml
[[mcp.servers]]
name = "deepl"
type = "stdio"
command = "npx"
args = ["-y", "deepl-mcp-server"]
timeout_seconds = 60
env = { DEEPL_API_KEY = "your-value" }
tools = []
```

**Notes:** Official DeepL package (published by deepl-com).

## Links

- [Homepage](https://github.com/DeepLcom/deepl-mcp-server)

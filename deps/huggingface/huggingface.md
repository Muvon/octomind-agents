# huggingface/huggingface

Hugging Face Hub MCP server. Access ML models, datasets, Spaces, and Gradio apps.

## MCP Server

The companion dependency script supports the local stdio package below, not the hosted endpoint.

- **Package**: `@llmindset/hf-mcp-server`
- **Transport**: stdio
- **Command**: `npx @llmindset/hf-mcp-server`

## Authentication

Hugging Face Token

| Variable | Required | Description |
|----------|----------|-------------|
| `DEFAULT_HF_TOKEN` | No | Fallback HF token (dev/test only) |

## Available Tools

| Tool | Description |
|------|-------------|
| `*Auto-discovered*` | Model access, dataset operations, Space deployment, Hub collaboration |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official Hugging Face endpoint](https://huggingface.co/docs/hub/agents-overview) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed. Keep `?login` to require OAuth rather than connect anonymously.

```toml
[[mcp.servers]]
name = "huggingface-oauth"
type = "http"
url = "https://huggingface.co/mcp?login"
timeout_seconds = 60
tools = []
```

### Local stdio

```toml
[[mcp.servers]]
name = "huggingface"
type = "stdio"
command = "npx"
args = ["-y", "@llmindset/hf-mcp-server"]
timeout_seconds = 60
env = { DEFAULT_HF_TOKEN = "your-value" }
tools = []
```

**Notes:** The local server dashboard runs on port 3000.

## Links

- [Homepage](https://github.com/huggingface/hf-mcp-server)

# heygen/heygen

HeyGen MCP server. Generate AI-avatar talking-head videos for ads, UGC, and translation. Best-in-class for performance-ad UGC.

## MCP Server

- **Package**: `heygen-mcp (PyPI)`
- **Transport**: stdio
- **Command**: `uvx --with 'mcp<2' heygen-mcp`

## Authentication

API key

| Variable | Required | Description |
|----------|----------|-------------|
| `HEYGEN_API_KEY` | Yes | HeyGen API key from app.heygen.com → Space Settings → API |

## Available Tools

| Tool | Description |
|------|-------------|
| `generate_avatar_video` | Generate an avatar video |
| `get_avatar_video_status` | Poll generation status |
| `get_avatar_groups` | List avatar groups |
| `get_avatars_in_avatar_group` | Browse avatars in a group |
| `get_voices` | List voices |
| `get_remaining_credits` | Check remaining credits |

## Configuration Example

Select the hosted provider in your Octomind config and sign in with browser OAuth:

```toml
[capabilities]
avatar = "heygen-oauth"
```

The default `heygen` provider still uses `HEYGEN_API_KEY` and the existing stdio tools. The hosted option uses the HeyGen web account and different tool names, such as `create_video_from_avatar` and `get_video`; it does not expose a dedicated credits tool.

**Notes:** Paid plans start at $29/mo (Creator). Generation is async; poll status.

## Links

- [HeyGen API docs](https://docs.heygen.com/)
- [API key dashboard](https://app.heygen.com/settings)

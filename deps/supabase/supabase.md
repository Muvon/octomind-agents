# supabase/supabase

Supabase MCP server. Manage projects, databases, migrations, Edge Functions, storage, and access documentation.

## MCP Server

Supabase hosts this server over Streamable HTTP. The companion script only provides `npx`; it is not needed for this endpoint.

## Authentication

Sign in with your Supabase account via OAuth; no API token or environment variable is needed for the hosted server.

## Available Tools

| Tool | Description |
|------|-------------|
| `manage_projects` | Project operations |
| `manage_tables` | Table operations |
| `run_migrations` | Database migrations |
| `run_sql` | Execute SQL |
| `manage_edge_functions` | Edge Functions |
| `search_docs` | Documentation search |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official Supabase endpoint](https://supabase.com/docs/guides/ai-tools/mcp) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed. Use `?project_ref=…&read_only=true` to scope access to a single project and restrict writes. Avoid connecting to production data.

```toml
[[mcp.servers]]
name = "supabase-oauth"
type = "http"
url = "https://mcp.supabase.com/mcp"
timeout_seconds = 60
tools = []
```

### Local development

For the Supabase CLI's local stack, use `http://localhost:54321/mcp` over HTTP instead. It is a separate endpoint and does not use browser OAuth.

## Links

- [Homepage](https://www.npmjs.com/package/@supabase/mcp-server-supabase)

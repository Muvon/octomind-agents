# linear-app/linear

Linear project management MCP server. Find, create, and update issues, projects, and comments.

## MCP Server

- **Package**: `@tacticlaunch/mcp-linear`
- **Transport**: stdio
- **Command**: `npx -y @tacticlaunch/mcp-linear`

## Authentication

The pinned stdio provider authenticates with a Linear API key.

| Variable | Required | Description |
|----------|----------|-------------|
| `LINEAR_API_KEY` | Yes | Linear API key |

## Available Tools

| Tool | Description |
|------|-------------|
| `find_issues` | Search issues |
| `create_issue` | Create issue |
| `update_issue` | Update issue |
| `manage_projects` | Project management |
| `add_comment` | Add comment |

## Configuration Example

Select the hosted provider in your Octomind config and sign in with browser OAuth:

```toml
[capabilities]
task-management = "linear-oauth"
```

The default `linear` provider keeps the pinned stdio server, `LINEAR_API_KEY`, and comment tools. The hosted provider does not expose comments and uses `save_issue` instead of `create_issue` or `update_issue`.

## Links

- [Homepage](https://linear.app/docs/mcp.md)

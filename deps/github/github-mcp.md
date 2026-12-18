# github/github-mcp

GitHub repositories, issues, and pull requests via the optional `github` provider for `versioning`.

## MCP Server

- **Package**: `@modelcontextprotocol/server-github@2025.4.8`
- **Transport**: stdio
- **Command**: `npx -y @modelcontextprotocol/server-github@2025.4.8`

This dependency ensures `npx` is available; it does not install GitHub's native `github-mcp-server` binary.

## Authentication

The tap's npm provider requires a GitHub personal access token (PAT) in `GITHUB_PERSONAL_ACCESS_TOKEN`; it does not run the browser OAuth flow. Set the variable in the environment that launches Octomind, and grant only the repository access and permissions you need.

## Available Tools

| Tool | Description |
|------|-------------|
| `get_file_contents` | Read file |
| `create_issue` | Create issue |
| `create_pull_request` | Create PR |
| `list_commits` | List commits |
| `search_code` | Search code |
| `list_pull_requests` | List pull requests |

## Configuration Example

Select the existing provider in your Octomind config:

```toml
[capabilities]
versioning = "github"
```

This selects the following server wiring (do not add it to an agent manifest):

```toml
[[mcp.servers]]
name = "github"
type = "stdio"
command = "npx"
args = ["-y", "@modelcontextprotocol/server-github@2025.4.8"]
timeout_seconds = 60
env = { GITHUB_PERSONAL_ACCESS_TOKEN = "{{ENV:GITHUB_PERSONAL_ACCESS_TOKEN}}" }
tools = []
```

## Optional: Native stdio OAuth

If you already have an official `github-mcp-server` binary that supports OAuth, configure a local MCP client to launch it over stdio:

```bash
github-mcp-server stdio
```

Leave `GITHUB_PERSONAL_ACCESS_TOKEN` unset for that process: a PAT takes precedence and skips OAuth. On `github.com`, official builds include a registered app, so no client ID is needed. For GitHub Enterprise Server or `ghe.com`, set the HTTPS host with `--gh-host` or `GITHUB_HOST` and pass `--oauth-client-id` for an app registered on that host (and a client secret if the app requires one). A custom app used on `github.com` also needs its own client ID. Register the native loopback callback as `http://localhost/callback`.

On first use, the server opens the browser for you to authorize access and receives the authorization code through a local loopback callback using PKCE. This requires someone to approve access in a browser and, for the browser callback flow, a browser that can reach the local callback. If the server cannot open the browser, a client that supports MCP URL elicitation can show the authorization link outside the model context; otherwise the link may appear in a tool response. If the callback flow is unavailable, the upstream device-code fallback still requires someone to authorize. The server keeps OAuth tokens in memory only, so restarting it requires signing in again.

This is a separate client setup, not a change to the tap's npm provider or to hosted HTTP authentication.

## Links

- [Homepage](https://github.com/github/github-mcp-server)
- [GitHub's local stdio OAuth guide](https://raw.githubusercontent.com/github/github-mcp-server/main/docs/oauth-login.md)

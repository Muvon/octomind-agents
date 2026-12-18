# gitlab/gitlab

GitLab integration MCP server. Manage repositories, merge requests, issues, and CI/CD pipelines.

## MCP Server

- **Package**: `@modelcontextprotocol/server-gitlab`
- **Transport**: stdio
- **Command**: `npx -y @modelcontextprotocol/server-gitlab`

## Authentication

Personal Access Token

| Variable | Required | Description |
|----------|----------|-------------|
| `GITLAB_API_URL` | For self-managed instances | GitLab API URL |
| `GITLAB_PERSONAL_ACCESS_TOKEN` | Yes | Personal access token |

## Available Tools

| Tool | Description |
|------|-------------|
| `search_repositories` | Find repositories |
| `get_file_contents` | Read repository files |
| `create_issue` | Create an issue |
| `create_merge_request` | Create a merge request |

## Configuration Example

Select the hosted provider in your Octomind config and sign in with browser OAuth:

```toml
[capabilities]
versioning = "gitlab-oauth"
```

Use `gitlab` to keep the pinned stdio server and configure `GITLAB_PERSONAL_ACCESS_TOKEN` and `GITLAB_API_URL` for a self-managed instance. The hosted option connects only to GitLab.com and exposes only project, branch, and repository-file reads.

**Notes:** Supports self-hosted GitLab and gitlab.com.

## Links

- [Homepage](https://github.com/modelcontextprotocol/servers-archived/tree/main/src/gitlab)

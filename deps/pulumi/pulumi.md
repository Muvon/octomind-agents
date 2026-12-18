# pulumi/pulumi

Official Pulumi Infrastructure as Code MCP server. Manage stacks, search resources, enforce policies, and deploy to AWS.

## MCP Server

Pulumi offers a hosted Streamable HTTP server and a separate local stdio server. The companion dependency script provides `npx` for the local `@pulumi/mcp-server` package only; local tooling also requires the Pulumi CLI.

## Authentication

The hosted server starts a browser OAuth flow. In that flow, provide a Pulumi access token and choose your organization. For local Pulumi Cloud operations, set `PULUMI_ACCESS_TOKEN`.

## Available Tools

| Tool | Description |
|------|-------------|
| `get-stacks` | List stacks |
| `resource-search` | Search resources |
| `get-policy-violations` | Policy violations |
| `deploy-to-aws` | AWS deployment guidance |
| `neo-bridge` | Delegate to Pulumi Neo |

## Configuration Example

### Hosted OAuth (no local dependency)

Add this [official Pulumi endpoint](https://www.pulumi.com/docs/ai/mcp-server/) to your Octomind config, set `auto_bind` to the exact role tags that should use it, and authorize in your browser when prompted. No dependency script or token header is needed.

```toml
[[mcp.servers]]
name = "pulumi-oauth"
type = "http"
url = "https://mcp.ai.pulumi.com/mcp"
timeout_seconds = 60
tools = []
```

### Local stdio

```toml
[[mcp.servers]]
name = "pulumi"
type = "stdio"
command = "npx"
args = ["-y", "@pulumi/mcp-server@0.2.0", "stdio"]
timeout_seconds = 60
env = { PULUMI_ACCESS_TOKEN = "{{ENV:PULUMI_ACCESS_TOKEN}}" }
tools = []
```

## Links

- [Homepage](https://www.pulumi.com/docs/ai/mcp-server/)

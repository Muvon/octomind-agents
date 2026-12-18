# stripe/stripe

Stripe payments MCP server.

## MCP Server

- **Package**: `@stripe/mcp`
- **Transport**: stdio
- **Command**: `npx -y @stripe/mcp`

## Authentication

Stripe secret key

| Variable | Required | Description |
|----------|----------|-------------|
| `STRIPE_SECRET_KEY` | Yes | Stripe secret key |

## Available Tools

| Tool | Description |
|------|-------------|
| `*Auto-discovered*` | Payments, customers, subscriptions, invoices |

## Configuration Example

Select the hosted provider in your Octomind config and sign in with browser OAuth:

```toml
[capabilities]
payments = "stripe-oauth"
```

The default `stripe` provider keeps the pinned stdio server and `STRIPE_SECRET_KEY`, including its write tools. The hosted provider allows API discovery and reads only; Stripe's hosted write tool can also perform unrelated mutations.

## Links

- [Homepage](https://www.npmjs.com/package/@stripe/mcp)

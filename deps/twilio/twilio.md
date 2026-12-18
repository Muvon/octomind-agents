# twilio/twilio

Twilio Labs' stdio MCP server. The tap restricts it to the Twilio Core API (`twilio_api_v2010`) for SMS and voice.

## MCP Server

- **Package**: `@twilio-alpha/mcp`
- **Transport**: stdio
- **Command**: `npx -y @twilio-alpha/mcp@0.7.0 ACCOUNT_SID/API_KEY:API_SECRET --services twilio_api_v2010`

## Authentication

Octomind reads the variables below and passes them to the server as the positional argument `ACCOUNT_SID/API_KEY:API_SECRET`.

| Variable | Required | Description |
|----------|----------|-------------|
| `TWILIO_ACCOUNT_SID` | Yes | Twilio account SID |
| `TWILIO_API_KEY` | Yes | Twilio API key SID |
| `TWILIO_API_SECRET` | Yes | Twilio API key secret |

## Available Tools

The tap exposes the `twilio_api_v2010` service, including SMS and voice operations. Other Twilio services are not enabled.

## Configuration Example

```toml
[capabilities]
messaging-sms = "twilio"
```

[Twilio's documented hosted MCP](https://www.twilio.com/docs/ai/mcp.md) at `https://mcp.twilio.com/docs` searches public documentation only. The separate `/mcp` endpoint advertises OAuth client metadata support, but Twilio does not document its SMS or voice tools. Keep the stdio provider for these operations.

## Links

- [Homepage](https://www.npmjs.com/package/@twilio-alpha/mcp)

# replicate/replicate

Replicate AI image generation MCP server. Generate images and SVGs using Flux Schnell and Recraft V3 models.

## MCP Server

- **Package**: `replicate-flux-mcp`
- **Transport**: stdio
- **Command**: `npx -y replicate-flux-mcp`

## Authentication

API token

| Variable | Required | Description |
|----------|----------|-------------|
| `REPLICATE_API_TOKEN` | Yes | API token from Replicate account |

## Available Tools

| Tool | Description |
|------|-------------|
| `generate_image` | Generate image from text |
| `generate_multiple_images` | Batch generate 1-10 images |
| `generate_image_variants` | 2-10 variations |
| `generate_svg` | Vector graphics via Recraft V3 |
| `prediction_list` | Recent predictions |
| `get_prediction` | Prediction details |

## Configuration Example

Select the hosted provider in your Octomind config and sign in with browser OAuth:

```toml
[capabilities]
image-gen = "replicate-oauth"
```

Use `replicate-flux` to keep the pinned stdio server, `REPLICATE_API_TOKEN`, and Flux/Recraft shortcuts. The hosted option uses native model inputs and returns prediction URLs; it does not provide batch or SVG shortcuts. Predictions are billed to the signed-in account.

## Links

- [Homepage](https://www.npmjs.com/package/replicate-flux-mcp)

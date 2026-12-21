# SpeedyHub MCP server: client configs

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-swandive0209-speedyhub-examples-a58c0a26/badge.svg)](https://www.tensorblock.co/mcp/servers/github-swandive0209-speedyhub-examples-a58c0a26)

SpeedyHub runs a **hosted** MCP server (Streamable HTTP), so there is nothing to install.

| | |
|---|---|
| Endpoint | `https://speedyhub.io/api/mcp` |
| Auth | header `x-api-key: <your key>` (also accepts `Authorization: Bearer <key>`) |
| Get a key | speedyhub.io → Dashboard → MCP (paid plans) |
| Registry | `io.speedyhub/proxy` in the [official MCP registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=io.speedyhub) · [Glama](https://glama.ai/mcp/connectors/io.speedyhub/proxy) |

## Tools

| Tool | What it does |
|---|---|
| `residential_fetch(url, geo?, method?)` | Fetch a URL through your residential proxy. `geo` is a country code (`US`, `JP`, `DE`, …) or a gateway name. Returns status, length, the first 6,000 characters of the body and the gateway actually used (`via`). |
| `list_locations()` | Gateways and countries available on your plan |
| `rotate_session()` | New sticky session, so later fetches use a new exit IP |
| `get_usage()` | GB used / remaining (refreshes about every 3 minutes) |

If the requested gateway fails, `residential_fetch` may fall back to another one, so check `via.country` in the result when the location matters.

## Claude Code

One command:

```bash
claude mcp add --transport http speedyhub-proxy https://speedyhub.io/api/mcp \
  --header "x-api-key: YOUR_SPEEDYHUB_API_KEY"
```

Or commit [`claude-code.mcp.json`](claude-code.mcp.json) as `.mcp.json` in your project. It reads the key from the
`SPEEDYHUB_API_KEY` environment variable, so the key stays out of git.

## Cursor

Merge [`cursor.json`](cursor.json) into `~/.cursor/mcp.json` (global) or `.cursor/mcp.json` (project) and export
`SPEEDYHUB_API_KEY` in the environment Cursor starts from.

## Claude Desktop

Claude Desktop's config file launches local (stdio) servers, so bridge to the hosted endpoint with
[`mcp-remote`](https://github.com/geelen/mcp-remote) (needs Node.js 18+). Merge
[`claude-desktop.json`](claude-desktop.json) into:

- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`

Replace `YOUR_SPEEDYHUB_API_KEY`, then restart Claude Desktop.

## Try it

Ask your agent something like:

> Use residential_fetch to load https://api.ipify.org from Japan, then tell me which gateway was used.

## Quick check without an MCP client

```bash
curl -sS https://speedyhub.io/api/mcp \
  -H "x-api-key: $SPEEDYHUB_API_KEY" \
  -H "content-type: application/json" \
  -H "accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

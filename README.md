# SpeedyHub residential proxy examples

Copy-paste examples for routing scrapers, headless browsers and AI agents through
[SpeedyHub](https://speedyhub.io) residential proxies: Python `requests`/`httpx`, Scrapy, Playwright
(Python and Node), Puppeteer, curl and Crawl4AI. There are also MCP configs for Claude Code, Cursor and Claude Desktop.

Every example reads credentials from environment variables. None contain real keys.

| Example | Path | Tested with |
|---|---|---|
| Python `requests` (one-off, sticky, rotating) | [`python/requests_example.py`](python/requests_example.py) | requests 2.34 |
| Python `httpx` async | [`python/httpx_async_example.py`](python/httpx_async_example.py) | httpx 0.29 |
| Scrapy spider | [`scrapy/ip_spider.py`](scrapy/ip_spider.py) | Scrapy 2.20 |
| Playwright, Python (one browser, a different country per context) | [`playwright/python/example.py`](playwright/python/example.py) | Playwright 1.66 |
| Playwright, Node.js | [`playwright/node/example.mjs`](playwright/node/example.mjs) | Playwright 1.66 |
| Puppeteer | [`puppeteer/example.mjs`](puppeteer/example.mjs) | Puppeteer 23 |
| curl | [`curl/examples.sh`](curl/examples.sh) | curl 8 |
| Crawl4AI (page to Markdown for LLMs) | [`crawl4ai/example.py`](crawl4ai/example.py) | Crawl4AI 0.9 |
| MCP server configs for AI agents | [`mcp/`](mcp/) | Claude Code, mcp-remote |

All of these were run end-to-end against the live gateways in December 2026.

## Quick start

```bash
git clone https://github.com/swandive0209/speedyhub-examples
cd speedyhub-examples
export SPEEDYHUB_USER="YOUR_PROXY_USERNAME"
export SPEEDYHUB_PASS="YOUR_PROXY_PASSWORD"
bash curl/examples.sh
```

You can find your proxy username and password at [speedyhub.io](https://speedyhub.io) → Dashboard → **Generate Proxies**.
See [`.env.example`](.env.example) for every variable the examples read.

## Connection format

The dashboard generates lines like this:

```
<gateway>.speedyhub.net:<port>:<username>+<session>:<password>
```

As a proxy URL (HTTP proxy; HTTPS targets go through `CONNECT`):

```
http://<username>+<session>:<password>@<gateway>.speedyhub.net:<port>
```

- **Country is chosen by the gateway host**, e.g. `uk-direct.speedyhub.net` or `jp-direct.speedyhub.net`.
- **The `+session` suffix is required.** If you leave it off, you get `407 Proxy Authentication Required`.
  - Reuse the same session ID to keep the same exit IP (sticky).
  - Use a new session ID to get a new exit IP (rotating). The examples use a random hex string.
- **Port**: use any port in the gateway's range.
- Use the `http://` scheme even for `https://` targets. SOCKS5 is not offered.

### Some gateways

| Country | Host | Port range |
|---|---|---|
| United Kingdom | `uk-direct.speedyhub.net` | 20811–20820 |
| Germany | `de-direct.speedyhub.net` | 21025–21026 |
| France | `fr-direct.speedyhub.net` | 21114–21115 |
| Canada | `ca-direct.speedyhub.net` | 20135–20144 |
| Australia | `au-direct.speedyhub.net` | 20007–20008 |
| Japan | `jp-direct.speedyhub.net` | 20207–20208 |
| South Korea | `kr-direct.speedyhub.net` | 20407–20408 |
| Singapore | `sg-direct.speedyhub.net` | 20710–20711 |
| Indonesia | `id-direct.speedyhub.net` | 21094–21095 |
| United States (AT&T ISP, Premium plan) | `isp-att.speedyhub.net` | 21206–21207 |

There are about 30 countries in total. The dashboard (**Generate Proxies → Country Gateway**) shows the gateways
your plan can use, and so does the API:

```bash
curl -H "x-api-key: $SPEEDYHUB_API_KEY" https://speedyhub.io/api/me/gateways
```

## Use it from AI agents (MCP)

SpeedyHub hosts an MCP server at `https://speedyhub.io/api/mcp` (Streamable HTTP, `x-api-key` header).
It gives agents four tools: `residential_fetch`, `list_locations`, `rotate_session` and `get_usage`.

```bash
claude mcp add --transport http speedyhub-proxy https://speedyhub.io/api/mcp \
  --header "x-api-key: YOUR_SPEEDYHUB_API_KEY"
```

Configs for Cursor and Claude Desktop are in [`mcp/`](mcp/). The server is listed in the official MCP registry as
`io.speedyhub/proxy` and on [Glama](https://glama.ai/mcp/connectors/io.speedyhub/proxy).

## Tips

- **Bandwidth is billed per GB.** The browser examples block images, media and fonts. Turn that off only if
  you need those resources.
- **Always set timeouts.** Residential routes are slower than data-center routes. The examples use 30–60 s.
- **Special characters in the password:** URL-encode it when you build a proxy URL. The Python examples do this
  with `urllib.parse.quote`.
- **Check your balance:** `curl -H "x-api-key: $SPEEDYHUB_API_KEY" https://speedyhub.io/api/me/usage`.

| Symptom | Likely cause |
|---|---|
| `407 Proxy Authentication Required` | Wrong username or password, the `+session` suffix is missing, or the gateway isn't included in your plan |
| Connection timeout | The port is outside the gateway's range, or that gateway is busy. Try another port or gateway |
| Requests stop after a while | Your data balance is used up |

## More guides

- [Python requests, Playwright and Puppeteer with residential proxies](https://speedyhub.io/guides/residential-proxies-python-playwright-puppeteer)
- [Give your AI agent a residential IP: MCP setup for Claude, Cursor and Claude Code](https://speedyhub.io/guides/mcp-residential-proxy-claude-cursor)
- [E-commerce price and listing monitoring across regions](https://speedyhub.io/guides/ecommerce-price-monitoring-residential-proxies)
- All guides: <https://speedyhub.io/guides>

## Pricing

Prepaid per GB, from $5/GB (2 GB) down to $2/GB (500 GB). See [speedyhub.io](https://speedyhub.io).

## Responsible use

Use residential proxies for legitimate work: collecting public data, monitoring prices, verifying ads and SEO
in different regions, QA of your own sites, and AI agent browsing. Respect each site's terms and `robots.txt`
(the Scrapy example obeys it by default). Rate-limit your jobs and don't collect personal data.

## License

[MIT](LICENSE)

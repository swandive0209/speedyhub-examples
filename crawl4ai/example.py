"""Crawl4AI through a SpeedyHub residential proxy, returning LLM-ready Markdown.

    pip install -r requirements.txt && crawl4ai-setup
    export SPEEDYHUB_USER=... SPEEDYHUB_PASS=...
    python example.py https://example.com

Tip: to see the exit IP, crawl an HTML "what is my IP" page such as
https://ipinfo.io/what-is-my-ip (Crawl4AI's anti-bot heuristics flag tiny
plain-text responses like api.ipify.org as "blocked").
"""
import asyncio
import os
import secrets
import sys

from crawl4ai import AsyncWebCrawler, BrowserConfig, CacheMode, CrawlerRunConfig

USER = os.environ["SPEEDYHUB_USER"]
PASS = os.environ["SPEEDYHUB_PASS"]
HOST = os.environ.get("SPEEDYHUB_HOST", "uk-direct.speedyhub.net")
PORT = os.environ.get("SPEEDYHUB_PORT", "20811")


async def main(url: str) -> None:
    browser_cfg = BrowserConfig(
        headless=True,
        proxy_config={
            "server": f"http://{HOST}:{PORT}",
            "username": f"{USER}+{secrets.token_hex(4)}",  # +session is required
            "password": PASS,
        },
    )
    run_cfg = CrawlerRunConfig(cache_mode=CacheMode.BYPASS, page_timeout=60_000)
    async with AsyncWebCrawler(config=browser_cfg) as crawler:
        result = await crawler.arun(url, config=run_cfg)
        if not result.success:
            sys.exit(f"crawl failed: {result.error_message}")
        print(result.markdown[:2000])


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "https://example.com"))

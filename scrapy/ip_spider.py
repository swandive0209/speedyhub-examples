"""Scrapy spider that routes every request through a SpeedyHub residential proxy.

Scrapy's built-in HttpProxyMiddleware reads `request.meta["proxy"]` and turns
credentials in the URL into a Proxy-Authorization header.

    pip install scrapy
    export SPEEDYHUB_USER=... SPEEDYHUB_PASS=...
    scrapy runspider ip_spider.py -O out.json
"""
import os
import secrets
from urllib.parse import quote

import scrapy

USER = os.environ["SPEEDYHUB_USER"]
PASS = quote(os.environ["SPEEDYHUB_PASS"], safe="")
HOST = os.environ.get("SPEEDYHUB_HOST", "uk-direct.speedyhub.net")
PORT = int(os.environ.get("SPEEDYHUB_PORT", "20811"))


def proxy_url(session: str | None = None) -> str:
    # Reuse a session ID for a sticky IP; a fresh one rotates the exit IP.
    return f"http://{USER}+{session or secrets.token_hex(4)}:{PASS}@{HOST}:{PORT}"


class IpSpider(scrapy.Spider):
    name = "speedyhub_ip"
    custom_settings = {
        "ROBOTSTXT_OBEY": True,
        "CONCURRENT_REQUESTS": 4,
        "DOWNLOAD_TIMEOUT": 60,
        "RETRY_TIMES": 3,
        "AUTOTHROTTLE_ENABLED": True,
        "LOG_LEVEL": "INFO",
    }

    async def start(self):  # Scrapy >= 2.13
        for request in self.start_requests():
            yield request

    def start_requests(self):  # Scrapy < 2.13 calls this directly
        # Three requests, each on its own session -> rotating exit IPs.
        for i in range(3):
            yield scrapy.Request(
                f"https://api.ipify.org/?format=json&n={i}",
                meta={"proxy": proxy_url()},
                dont_filter=True,
            )

    def parse(self, response):
        yield {"exit_ip": response.json()["ip"], "url": response.url}

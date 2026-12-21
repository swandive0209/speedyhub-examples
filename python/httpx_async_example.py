"""Async fetches through a SpeedyHub residential proxy with httpx (>= 0.26).

    pip install -r requirements.txt
    python httpx_async_example.py
"""
import asyncio
import os
import secrets
from urllib.parse import quote

import httpx

USER = os.environ["SPEEDYHUB_USER"]
PASS = quote(os.environ["SPEEDYHUB_PASS"], safe="")
HOST = os.environ.get("SPEEDYHUB_HOST", "uk-direct.speedyhub.net")
PORT = int(os.environ.get("SPEEDYHUB_PORT", "20811"))


async def fetch_ip(session: str) -> str:
    proxy = f"http://{USER}+{session}:{PASS}@{HOST}:{PORT}"
    async with httpx.AsyncClient(proxy=proxy, timeout=30) as client:
        return (await client.get("https://api.ipify.org")).text


async def main() -> None:
    # Three concurrent requests, each with its own session -> (usually) three different IPs
    ips = await asyncio.gather(*(fetch_ip(secrets.token_hex(4)) for _ in range(3)))
    print(ips)


if __name__ == "__main__":
    asyncio.run(main())

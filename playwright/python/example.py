"""Playwright (Python) through a SpeedyHub residential proxy.

One browser, several contexts: each context gets its own gateway (country)
and session, so you can view the same public page from multiple regions.

    pip install -r requirements.txt && playwright install chromium
    export SPEEDYHUB_USER=... SPEEDYHUB_PASS=...
    python example.py
"""
import os
import secrets

from playwright.sync_api import sync_playwright

USER = os.environ["SPEEDYHUB_USER"]
PASS = os.environ["SPEEDYHUB_PASS"]

# (gateway host, port, locale, timezone). Full list: dashboard or GET /api/me/gateways
REGIONS = {
    "UK": ("uk-direct.speedyhub.net", 20811, "en-GB", "Europe/London"),
    "DE": ("de-direct.speedyhub.net", 21025, "de-DE", "Europe/Berlin"),
    "JP": ("jp-direct.speedyhub.net", 20207, "ja-JP", "Asia/Tokyo"),
}


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for country, (host, port, locale, tz) in REGIONS.items():
            ctx = browser.new_context(
                proxy={
                    "server": f"http://{host}:{port}",
                    "username": f"{USER}+{secrets.token_hex(4)}",  # +session is required
                    "password": PASS,
                },
                locale=locale,
                timezone_id=tz,
            )
            page = ctx.new_page()
            # Save bandwidth (billed per GB): skip images, media and fonts
            page.route(
                "**/*",
                lambda route: route.abort()
                if route.request.resource_type in ("image", "media", "font")
                else route.continue_(),
            )
            page.goto("https://api.ipify.org", timeout=60_000)
            print(f"{country}: {page.inner_text('body')}")
            ctx.close()
        browser.close()


if __name__ == "__main__":
    main()

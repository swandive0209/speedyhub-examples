"""Route Python `requests` through a SpeedyHub residential proxy.

Shows three patterns: one-off request, sticky session (same exit IP),
and rotation (new exit IP per request).

    pip install -r requirements.txt
    export SPEEDYHUB_USER=... SPEEDYHUB_PASS=...
    python requests_example.py
"""
import os
import secrets
from urllib.parse import quote

import requests

USER = os.environ["SPEEDYHUB_USER"]
PASS = quote(os.environ["SPEEDYHUB_PASS"], safe="")  # URL-encode in case of special chars
HOST = os.environ.get("SPEEDYHUB_HOST", "uk-direct.speedyhub.net")
PORT = int(os.environ.get("SPEEDYHUB_PORT", "20811"))

IP_CHECK = "https://api.ipify.org"  # replace with your real target


def proxies(session: str | None = None, host: str = HOST, port: int = PORT) -> dict:
    """requests-style proxies dict. The `+session` suffix on the username is required:
    reuse a session ID to keep the same exit IP, change it to rotate."""
    session = session or secrets.token_hex(4)
    url = f"http://{USER}+{session}:{PASS}@{host}:{port}"
    return {"http": url, "https": url}


if __name__ == "__main__":
    # 1) One-off request
    print("one-off  :", requests.get(IP_CHECK, proxies=proxies(), timeout=30).text)

    # 2) Sticky session: same session ID -> same exit IP
    with requests.Session() as s:
        s.proxies.update(proxies(session="sticky01"))
        for _ in range(2):
            print("sticky   :", s.get(IP_CHECK, timeout=30).text)

    # 3) Rotating: new session ID per request -> new exit IP
    for _ in range(2):
        print("rotating :", requests.get(IP_CHECK, proxies=proxies(), timeout=30).text)

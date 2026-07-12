#!/usr/bin/env python3
"""Fetch public forum board indexes from SexoMercadoBCN and list recent threads.

Usage:
  python3 scripts/fetch_threads.py

Notes:
  - Adult site; age-gated content.
  - Does not store phone numbers.
  - Output: data/raw_threads_index.json
"""

from __future__ import annotations

import json
import re
import time
import urllib.request
from html import unescape
from pathlib import Path

BASE = "https://www.sexomercadobcn.com"
UA = "Mozilla/5.0 (compatible; YebcnDigestBot/1.0; +local-research)"
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw_threads_index.json"

BOARDS = [
    "blogs-chicas-escorts-y-agencias-f14.html",
    "blogs-masajistas-y-centros-de-masaje-f382.html",
    "escorts-con-tarifa-minima-100-f6.html",
    "chicas-y-agencias-tarifa-minima-100-f37.html",
    "masajistas-y-centros-de-masaje-erotico-f10.html",
    "pisos-y-locales-de-chinas-f8.html",
    "travestis-y-transexuales-en-barcelona-f12.html",
    "temas-de-consulta-que-estas-buscando-f13.html",
    "el-bar-de-sexomercadobcn-f17.html",
]


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def extract_threads(html: str, board: str) -> list[dict]:
    threads: list[dict] = []
    pattern = re.compile(
        r'<a[^>]+href="(https://www\.sexomercadobcn\.com/[^"#]*?-t(\d+)(?:-i\d+)?\.html)"'
        r'[^>]*id="thread_title_\2"[^>]*>(.*?)</a>',
        re.S | re.I,
    )
    for m in pattern.finditer(html):
        url, tid, title = m.group(1), m.group(2), re.sub(r"<[^>]+>", "", m.group(3))
        title = unescape(re.sub(r"\s+", " ", title)).strip()
        threads.append(
            {
                "id": tid,
                "title": title,
                "url": url.split("#")[0],
                "board": board,
            }
        )
    seen: set[str] = set()
    uniq: list[dict] = []
    for t in threads:
        if t["id"] in seen:
            continue
        seen.add(t["id"])
        uniq.append(t)
    return uniq


def main() -> None:
    all_threads: list[dict] = []
    for board in BOARDS:
        url = f"{BASE}/{board}"
        print(f"fetch {url}")
        html = fetch(url)
        items = extract_threads(html, board)
        print(f"  -> {len(items)} threads")
        all_threads.extend(items)
        time.sleep(0.5)

    seen: set[str] = set()
    uniq: list[dict] = []
    for t in all_threads:
        if t["id"] in seen:
            continue
        seen.add(t["id"])
        uniq.append(t)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        json.dumps(
            {
                "source": BASE,
                "fetchedAt": time.strftime("%Y-%m-%d"),
                "count": len(uniq),
                "threads": uniq,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"wrote {OUT} ({len(uniq)} threads)")


if __name__ == "__main__":
    main()

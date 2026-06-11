from __future__ import annotations

from datetime import datetime, timezone
import re
from typing import Iterable
from urllib.parse import urlparse, urlunparse


from models import NewsItem
from config import load_sources


def _clean_html(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _extract_keywords(text: str, keywords: Iterable[str]) -> list[str]:
    lower = text.lower()
    found = []
    for keyword in keywords:
        if keyword.lower() in lower:
            found.append(keyword)
    return found


def _canonical_url(url: str) -> str:
    if not url:
        return ""
    parsed = urlparse(url.strip())
    return urlunparse((parsed.scheme, parsed.netloc, parsed.path.rstrip("/"), "", "", ""))


def _entry_datetime(entry) -> str:
    for attr in ("published_parsed", "updated_parsed"):
        value = getattr(entry, attr, None)
        if value:
            return datetime(*value[:6], tzinfo=timezone.utc).isoformat()
    return getattr(entry, "published", "") or getattr(entry, "updated", "")


def fetch_rss_source(category: str, source: dict, limit: int = 10) -> list[NewsItem]:
    try:
        import feedparser
    except ImportError as exc:
        raise RuntimeError("feedparser is required for live RSS. Run: pip install -r requirements.txt") from exc

    feed = feedparser.parse(source["url"])
    if getattr(feed, "bozo", False) and not getattr(feed, "entries", []):
        raise RuntimeError(getattr(feed, "bozo_exception", "RSS parse failed"))

    items: list[NewsItem] = []
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    for entry in feed.entries[:limit]:
        title = _clean_html(getattr(entry, "title", ""))
        summary = _clean_html(getattr(entry, "summary", ""))[:500]
        link = _canonical_url(getattr(entry, "link", ""))
        published = _entry_datetime(entry)
        if not title or not link:
            continue
        items.append(
            NewsItem(
                date=now,
                source=source.get("name", "unknown"),
                category=category,
                headline=title,
                summary=summary,
                url=link,
                published_time=published,
            )
        )
    return items


def fetch_all_news(per_source_limit: int = 8) -> list[NewsItem]:
    sources = load_sources()
    items: list[NewsItem] = []
    seen: set[str] = set()

    for category in ["crypto", "ai", "macro"]:
        for source in sources.get(category, []):
            if source.get("type") != "rss":
                continue
            try:
                for item in fetch_rss_source(category, source, per_source_limit):
                    key = item.url or item.headline.lower()
                    if key in seen:
                        continue
                    seen.add(key)
                    items.append(item)
            except Exception as exc:
                print(f"[WARN] failed to fetch {source.get('name')}: {exc}")

    keyword_cfg = sources.get("watch_keywords", {})
    tokens = keyword_cfg.get("tokens", [])
    topics = keyword_cfg.get("narratives", []) + keyword_cfg.get("exchanges", [])

    for item in items:
        text = f"{item.headline} {item.summary}"
        item.related_tokens = ", ".join(_extract_keywords(text, tokens))
        item.related_topics = ", ".join(_extract_keywords(text, topics))

    return items


def sample_news() -> list[NewsItem]:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    return [
        NewsItem(
            date=today,
            source="Manual Sample",
            category="ai",
            headline="Major AI company launches new agent workflow for enterprise users",
            summary="The update suggests AI agents are moving from chat interfaces into actual workplace execution layers.",
            url="https://example.com/ai-agent-news",
            related_topics="AI Agent",
            raw_score=0,
        ),
        NewsItem(
            date=today,
            source="Manual Sample",
            category="crypto",
            headline="Large exchange expands alpha market and perps support for early-stage tokens",
            summary="The move could reshape how early-stage crypto projects approach liquidity, community attention and pre-listing narratives.",
            url="https://example.com/exchange-alpha",
            related_topics="Binance, perps, listing",
            raw_score=0,
        ),
        NewsItem(
            date=today,
            source="Manual Sample",
            category="macro",
            headline="US dollar liquidity expectations shift before the next Fed decision",
            summary="Crypto traders are watching whether macro liquidity conditions will support risk assets.",
            url="https://example.com/macro-liquidity",
            related_tokens="BTC, ETH",
            related_topics="ETF",
            raw_score=0,
        ),
        NewsItem(
            date=today,
            source="Manual Sample",
            category="crypto",
            headline="Stablecoin issuer partners with Asian fintech platform for cross-border settlement pilot",
            summary="The announcement is early, but it points to stablecoins moving from crypto-native trading rails into regional payment distribution.",
            url="https://example.com/stablecoin-asia-fintech",
            related_topics="stablecoin, PayFi, Asia",
            raw_score=0,
        ),
        NewsItem(
            date=today,
            source="Manual Sample",
            category="crypto",
            headline="Small NFT collection announces testnet campaign and possible future rewards",
            summary="The update has limited market impact and mostly looks like engagement farming.",
            url="https://example.com/nft-testnet",
            related_topics="testnet",
            raw_score=0,
        ),
    ]

from __future__ import annotations

from models import NewsItem

HIGH_VALUE_TERMS = {
    "exchange": 1.0,
    "listing": 1.2,
    "binance": 1.5,
    "okx": 1.1,
    "bybit": 1.1,
    "upbit": 1.1,
    "etf": 1.2,
    "fed": 1.0,
    "stablecoin": 1.1,
    "ai agent": 1.3,
    "agent": 0.8,
    "nvidia": 1.0,
    "openai": 1.0,
    "rwa": 1.0,
    "depin": 0.8,
    "perps": 1.1,
    "launchpool": 1.2,
    "liquidity": 1.2,
    "regulation": 1.0,
    "sec": 1.0,
    "stablecoins": 1.1,
    "payment": 0.8,
    "settlement": 0.9,
    "asia": 1.1,
    "china": 0.9,
    "hong kong": 1.0,
    "japan": 0.7,
    "korea": 0.7,
    "treasury": 0.8,
    "rate": 0.6,
}

LOW_VALUE_TERMS = {
    "partnership": -0.3,
    "testnet": -0.4,
    "airdrop": -0.2,
    "nft collection": -0.5,
    "possible future rewards": -0.5,
    "giveaway": -0.4,
    "minor update": -0.5,
}


def score_item(item: NewsItem) -> NewsItem:
    text = f"{item.headline} {item.summary} {item.related_tokens} {item.related_topics}".lower()
    score = 4.5
    hits: list[str] = []

    for term, weight in HIGH_VALUE_TERMS.items():
        if term in text:
            score += weight
            hits.append(term)
    for term, weight in LOW_VALUE_TERMS.items():
        if term in text:
            score += weight
            hits.append(f"low:{term}")

    if item.category == "crypto":
        score += 0.4
    if item.category == "ai" and ("crypto" in text or "agent" in text):
        score += 0.7
    if item.related_tokens:
        score += 0.4
    if item.related_topics:
        score += 0.5

    item.raw_score = round(max(0, min(score, 10)), 2)
    item.final_score = item.raw_score
    item.reason_to_post = make_reason(item, hits)
    return item


def make_reason(item: NewsItem, hits: list[str] | None = None) -> str:
    hit_text = ""
    if hits:
        hit_text = f" Signals: {', '.join(hits[:5])}."
    if item.final_score >= 8:
        return "High-priority signal: connects to market narrative, liquidity, exchange dynamics, macro, or AI x Crypto." + hit_text
    if item.final_score >= 6.5:
        return "Worth posting if framed with a clear Asia/CN, BD, liquidity, or project marketing angle." + hit_text
    if item.final_score >= 5.5:
        return "Backup item: usable only if the angle is sharper than the headline." + hit_text
    return "Low priority: likely too generic, promotional, or limited in market impact." + hit_text


def rank_news(items: list[NewsItem]) -> tuple[list[NewsItem], list[NewsItem]]:
    scored = [score_item(item) for item in items]
    ranked = sorted(scored, key=lambda x: x.final_score, reverse=True)
    top = [item for item in ranked if item.final_score >= 5.5][:10]
    not_post = [item for item in ranked if item.final_score < 5.5][:10]
    return top, not_post

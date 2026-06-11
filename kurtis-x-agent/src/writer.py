from __future__ import annotations

from models import NewsItem, DraftPost, today_str
from config import load_prompt
from openai_client import call_openai

SURFACE = "\u8868\u9762\u770b\u662f\u4e00\u6761\u65b0\u95fb\uff0c\u4f46\u91cd\u70b9\u4e0d\u662f\u65b0\u95fb\u672c\u8eab\u3002"
BD_LENS = "\u4ece Web3 BD / \u4e9a\u6d32\u5e02\u573a\u89d2\u5ea6\u770b"
VALUE = "\u7684\u4ef7\u503c\u5728\u4e8e\u5b83\u80fd\u4e0d\u80fd\u5f62\u6210\u53d9\u4e8b\u3001\u5206\u53d1\u548c\u6d41\u52a8\u6027\u5165\u53e3\u3002"
WATCH = "\u503c\u5f97\u7ee7\u7eed\u89c2\u5bdf\uff0c\u4f46\u4e0d\u6784\u6210\u6295\u8d44\u5efa\u8bae\u3002"


def _news_brief(item: NewsItem) -> str:
    return (
        f"Headline: {item.headline}\n"
        f"Category: {item.category}\n"
        f"Summary: {item.summary}\n"
        f"Source: {item.source}\n"
        f"URL: {item.url}\n"
        f"Related tokens: {item.related_tokens}\n"
        f"Related topics: {item.related_topics}\n"
        f"Score: {item.final_score}\n"
        f"Reason: {item.reason_to_post}\n"
    )


def generate_angle(item: NewsItem) -> str:
    system = load_prompt("system_persona.md")
    prompt = load_prompt("angle_maker.md") + "\n\nNews item:\n" + _news_brief(item)
    result = call_openai(system, prompt)
    if result:
        return result
    topic = item.related_topics or item.category
    return (
        f"Surface news: {item.headline}\n"
        f"What matters: this may affect the market narrative around {topic}.\n"
        "BD/Asia angle: the question is whether the signal can turn into attention, "
        "distribution, user behavior, or liquidity entrance."
    )


def fallback_post(item: NewsItem, post_type: str, language: str) -> str:
    topic = item.related_topics or item.category
    headline = item.headline

    if language == "EN":
        return (
            f"The headline is about {headline}.\n\n"
            "But the more important question is not the news itself.\n\n"
            f"It is whether this becomes a new narrative around {topic}, liquidity and market distribution.\n\n"
            "In crypto, attention only matters when it can turn into user behavior, capital flow or exchange-level momentum."
        )

    if language == "Mixed":
        return (
            f"{headline}\n\n"
            f"{SURFACE}\n\n"
            "CN market is not just retail liquidity. It is often a narrative amplifier.\n\n"
            "If this connects to exchanges, KOLs, community attention and capital flow, it becomes worth tracking."
        )

    if post_type == "question":
        return (
            f"\u5173\u4e8e {topic}\uff0c\u6211\u66f4\u597d\u5947\u4e00\u4e2a\u95ee\u9898\uff1a\n\n"
            "\u73b0\u5728\u5e02\u573a\u662f\u771f\u7684\u5728\u5f62\u6210\u65b0\u53d9\u4e8b\uff0c"
            "\u8fd8\u662f\u53ea\u662f\u628a\u4e00\u6761\u65b0\u95fb\u77ed\u6682\u4ea4\u6613\u5316\uff1f\n\n"
            "\u4f60\u4eec\u66f4\u5173\u6ce8\u57fa\u672c\u9762\u53d8\u5316\uff0c\u8fd8\u662f\u6d41\u52a8\u6027\u5165\u53e3\uff1f"
        )

    if post_type == "bd_observation":
        return (
            "\u505a Web3 BD \u540e\uff0c\u6211\u8d8a\u6765\u8d8a\u89c9\u5f97\uff1a\n\n"
            "\u5f88\u591a\u9879\u76ee\u4e0d\u662f\u7f3a\u6280\u672f\uff0c"
            "\u800c\u662f\u7f3a\u4e00\u4e2a\u80fd\u88ab\u5e02\u573a\u7406\u89e3\u548c\u4f20\u64ad\u7684\u53d9\u4e8b\u7ed3\u6784\u3002\n\n"
            f"\u50cf {topic} \u8fd9\u79cd\u4fe1\u53f7\uff0c\u9879\u76ee\u65b9\u771f\u6b63\u8be5\u601d\u8003\u7684"
            "\u4e0d\u662f\u600e\u4e48\u53d1\u516c\u544a\uff0c\u800c\u662f\u600e\u4e48\u628a\u5b83\u8f6c\u5316\u6210 market consensus\u3002"
        )

    if post_type == "thread":
        return (
            f"Thread: \u4e3a\u4ec0\u4e48 {topic} \u503c\u5f97 Web3 \u9879\u76ee\u65b9\u5173\u6ce8\uff1f\n\n"
            "1/ \u8868\u9762\u662f\u65b0\u95fb\uff0c\u80cc\u540e\u662f\u6ce8\u610f\u529b\u91cd\u65b0\u5206\u914d\u3002\n"
            "2/ \u5bf9\u9879\u76ee\u65b9\u6765\u8bf4\uff0c\u673a\u4f1a\u5728\u4e8e\u627e\u5230\u81ea\u5df1\u548c\u53d9\u4e8b\u7684\u8fde\u63a5\u70b9\u3002\n"
            "3/ \u5bf9\u4e9a\u6d32\u5e02\u573a\u6765\u8bf4\uff0c\u4f20\u64ad\u901f\u5ea6\u548c\u4fe1\u4efb\u8def\u5f84\u5f80\u5f80\u66f4\u77ed\u3002\n"
            "4/ \u5bf9\u4ea4\u6613\u6240\u548c\u6d41\u52a8\u6027\u6765\u8bf4\uff0c\u53d9\u4e8b\u53ea\u6709\u53d8\u6210\u4ea4\u6613\u7406\u7531\uff0c\u624d\u4f1a\u771f\u6b63\u8fdb\u5165\u5e02\u573a\u3002\n"
            "5/ \u6240\u4ee5\u91cd\u70b9\u4e0d\u662f\u8ffd\u70ed\u70b9\uff0c\u800c\u662f\u5224\u65ad\u5b83\u80fd\u4e0d\u80fd\u53d8\u6210\u6301\u7eed\u7684\u5e02\u573a\u5171\u8bc6\u3002"
        )

    return (
        f"{headline}\n\n"
        f"{SURFACE}\n\n"
        f"{BD_LENS}\uff0c{topic}{VALUE}\n\n"
        f"{WATCH}"
    )


def generate_post(item: NewsItem, post_type: str, language: str, index: int) -> DraftPost:
    system = load_prompt("system_persona.md")
    writer_rules = load_prompt("writer.md")
    angle = generate_angle(item)
    user_prompt = f"""
{writer_rules}

Create one {language} X post.
Post type: {post_type}

News:
{_news_brief(item)}

Angles:
{angle}
"""
    draft = call_openai(system, user_prompt) or fallback_post(item, post_type, language)
    return DraftPost(
        date=today_str(),
        post_id=f"{today_str()}-{index:02d}",
        post_type=post_type,
        language=language,
        topic=item.related_topics or item.category,
        source_news=item.headline,
        source_url=item.url,
        draft=draft.strip(),
        persona_score=8.0,
        risk_level="low",
    )


def generate_daily_posts(top_news: list[NewsItem]) -> list[DraftPost]:
    if not top_news:
        return []

    plan = [
        ("short", "CN"),
        ("short", "CN"),
        ("short", "CN"),
        ("mixed", "Mixed"),
        ("short", "EN"),
        ("thread", "CN"),
        ("question", "CN"),
        ("bd_observation", "CN"),
    ]
    posts: list[DraftPost] = []
    for idx, (post_type, language) in enumerate(plan, start=1):
        item = top_news[(idx - 1) % len(top_news)]
        posts.append(generate_post(item, post_type, language, idx))
    return posts

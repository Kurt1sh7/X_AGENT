from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable

from models import NewsItem, DraftPost, today_str
from config import OUTPUTS_DIR, DATA_DIR


def _write_csv(path: Path, rows: list[dict]) -> Path:
    if not rows:
        path.write_text("", encoding="utf-8")
        return path
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return path


def write_news_csv(items: Iterable[NewsItem], filename: str = "news.csv") -> Path:
    path = DATA_DIR / filename
    return _write_csv(path, [item.to_dict() for item in items])


def write_posts_csv(posts: Iterable[DraftPost], filename: str = "posts.csv") -> Path:
    path = DATA_DIR / filename
    return _write_csv(path, [post.to_dict() for post in posts])


def write_review_sheet(posts: Iterable[DraftPost], date: str | None = None) -> Path:
    date = date or today_str()
    path = OUTPUTS_DIR / f"{date}-review-sheet.csv"
    rows = [
        {
            "post_id": p.post_id,
            "post_type": p.post_type,
            "language": p.language,
            "topic": p.topic,
            "source_news": p.source_news,
            "source_url": p.source_url,
            "draft": p.draft,
            "persona_score": p.persona_score,
            "risk_level": p.risk_level,
            "guard_notes": p.guard_notes,
            "review_priority": p.review_priority,
            "suggested_action": p.suggested_action,
            "status": p.status,
            "feedback_tag": p.feedback_tag,
            "final_post": p.final_post,
        }
        for p in posts
    ]
    return _write_csv(path, rows)


def write_daily_pack(top_news: list[NewsItem], not_post: list[NewsItem], posts: list[DraftPost], date: str | None = None) -> Path:
    date = date or today_str()
    path = OUTPUTS_DIR / f"{date}-daily-content-pack.md"

    lines: list[str] = []
    lines.append(f"# Daily Content Pack - {date}\n")
    lines.append("> No auto-posting. Review, edit, and approve manually before publishing to X.\n")
    lines.append("## 1. Today Top Signals\n")
    for i, item in enumerate(top_news[:10], 1):
        lines.append(f"### {i}. {item.headline}")
        lines.append(f"- Source: {item.source}")
        lines.append(f"- Category: {item.category}")
        lines.append(f"- Score: {item.final_score}")
        lines.append(f"- Reason: {item.reason_to_post}")
        lines.append(f"- URL: {item.url}")
        lines.append(f"- Summary: {item.summary}\n")

    lines.append("## 2. Draft Posts For Review\n")
    for post in posts:
        lines.append(f"### {post.post_id} - {post.post_type} / {post.language}")
        lines.append(f"- Topic: {post.topic}")
        lines.append(f"- Source News: {post.source_news}")
        lines.append(f"- Source URL: {post.source_url}")
        lines.append(f"- Persona Score: {post.persona_score}")
        lines.append(f"- Risk Level: {post.risk_level}")
        lines.append(f"- Guard Notes: {post.guard_notes}")
        lines.append("\n**Draft:**\n")
        lines.append(post.draft)
        lines.append("\n---\n")

    lines.append("## 3. Not Post List\n")
    for item in not_post:
        lines.append(f"- {item.headline} - {item.reason_to_post}")

    lines.append("\n## 4. Content Strategy Notes\n")
    lines.append("- Prioritize posts with a clear BD, Asia/CN market, liquidity, or exchange-distribution angle.")
    lines.append("- Avoid turning every headline into a trading opportunity.")
    lines.append("- Use English posts to connect with overseas builders; use Chinese posts to build CN-market persona and discussion.")

    lines.append("\n## 5. Risk Reminders\n")
    lines.append("- Do not publish unconfirmed listing claims.")
    lines.append("- Do not give direct buy/sell advice.")
    lines.append("- Do not imply private client, exchange, or project-side information.")
    lines.append("- Prefer hedge language: from public information, possible, worth watching, not financial advice.")

    path.write_text("\n".join(lines), encoding="utf-8")
    return path

from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Any


@dataclass
class NewsItem:
    date: str
    source: str
    category: str
    headline: str
    summary: str
    url: str
    published_time: str = ""
    related_tokens: str = ""
    related_topics: str = ""
    raw_score: float = 0.0
    final_score: float = 0.0
    reason_to_post: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class DraftPost:
    date: str
    post_id: str
    post_type: str
    language: str
    topic: str
    source_news: str
    draft: str
    persona_score: float = 0.0
    risk_level: str = "low"
    status: str = "pending"
    feedback_tag: str = ""
    final_post: str = ""
    guard_notes: str = ""
    source_url: str = ""
    review_priority: str = "normal"
    suggested_action: str = "review"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def today_str() -> str:
    return datetime.now().strftime("%Y-%m-%d")

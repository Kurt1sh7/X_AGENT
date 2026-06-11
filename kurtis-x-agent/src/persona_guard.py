from __future__ import annotations

from models import DraftPost

RISK_REWRITES = {
    "\u4e00\u5b9a\u4f1a\u6da8": "\u53ef\u80fd\u5e26\u6765\u66f4\u591a\u5e02\u573a\u5173\u6ce8",
    "\u80af\u5b9a\u4f1a\u6da8": "\u503c\u5f97\u7ee7\u7eed\u89c2\u5bdf\u5e02\u573a\u53cd\u9988",
    "\u5fc5\u4e70": "\u503c\u5f97\u89c2\u5bdf",
    "\u68ad\u54c8": "\u8c28\u614e\u89c2\u5bdf",
    "\u5185\u5e55\u6d88\u606f": "\u4ece\u516c\u5f00\u4fe1\u606f\u770b",
    "\u786e\u5b9a\u4e0a\u5e01": "\u540e\u7eed\u6d41\u52a8\u6027\u5165\u53e3\u503c\u5f97\u89c2\u5bdf",
    "\u786e\u5b9a\u4e0a Binance": "future liquidity entrance is worth watching",
    "guaranteed": "possible",
    "must buy": "worth watching",
    "will pump": "may attract more attention",
    "financial advice": "market observation",
}

PERSONA_MARKERS = [
    "Web3 BD",
    "\u4e9a\u6d32",
    "CN market",
    "liquidity",
    "\u6d41\u52a8\u6027",
    "\u53d9\u4e8b",
    "market consensus",
    "exchange",
    "\u4ea4\u6613\u6240",
]

GENERIC_MARKERS = [
    "this is very important",
    "game changer",
    "big news",
]


def review_post(post: DraftPost) -> DraftPost:
    text = post.draft
    lower = text.lower()
    risk_hits = [term for term in RISK_REWRITES if term.lower() in lower]
    persona_hits = [term for term in PERSONA_MARKERS if term.lower() in lower]
    generic_hits = [term for term in GENERIC_MARKERS if term.lower() in lower]
    notes: list[str] = []

    if risk_hits:
        post.risk_level = "medium"
        for src, dst in RISK_REWRITES.items():
            text = text.replace(src, dst)
        post.draft = text
        post.persona_score = min(post.persona_score or 8.0, 7.2)
        notes.append("Risky language softened")
    else:
        post.risk_level = "low"
        post.persona_score = max(post.persona_score or 0, 8.0)

    if len(text) > 1100:
        post.review_priority = "high"
        notes.append("Long draft; review thread structure")

    if generic_hits and len(persona_hits) < 2:
        post.persona_score = min(post.persona_score, 7.0)
        notes.append("May be too generic; add BD/Asia/liquidity lens")

    if len(persona_hits) >= 2 and not risk_hits:
        notes.append("Good persona fit")

    post.feedback_tag = "; ".join(notes) if notes else "Ready for human review"
    post.guard_notes = post.feedback_tag
    post.suggested_action = "rewrite" if post.persona_score < 7.5 or post.risk_level != "low" else "review"
    return post


def review_posts(posts: list[DraftPost]) -> list[DraftPost]:
    return [review_post(post) for post in posts]

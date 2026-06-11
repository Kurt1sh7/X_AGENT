from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

from fetch_news import sample_news
from models import DraftPost
from persona_guard import review_post
from scoring import rank_news


def test_rank_news_returns_top_items():
    top, not_post = rank_news(sample_news())
    assert len(top) > 0
    assert top[0].final_score >= top[-1].final_score


def test_rank_news_filters_low_value_items():
    top, not_post = rank_news(sample_news())
    assert any("NFT collection" in item.headline for item in not_post)
    assert all(item.final_score >= 5.5 for item in top)


def test_persona_guard_softens_risky_language():
    post = DraftPost(
        date="2026-06-11",
        post_id="test-01",
        post_type="short",
        language="EN",
        topic="BTC",
        source_news="sample",
        draft="BTC will pump, must buy. This is financial advice.",
    )

    reviewed = review_post(post)

    assert reviewed.risk_level == "medium"
    assert reviewed.suggested_action == "rewrite"
    assert "must buy" not in reviewed.draft

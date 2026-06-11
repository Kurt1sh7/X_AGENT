from __future__ import annotations

import argparse

from fetch_news import fetch_all_news, sample_news
from scoring import rank_news
from writer import generate_daily_posts
from persona_guard import review_posts
from output import write_daily_pack, write_news_csv, write_posts_csv, write_review_sheet


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate @Kurt1sh Daily Content Pack")
    parser.add_argument("--sample", action="store_true", help="Use sample news instead of live RSS")
    parser.add_argument("--per-source-limit", type=int, default=8, help="RSS items per source")
    args = parser.parse_args()

    news = sample_news() if args.sample else fetch_all_news(args.per_source_limit)
    top_news, not_post = rank_news(news)
    posts = review_posts(generate_daily_posts(top_news[:5]))

    news_csv = write_news_csv(top_news + not_post)
    posts_csv = write_posts_csv(posts)
    pack_path = write_daily_pack(top_news, not_post, posts)
    review_path = write_review_sheet(posts)

    print("Generated:")
    print(f"- {pack_path}")
    print(f"- {review_path}")
    print(f"- {news_csv}")
    print(f"- {posts_csv}")


if __name__ == "__main__":
    main()

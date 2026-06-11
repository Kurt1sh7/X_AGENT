from __future__ import annotations

import csv
from config import DATA_DIR

FIELDS = [
    "post_id",
    "publish_time",
    "impressions",
    "likes",
    "comments",
    "reposts",
    "bookmarks",
    "followers_added",
    "notes",
]


def main() -> None:
    path = DATA_DIR / "analytics.csv"
    if not path.exists():
        with path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
    print(path)


if __name__ == "__main__":
    main()

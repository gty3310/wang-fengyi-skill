#!/usr/bin/env python3
"""在章节库里按关键词找落点，供编写索引和测试检索。"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "sources/chapters/catalog.json").read_text(encoding="utf-8"))


def search(keywords: list[str], limit: int = 12) -> list[dict]:
    hits = []
    for item in CATALOG:
        text = (ROOT / item["path"]).read_text(encoding="utf-8")
        score = 0
        found = []
        for kw in keywords:
            n = text.count(kw)
            if n:
                score += n
                found.append(f"{kw}×{n}")
        if score:
            hits.append((score, item, found))
    hits.sort(key=lambda x: (-x[0], x[1]["id"]))
    out = []
    for score, item, found in hits[:limit]:
        out.append(
            {
                "score": score,
                "id": item["id"],
                "book": item["book"],
                "chapter": item["chapter"],
                "path": item["path"],
                "level": item["level_label"],
                "found": found,
            }
        )
    return out


def main() -> None:
    if len(sys.argv) < 2:
        print("usage: scan_keywords.py 词1 词2 ...")
        raise SystemExit(2)
    for row in search(sys.argv[1:]):
        print(f"{row['score']:4d}  {row['id']:36s}  {row['book']} · {row['chapter']}  [{', '.join(row['found'])}]")
        print(f"      {row['path']}")


if __name__ == "__main__":
    main()

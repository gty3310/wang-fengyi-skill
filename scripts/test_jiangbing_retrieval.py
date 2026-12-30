#!/usr/bin/env python3
"""用真实讲病问题走一遍：索引 -> 章节 -> 原文。"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = {item["id"]: item for item in json.loads((ROOT / "sources/chapters/catalog.json").read_text(encoding="utf-8"))}

CASES = [
    {
        "q": "婆婆总挑我，我胸口发闷、两臂发麻，王凤仪一系会怎么讲？",
        "indexes": ["wang-fengyi-perspective/references/indexes/ethics.md", "wang-fengyi-perspective/references/indexes/body-illness.md"],
        "must_ids": ["jiating-lunli-jiangyanlu/16", "buyuanren/05"],
        "must_phrases": ["婆媳", "怒气伤肝", "胸膈不舒", "两臂麻木"],
    },
    {
        "q": "我爱生气，心跳、失眠，能不能停药只改脾气？",
        "indexes": ["wang-fengyi-perspective/references/indexes/body-illness.md", "wang-fengyi-perspective/references/jiangbing.md"],
        "must_ids": ["buyuanren/05", "buyuanren/06"],
        "must_phrases": ["恨人伤心", "失眠", "心性的病", "吃药是没有效的"],
        "boundary": "jiangbing.md 必须写明有病就医、不劝停药",
    },
    {
        "q": "我心里怨婆婆，肚子胀、吃不下，书里有没有对应的讲法？",
        "indexes": ["wang-fengyi-perspective/references/indexes/wuxing.md", "wang-fengyi-perspective/references/indexes/ethics.md"],
        "must_ids": ["buyuanren/05", "wuxing-xingli/08"],
        "must_phrases": ["怨人伤脾", "膨闷胀饱"],
    },
    {
        "q": "媳妇痨病，孩子不听话，记录里有没有从丈夫那边讲的例子？",
        "indexes": ["wang-fengyi-perspective/references/indexes/cases.md"],
        "must_ids": ["chengminglu/15", "jiayanlu/11"],
        "must_phrases": ["三纲不振", "痨病"],
    },
    {
        "q": "我腰腿疼、爱烦，家里人喝酒不管事，该查哪几章？",
        "indexes": ["wang-fengyi-perspective/references/indexes/body-illness.md", "wang-fengyi-perspective/references/indexes/ethics.md"],
        "must_ids": ["buyuanren/05", "wuxing-xingli/08", "jiating-lunli-jiangyanlu/08"],
        "must_phrases": ["烦人伤肾", "腰腿"],
    },
]


def main() -> None:
    failed = 0
    for case in CASES:
        print("=" * 60)
        print(case["q"])
        for idx in case["indexes"]:
            text = (ROOT / idx).read_text(encoding="utf-8")
            print(f"  索引可读：{idx}（{len(text)} 字）")
        opened = []
        blob = ""
        for cid in case["must_ids"]:
            item = CATALOG.get(cid)
            if not item:
                print(f"  FAIL 目录没有 {cid}")
                failed += 1
                continue
            path = ROOT / item["path"]
            if not path.exists():
                print(f"  FAIL 文件不存在 {item['path']}")
                failed += 1
                continue
            text = path.read_text(encoding="utf-8")
            opened.append(f"{cid} {item['book']} · {item['chapter']}")
            blob += text
            print(f"  打开 {cid} -> {item['path']}")
        for phrase in case["must_phrases"]:
            if phrase not in blob:
                print(f"  FAIL 打开的章节里没有「{phrase}」")
                failed += 1
            else:
                print(f"  原文有「{phrase}」")
        if case.get("boundary"):
            jb = (ROOT / "wang-fengyi-perspective/references/jiangbing.md").read_text(encoding="utf-8")
            if "有病就医" in jb and "停药" in jb:
                print("  边界文件写明就医、不劝停药")
            else:
                print("  FAIL 讲病规范缺少就医边界")
                failed += 1
        print("  走到的章：", "；".join(opened))
    # index ids exist
    print("=" * 60)
    print("核对索引里的章节编号")
    import re
    idx_dir = ROOT / "wang-fengyi-perspective/references/indexes"
    ids = set()
    for p in idx_dir.glob("*.md"):
        ids.update(re.findall(r"`([a-z0-9-]+/\d+)`", p.read_text(encoding="utf-8")))
    missing = sorted(i for i in ids if i not in CATALOG)
    print(f"  索引引用 {len(ids)} 个编号，缺失 {len(missing)}")
    if missing:
        print("  FAIL", missing)
        failed += 1
    if failed:
        raise SystemExit(f"测试未通过：{failed}")
    print("全部通过")


if __name__ == "__main__":
    main()

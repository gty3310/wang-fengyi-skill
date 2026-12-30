#!/usr/bin/env python3
"""把 sources/ 里的全书拆成章节文件，供检索。不改原书文字。"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "sources"
OUT = SRC / "chapters"

REPO = "gty3310/wang-fengyi-skill"
DEFAULT_REF = "main"


def slug(text: str) -> str:
    table = str.maketrans(
        {
            "，": "-",
            ",": "-",
            "。": "",
            "、": "-",
            "：": "-",
            ":": "-",
            "（": "",
            "）": "",
            "(": "",
            ")": "",
            "【": "",
            "】": "",
            "《": "",
            "》": "",
            "·": "-",
            " ": "-",
            "　": "-",
            "/": "-",
        }
    )
    s = text.strip().translate(table)
    s = re.sub(r"-{2,}", "-", s).strip("-")
    return s or "section"


def read_lines(name: str) -> list[str]:
    return (SRC / name).read_text(encoding="utf-8").splitlines()


def _norm(line: str) -> str:
    s = line.strip()
    if s.startswith("#"):
        s = s.lstrip("#").strip()
    return s


def _hits(lines: list[str], marker: str, after: int) -> list[int]:
    exact = [i for i, line in enumerate(lines) if i >= after and _norm(line) == marker]
    if exact:
        return exact
    return [
        i
        for i, line in enumerate(lines)
        if i >= after and _norm(line).startswith(marker) and len(_norm(line)) <= max(len(marker) + 12, 24)
    ]


def find_body_starts(lines: list[str], markers: list[str], after: int = 0) -> list[tuple[int, str]]:
    """Walk forward: each marker is the first match after the previous one."""
    found: list[tuple[int, str]] = []
    cursor = after
    for marker in markers:
        hits = _hits(lines, marker, cursor)
        if not hits:
            raise SystemExit(f"marker not found after {cursor}: {marker!r}")
        found.append((hits[0], marker))
        cursor = hits[0] + 1
    return found


def write_chapter(
    book_id: str,
    index: int,
    title: str,
    body: list[str],
    meta: dict,
) -> dict:
    book_dir = OUT / book_id
    book_dir.mkdir(parents=True, exist_ok=True)
    fname = f"{index:02d}-{slug(title)}.md"
    path = book_dir / fname
    rel = f"sources/chapters/{book_id}/{fname}"
    header = [
        "---",
        f"id: {book_id}/{index:02d}",
        f"book: {meta['book']}",
        f"chapter: {title}",
        f"source: {meta['source']}",
        f"voice: {meta['voice']}",
        f"level: {meta['level']}",
        "note: 本章从原书拆出，正文未改字。讲病文字只作文献，不是医疗建议。",
        "---",
        "",
        f"# 《{meta['book']}》· {title}",
        "",
        f"- 原书：`{meta['source']}`",
        f"- 说话层级：{meta['level_label']}",
        f"- 本地路径：`{rel}`",
        "",
        "---",
        "",
    ]
    text = "\n".join(header + [line.rstrip() for line in body]).rstrip() + "\n"
    path.write_text(text, encoding="utf-8")
    return {
        "id": f"{book_id}/{index:02d}",
        "book_id": book_id,
        "book": meta["book"],
        "chapter": title,
        "path": rel,
        "source": meta["source"],
        "voice": meta["voice"],
        "level": meta["level"],
        "level_label": meta["level_label"],
    }


def split_by_markers(
    book_id: str,
    source: str,
    markers: list[str],
    meta: dict,
    after: int = 0,
    include_front: bool = True,
    front_title: str = "书前",
) -> list[dict]:
    lines = read_lines(source)
    starts = find_body_starts(lines, markers, after=after)
    chapters: list[dict] = []
    idx = 0
    if include_front and starts[0][0] > 0:
        front = lines[: starts[0][0]]
        if any(x.strip() for x in front):
            idx += 1
            chapters.append(write_chapter(book_id, idx, front_title, front, meta))
    for i, (start, title) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(lines)
        idx += 1
        chapters.append(write_chapter(book_id, idx, title, lines[start:end], meta))
    return chapters


def split_buyuanren() -> list[dict]:
    meta = {
        "book": "不怨人",
        "source": "sources/buyuanren.txt",
        "voice": "王凤仪讲，后人辑为十二章一百一十八条",
        "level": "wang",
        "level_label": "王凤仪讲道记录（辑本）",
    }
    lines = read_lines("buyuanren.txt")
    markers = [
        "【不怨人】",
        "【不生气，不上火】",
        "【找好处，认不是】",
        "【五行性】",
        "【三界】",
        "【三性】",
        "【三命】",
        "【性命】",
        "【四大界】",
        "【学道】",
        "【立命】",
        "【化性】",
    ]
    starts = []
    for m in markers:
        hits = [i for i, line in enumerate(lines) if line.strip() == m]
        if not hits:
            raise SystemExit(f"buyuanren missing {m}")
        starts.append((hits[0], m.strip("【】")))
    chapters = []
    chapters.append(write_chapter("buyuanren", 1, "书前", lines[: starts[0][0]], meta))
    for i, (start, title) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(lines)
        chapters.append(write_chapter("buyuanren", i + 2, title, lines[start:end], meta))
    return chapters


def split_zhengyanlu() -> list[dict]:
    meta = {
        "book": "性理疗病征验录",
        "source": "sources/xingli-liaobing-zhengyanlu.txt",
        "voice": "阎海川笔录历年讲病事例",
        "level": "disciple",
        "level_label": "弟子笔录的病例（无从核验，非医疗依据）",
    }
    lines = read_lines("xingli-liaobing-zhengyanlu.txt")
    # body starts after TOC; find last 整理说明 then use later short titles
    body_after = 0
    for i, line in enumerate(lines):
        if line.strip() == "整理说明" and i > 20:
            body_after = i
            break
    # collect short titles in body
    titles: list[tuple[int, str]] = []
    for i, line in enumerate(lines):
        if i < body_after:
            continue
        s = line.strip()
        if not s or len(s) > 22:
            continue
        if s in {"整理说明", "整理日志", "序言", "说明"}:
            titles.append((i, s))
            continue
        if s.startswith("★") or s.startswith("2011-") or s.startswith("2010-"):
            continue
        if any(x in s for x in ("康德", "谨识", "笔记", "编篡", "正字", "大满洲")):
            continue
        if s.replace("\u3000", "").replace(" ", "") == "":
            continue
        # skip verse lines
        if "，" in s or "。" in s:
            continue
        titles.append((i, s))
    # keep first occurrence of each title in body
    seen = set()
    starts = []
    for i, s in titles:
        if s in seen:
            continue
        seen.add(s)
        starts.append((i, s))
    if not starts:
        raise SystemExit("zhengyanlu: no titles")
    chapters = []
    idx = 0
    if starts[0][0] > 0:
        idx += 1
        chapters.append(write_chapter("xingli-liaobing-zhengyanlu", idx, "书前", lines[: starts[0][0]], meta))
    for i, (start, title) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(lines)
        idx += 1
        chapters.append(write_chapter("xingli-liaobing-zhengyanlu", idx, title, lines[start:end], meta))
    return chapters


BOOKS = []


def add_book(book_id, source, book, voice, level, level_label, markers, after=0, front="书前"):
    BOOKS.append(
        {
            "book_id": book_id,
            "source": source,
            "meta": {
                "book": book,
                "source": f"sources/{source}",
                "voice": voice,
                "level": level,
                "level_label": level_label,
            },
            "markers": markers,
            "after": after,
            "front": front,
        }
    )


def main() -> None:
    if OUT.exists():
        for p in OUT.rglob("*"):
            if p.is_file():
                p.unlink()
    OUT.mkdir(parents=True, exist_ok=True)

    catalog: list[dict] = []
    catalog.extend(split_buyuanren())

    add_book(
        "huaxingtan-n12345",
        "huaxingtan-n12345.txt",
        "王凤仪化性谈（n12345本）",
        "与《不怨人》同为十二章一百一十八条，用字有异文",
        "wang",
        "王凤仪讲道记录（另一网络本）",
        [
            "前言",
            "不怨人",
            "不生气，不上火",
            "找好处，认不是",
            "五行性",
            "三界",
            "三性",
            "三命",
            "性命",
            "四大界",
            "学道",
            "立命",
            "化性",
            "五行图表",
            "问性疗病法",
            "整理日志",
        ],
        after=45,
    )
    add_book(
        "chengminglu",
        "chengminglu.txt",
        "诚明录",
        "王凤仪讲述，王国华等记录",
        "wang",
        "王凤仪讲述，王国华等记录",
        [
            "天地",
            "鬼神",
            "性命",
            "三界",
            "四界",
            "五行",
            "孝道",
            "妇女道",
            "家庭",
            "迩言",
            "发蒙",
            "譬喻",
            "教学",
            "劝病",
            "社会",
            "事证",
            "储金立业",
            "整理日志",
        ],
        after=520,
    )
    add_book(
        "jiayanlu",
        "jiayanlu.txt",
        "嘉言录",
        "汇编本。宋光宇说取材于朱允恭、张玉符语录，赵见龙《道德讲义》，以及郑子东听讲笔记",
        "disciple",
        "弟子与后人汇编，引用时写节名，不写成《不怨人》条号",
        [f"第{n}节" for n in [
            "一", "二", "三", "四", "五", "六", "七", "八", "九", "十",
            "十一", "十二", "十三", "十四", "十五", "十六", "十七", "十八", "十九", "二十",
            "二十一", "二十二", "二十三", "二十四", "二十五", "二十六", "二十七", "二十八", "二十九", "三十",
        ]],
        after=80,
    )
    # jiayanlu markers need full titles; rebuild below if needed

    # Use explicit full titles for 嘉言录
    BOOKS[-1]["markers"] = [
        "第一节 善恶",
        "第二节 学圣",
        "第三节 学佛",
        "第四节 天道",
        "第五节 破迷",
        "第六节 不怨人",
        "第七节 不生气 不上火",
        "第八节 找好处 认不是",
        "第九节 五行性",
        "第十节 讲病",
        "第十一节 讲道",
        "第十二节 慈道",
        "第十三节 孝道",
        "第十四节 妇女道",
        "第十五节 姑娘道·媳妇道·老太太道",
        "第十六节 夫妇道",
        "第十七节 立业结婚",
        "第十八节 因果",
        "第十九节 三界",
        "第二十节 三性",
        "第二十一节 三命",
        "第二十二节 性命",
        "第二十三节 立命",
        "第二十四节 化性",
        "第二十五节 学道",
        "第二十六节 悟道",
        "第二十七节 道德会",
        "第二十八节 行道做德",
        "第二十九节 四大界",
        "第三十节 立志",
        "整理日志",
    ]

    add_book(
        "duxinglu",
        "duxinglu.txt",
        "笃行录",
        "王国华记述父亲行事，节后附言也是王国华所写",
        "disciple",
        "王国华记述。附言是王国华的话，不是王凤仪原话",
        ["凡例", "赘言", "一、牧牛", "二、佣工", "三、力田", "四、从善", "五、庐墓", "六、赴东", "七、兴学", "整理日志"],
        after=180,
    )
    add_book(
        "yanxinglu",
        "yanxinglu.txt",
        "言行录",
        "郑子东讲述，郑宜时编辑",
        "disciple",
        "郑子东讲述、郑宜时编辑。标明讲述，是转述",
        [
            "序一",
            "序二",
            "《王凤仪言行录》再修订始末",
            "卷一 王凤仪善人行道实录",
            "第一章 童年（1864－1876）",
            "第二章 佣工（1877－1892）",
            "第三章 实行（1891－1897）",
            "第四章 明道（1898－1899）",
            "第五章 讲病齐家（1900）",
            "第六章 守墓（1901－1904年）",
            "第七章 度世化人（1904－1905年）",
            "第八章 倡办女学（1906－1909年）",
            "第九章 兴学受挫（1909年）",
            "卷二 王凤仪善人讲道（教人）兴学录",
            "第十章 讲病兴学（1911－1917）",
            "第十一章 吉林省兴学（1918－1922）",
            "第十二章 黑龙江省兴学（1922－1923）",
            "第十三章 兴学大会（1924年）",
            "第十四章 游行讲演团(1924－1925年)",
            "第十五章 贮金立业（1925年）",
            "第十六章 家庭教育研究大会（1925－1927年）",
            "第十七章 崇俭结婚（1927－1928年）",
            "卷三 王凤仪善人讲道（教人）创会录",
            "第十八章 北平万国道德总会（1929－1930年）",
            "第十九章 教人行道（1930－1932年）",
            "第二十章 东北立会（1933－1934年）",
            "第二十一章 游行讲道（1935－1936年）",
            "第二十二章 高级班",
            "第二十三章 圣者仪范（1936－1937年）",
            "整理日志",
        ],
        after=675,
    )
    add_book(
        "nianpu-yulu",
        "nianpu-yulu.txt",
        "年谱与语录",
        "朱允恭（字循天）编",
        "disciple",
        "朱允恭编。年谱是弟子所写；语录是分类编辑的讲话记录",
        [
            "前言",
            "年谱",
            "0-10岁",
            "11-20岁",
            "21-30岁",
            "31-40岁",
            "41-50岁",
            "51-60岁",
            "61-70岁",
            "71-74岁",
            "王凤仪先生纪念碑文",
            "语录",
            "第一篇 三界",
            "第二篇 五行",
            "第三篇 四大界",
            "第四篇 性理疗病",
            "第五篇 伦理",
            "第六篇 社会",
            "第七篇 诲人",
            "作者小传",
            "后记",
        ],
        after=310,
    )
    add_book(
        "shierzi-xinchuan",
        "shierzi-xinchuan.txt",
        "十二字薪传",
        "通行本题王凤仪，这次所用网络本没有另署记录人",
        "wang",
        "通行本题王凤仪。记录人不详，引用时写节名",
        [
            "第一节 十二字薪传",
            "第二节 三界是人的来踪",
            "第三节 三界分清",
            "第四节 清三界",
            "第五节 三界和三教",
            "第六节 三性",
            "第七节 三命",
            "第八节 三身",
            "第九节 横超三界",
            "第十节 五行性",
            "第十一节 五行性识别法",
            "第十二节 心界五行",
            "第十三节 身界五行",
            "第十四节 五行相生",
            "第十五节 五行相克",
            "第十六节 五行逆运",
            "第十七节 五行圆转",
            "第十八节 家庭五行定位",
            "第十九节 四大界",
            "第二十节 十二字道",
            "整理日志",
        ],
        after=50,
    )
    add_book(
        "jiating-lunli-jiangyanlu",
        "jiating-lunli-jiangyanlu.txt",
        "家庭伦理讲演录",
        "于从云根据王凤仪女子讲习班讲稿整理",
        "disciple",
        "于从云整理。性别和家庭角色条目有时代局限",
        [
            "出版前言",
            "伦理讲演录",
            "一、为人子之道",
            "二、姑娘道",
            "三、媳妇道",
            "四、老太太道",
            "五、夫妇道",
            "六、三纲三从之真理",
            "七、父母之道",
            "八、教育子女之道",
            "九、教与管的区别",
            "十、兄弟道",
            "十一、妯娌道",
            "十二、姑嫂道",
            "十三、婆媳道",
            "十四、继母道",
            "十五、孀妇道",
            "十六、朋友道",
            "十七、妇德女道",
            "十八、家庭五行定位与生克",
            "十九、家道转移在根底之培养",
            "二十、四等家庭之根底",
            "二十一、新家庭之建设",
            "出版补记",
            "整理日志",
        ],
        after=62,
    )
    add_book(
        "jiating-liubu-jiaoyu",
        "jiating-liubu-jiaoyu.txt",
        "家庭六步教育",
        "张晓阳编辑。不是王凤仪逐句口述",
        "later",
        "后来编成的家庭教育册，不能把全书句子都当成王凤仪原话",
        [
            "原序",
            "第一篇 根本教",
            "第二篇 胎教",
            "第三篇 襁褓教育",
            "第四篇 乳教",
            "第五篇 婴儿教育",
            "第六篇 儿童教育",
            "附一：四爱浅说",
            "附二：胎产要言",
            "整理日志",
        ],
        after=88,
    )
    add_book(
        "wuxing-xingli",
        "wuxing-xingli.txt",
        "五行性理",
        "通行本归在王凤仪名下。网络本说明是据其性理整理",
        "later",
        "后人按王凤仪性理整理，不是另一套独立学说",
        [
            "三性",
            "三界",
            "三命",
            "四界",
            "五行",
            "五行形相歌",
            "五行病状歌",
            "三界五行",
            "五行分阴阳",
            "男女行运顺逆",
            "五行相生",
            "五行相克",
            "家庭五行生克",
            "五行制伏",
            "五行化和",
            "五行旺相休求比和",
            "五行岁时",
            "眼分五行",
            "男女运数之差",
            "五行定义",
            "五行性横对照表",
            "附录：网络录入说明",
            "整理日志",
        ],
        after=90,
    )
    add_book(
        "xingli-jicheng",
        "xingli-jicheng.txt",
        "性理集成",
        "书前说明：根据王凤仪所阐明的性理",
        "later",
        "后人按王凤仪性理整理。与《五行性理》不是同一本书",
        [
            "引言",
            "五行来源",
            "十二月卦象",
            "五行人性",
            "谈性质次第",
            "五行人之形态",
            "色运形之刑克",
            "声音之五行",
            "五阴质之表现",
            "五行简断法",
            "五行阴面分别断法",
            "五行阳面的功能",
            "五阳质相生图",
            "五真浅解",
            "阳来阳生",
            "五气朝元",
            "五行不化有害心命",
            "五行攒簇",
            "五行之能",
            "生育与五行的关系",
            "五阴质为伤德之巨魔",
            "五行之顺逆",
            "五行相克",
            "因制成化",
            "五行化合",
            "张雅轩讲五行",
            "冯涵清讲五行",
            "日四季之应事",
            "女子月中四季",
            "补充五行的区别",
            "男女行运顺逆图",
            "女子五行补充法",
            "小孩五行补充法",
            "三界分五行阴阳表",
            "疾病五行",
            "五阴质之言行",
            "不敢为天下先",
            "顺则生人",
            "缩子见母",
            "率性之谓道",
            "性动必克",
            "化性了因果",
            "火水性人之性质",
            "不服时的表现",
            "女子运用五行",
            "内圣要道",
            "五行四时旺相休囚定例",
            "五行一览表",
            "附录：网络录入说明",
            "整理日志",
        ],
        after=238,
    )
    add_book(
        "daode-jiangyi",
        "daode-jiangyi.txt",
        "道德讲义",
        "赵见龙笔记。部分语录由赵见龙略加阐释",
        "commentary",
        "赵见龙笔记。阐释部分不是王凤仪原话",
        [
            "王善人略历",
            "赵见龙（本书作者）略历",
            "天性用事",
            "道自心中求",
            "道自逆中求",
            "道自净中求",
            "道自行中求",
            "道自低处求",
            "境缘皆自造",
            "不见他人过",
            "素位而行",
            "四大界",
            "整理日志",
        ],
        after=40,
    )
    add_book(
        "shizuo-suibi-1937",
        "shizuo-suibi-1937.txt",
        "侍坐随笔（一九三七年）",
        "朱允恭笔录。不是十二卷全文",
        "disciple",
        "朱允恭笔录。只收到一九三七年部分月份",
        [
            "王凤仪简介",
            "编者的话",
            "一九三七年一月",
            "一九三七年二月",
            "一九三七年三月",
            "一九三七年四月",
            "一九三七年九月",
            "一九三七年十月",
            "一九三七年十一月",
        ],
        after=0,
    )

    for spec in BOOKS:
        catalog.extend(
            split_by_markers(
                spec["book_id"],
                spec["source"],
                spec["markers"],
                spec["meta"],
                after=spec["after"],
                front_title=spec["front"],
            )
        )

    catalog.extend(split_zhengyanlu())

    # short files kept whole
    shorts = [
        (
            "chengminglu-xu",
            "chengminglu-xu.txt",
            "诚明录序",
            "诚明录序",
            "王国华",
            "commentary",
            "王国华序，不是王凤仪原话",
        ),
        (
            "huaxingtan-wenxing-liaobing",
            "huaxingtan-wenxing-liaobing.txt",
            "化性谈附篇",
            "五行图表与问性疗病法",
            "该网络本所附，整理者未另署名",
            "later",
            "讲病口令，不是医疗方法",
        ),
        (
            "buyuanren-md",
            "buyuanren.md",
            "不怨人（带存档说明的同一份）",
            "全文",
            "与 buyuanren.txt 同一份，前面加了存档说明",
            "wang",
            "与《不怨人》正文相同",
        ),
    ]
    for book_id, source, book, chapter, voice, level, level_label in shorts:
        meta = {
            "book": book,
            "source": f"sources/{source}",
            "voice": voice,
            "level": level,
            "level_label": level_label,
        }
        catalog.append(write_chapter(book_id, 1, chapter, read_lines(source), meta))

    catalog_path = OUT / "catalog.json"
    catalog_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # human catalog
    lines = [
        "# 章节目录",
        "",
        "原书仍在 `sources/*.txt`，未改字。这里是按章拆开的检索本，方便按章打开。",
        "",
        "本地读 `path`。只装了 skill 时，用下面的链接。`main` 在本改动合并后生效；合并前把 `main` 换成当前分支名。",
        "",
        "| 编号 | 书 | 章 | 层级 | 本地路径 |",
        "|---|---|---|---|---|",
    ]
    for item in catalog:
        lines.append(
            f"| `{item['id']}` | {item['book']} | {item['chapter']} | {item['level_label']} | `{item['path']}` |"
        )
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {len(catalog)} chapters")


if __name__ == "__main__":
    main()

# 王凤仪 · 修身视角与书库检索

这是一份按女娲流程蒸馏的 Agent Skill。用途有两层：

1. 修身：遇事先找自己的不是，不怨人，也不向对方讨道。
2. 检索：作为整个仓库书库的入口，帮助查章节、做研究，并按记录讲王凤仪一系的性理讲病。

它不是医疗工具，也不能代替就医。王凤仪（1864–1937）没有亲笔著作。这里的「著作」都是他口述、弟子和后人整理的记录。

## 怎么用

仓库公开在 https://github.com/gty3310/wang-fengyi-skill 。

一键安装：

```bash
npx skills add gty3310/wang-fengyi-skill
```

也可以只拷贝 skill 目录：

```bash
git clone https://github.com/gty3310/wang-fengyi-skill.git
cp -R wang-fengyi-skill/wang-fengyi-perspective ~/.cursor/skills/
```

然后可以说：

- 用王凤仪的视角
- 王凤仪会怎么看
- 切换到王凤仪
- 不怨人
- 认不是
- 查王凤仪
- 讲病
- 性理

一般性的问题不会自动触发。

## 三种取书方式

- **本地有仓库**：直接读 `sources/chapters/` 里的章节。原书仍在 `sources/*.txt`。
- **只装了 skill**：按 `wang-fengyi-perspective/references/access.md` 里的链接取章。国内访问 GitHub 不稳时，先用 jsDelivr 或 jsdmirror。
- **豆包、Kimi**：打开章节网页，或把单章文件当作附件。不要一次上传全书。

安装 skill 不会带上原文。索引在 skill 里，正文在仓库里。

## 目录

```
wang-fengyi-perspective/          可单独安装的 skill
  SKILL.md
  references/
    retrieval.md                  检索方法
    jiangbing.md                  讲病流程和引用规范
    access.md                     本地、GitHub、镜像
    catalog.md                    书目
    lineage.md                    弟子和再传
    external.md                   外部资料
    extend.md                     以后怎么加
    indexes/                      主题、概念、五行、病名、伦理、案例
sources/                          原文，不随 skill 安装
  *.txt                           原书，未改字
  chapters/                       按章拆开的检索本
scripts/build_chapters.py         重新拆章
README.md
CHANGELOG.md
LICENSE
```

## 讲病时怎么查

1. 先说有病就医，药不要停。
2. 用病名、五行、伦理或案例索引找到章节。
3. 打开原文，区分王凤仪记录、弟子转述、后人讲解。
4. 找不到就说找不到，不编。

细目见 `wang-fengyi-perspective/references/jiangbing.md`。

## 以后怎么加

- 加书：原文放进 `sources/`，在 `scripts/build_chapters.py` 登记章题，运行拆章脚本，再补索引。
- 加人物：写进 `references/lineage.md`，查清是弟子还是再传。
- 加外部资料：先核对链接，再写进 `references/external.md`。

完整步骤见 `wang-fengyi-perspective/references/extend.md`。

刘有生的《让阳光自然播洒》在另一个仓库：https://github.com/gty3310/liu-yousheng-skill 。全文目前在 PR #1，尚未合并进该仓库的 `main`。链接和核对日期见 `references/lineage.md`。

## 依据

核心文本是《不怨人》，又名《化性谈》，12 章 118 条。引用写章名和条号。

其他已收录的记录包括《诚明录》《嘉言录》《笃行录》《言行录》《年谱与语录》《十二字薪传》《家庭伦理讲演录》，以及几部后来的整理本。整理者、版本和没找到全文的书，都写在 `sources/README.md`。

讲病、病例、脏腑对应，只作历史记录。性别和家庭角色的条目有时代局限，不能当成今天的义务。

## 许可

蒸馏写成的 skill、说明和调研笔记，按 CC BY-NC-SA 4.0 提供。原文的权利状况见 `LICENSE`。

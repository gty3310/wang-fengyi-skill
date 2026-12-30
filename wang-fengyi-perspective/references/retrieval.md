# 检索方法

本 skill 是书库入口。全文不在本目录里。先查索引，再打开对应章节，再引用。

## 三种环境

1. **本地有仓库**：读 `sources/chapters/` 下的章节文件。原书仍在 `sources/*.txt`，未改字。
2. **只装了 skill**：用下面的稳定链接取章节。先试 jsDelivr 镜像，再试 GitHub。
3. **豆包、Kimi 这类只能读网页或附件的环境**：请对方打开章节的网页链接，或把章节文件当作附件。国内访问 GitHub 不稳时，优先用 jsDelivr 或 jsdmirror。

链接模板（把 `{path}` 换成目录里的路径，例如 `sources/chapters/buyuanren/05-五行性.md`）：

- 网页阅读：`https://github.com/gty3310/wang-fengyi-skill/blob/main/{path}`
- 原始文本：`https://raw.githubusercontent.com/gty3310/wang-fengyi-skill/main/{path}`
- 国内较常用的镜像：`https://cdn.jsdelivr.net/gh/gty3310/wang-fengyi-skill@main/{path}`
- 备用镜像：`https://cdn.jsdmirror.com/gh/gty3310/wang-fengyi-skill@main/{path}`
- 备用代理：`https://ghproxy.net/https://raw.githubusercontent.com/gty3310/wang-fengyi-skill/main/{path}`

本改动合并进 `main` 之前，把上面的 `main` 换成当前分支 `cursor/jiangbing-retrieval-66ee`。

章节总目：`sources/chapters/README.md`  
机器目录：`sources/chapters/catalog.json`

## 怎么查

1. 先判断问题类型：主题、概念、五行性、身体部位或病名、伦理关系、人物案例。
2. 打开对应索引：
   - 主题：`indexes/topics.md`
   - 概念：`indexes/concepts.md`
   - 五行性：`indexes/wuxing.md`
   - 身体与病名：`indexes/body-illness.md`
   - 伦理关系：`indexes/ethics.md`
   - 人物案例：`indexes/cases.md`
3. 按索引给出的章节编号打开 1 到 3 个最相关的章节，不要整库通读。
4. 同一句话若《不怨人》和其他书都有，优先引《不怨人》章名和条号。
5. 索引没有的，在本地对 `sources/chapters/` 做关键词搜索；只装 skill 时，先打开 `sources/chapters/README.md`，再按书名找章。
6. 找不到就说找不到，不补一段像原话的句子。

## 讲病时多走一步

讲病问题先走 `jiangbing.md` 的流程。身体对应只引记录里的说法，并标明那是当年的讲法，不是诊断。有病就医。

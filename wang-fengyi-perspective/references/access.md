# 怎么取到章节

原书没有改字。检索用的是按章拆开的文件，目录在 `sources/chapters/`。

## 本地

仓库根目录下直接打开：

```
sources/chapters/buyuanren/05-五行性.md
sources/chapters/catalog.json
```

也可以先读原书 `sources/buyuanren.txt`。章节文件只是把原书按章切开，正文仍是原句。

## 只装了 skill

skill 目录里没有全文。用链接取：

| 用途 | 地址 |
|---|---|
| 章节总目 | https://github.com/gty3310/wang-fengyi-skill/blob/main/sources/chapters/README.md |
| 机器目录 | https://cdn.jsdelivr.net/gh/gty3310/wang-fengyi-skill@main/sources/chapters/catalog.json |
| 某一章 | 把总目里的路径接到下面任一前缀后面 |

前缀：

1. `https://cdn.jsdelivr.net/gh/gty3310/wang-fengyi-skill@main/`
2. `https://cdn.jsdmirror.com/gh/gty3310/wang-fengyi-skill@main/`
3. `https://raw.githubusercontent.com/gty3310/wang-fengyi-skill/main/`
4. `https://github.com/gty3310/wang-fengyi-skill/blob/main/`

2026-12-30 在编写环境里核对过：jsDelivr、jsdmirror、raw、GitHub 网页都能取到当时 `main` 上的文件。国内网络情况会变，所以同时给出镜像和 GitHub。

本改动合并前，把 `main` 换成 `cursor/jiangbing-retrieval-66ee`。

## 豆包、Kimi

这些环境通常能打开网页，或读取你上传的附件。

- 能打开网页：把章节的 GitHub 网页链接或 jsDelivr 链接发给它。
- 打不开 GitHub：改用 jsDelivr 或 jsdmirror。
- 仍然打不开：把对应章节文件下载后当作附件上传。不要把全书一次塞进对话。

## 刘有生的书

《让阳光自然播洒》不在本仓库。见 `lineage.md`。

# 王凤仪 · 修身视角

这是一份按女娲流程蒸馏的 Agent Skill。用途是修身：遇事先找自己的不是，不怨人，也不向对方讨道。它不是医疗工具，也不能代替就医。

王凤仪（1864–1937）没有亲笔著作。这里的「著作」都是他口述、弟子和后人整理的记录。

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

一般性的问题不会自动触发。

全文在 `sources/`，不在 skill 目录里。安装 skill 不会带上这些原文。要核对原句，打开 `sources/`，书目和版本见 `sources/README.md`。

## 目录

```
wang-fengyi-perspective/   可单独安装的 skill
  SKILL.md
  references/
sources/                   原文，不随 skill 安装
README.md
CHANGELOG.md
LICENSE
```

## 依据

核心文本是《不怨人》，又名《化性谈》，12 章 118 条。引用写章名和条号。

其他已收录的记录包括《诚明录》《嘉言录》《笃行录》《言行录》《年谱与语录》《十二字薪传》《家庭伦理讲演录》，以及几部后来的整理本。整理者、版本和没找到全文的书，都写在 `sources/README.md`。

讲病、病例、脏腑对应，只作历史记录。性别和家庭角色的条目有时代局限，不能当成今天的义务。

## 许可

蒸馏写成的 skill、说明和调研笔记，按 CC BY-NC-SA 4.0 提供。原文的权利状况见 `LICENSE`。

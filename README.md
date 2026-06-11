# Zotero Obsidian Paper Reader

English | [中文](#中文说明)

This repository contains a Codex skill for turning Zotero or local academic PDFs into bilingual Obsidian deep-reading packs. It is designed for paper learning workflows where the user wants embedded figure screenshots, Chinese explanations, figure legend guidance, terminology, reviewer-style critique, and practical reading advice in a local Obsidian vault.

## What It Does

- Searches or uses Zotero papers and local PDF attachments.
- Extracts PDF pages or cropped figure screenshots into `assets/`.
- Builds Obsidian Markdown notes with one complete note per paper.
- Explains figures, legends, methods, terms, and claims in beginner-friendly Chinese.
- Adds strict reviewer questions:
  1. What problem is the paper really solving?
  2. What contribution does it claim?
  3. Where will reviewers likely attack it?
  4. What should a graduate student read closely or skip?

## Repository Layout

```text
zotero-obsidian-paper-reader-skill/
├─ README.md
└─ zotero-obsidian-paper-reader/
   ├─ SKILL.md
   ├─ agents/openai.yaml
   ├─ references/
   └─ scripts/
```

## Install

Copy the `zotero-obsidian-paper-reader` folder into your Codex skills directory, for example:

```text
C:\Users\<you>\.codex\skills\zotero-obsidian-paper-reader
```

Then invoke it in Codex with:

```text
Use $zotero-obsidian-paper-reader to turn these Zotero PDFs into a bilingual Obsidian paper-reading vault.
```

## Requirements

- Python 3
- PyMuPDF for PDF screenshot extraction:

```bash
pip install pymupdf
```

The skill works best with the Zotero plugin, but it can also use direct local PDF paths.

## Notes on Copyright

The generated vault is intended for local personal study. The skill avoids recreating a full copyrighted paper as a complete bilingual substitute. It uses figure screenshots from the user's local PDFs, short English context, and Chinese learning explanations.

---

# 中文说明

这个仓库包含一个 Codex skill，用来把 Zotero 文献或本地 PDF 转成 Obsidian 论文精读包。它适合这种需求：用户不想只看摘要，而是希望在 Obsidian 里看到 PDF/figure 截图、图注中文解释、术语说明、正文导读、审稿人式批判，以及“研究生该精读/跳过什么”的建议。

## 它能做什么

- 从 Zotero 或本地路径找到论文 PDF。
- 从 PDF 里裁出整页或 Figure 截图，放进 `assets/`。
- 生成 Obsidian Markdown 笔记，默认“一篇论文一个完整大笔记”。
- 用中文解释图、图注、方法、术语和文章主张，适合小白入门。
- 每篇文章都回答严格审稿人问题：
  1. 它真正想解决的问题是什么？
  2. 它声称的贡献是什么？
  3. 最可能被 reviewer 攻击的地方在哪里？
  4. 如果我是同方向研究生，应该精读哪部分，跳过哪部分？

## 安装方式

把 `zotero-obsidian-paper-reader` 文件夹复制到你的 Codex skills 目录，例如：

```text
C:\Users\<你的用户名>\.codex\skills\zotero-obsidian-paper-reader
```

之后在 Codex 里这样调用：

```text
Use $zotero-obsidian-paper-reader 把这些 Zotero PDF 做成中英结合的 Obsidian 论文精读库。
```

## 依赖

- Python 3
- PyMuPDF，用于 PDF 截图：

```bash
pip install pymupdf
```

最好配合 Zotero 插件使用；如果没有 Zotero，也可以直接给本地 PDF 路径。

## 版权说明

生成内容用于本地个人学习。skill 不会把版权论文整篇复制成完整中英替代版本；它以本地 PDF 截图、必要英文短句、中文导读和解释为主。

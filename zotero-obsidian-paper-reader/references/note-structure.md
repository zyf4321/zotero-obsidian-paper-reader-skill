# Obsidian Paper Note Structure

Use this structure for each paper. Keep all learning content for one paper in one Markdown file.

## Frontmatter

Include practical metadata:

```yaml
---
title: Paper title
authors: Author A; Author B
journal: Journal or meeting
year: 2025
zotero_key: ABC123
tags: [paper-reading, spatial-transcriptomics]
---
```

## Required Sections

1. `# Paper title`
2. Original PDF path or Zotero attachment note
3. `## 先给小白的一句话` / `Plain-language one-liner`
4. `## 你先懂这些术语` / `Terms to understand first`
5. Figure sections, one per figure
6. `## 正文导读` / `Guided reading`
7. `## 严格审稿人视角` / `Strict reviewer view`
8. `## 这篇你真正要带走什么` / `What to take away`

## Figure Section Pattern

Use this pattern for every figure or figure-like panel:

```markdown
## Figure 1: short Chinese title

![Figure 1](assets/paper1_figure1.png)

### English context / legend core meaning

Summarize the English legend or preserve only short essential original phrases.

### 中文翻译式解释

Translate and explain the legend in Chinese. Do not merely translate words; explain what the figure is trying to prove.

### Panel-by-panel

**a:** Explain what this panel shows and how to read it.

**b:** Explain the biological or computational point.

### 小白版理解

Explain with everyday analogies when needed.

### 审稿人怎么看

State the strength and the likely criticism.
```

## Bilingual Style

- Keep English titles, figure names, gene names, algorithms, and short phrases.
- Put Chinese explanation immediately under the English context.
- Avoid long uninterrupted English blocks.
- Explain AI/computational terms as research operations: "what input, what output, what assumption, what risk."

## Obsidian Usability

- Use relative image paths: `assets/name.png`.
- Avoid splitting terminology into many tiny notes unless the user explicitly wants a graph-style vault.
- Keep headings stable and descriptive so the outline pane is useful.
- If a paper has no real figures in the PDF, include a full-page screenshot and state the limitation.

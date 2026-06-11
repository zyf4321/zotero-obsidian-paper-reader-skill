---
name: zotero-obsidian-paper-reader
description: Create bilingual English-Chinese Obsidian deep-reading vaults from Zotero or local academic PDFs, including PDF/figure screenshots, figure legend translation and explanation, novice-friendly background, terminology, reviewer-style critique, and "what to read or skip" guidance. Use when the user asks to turn Zotero papers, PDFs, literature, figures, captions, or paper-reading tasks into Obsidian Markdown notes, especially for Chinese learning notes, figure-by-figure explanations, or reviewer questions.
---

# Zotero Obsidian Paper Reader

## Overview

Build a local Obsidian-ready paper-reading pack from Zotero items or local PDFs. Optimize for the user's learning experience: one complete note per paper, embedded figure screenshots, Chinese explanations under the relevant English context, and minimal jumping between notes.

Use this skill with the `Zotero` plugin when papers are in Zotero. Use local PDF paths directly when the user provides files outside Zotero.

## Output Principles

- Prefer `one paper = one complete Markdown note`.
- Put figures, legend explanation, terminology, reviewer critique, and reading advice inside the same paper note.
- Keep a small `00_阅读入口.md` / `00_Reading_Index.md` only for navigation.
- Store images in `assets/` and embed them with relative Markdown links such as `![Figure 1](assets/paper1_figure1.png)`.
- Make the note useful without forcing the user to open the PDF, while still linking the original PDF path.
- For novice users, explain terms at first use and translate algorithmic language into plain biology/research logic.

## Copyright Boundary

Do not recreate a full copyrighted paper as a full bilingual substitute. For non-open or unclear licenses:

- Keep original English mainly in PDF/figure screenshots and short necessary excerpts.
- Provide Chinese translation, paraphrase, explanation, and guided reading.
- Figure screenshots from the user's local PDFs are acceptable for local personal-study vaults, but do not publish the generated vault.

If the PDF is explicitly open access with a permissive license, you may preserve more original legend text, but still prefer learning-oriented explanations over bulk copying.

## Workflow

1. **Clarify scope only if needed.**
   - If the user gave topic + Zotero, search Zotero first.
   - If the user gave exact PDFs, use those files.
   - If the user asks for Obsidian but no output path, create a local vault under the current workspace with a descriptive name.

2. **Resolve source PDFs.**
   - For Zotero: run status/search/children/file-url with the Zotero helper.
   - Record item title, authors, year, Zotero key, attachment key, DOI/URL when available.
   - Confirm each selected paper has a PDF attachment or local path.

3. **Inspect each PDF before writing.**
   - Count pages.
   - Extract text to identify title, abstract, section structure, figure markers, and legend placement.
   - Determine whether the PDF is a full article, review/commentary, meeting abstract, or supplement.
   - If figures are missing or only embedded in a single-page abstract, state that plainly in the note.

4. **Extract images into `assets/`.**
   - Use `scripts/extract_pdf_assets.py` for full-page and cropped figure screenshots.
   - Prefer crops that include the figure and its visible legend when practical.
   - For tiny poster/abstract figures, crop enlarged images separately.

5. **Write each paper note.**
   - Follow `references/note-structure.md`.
   - For each figure, include: image, English context/legend summary, Chinese translation/explanation, panel-by-panel reading, novice explanation, reviewer critique.
   - Keep paper-specific terminology inside the same note; avoid forcing the user to jump to a separate glossary.

6. **Answer reviewer questions in every paper note.**
   - Use `references/reviewer-questions.md`.
   - Always cover:
     1. What problem is it really trying to solve?
     2. What contribution does it claim?
     3. Where will reviewers most likely attack it?
     4. What should a same-field graduate student read closely or skip?

7. **Validate the vault.**
   - Run `scripts/validate_obsidian_pack.py <vault-path>` after writing.
   - Fix broken image links or unresolved wiki links before reporting completion.

## Script Quick Start

Create a manifest:

```json
{
  "papers": [
    {
      "id": "paper1",
      "pdf": "E:/path/to/paper.pdf",
      "assets": [
        {"name": "figure1", "page": 1, "crop": [25, 120, 570, 755], "zoom": 2.5},
        {"name": "full_page", "page": 2, "zoom": 2.0}
      ]
    }
  ]
}
```

Run:

```bash
python zotero-obsidian-paper-reader/scripts/extract_pdf_assets.py --manifest manifest.json --out Obsidian_topic/assets
python zotero-obsidian-paper-reader/scripts/validate_obsidian_pack.py Obsidian_topic
```

Coordinates are PDF points `[x0, y0, x1, y1]`, page numbers are 1-based, and omitted `crop` means render the whole page.

## Reference Files

- `references/note-structure.md`: required note layout and bilingual writing pattern.
- `references/reviewer-questions.md`: reviewer-style critique framework.
- `references/zotero-and-pdf-tips.md`: Zotero helper commands, Windows path tips, and PDF extraction checks.

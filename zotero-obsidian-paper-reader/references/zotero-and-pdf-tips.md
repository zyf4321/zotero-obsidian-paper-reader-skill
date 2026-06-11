# Zotero and PDF Tips

## Zotero Helper Commands

Use the Zotero plugin helper when available:

```bash
python <plugin-root>/skills/zotero/scripts/zotero.py status --json
python <plugin-root>/skills/zotero/scripts/zotero.py search "query" --json
python <plugin-root>/skills/zotero/scripts/zotero.py children ITEMKEY --json
python <plugin-root>/skills/zotero/scripts/zotero.py file-url ATTACHMENTKEY
```

Use `children` to confirm PDF attachments before promising figure extraction.

## Windows Path Handling

Chinese paths may display incorrectly in PowerShell while the files themselves are valid UTF-8. If Python receives `????` in a path:

- Start from an ASCII path and discover files with `Path.rglob`.
- Use Unicode escape strings for known Chinese folder names.
- Prefer passing paths through JSON manifests saved as UTF-8.

## PDF Inspection Checklist

Before writing notes:

- Count pages.
- Extract text from each page.
- Search for `Fig.`, `Figure`, `Supplementary Fig.`, `Introduction`, `Methods`, `Results`, and `Discussion`.
- Inspect figure pages visually when possible.
- Determine whether figure legends are embedded near the figure or separated.

## Figure Extraction Guidance

- Use full-page screenshots when automatic figure cropping is risky.
- Use manual crop rectangles for cleaner figures.
- For poster/abstract PDFs, crop tiny bottom figures at higher zoom.
- Name assets consistently: `paper1_figure1.png`, `paper2_full_page.png`.

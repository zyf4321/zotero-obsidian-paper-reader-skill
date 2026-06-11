#!/usr/bin/env python3
"""Validate basic Obsidian Markdown image links and wiki links."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
WIKI_RE = re.compile(r"\[\[([^]\|#]+)(?:[|#][^\]]*)?\]\]")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Obsidian vault links.")
    parser.add_argument("vault", help="Path to the generated Obsidian vault")
    args = parser.parse_args()

    vault = Path(args.vault)
    if not vault.exists():
        print(f"ERROR: vault not found: {vault}", file=sys.stderr)
        return 1

    errors: list[str] = []
    markdown_files = list(vault.rglob("*.md"))
    note_stems = {p.stem for p in markdown_files}

    for md in markdown_files:
        text = md.read_text(encoding="utf-8")
        for match in IMAGE_RE.finditer(text):
            target = match.group(1).strip()
            if "://" in target:
                continue
            if not (md.parent / target).exists() and not (vault / target).exists():
                errors.append(f"{md}: missing image {target}")
        for match in WIKI_RE.finditer(text):
            target = match.group(1).strip()
            if target and target not in note_stems:
                errors.append(f"{md}: unresolved wiki link [[{target}]]")

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"OK: {len(markdown_files)} Markdown files checked")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Extract full-page or cropped PDF screenshots for Obsidian paper notes.

Manifest schema:
{
  "papers": [
    {
      "id": "paper1",
      "pdf": "E:/path/to/paper.pdf",
      "assets": [
        {"name": "figure1", "page": 1, "crop": [25, 120, 570, 755], "zoom": 2.5},
        {"name": "full_page", "page": 2}
      ]
    }
  ]
}
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def die(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def load_fitz():
    try:
        import fitz  # type: ignore
    except Exception as exc:  # pragma: no cover - environment dependent
        die("PyMuPDF is required. Install with: pip install pymupdf")
    return fitz


def render_asset(fitz, doc, paper_id: str, asset: dict, out_dir: Path) -> Path:
    name = asset.get("name")
    if not name:
        die(f"Asset in paper {paper_id!r} is missing a name")

    page_no = int(asset.get("page", 1))
    if page_no < 1 or page_no > doc.page_count:
        die(f"{paper_id}/{name}: page {page_no} outside PDF page range 1-{doc.page_count}")

    zoom = float(asset.get("zoom", 2.2))
    page = doc[page_no - 1]
    clip = None
    if asset.get("crop") is not None:
        crop = asset["crop"]
        if not isinstance(crop, list) or len(crop) != 4:
            die(f"{paper_id}/{name}: crop must be [x0, y0, x1, y1]")
        clip = fitz.Rect(*[float(v) for v in crop])

    pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip, alpha=False)
    out_path = out_dir / f"{paper_id}_{name}.png"
    pix.save(str(out_path))
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract PDF screenshots for Obsidian notes.")
    parser.add_argument("--manifest", required=True, help="UTF-8 JSON manifest path")
    parser.add_argument("--out", required=True, help="Output assets directory")
    args = parser.parse_args()

    manifest_path = Path(args.manifest)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    papers = data.get("papers")
    if not isinstance(papers, list) or not papers:
        die("Manifest must contain a non-empty papers list")

    fitz = load_fitz()
    written: list[Path] = []
    for paper in papers:
        paper_id = paper.get("id")
        pdf = paper.get("pdf")
        if not paper_id or not pdf:
            die("Each paper must include id and pdf")
        pdf_path = Path(pdf)
        if not pdf_path.exists():
            die(f"PDF not found: {pdf_path}")
        assets = paper.get("assets") or [{"name": f"page{n}", "page": n} for n in range(1, 1 + fitz.open(str(pdf_path)).page_count)]
        doc = fitz.open(str(pdf_path))
        for asset in assets:
            written.append(render_asset(fitz, doc, str(paper_id), asset, out_dir))

    for path in written:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Normalize a financial report into a shared `report_context.md` for sub-agents.

Accepts:
  - .pdf   : extracted with pypdf (third-party; `pip install pypdf`)
  - .txt/.md : read as-is
  - .json/.csv : pretty-printed / summarized

The produced file is the single context all seven parallel sub-analysts read,
so they don't each re-parse a huge input.

Usage:
  python3 scripts/parse_report.py --input annual_report.pdf --out report_context.md
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def extract_pdf(path: Path) -> str:
    try:
        import pypdf  # type: ignore
    except ImportError:
        sys.stderr.write(
            "ERROR: pypdf not installed. Run `pip install pypdf` "
            "or provide the report as extracted text / structured data.\n"
        )
        raise SystemExit(2)
    reader = pypdf.PdfReader(str(path))
    chunks = []
    for i, page in enumerate(reader.pages, 1):
        text = (page.extract_text() or "").strip()
        if text:
            chunks.append(f"\n\n----- PAGE {i} -----\n\n{text}")
    return "\n".join(chunks)


def normalize(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return extract_pdf(path)
    if suffix in (".txt", ".md"):
        return path.read_text(encoding="utf-8", errors="replace")
    if suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        return f"# 结构化财报数据\n\n```json\n{json.dumps(data, ensure_ascii=False, indent=2)}\n```\n"
    if suffix == ".csv":
        return f"# CSV 财报数据\n\n```csv\n{path.read_text(encoding='utf-8', errors='replace')}\n```\n"
    # Fallback: read raw bytes as text
    return path.read_text(encoding="utf-8", errors="replace")


def main() -> None:
    ap = argparse.ArgumentParser(description="Normalize a financial report into report_context.md")
    ap.add_argument("--input", required=True, help="Path to the annual report (pdf/txt/md/json/csv)")
    ap.add_argument("--out", default="report_context.md", help="Output context file")
    args = ap.parse_args()

    src = Path(args.input)
    if not src.exists():
        sys.stderr.write(f"ERROR: input not found: {src}\n")
        raise SystemExit(2)

    text = normalize(src)
    out = Path(args.out)
    out.write_text(f"# 财报上下文（来源：{src.name}）\n\n{text}\n", encoding="utf-8")
    print(f"OK: wrote {len(text)} chars of context -> {out}")


if __name__ == "__main__":
    main()

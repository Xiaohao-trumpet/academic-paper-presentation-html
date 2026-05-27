#!/usr/bin/env python3
"""Extract text from a PDF with page markers.

Preferred backend: pypdf/PyPDF2 for page-aware extraction.
Fallback backend: pdftotext if available.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def parse_page_range(value: str | None, total_pages: int | None = None) -> list[int] | None:
    if not value:
        return None
    pages: set[int] = set()
    for part in value.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            start_s, end_s = part.split("-", 1)
            start = int(start_s)
            end = int(end_s)
            pages.update(range(start, end + 1))
        else:
            pages.add(int(part))
    cleaned = sorted(p for p in pages if p > 0)
    if total_pages is not None:
        cleaned = [p for p in cleaned if p <= total_pages]
    return cleaned


def _pypdf_reader(pdf_path: Path):
    try:
        from pypdf import PdfReader  # type: ignore
    except Exception:
        try:
            from PyPDF2 import PdfReader  # type: ignore
        except Exception:
            return None
    return PdfReader(str(pdf_path))


def extract_pages(pdf_path: Path, pages: list[int] | None = None) -> str:
    reader = _pypdf_reader(pdf_path)
    if reader is None:
        return extract_with_pdftotext(pdf_path, pages)

    total = len(reader.pages)
    selected = pages or list(range(1, total + 1))
    selected = [p for p in selected if 1 <= p <= total]

    chunks: list[str] = []
    for page_no in selected:
        page = reader.pages[page_no - 1]
        try:
            text = page.extract_text() or ""
        except Exception as exc:
            text = f"[text extraction failed: {exc}]"
        chunks.append(f"\n\n===== PAGE {page_no} =====\n{text.strip()}\n")
    return "".join(chunks).strip() + "\n"


def extract_with_pdftotext(pdf_path: Path, pages: list[int] | None = None) -> str:
    exe = shutil.which("pdftotext")
    if not exe:
        raise RuntimeError("No PDF text backend found. Install pypdf/PyPDF2 or pdftotext.")

    selected = pages
    if selected is None:
        selected = list(range(1, detect_page_count(pdf_path) + 1))

    chunks: list[str] = []
    for page_no in selected:
        cmd = [exe, "-layout", "-f", str(page_no), "-l", str(page_no), str(pdf_path), "-"]
        result = subprocess.run(cmd, check=True, capture_output=True)
        text = result.stdout.decode("utf-8", errors="replace").strip()
        chunks.append(f"\n\n===== PAGE {page_no} =====\n{text}\n")
    return "".join(chunks).strip() + "\n"


def detect_page_count(pdf_path: Path) -> int:
    exe = shutil.which("pdfinfo")
    if not exe:
        # Conservative fallback. Most callers pass --pages for inspection.
        return 1
    result = subprocess.run([exe, str(pdf_path)], check=True, capture_output=True, text=True, errors="replace")
    for line in result.stdout.splitlines():
        if line.lower().startswith("pages:"):
            return int(line.split(":", 1)[1].strip())
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract PDF text with optional page range.")
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--pages", help="1-based page range, e.g. 1-3,7,10-12")
    parser.add_argument("--out", type=Path, help="Output .txt path. Defaults to stdout.")
    args = parser.parse_args()

    pdf_path = args.pdf.resolve()
    if not pdf_path.exists():
        parser.error(f"PDF not found: {pdf_path}")

    pages = parse_page_range(args.pages)
    text = extract_pages(pdf_path, pages)

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Inspect likely paper structure: sections, RQs, figures, and tables."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from extract_pdf_text import extract_pages, parse_page_range


SECTION_RE = re.compile(
    r"^\s*((?:[IVXLC]+\.\s+)?(?:ABSTRACT|INTRODUCTION|BACKGROUND|METHODOLOGY|METHOD|APPROACH|EXPERIMENTAL SETUP|EVALUATION RESULTS|EXPERIMENTS|RESULTS|RELATED WORK|CONCLUSION|LIMITATIONS)|[A-Z]\.\s+[A-Z][^\n]{3,80})\s*$",
    re.IGNORECASE,
)
RQ_RE = re.compile(r"\bRQ\s*\d+\s*[:：][^\n]+", re.IGNORECASE)
FIG_RE = re.compile(r"\b(?:Fig\.|Figure)\s*\d+\s*[.:]\s*[^\n]+", re.IGNORECASE)
TABLE_RE = re.compile(r"\bTABLE\s+[IVXLC\d]+(?:\s*\n\s*[A-Z][^\n]+)?", re.IGNORECASE)


def page_blocks(text: str) -> list[tuple[int | None, str]]:
    parts = re.split(r"(?:^|\n)=+\s*PAGE\s+(\d+)\s*=+\n", text)
    if len(parts) == 1:
        return [(None, text)]
    blocks: list[tuple[int | None, str]] = []
    prefix = parts[0].strip()
    if prefix:
        blocks.append((None, prefix))
    for i in range(1, len(parts), 2):
        page = int(parts[i])
        body = parts[i + 1]
        blocks.append((page, body))
    return blocks


def collect_matches(text: str) -> dict[str, list[dict[str, str | int | None]]]:
    result = {"sections": [], "research_questions": [], "figures": [], "tables": []}
    for page, body in page_blocks(text):
        for line in body.splitlines():
            line = line.strip()
            if not line:
                continue
            if SECTION_RE.match(line):
                result["sections"].append({"page": page, "text": line})
            for match in RQ_RE.finditer(line):
                result["research_questions"].append({"page": page, "text": match.group(0).strip()})
            for match in FIG_RE.finditer(line):
                result["figures"].append({"page": page, "text": match.group(0).strip()})
            for match in TABLE_RE.finditer(line):
                result["tables"].append({"page": page, "text": match.group(0).strip()})
    return result


def print_markdown(summary: dict[str, list[dict[str, str | int | None]]]) -> None:
    labels = [
        ("sections", "Sections"),
        ("research_questions", "Research Questions"),
        ("figures", "Figures"),
        ("tables", "Tables"),
    ]
    for key, title in labels:
        print(f"\n## {title}")
        items = summary.get(key, [])
        if not items:
            print("- none detected")
            continue
        for item in items:
            page = item.get("page")
            page_s = f"p.{page}" if page else "p.?"
            print(f"- {page_s}: {item.get('text')}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect PDF structure.")
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--pages", help="1-based page range, e.g. 1-3,7,10-12")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of Markdown.")
    parser.add_argument("--out", type=Path, help="Optional output path.")
    args = parser.parse_args()

    pages = parse_page_range(args.pages)
    text = extract_pages(args.pdf.resolve(), pages)
    summary = collect_matches(text)

    if args.json:
        output = json.dumps(summary, ensure_ascii=False, indent=2)
    else:
        from io import StringIO

        old_stdout = sys.stdout
        buf = StringIO()
        sys.stdout = buf
        try:
            print_markdown(summary)
        finally:
            sys.stdout = old_stdout
        output = buf.getvalue()

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(output, encoding="utf-8")
    else:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

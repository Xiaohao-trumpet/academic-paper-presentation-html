#!/usr/bin/env python3
"""Validate local image references in an HTML file."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

IMG_RE = re.compile(r"<img\b[^>]*\bsrc=[\"']([^\"']+)[\"']", re.IGNORECASE)


def is_local_src(src: str) -> bool:
    parsed = urlparse(src)
    if parsed.scheme in {"http", "https", "data", "mailto"}:
        return False
    return True


def resolve_src(src: str, root: Path) -> Path:
    clean = unquote(src.split("#", 1)[0].split("?", 1)[0])
    if clean.startswith("./"):
        clean = clean[2:]
    return (root / clean).resolve()


def main() -> int:
    parser = argparse.ArgumentParser(description="Check local <img src> references.")
    parser.add_argument("html", type=Path)
    parser.add_argument("--root", type=Path, help="Root directory for relative image paths. Defaults to HTML parent.")
    args = parser.parse_args()

    html = args.html.resolve()
    if not html.exists():
        parser.error(f"HTML not found: {html}")
    root = args.root.resolve() if args.root else html.parent

    text = html.read_text(encoding="utf-8", errors="replace")
    missing: list[tuple[str, Path]] = []
    checked = 0
    for match in IMG_RE.finditer(text):
        src = match.group(1)
        if not is_local_src(src):
            continue
        checked += 1
        path = resolve_src(src, root)
        if not path.exists():
            missing.append((src, path))

    if missing:
        print(f"Missing {len(missing)} of {checked} local image references:", file=sys.stderr)
        for src, path in missing:
            print(f"- {src} -> {path}", file=sys.stderr)
        return 1

    print(f"All {checked} local image references exist.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

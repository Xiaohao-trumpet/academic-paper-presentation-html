#!/usr/bin/env python3
"""Crop PDF pages into PNG assets using pdftoppm.

Asset format:
  name:page:x:y:w:h

Coordinates are pdftoppm crop coordinates at the selected DPI.
Use full-page renders first to discover crop boxes, then rerun with assets.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path


def parse_asset(value: str) -> dict[str, int | str]:
    parts = value.split(":")
    if len(parts) != 6:
        raise argparse.ArgumentTypeError("Asset must be name:page:x:y:w:h")
    name, page, x, y, w, h = parts
    if not name:
        raise argparse.ArgumentTypeError("Asset name cannot be empty")
    return {
        "name": name,
        "page": int(page),
        "x": int(x),
        "y": int(y),
        "w": int(w),
        "h": int(h),
    }


def run_pdftoppm(pdf: Path, out_prefix: Path, page: int, dpi: int, crop: dict[str, int | str] | None) -> Path:
    exe = shutil.which("pdftoppm")
    if not exe:
        raise RuntimeError("pdftoppm not found. Install Poppler or TeX Live tools.")

    cmd = [exe, "-png", "-r", str(dpi), "-f", str(page), "-l", str(page), "-singlefile"]
    if crop:
        cmd += [
            "-x",
            str(crop["x"]),
            "-y",
            str(crop["y"]),
            "-W",
            str(crop["w"]),
            "-H",
            str(crop["h"]),
        ]
    cmd += [str(pdf), str(out_prefix)]
    subprocess.run(cmd, check=True)
    return out_prefix.with_suffix(".png")


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract cropped PNG assets from a PDF.")
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--dpi", type=int, default=180)
    parser.add_argument("--asset", action="append", type=parse_asset, default=[], help="name:page:x:y:w:h")
    parser.add_argument("--full-page", action="append", default=[], help="name:page")
    args = parser.parse_args()

    pdf = args.pdf.resolve()
    if not pdf.exists():
        parser.error(f"PDF not found: {pdf}")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    manifest: list[dict[str, str | int]] = []

    for spec in args.full_page:
        name, page_s = spec.split(":", 1)
        page = int(page_s)
        out = run_pdftoppm(pdf, args.out_dir / name, page, args.dpi, None)
        manifest.append({"name": name, "page": page, "path": str(out)})

    for asset in args.asset:
        name = str(asset["name"])
        page = int(asset["page"])
        out = run_pdftoppm(pdf, args.out_dir / name, page, args.dpi, asset)
        manifest.append({"name": name, "page": page, "path": str(out)})

    manifest_path = args.out_dir / "assets-manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {len(manifest)} assets. Manifest: {manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

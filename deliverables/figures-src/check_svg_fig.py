#!/usr/bin/env python3
"""Mechanical verification for dvisvgm SVG + whitened PNG figures.

Checks:
1. SVG exists, parses as XML, has valid viewBox, <text> count > 0, <use> == 0.
2. No raw LaTeX macro leakage inside <text> elements (e.g. \\omega, \\Omega, \\text, \\dot).
3. Paired PNG exists, passes whiten.py --check (opaque white RGB, no alpha).
"""
from __future__ import annotations

import hashlib
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image

LATEX_LEAK_RE = re.compile(
    r"\\(?:omega|Omega|text|dot|frac|sqrt|times|cdot|degree|varphi|alpha|beta|phi)\b"
)


def md5_file(path: Path) -> str:
    """Return lowercase hex MD5 digest of a file."""
    return hashlib.md5(path.read_bytes()).hexdigest()


def _inspect_svg(svg_path: Path) -> tuple[list[str], int, int, int]:
    """Parse SVG and return (errors, text_count, path_count, use_count)."""
    if not svg_path.is_file():
        return ([f"missing SVG: {svg_path}"], 0, 0, 0)
    try:
        root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
    except ET.ParseError as exc:
        return ([f"SVG XML parse error in {svg_path}: {exc}"], 0, 0, 0)

    errs: list[str] = []
    if not root.attrib.get("viewBox"):
        errs.append(f"{svg_path.name}: missing viewBox")

    texts, uses, paths = _scan_svg_elements(root, svg_path.name, errs)
    if texts == 0:
        errs.append(f"{svg_path.name}: 0 <text> nodes (text must not be outlined)")
    if uses > 0:
        errs.append(f"{svg_path.name}: {uses} <use> nodes found (expected 0)")
    return (errs, texts, paths, uses)


def _scan_svg_elements(
    root: ET.Element, name: str, errs: list[str]
) -> tuple[int, int, int]:
    """Count <text>, <use>, <path> nodes and flag leaked LaTeX macros."""
    texts = uses = paths = 0
    for elem in root.iter():
        tag = elem.tag.split("}")[-1]
        if tag == "text":
            texts += 1
            txt = "".join(elem.itertext())
            if LATEX_LEAK_RE.search(txt):
                errs.append(f"{name}: raw LaTeX macro leaked in <text>: {txt!r}")
        elif tag == "use":
            uses += 1
        elif tag == "path":
            paths += 1
    return (texts, uses, paths)


def _inspect_png(png_path: Path) -> tuple[list[str], int, int]:
    """Verify PNG is opaque white RGB and return (errors, width, height)."""
    if not png_path.is_file():
        return ([f"missing PNG: {png_path}"], 0, 0)
    with Image.open(png_path) as im:
        errs: list[str] = []
        if im.mode != "RGB" or "transparency" in im.info:
            errs.append(f"{png_path.name}: not opaque white RGB (mode={im.mode})")
        return (errs, im.width, im.height)


def check_pair(svg_path: Path, png_path: Path) -> list[str]:
    """Validate one SVG + PNG figure pair and print summary metrics."""
    svg_errs, texts, paths, uses = _inspect_svg(svg_path)
    png_errs, w, h = _inspect_png(png_path)
    errs = svg_errs + png_errs
    if svg_path.is_file() and png_path.is_file():
        print(
            f"CHECK {svg_path.name}: text={texts} path={paths} use={uses} "
            f"svg_md5={md5_file(svg_path)} png={w}x{h} png_md5={md5_file(png_path)}"
        )
    return errs


def main(argv: list[str]) -> int:
    """CLI entry point."""
    args = argv[1:]
    if not args:
        print("Usage: check_svg_fig.py <svg_path> [<svg_path> ...]")
        return 2
    all_errs: list[str] = []
    for arg in args:
        svg_path = Path(arg).resolve()
        all_errs.extend(check_pair(svg_path, svg_path.with_suffix(".png")))
    if all_errs:
        for e in all_errs:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"OK: {len(args)} figure pair(s) passed mechanical checks")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

#!/usr/bin/env python3
"""Check the amount of text and the extent of an uncompressed draw.io board, and export it to PNG.

The PNG is exported with the Windows build of draw.io, called from WSL.
View it to judge the layout, namely overlaps, labels that do not fit,
and the board as a whole.

The SKILL.md of the skill that contains this script describes the discussion
that uses it, and references/setup.md states what the export requires.
"""

EPILOG = """\
checks:
  dense    a vertex holds more than --max-chars, or more than --max-lines lines
  total    the board holds more than --max-total-chars
  extent   the vertices span more than --max-extent in width or in height
  font     a vertex has a fontSize smaller than the default 12

The extent is in draw.io units, so it limits the size of the board relative to
the text, whatever the zoom of the view.

Lines are counted by the explicit line breaks, so wrapped lines are not counted.
A vertex whose style contains "boardcheck=dense-ok" is exempt from "dense", for
a mock-up or a code excerpt that has to be long. draw.io keeps the key when it
saves the board.

Prints one line per finding, then a summary line and the PNG path. Exits with 0
when there is no finding and no error, with 2 when the command line is invalid,
and with 1 otherwise.
"""

import argparse
import glob
import html
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

DRAWIO_CANDIDATES = [
    "/mnt/c/Users/*/AppData/Local/Programs/draw.io/draw.io.exe",
    "/mnt/c/Program Files/draw.io/draw.io.exe",
]


def label_lines(value, style):
    """Return the non-empty lines of a label, with the HTML markup removed."""
    if style.get("html") == "1":
        value = re.sub(r"<br\s*/?>|</?(div|p|li|tr)\b[^>]*>", "\n", value, flags=re.I)
        value = html.unescape(re.sub(r"<[^>]+>", "", value))
    return [line for line in value.split("\n") if line.strip()]


def parse_style(text):
    pairs = (part.split("=", 1) for part in (text or "").split(";") if "=" in part)
    return dict(pairs)


def absolute_box(cell, cells):
    """Return the box of a vertex, adding the positions of the containers that hold it."""
    geo = cell.find("mxGeometry")
    x, y = float(geo.get("x", 0)), float(geo.get("y", 0))
    parent = cells.get(cell.get("parent"))
    if parent is not None and parent.get("vertex") == "1":
        px, py, _, _ = absolute_box(parent, cells)
        x, y = x + px, y + py
    return x, y, x + float(geo.get("width", 0)), y + float(geo.get("height", 0))


def export_png(board, png):
    exes = [p for pattern in DRAWIO_CANDIDATES for p in glob.glob(pattern)]
    if not exes:
        sys.exit("error: draw.io.exe is not found in " + ", ".join(DRAWIO_CANDIDATES))
    win = lambda p: subprocess.run(["wslpath", "-w", os.path.abspath(p)], capture_output=True, text=True, check=True).stdout.strip()
    result = subprocess.run([exes[0], "--export", "--format", "png", "--output", win(png), win(board)], capture_output=True, text=True, timeout=120)
    if result.returncode != 0 or not os.path.exists(png):
        sys.exit(f"error: the export failed\n{result.stdout}{result.stderr}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog=EPILOG, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("board", help="the .drawio file")
    parser.add_argument("--png", help="where to write the PNG (default: the board path with .png)")
    parser.add_argument("--max-chars", type=int, default=120, help="characters per vertex, whitespace excluded (default: 120)")
    parser.add_argument("--max-lines", type=int, default=6, help="lines per vertex (default: 6)")
    parser.add_argument("--max-total-chars", type=int, default=1200, help="characters on the whole board (default: 1200)")
    parser.add_argument("--max-extent", type=int, default=1000, help="width and height of the board, in draw.io units (default: 1000)")
    args = parser.parse_args()

    root = ET.parse(args.board).getroot()
    if root.find(".//mxGraphModel") is None:
        sys.exit("error: the diagram is compressed; save it uncompressed")

    # A cell with custom properties or a link is wrapped in an <object> or
    # <UserObject>, which holds the label and the ID instead of the cell.
    pairs = [(parent if parent.tag in ("object", "UserObject") else cell, cell) for parent in root.iter() for cell in parent.findall("mxCell")]
    cells = {holder.get("id"): cell for holder, cell in pairs}

    findings, total, boxes = [], 0, []
    for holder, cell in pairs:
        style = parse_style(cell.get("style"))
        lines = label_lines(holder.get("label" if holder is not cell else "value") or "", style)
        chars = sum(len(re.sub(r"\s", "", line)) for line in lines)
        total += chars
        if cell.get("vertex") != "1":
            continue
        geo = cell.find("mxGeometry")
        # A vertex with a relative geometry is a label placed along an edge.
        if geo is not None and geo.get("relative") != "1":
            boxes.append(absolute_box(cell, cells))
        if float(style.get("fontSize", 12)) < 12:
            findings.append(f"[font] {holder.get('id')}: fontSize {style['fontSize']} (minimum 12)")
        if style.get("boardcheck") == "dense-ok":
            continue
        if chars > args.max_chars or len(lines) > args.max_lines:
            findings.append(f"[dense] {holder.get('id')}: {chars} chars, {len(lines)} lines (limits {args.max_chars} chars, {args.max_lines} lines)")
    if boxes:
        width = max(b[2] for b in boxes) - min(b[0] for b in boxes)
        height = max(b[3] for b in boxes) - min(b[1] for b in boxes)
        if max(width, height) > args.max_extent:
            findings.append(f"[extent] the board spans {width:.0f} x {height:.0f} (limit {args.max_extent} each)")
    if total > args.max_total_chars:
        findings.append(f"[total] {total} chars on the board (limit {args.max_total_chars})")

    png = args.png or os.path.splitext(args.board)[0] + ".png"
    print("\n".join(findings + [f"board: {total} chars, {len(findings)} findings"]), flush=True)
    export_png(args.board, png)
    print(f"png: {png}")
    sys.exit(1 if findings else 0)


if __name__ == "__main__":
    main()

"""Clean a YouTube VTT into a readable verbatim script.

Usage:
  py -3 scripts/clean_vtt.py INPUT.vtt OUTPUT.txt --title "Title" --url "https://..."
"""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path


def clean_vtt(path: Path) -> list[str]:
    lines, prev = [], ""
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if (
            not line
            or line.startswith(("WEBVTT", "Kind:", "Language:"))
            or "-->" in line
            or line.isdigit()
        ):
            continue
        line = re.sub(r"<\d{2}:\d{2}:\d{2}\.\d{3}>", "", line)
        line = re.sub(r"</?c[^>]*>", "", line)
        line = html.unescape(line)
        line = re.sub(r"\s+", " ", line).strip()
        if line and line != prev:
            lines.append(line)
            prev = line
    return lines


def to_paragraphs(lines: list[str]) -> str:
    paras: list[str] = []
    buf: list[str] = []
    for line in lines:
        buf.append(line)
        joined = " ".join(buf)
        if re.search(r"[.?!]$", line) and len(joined) > 220:
            paras.append(joined)
            buf = []
        elif len(joined) > 900:
            paras.append(joined)
            buf = []
    if buf:
        paras.append(" ".join(buf))
    return "\n\n".join(paras)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_vtt")
    parser.add_argument("output_txt")
    parser.add_argument("--title", required=True)
    parser.add_argument("--url", required=True)
    args = parser.parse_args()

    src = Path(args.input_vtt)
    out = Path(args.output_txt)
    lines = clean_vtt(src)
    header = (
        f"{args.title}\n"
        f"Source video: {args.url}\n"
        "Transcript source: YouTube automatic English (original) captions, "
        "cleaned of timestamps and duplicate cue lines.\n"
        "Limitation: automatic speech recognition; Hawaiian names/places "
        "and vote tallies may be garbled.\n"
        f"Caption fragments: {len(lines)}\n\n"
        "VERBATIM SCRIPT\n"
        "===============\n\n"
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(header + to_paragraphs(lines), encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()

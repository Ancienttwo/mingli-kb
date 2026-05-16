#!/usr/bin/env python3
"""Normalize .srt, .vtt, or plain transcript text into Markdown."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TIMESTAMP_RE = re.compile(
    r"(?P<start>\d{1,2}:\d{2}:\d{2}(?:[,.]\d{1,3})?)\s*-->\s*(?P<end>\d{1,2}:\d{2}:\d{2}(?:[,.]\d{1,3})?)"
)


def parse_blocks(text: str) -> list[tuple[str | None, str]]:
    lines = [line.strip("\ufeff").rstrip() for line in text.splitlines()]
    blocks: list[tuple[str | None, str]] = []
    current_time: str | None = None
    current_text: list[str] = []

    def flush() -> None:
        nonlocal current_time, current_text
        body = " ".join(part.strip() for part in current_text if part.strip())
        body = re.sub(r"\s+", " ", body).strip()
        if body:
            blocks.append((current_time, body))
        current_time = None
        current_text = []

    for raw in lines:
        line = raw.strip()
        if not line or line == "WEBVTT" or line.startswith("NOTE "):
            flush()
            continue
        if line.isdigit():
            continue
        match = TIMESTAMP_RE.search(line)
        if match:
            flush()
            current_time = match.group("start").replace(",", ".")
            continue
        line = re.sub(r"<[^>]+>", "", line)
        if line:
            current_text.append(line)
    flush()

    if not blocks:
        plain = re.sub(r"\n{3,}", "\n\n", text.strip())
        return [(None, plain)] if plain else []
    return blocks


def render_markdown(blocks: list[tuple[str | None, str]], title: str | None) -> str:
    out: list[str] = []
    if title:
        out.extend([f"# {title}", ""])
    out.append("## Transcript")
    out.append("")
    for timestamp, body in blocks:
        if timestamp:
            out.append(f"- `[{timestamp}]` {body}")
        else:
            out.append(body)
    out.append("")
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description="Normalize transcript/subtitle text to Markdown.")
    parser.add_argument("input", type=Path, help="Input .srt, .vtt, or text file.")
    parser.add_argument("--output", type=Path, help="Output Markdown file. Defaults to stdout.")
    parser.add_argument("--title", help="Optional Markdown title.")
    args = parser.parse_args()

    text = args.input.read_text(encoding="utf-8-sig")
    markdown = render_markdown(parse_blocks(text), args.title)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(markdown, encoding="utf-8")
    else:
        sys.stdout.write(markdown)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

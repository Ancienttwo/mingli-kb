#!/usr/bin/env python3
"""Create a Mingli raw source note and adjacent manifest."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

VALID_SOURCE_KINDS = {"x_post", "x_thread", "video_transcript", "subtitle", "web", "note"}


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^\w\u4e00-\u9fff]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value[:80] or "source"


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def yaml_quote(value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def output_dir(vault_root: Path, domain: str | None, source_kind: str) -> Path:
    base = vault_root / domain if domain else vault_root
    return base / "raw" / "sources" / source_kind


def render_note(args: argparse.Namespace, content: str, digest: str, captured_at: str) -> str:
    tags = ["mingli-source", args.source_kind]
    frontmatter = {
        "title": args.title,
        "type": "raw_source",
        "canonical_layer": "source",
        "status": "raw_only",
        "source_kind": args.source_kind,
        "platform": args.platform or "",
        "source_url": args.url or "",
        "author": args.author or "",
        "published_at": args.published_at or "",
        "captured_at": captured_at,
        "language": args.language or "",
        "content_sha256": digest,
    }

    lines = ["---"]
    for key, value in frontmatter.items():
        lines.append(f"{key}: {yaml_quote(value)}")
    lines.append("tags:")
    for tag in tags:
        lines.append(f"  - {tag}")
    lines.extend(["---", "", f"# {args.title}", ""])
    lines.extend(
        [
            "> [!source]",
            f"> kind: `{args.source_kind}`",
            f"> url: {args.url or 'unknown'}",
            f"> author: {args.author or 'unknown'}",
            f"> captured_at: `{captured_at}`",
            "",
            "## Source Metadata",
            "",
            f"- Platform: {args.platform or 'unknown'}",
            f"- Published at: {args.published_at or 'unknown'}",
            f"- Language: {args.language or 'unknown'}",
            f"- Content SHA256: `{digest}`",
            "",
            "## Raw Content",
            "",
            content.strip(),
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Create raw source note and manifest.")
    parser.add_argument("--vault-root", type=Path, required=True)
    parser.add_argument("--domain", choices=["bazi", "ziwei", "liuyao", "liuren", "qimen"])
    parser.add_argument("--source-kind", choices=sorted(VALID_SOURCE_KINDS), required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--url")
    parser.add_argument("--author")
    parser.add_argument("--published-at")
    parser.add_argument("--captured-at")
    parser.add_argument("--language")
    parser.add_argument("--platform")
    parser.add_argument("--slug")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    vault_root = args.vault_root.expanduser().resolve()
    content = args.input.read_text(encoding="utf-8-sig")
    digest = sha256_text(content)
    captured_at = args.captured_at or datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    slug = args.slug or slugify(args.title)
    target_dir = output_dir(vault_root, args.domain, args.source_kind)
    note_path = target_dir / f"{slug}.md"
    manifest_path = target_dir / f"{slug}.manifest.json"

    if (note_path.exists() or manifest_path.exists()) and not args.overwrite:
        raise SystemExit(f"Refusing to overwrite existing source: {note_path}")

    target_dir.mkdir(parents=True, exist_ok=True)
    note_path.write_text(render_note(args, content, digest, captured_at), encoding="utf-8")

    manifest = {
        "title": args.title,
        "source_kind": args.source_kind,
        "platform": args.platform or "",
        "source_url": args.url or "",
        "author": args.author or "",
        "published_at": args.published_at or "",
        "captured_at": captured_at,
        "language": args.language or "",
        "input_path": str(args.input.expanduser().resolve()),
        "output_note": str(note_path),
        "content_sha256": digest,
        "tool": "make_source_note.py",
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(json.dumps({"note": str(note_path), "manifest": str(manifest_path), "content_sha256": digest}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Fetch a YouTube transcript as JSON or text."""

from __future__ import annotations

import argparse
import json
import re
import sys


def extract_video_id(url_or_id: str) -> str:
    value = url_or_id.strip()
    patterns = [
        r"(?:v=|youtu\.be/|shorts/|embed/|live/)([a-zA-Z0-9_-]{11})",
        r"^([a-zA-Z0-9_-]{11})$",
    ]
    for pattern in patterns:
        match = re.search(pattern, value)
        if match:
            return match.group(1)
    return value


def format_timestamp(seconds: float) -> str:
    total = int(seconds)
    hours, rem = divmod(total, 3600)
    minutes, secs = divmod(rem, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def fetch_transcript(video_id: str, languages: list[str] | None) -> list[dict[str, float | str]]:
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError:
        raise SystemExit("Missing dependency: python3 -m pip install youtube-transcript-api")

    api = YouTubeTranscriptApi()
    transcript = api.fetch(video_id, languages=languages) if languages else api.fetch(video_id)
    return [{"text": item.text, "start": item.start, "duration": item.duration} for item in transcript]


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch YouTube transcript.")
    parser.add_argument("url", help="YouTube URL or video ID.")
    parser.add_argument("--language", "-l", help="Comma-separated language fallback chain, e.g. zh,en.")
    parser.add_argument("--timestamps", "-t", action="store_true", help="Include timestamped text.")
    parser.add_argument("--text-only", action="store_true", help="Print text instead of JSON.")
    args = parser.parse_args()

    video_id = extract_video_id(args.url)
    languages = [part.strip() for part in args.language.split(",")] if args.language else None

    try:
        segments = fetch_transcript(video_id, languages)
    except Exception as exc:
        print(json.dumps({"error": str(exc), "video_id": video_id}, ensure_ascii=False))
        return 1

    full_text = " ".join(str(seg["text"]) for seg in segments)
    timestamped_text = "\n".join(f"{format_timestamp(float(seg['start']))} {seg['text']}" for seg in segments)

    if args.text_only:
        print(timestamped_text if args.timestamps else full_text)
        return 0

    result = {
        "video_id": video_id,
        "segment_count": len(segments),
        "duration": format_timestamp(float(segments[-1]["start"]) + float(segments[-1]["duration"])) if segments else "0:00",
        "segments": segments,
        "full_text": full_text,
    }
    if args.timestamps:
        result["timestamped_text"] = timestamped_text
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

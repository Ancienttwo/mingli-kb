#!/usr/bin/env python3
"""Fetch Bilibili official subtitles or report audio playurl candidates."""

from __future__ import annotations

import argparse
import json
import re
import urllib.parse
import urllib.request

UA = "Mozilla/5.0"


def request_json(url: str, referer: str = "https://www.bilibili.com/") -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": referer})
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def resolve_bvid(value: str) -> str:
    value = value.strip()
    match = re.search(r"(BV[0-9A-Za-z]+)", value)
    if match:
        return match.group(1)
    if "b23.tv" in value:
        req = urllib.request.Request(value, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as response:
            final_url = response.geturl()
        match = re.search(r"(BV[0-9A-Za-z]+)", final_url)
        if match:
            return match.group(1)
    raise SystemExit(f"Could not resolve BV id from: {value}")


def format_timestamp(seconds: float) -> str:
    total = int(seconds)
    hours, rem = divmod(total, 3600)
    minutes, secs = divmod(rem, 60)
    if hours:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def fetch_view(bvid: str) -> dict:
    url = "https://api.bilibili.com/x/web-interface/view?bvid=" + urllib.parse.quote(bvid)
    data = request_json(url)
    if data.get("code") != 0:
        raise SystemExit(f"Bilibili view API failed: {data.get('code')} {data.get('message')}")
    return data["data"]


def fetch_subtitle_meta(bvid: str, cid: int) -> dict:
    url = f"https://api.bilibili.com/x/player/v2?bvid={urllib.parse.quote(bvid)}&cid={cid}"
    data = request_json(url, referer=f"https://www.bilibili.com/video/{bvid}")
    if data.get("code") != 0:
        raise SystemExit(f"Bilibili subtitle API failed: {data.get('code')} {data.get('message')}")
    return data["data"].get("subtitle") or {}


def normalize_subtitle_url(url: str) -> str:
    if url.startswith("//"):
        return "https:" + url
    if url.startswith("/"):
        return "https://www.bilibili.com" + url
    return url


def fetch_subtitle(url: str, bvid: str) -> list[dict[str, float | str]]:
    data = request_json(normalize_subtitle_url(url), referer=f"https://www.bilibili.com/video/{bvid}")
    body = data.get("body") or []
    return [{"start": item.get("from", 0), "end": item.get("to", 0), "text": item.get("content", "")} for item in body]


def playurl_candidates(bvid: str, cid: int) -> list[dict[str, object]]:
    candidates: list[dict[str, object]] = []
    for fnval in (4048, 16, 1):
        url = f"https://api.bilibili.com/x/player/playurl?bvid={urllib.parse.quote(bvid)}&cid={cid}&qn=80&fnval={fnval}&fourk=1"
        try:
            data = request_json(url, referer=f"https://www.bilibili.com/video/{bvid}")
        except Exception as exc:
            candidates.append({"fnval": fnval, "error": str(exc)})
            continue
        if data.get("code") != 0:
            candidates.append({"fnval": fnval, "error": data.get("message")})
            continue
        payload = data.get("data") or {}
        if payload.get("dash") and payload["dash"].get("audio"):
            audio = payload["dash"]["audio"][0]
            urls = [audio.get("baseUrl")] + list(audio.get("backupUrl") or [])
            candidates.append({"fnval": fnval, "kind": "dash_audio", "urls": [u for u in urls if u]})
        if payload.get("durl"):
            candidates.append({"fnval": fnval, "kind": "durl", "urls": [payload["durl"][0].get("url")]})
    return candidates


def render_markdown(title: str, bvid: str, source_url: str, segments: list[dict[str, float | str]]) -> str:
    lines = [
        f"# {title}",
        "",
        "## Meta",
        f"- Platform: Bilibili",
        f"- URL: {source_url}",
        f"- BVID: {bvid}",
        "- Method: official subtitle",
        "",
        "## Transcript",
        "",
    ]
    for seg in segments:
        start = format_timestamp(float(seg["start"]))
        end = format_timestamp(float(seg["end"]))
        lines.append(f"### {start}-{end}")
        lines.append(str(seg["text"]).strip())
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch Bilibili official subtitles or playurl candidates.")
    parser.add_argument("url", help="Bilibili URL, b23.tv URL, or BV id.")
    parser.add_argument("--page", type=int, default=1, help="1-based page index.")
    parser.add_argument("--language", help="Preferred Bilibili subtitle lan value, e.g. zh-CN.")
    parser.add_argument("--markdown", action="store_true", help="Print Markdown when subtitles exist.")
    args = parser.parse_args()

    bvid = resolve_bvid(args.url)
    view = fetch_view(bvid)
    pages = view.get("pages") or []
    if args.page < 1 or args.page > len(pages):
        raise SystemExit(f"Invalid page {args.page}; video has {len(pages)} pages")
    page = pages[args.page - 1]
    cid = int(page["cid"])
    source_url = f"https://www.bilibili.com/video/{bvid}"
    title = view.get("title") or bvid

    subtitle_meta = fetch_subtitle_meta(bvid, cid)
    subtitles = subtitle_meta.get("subtitles") or []
    chosen = None
    if subtitles:
        chosen = next((item for item in subtitles if args.language and item.get("lan") == args.language), None) or subtitles[0]

    if chosen:
        segments = fetch_subtitle(chosen.get("subtitle_url") or chosen.get("subtitleUrl"), bvid)
        if args.markdown:
            print(render_markdown(title, bvid, source_url, segments))
        else:
            print(json.dumps({
                "bvid": bvid,
                "cid": cid,
                "title": title,
                "source_url": source_url,
                "subtitle": chosen,
                "segments": segments,
                "full_text": " ".join(str(seg["text"]) for seg in segments),
            }, ensure_ascii=False, indent=2))
        return 0

    print(json.dumps({
        "bvid": bvid,
        "cid": cid,
        "title": title,
        "source_url": source_url,
        "subtitle_found": False,
        "error": "No official subtitles found.",
        "playurl_candidates": playurl_candidates(bvid, cid),
        "next_step": "Validate media bytes with Referer header, extract audio, then use Qwen ASR before Whisper fallback.",
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

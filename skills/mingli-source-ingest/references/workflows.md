# Workflows

## X/Twitter Capture

Use this lane when the user provides a tweet, thread, URL, screenshot OCR, or copied post text.

Minimum fields:

- URL when available
- author or handle when available
- published time when available
- capture time
- exact text
- thread order if a thread

Recommended flow:

```text
user/source -> exact text capture -> make_source_note.py -> raw source note + manifest -> governance
```

Do not require live scraping. X pages often require login, shift markup, rate-limit, or block automation. A pasted/exported source is often more reliable than brittle scraping.

## Video Or Audio Transcript

Use this lane when the source is a video, podcast, recording, or subtitle file.

Recommended flow:

```text
media URL/local file -> transcript/subtitles -> normalize_transcript.py -> make_source_note.py -> governance
```

If external tools are available, they may be used before this skill's scripts:

- `yt-dlp` for public captions or user-authorized downloads
- `ffmpeg` for audio extraction
- local Whisper-compatible tools for ASR

Record tool name and command in the source note or manifest when material to provenance.

For platform-specific extraction, load:

- `youtube.md` for YouTube transcript fetching.
- `bilibili.md` for Bilibili subtitle/playurl/audio/ASR fallback.

## Handoff To Governance

After raw source notes exist, use `$mingli-kb-governance` for:

- source-summary-main-verification chain review
- `knowledge_category`
- `level`
- `status` beyond `raw_only`
- case validation
- promotion or demotion decisions

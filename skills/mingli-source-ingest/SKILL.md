---
name: mingli-source-ingest
description: Capture and normalize external Mingli source material into Obsidian raw-source notes and manifests. Use for Twitter/X posts or threads, video transcripts, subtitles, pasted social posts, downloaded captions, source provenance, raw/sources ingestion, and preparing BaZi or ZiWei material before knowledge-base governance and promotion.
---

# Mingli Source Ingest

## Goal

Use this skill to turn external material into stable source-layer artifacts. It does not promote claims, assign confidence levels, or rewrite doctrine. Hand off to `$mingli-kb-governance` after raw sources and manifests exist.

## Inputs

Accept one or more of:

- YouTube URL, youtu.be URL, Shorts URL, live URL, or raw video ID;
- Bilibili `BV...`, `bilibili.com/video/...`, or `b23.tv` URL;
- local `.srt`, `.vtt`, `.txt`, `.md`, or ASR JSON output;
- pasted X/Twitter post or thread text with URL/author metadata if available;
- target vault root and optional domain (`bazi`, `ziwei`, `liuyao`, `liuren`, `qimen`).

If a live platform fetch is unavailable, use user-provided text or local files and record that provenance explicitly.

## Workflow

1. Confirm the target vault with `pwd`.
2. Identify the source lane:
   - YouTube: fetch available transcript first; only fall back to user-provided transcript if disabled or unavailable.
   - Bilibili: check official subtitle metadata first; only then use playable audio + ASR.
   - X/Twitter post or thread: capture URL, author, publish time if available, and exact text.
   - Video/audio: capture URL, title, channel/author, publish time, transcript or subtitle.
   - Existing local transcript: normalize timestamps and content.
3. Preserve provenance before summarizing. Prefer raw text, timestamps, URL, capture time, and local file hashes.
4. Use `scripts/normalize_transcript.py` for `.srt`, `.vtt`, or plain transcript cleanup.
5. Use `scripts/make_source_note.py` to write a raw source note plus adjacent `.manifest.json`.
6. Only after source artifacts exist, summarize or route to governance.

## Output Contract

Default placement:

```text
<vault>/<domain>/raw/sources/<source-kind>/<slug>.md
<vault>/<domain>/raw/sources/<source-kind>/<slug>.manifest.json
```

Use `--domain bazi` or `--domain ziwei` when the source belongs to a domain vault. If no domain is given, write under `<vault>/raw/sources/<source-kind>/`.

Each source note should remain source-layer material:

- `canonical_layer: source`
- `status: raw_only`
- `type: raw_source`
- `source_kind: x_post | x_thread | video_transcript | subtitle | web | note`
- no `level`
- no high-confidence rule language

## Scripts

Normalize subtitles or transcripts:

```bash
python3 /path/to/mingli-source-ingest/scripts/normalize_transcript.py input.srt --output normalized.md
```

Fetch YouTube transcript:

```bash
python3 /path/to/mingli-source-ingest/scripts/fetch_youtube_transcript.py "https://youtube.com/watch?v=VIDEO_ID" --timestamps
```

Fetch Bilibili official subtitles or playurl candidates:

```bash
python3 /path/to/mingli-source-ingest/scripts/fetch_bilibili_subtitle.py "https://www.bilibili.com/video/BV..." --markdown
```

Create source note and manifest:

```bash
python3 /path/to/mingli-source-ingest/scripts/make_source_note.py \
  --vault-root /path/to/vault \
  --domain bazi \
  --source-kind video_transcript \
  --title "Example video title" \
  --url "https://example.com/video" \
  --author "source author" \
  --input normalized.md
```

## Guardrails

- Do not scrape private, paywalled, or login-only material unless the user provides lawful access and asks for local capture.
- Do not bypass platform controls. Prefer official export, user-provided text, public captions, or local files.
- Do not include full copyrighted transcripts in final chat output. Store local source artifacts when the user has provided or authorized them.
- Do not use captured social/video material as verified doctrine. It starts as `raw_only` until governance reviews it.
- Do not add `assets/` unless a future workflow needs reusable media templates or bundled fixtures.

## Boundaries

Own capture and normalization: public/user-provided social text, subtitles, transcripts, source notes, manifests, and provenance.

Do not own doctrine cleanup, confidence levels, reusable rule promotion, case validation, or BaZi/ZiWei governance migration. Use `$mingli-kb-governance` after source capture.

## Source Patterns

Treat the bundled reference files as extracted source patterns from working skills:

- `references/bilibili.md`: official subtitles first, then playurl/audio validation, Qwen ASR before Whisper fallback.
- `references/youtube.md`: transcript API helper, timestamped output, derivative formats kept separate from raw source.
- `references/source-schema.md`: source note and manifest contract.

## Outputs

Produce source-layer artifacts only:

- `<vault>/<domain>/raw/sources/<source-kind>/<slug>.md`
- `<vault>/<domain>/raw/sources/<source-kind>/<slug>.manifest.json`
- optional normalized transcript Markdown before source-note creation

Derivative summaries or distilled rules must be separate notes and should be reviewed by `$mingli-kb-governance` before promotion.

## Exit Conditions

Finish only when:

- source note and manifest exist, or an external platform failure is clearly reported;
- source note has `canonical_layer: source`, `status: raw_only`, `type: raw_source`, and no `level`;
- manifest JSON parses;
- transcript/subtitle text is non-empty when source capture succeeds;
- ASR output is labelled as ASR, and cleaned semantic versions are labelled separately.

## How to Verify

Use script-level checks:

```bash
python3 -m py_compile /path/to/mingli-source-ingest/scripts/*.py
python3 /path/to/mingli-source-ingest/scripts/fetch_youtube_transcript.py --help
python3 /path/to/mingli-source-ingest/scripts/fetch_bilibili_subtitle.py --help
python3 -m json.tool <manifest.json>
```

For a full local smoke, run `normalize_transcript.py` on a tiny `.srt`, then pass its output to `make_source_note.py` in a temporary vault.

## Reference Files

- `references/workflows.md`: capture lanes and handoff flow.
- `references/youtube.md`: YouTube transcript lane.
- `references/bilibili.md`: Bilibili subtitle/audio/ASR lane.
- `references/source-schema.md`: frontmatter and manifest contract.
- `references/provenance-policy.md`: source integrity, copyright, and failure handling.

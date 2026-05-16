# Source Schema

## Source Note Frontmatter

```yaml
title: "Source title"
type: raw_source
canonical_layer: source
status: raw_only
source_kind: video_transcript
platform: youtube
source_url: "https://..."
author: "Author"
published_at: "YYYY-MM-DD"
captured_at: "YYYY-MM-DDTHH:MM:SSZ"
language: zh
content_sha256: "..."
tags:
  - mingli-source
  - video
```

Do not add `level` to raw sources. Confidence is assigned only after governance turns source material into bounded claims.

## Manifest JSON

The adjacent manifest should include:

```json
{
  "title": "...",
  "source_kind": "video_transcript",
  "source_url": "...",
  "author": "...",
  "published_at": "...",
  "captured_at": "...",
  "language": "zh",
  "input_path": "...",
  "output_note": "...",
  "content_sha256": "...",
  "tool": "make_source_note.py"
}
```

## Source Kinds

Use one of:

- `x_post`
- `x_thread`
- `video_transcript`
- `subtitle`
- `web`
- `note`

If a source is ambiguous, use `note` and describe the provenance in the note body.

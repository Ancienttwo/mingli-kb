# YouTube Lane

Use this when the user provides a YouTube URL, youtu.be link, Shorts link, embed URL, live URL, or raw video ID.

## Preferred Path

1. Run `scripts/fetch_youtube_transcript.py` with `--timestamps`.
2. Validate non-empty output and expected language.
3. If no transcript exists, retry without language constraints.
4. Save transcript through `make_source_note.py`.
5. Summaries, chapters, threads, or blog posts are derivative outputs; keep the source transcript separate.

## Commands

```bash
python3 scripts/fetch_youtube_transcript.py "URL" --timestamps
python3 scripts/fetch_youtube_transcript.py "URL" --text-only --timestamps
python3 scripts/fetch_youtube_transcript.py "URL" --language zh,en
```

Dependency:

```bash
python3 -m pip install youtube-transcript-api
```

## Output Formats

Common derivative formats:

- timestamped chapters
- 5-10 sentence summary
- chapter summaries
- quotes with timestamps
- social thread
- blog article

Do not merge derivative notes into the raw source note. Cross-link them.

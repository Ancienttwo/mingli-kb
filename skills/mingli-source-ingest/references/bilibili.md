# Bilibili Lane

Use this when the user provides a `bilibili.com/video/...` or `b23.tv/...` link.

## Preferred Path

1. Resolve `b23.tv` links to the final `BV...` URL.
2. Use Bilibili API metadata, not webpage scraping, to get `cid`.
3. Check official subtitles through `x/player/v2`.
4. If subtitles exist, fetch subtitle JSON and convert to Markdown.
5. If subtitles are absent, fetch playurl candidates and validate media bytes before ASR.
6. Use Qwen ASR first for Chinese domain videos; Whisper is fallback.
7. Save raw/rough transcript and label any cleaned semantic version separately.

## Practical Notes

- `x/web-interface/view` is reliable for `cid`.
- `x/player/v2` exposes subtitle metadata.
- `x/player/playurl` can return DASH audio URLs that download as HTML; validate with `file` before transcription.
- Request media with `Referer: https://www.bilibili.com/` and a browser User-Agent.
- Try `fnval=4048`, then `16`, then `1`; `fnval=1` often returns a stable `durl`.

## ASR Preference

Prefer local Qwen ASR if available:

```bash
qwen-asr-transcribe audio.wav \
  --model Qwen/Qwen3-ASR-0.6B \
  --language Chinese \
  --context 'Chinese domain teaching video. Preserve technical terms.' \
  --chunk-seconds 30 \
  --json-out transcript.json
```

Use domain prompts. For Mingli content include terms such as `地支六合`, `卯戌合`, `月令`, `用神`, `忌神`, `十神`, `六亲`, `应事`.

If Qwen ASR is unavailable or fails validation, use Whisper or `mlx-whisper` with a domain prompt.

## Cleaned Transcript Boundary

If raw ASR is noisy, a second-pass cleaned transcript is allowed, but label it clearly as a semantic cleaned version. Keep the raw source transcript for traceability.

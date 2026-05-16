# Provenance Policy

## What To Preserve

- original URL or local path
- author/channel/handle
- publish date and capture date
- source kind and platform
- exact captured text or timestamped transcript
- command/tool used for extraction when relevant
- content hash

## Failure Handling

If live capture fails:

- ask for pasted/exported text only when no local source is available;
- record that the source was user-provided;
- do not invent missing timestamps or author fields;
- use `unknown` only in manifest fields where the absence matters.

## Copyright And Privacy

Do not print long copyrighted transcripts into the chat. Store local artifacts when the user has authorization. Avoid private, deleted, paywalled, or login-only sources unless the user explicitly provides lawful access and asks for local processing.

## Doctrine Boundary

Source capture is not validation. A transcript can be accurate while the doctrine is wrong, disputed, or low confidence. Keep all captured material `raw_only` until governance promotes it.

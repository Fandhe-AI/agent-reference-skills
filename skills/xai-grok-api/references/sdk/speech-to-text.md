---
source: https://docs.grok.com/developers/sdk/typescript/voice
---

# Speech to text

Transcribe audio with `client.voice.transcribe()`. Pass a `Blob` or `File`, or provide a `url` for the API to fetch.

## Signature / Usage

```typescript
import { openAsBlob } from 'node:fs';

const transcript = await client.voice.transcribe({
  file: await openAsBlob('./meeting.mp3'),
  language: 'en',
  format: true,
});

console.log(transcript.text);
```

```typescript
const redacted = await client.voice.transcribe({
  file: await openAsBlob('./call.mp3'),
  language: 'en',
  redact: ['pii', 'pci'],
  show_redacted_text: true,
});

console.log(redacted.text); // "My card number is [CREDIT_CARD_1]."
```

## Notes

- `format: true` formats spoken numbers, currencies, and units into written form and requires `language`. Word-level timestamps appear in `transcript.words`.
- With `diarize: true`, each word includes a `speaker` index.
- A `File` sends its own filename; for a `Blob`, the SDK derives a filename from its MIME type or detects MP3, AAC, WAV, FLAC, Ogg, Opus, M4A, MP4, Matroska, WebM, AVI, or MOV from the leading bytes. For other formats, set `type` when creating the `Blob`.
- `redact` takes one or more groups (`'pii'`, `'pci'`, `'phi'`) or specific types such as `'ssn'`, replacing sensitive values with placeholder tags such as `[NAME_1]`. `show_redacted_text: true` returns the original words on each redacted word as `redacted_text`.
- `'pii'` does not cover card or bank details, so include `'pci'`, `'bank_account'`, and `'routing_number'` when redacting payment details. If redaction cannot run, the API fails with HTTP 503 rather than returning an unredacted transcript. Redaction is billed per hour of audio on top of transcription.
- Guide: https://docs.grok.com/developers/model-capabilities/audio/speech-to-text
- Source: https://docs.grok.com/developers/sdk/typescript/voice (retrieved 2026-12-07)

## Related

- [Text to speech](./text-to-speech.md)

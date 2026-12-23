---
source: https://docs.cloud.google.com/text-to-speech/docs/basics
---

# Cloud Text-to-Speech Basics

Cloud Text-to-Speech (Cloud TTS) is an API that creates natural-sounding, synthetic human speech as playable audio. It converts text or Speech Synthesis Markup Language (SSML) input into audio data such as `MP3` or `LINEAR16` (the encoding used in `WAV` files). Synthesis is requested through the `synthesize` endpoint; the response carries the audio as a base64-encoded string that must be decoded before playback.

## Signature / Usage

### Synthesize with a Chirp 3: HD voice

The request needs a voice (language, name), the input text and an `audioConfig`. The sample retrieves an access token with `gcloud auth print-access-token`; replace `PROJECT_ID` with your project ID.

Adapted (not in the official docs): the official one-liner used single-quoted JSON strings and a trailing comma, which is not valid JSON; the body is rewritten with double-quoted JSON inside a single-quoted shell string, with the same fields and values. Also, the whole `Authorization` header, including the `$(gcloud ...)` command substitution, is in one pair of double quotes.

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "x-goog-user-project: PROJECT_ID" -H "Content-Type: application/json; charset=utf-8" --data '{
  "input": {
    "text": "With Cloud machine learning, your application interprets images, texts, and more."
  },
  "voice": {
    "languageCode": "en-gb",
    "name": "en-GB-Chirp3-HD-Charon"
  },
  "audioConfig": {
    "audioEncoding": "LINEAR16"
  }
}' "https://texttospeech.googleapis.com/v1/text:synthesize"
```

## Notes

- Corrected from the official docs: the source writes the header as `-H "Authorization: Bearer "$(gcloud auth print-access-token)`, with the command substitution outside the quotes; the page quotes the whole header so the token is passed as part of one argument.
- Input is raw text or SSML-formatted data. A voice must be specified in every synthesis request; voices differ by language, gender and accent (for some languages). Full list: Supported Voices (https://docs.cloud.google.com/text-to-speech/docs/voices).
- Besides the voice, the speaking rate, pitch, volume and sample rate hertz can be configured (see the `AudioConfig` reference: https://docs.cloud.google.com/text-to-speech/docs/reference/rest/v1/text/synthesize#audioconfig).
- SSML lets you insert pauses, acronym pronunciations or other details; Cloud TTS supports a subset of the SSML elements (https://docs.cloud.google.com/text-to-speech/docs/ssml) and does not support all SSML elements for all available languages.
- The response audio is a base64-encoded string; decode it into an audio file before an application can play it.
- Corrected from the official docs: the original request body is a double-quoted shell string with single-quoted keys and values (`--data "{`, `'languageCode':'en-gb',`) and a trailing comma (`'name':'en-GB-Chirp3-HD-Charon',`), which is not valid JSON.
- Cloud TTS output is subject to the Google Cloud Platform Terms of Service, including compliance with all applicable law.
- Deprecated: "Long Audio Synthesis (the `synthesizeLongAudio` method in `v1` and `v1beta1`) is deprecated as of November 25, 2026, and will be shut down on January 28, 2027. Starting January 28, 2027, requests to the `synthesizeLongAudio` endpoint fail with HTTP `404` errors." To migrate before January 28, 2027, split long text on the client side at sentence or paragraph boundaries into chunks within the 5,000-byte per-request system limit, synthesize the chunks with the `text:synthesize` method or the `StreamingSynthesize` gRPC method, then concatenate the audio; for supported workloads you can also use [Gemini-TTS](./gemini-tts.md). Source: https://docs.cloud.google.com/text-to-speech/docs/create-audio-text-long-audio-synthesis (retrieved 2026-12-23).
- Source: https://docs.cloud.google.com/text-to-speech/docs/basics (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-audio-text-command-line.md](./create-audio-text-command-line.md)
- [chirp3-hd.md](./chirp3-hd.md)
- [gemini-tts.md](./gemini-tts.md)
- REST reference for `synthesize`: https://docs.cloud.google.com/text-to-speech/docs/reference/rest/v1/text/synthesize

---
source: https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd
---

# Chirp 3: HD SSML and voice controls

SSML support and the voice controls (pace control, pause control and custom pronunciations) of Cloud TTS Chirp 3: HD voices. Both are Preview. The voice control features are specifically for HD voice synthesis.

## Signature / Usage

### SSML (Preview)

Sample `SynthesizeSpeechRequest` using SSML. The supported tags (listed in Notes) work for synchronous requests with Chirp 3: HD voices; any tag that is not on the list is ignored, and SSML tags are not currently supported for streaming requests.

Adapted (not in the official docs): the official sample has trailing commas (invalid JSON) and an unclosed `<phoneme>` element (the second `<phoneme>` must be `</phoneme>` for well-formed SSML); both are fixed.

```json
{
  "audio_config": {
    "audio_encoding": "LINEAR16"
  },
  "input": {
    "ssml": "<speak>Here are <say-as interpret-as=\"characters\">SSML</say-as> samples. I can also substitute phrases, like the <sub alias=\"World Wide Web Consortium\">W3C</sub>. Hi,<phoneme alphabet=\"ipa\" ph=\"ˌmænɪˈtoʊbə\">manitoba</phoneme>! Finally, I can speak a paragraph with two sentences. <p><s>This is sentence one.</s><s>This is sentence two.</s></p></speak>"
  },
  "voice": {
    "language_code": "en-US",
    "name": "en-us-Chirp3-HD-Leda"
  }
}
```

### Pace control (Preview)

Set `speaking_rate` between 0.25 and 2.0 (1.0 = unadjusted pace).

Adapted (not in the official docs): trailing commas removed (invalid JSON).

```json
{
  "audio_config": {
    "audio_encoding": "LINEAR16",
    "speaking_rate": 2.0
  },
  "input": {
    "text": "Once upon a time, there was a cute cat. He was so cute that he got lots of treats."
  },
  "voice": {
    "language_code": "en-US",
    "name": "en-us-Chirp3-HD-Leda"
  }
}
```

### Pause control (Preview)

Pause tags (`[pause short]`, `[pause long]`, `[pause]`) work only in the `markup` input field, not in `text`.

Adapted (not in the official docs): trailing commas removed (invalid JSON).

```json
{
  "audio_config": {
    "audio_encoding": "LINEAR16"
  },
  "input": {
    "markup": "Let me take a look, [pause long] yes, I see it."
  },
  "voice": {
    "language_code": "en-US",
    "name": "en-us-Chirp3-HD-Leda"
  }
}
```

### Custom pronunciations (Preview)

Adapted (not in the official docs): the official sample puts one `custom_pronunciations` object directly under `input`, with trailing commas; the `texttospeech` `v1` Discovery document defines `SynthesisInput.customPronunciations` as `CustomPronunciations` whose `pronunciations` is an array of `CustomPronunciationParams`, so the request is rewritten in that shape (same phrase, encoding and pronunciation).

```json
{
  "audio_config": {
    "audio_encoding": "LINEAR16"
  },
  "input": {
    "text": "There is a dog in the boat",
    "custom_pronunciations": {
      "pronunciations": [
        {
          "phrase": "dog",
          "phonetic_encoding": "PHONETIC_ENCODING_X_SAMPA",
          "pronunciation": "\"k{t"
        }
      ]
    }
  },
  "voice": {
    "language_code": "en-US",
    "name": "en-us-Chirp3-HD-Leda"
  }
}
```

Two overrides for the same word (`read` pronounced two ways) by formatting the phrase to remove ambiguity (`read1`, `read2`):

Adapted (not in the official docs): the official sample repeats the `custom_pronunciations` key (a JSON object cannot hold duplicate keys) and omits a comma; both overrides are moved into one `pronunciations` array.

```json
{
  "audio_config": {
    "audio_encoding": "LINEAR16"
  },
  "input": {
    "text": "I read1 a book, and I will now read2 it to you.",
    "custom_pronunciations": {
      "pronunciations": [
        {
          "phrase": "read1",
          "phonetic_encoding": "PHONETIC_ENCODING_IPA",
          "pronunciation": "rɛd"
        },
        {
          "phrase": "read2",
          "phonetic_encoding": "PHONETIC_ENCODING_IPA",
          "pronunciation": "riːd"
        }
      ]
    }
  },
  "voice": {
    "language_code": "en-US",
    "name": "en-us-Chirp3-HD-Leda"
  }
}
```

## Notes

- SSML and the voice controls are Preview: subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA products and features are available "as is" and might have limited support.
- Supported SSML elements (synchronous requests): `<speak>` (root element), `<say-as>` (hints about how to pronounce the contained text; `interpret-as="expletive"` or `interpret-as="bleep"` are not supported), `<p>` (paragraph), `<s>` (sentence), `<phoneme>` (phonetic pronunciation for the contained text), `<sub>` (pronounces the alias value instead of the contained text), `<break>` (controls pausing between words), `<audio>` (inserts a recorded audio file from a URL), `<prosody>` (customizes pitch, speaking rate and volume), `<voice>` (requests a different voice for the contained text).
- Pace control is available across all locales.
- Pause control is available across all locales except: bg-bg, cs-cz, el-gr, et-ee, he-il, hr-hr, hu-hu, lt-lt, lv-lv, pa-in, ro-ro, sk-sk, sl-si, sr-rs, and yue-hk.
- Custom pronunciations is available across all locales except: bg-bg, bn-in, cs-cz, da-dk, el-gr, et-ee, fi-fi, gu-in, he-il, hr-hr, hu-hu, lt-lt, lv-lv, nb-no, nl-be, pa-in, ro-ro, sk-sk, sl-si, sr-rs, sv-se, sw-ke, th-th, uk-ua, ur-in, vi-vn, and yue-hk.
- Pause length is not fixed: the model adjusts the duration by context and might occasionally disregard pause tags placed in unnatural positions; multiple tags can be combined for longer silences, but excessive use can lead to problems.
- Custom pronunciations use IPA or X-SAMPA phonetic representations; use language-appropriate phonemes. Overridden phrases can be formatted in any way, including symbols (for example `"read1"`, `"[read]"`, `"(read)"` in both the input text and the override) to avoid matching other instances of the word.
- Corrected from the official docs: the SSML sample contains `manitoba<phoneme>` (the element is not closed), and the request bodies end objects with trailing commas such as `"audio_encoding": "LINEAR16",` and `"name": "en-us-Chirp3-HD-Leda",`.
- Corrected from the official docs: the custom-pronunciation samples write `"custom_pronunciations": {` with `"phrase": "dog",` directly inside it (and the two-word sample repeats the `"custom_pronunciations"` key); the `texttospeech` `v1` Discovery document defines `SynthesisInput.customPronunciations` as `CustomPronunciations`, whose `pronunciations` field is an array of `CustomPronunciationParams` (`phrase`, `phoneticEncoding`, `pronunciation`).
- Omitted: the streaming JSON samples (`StreamingSynthesizeConfig` with `streaming_audio_config`, `StreamingSynthesisInput` with `markup`), because the source blocks are not valid JSON (trailing and missing commas) and the local `texttospeech` Discovery documents have no streaming schemas to check a fix against; the sample that combines custom pronunciations with `markup` input (`"Did you [pause long] read this book?"`), left out for size; audio-demo tables.
- Source: https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [chirp3-hd.md](./chirp3-hd.md)
- [gemini-tts.md](./gemini-tts.md)
- SSML: https://docs.cloud.google.com/text-to-speech/docs/ssml

---
source: https://firebase.google.com/docs/ai-logic/live-api/limits-and-specs
---

# Live API limits and specifications

Using the Firebase AI Logic SDKs with the [Live API](./live-api.md) is in **Preview**: no SLA or deprecation policy, and it could change in backwards-incompatible ways.

## Signature / Usage

Specify a response voice in the model configuration:

Snippet taken from <https://firebase.google.com/docs/ai-logic/live-api/configuration>.

```javascript
// ...

const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

const liveModel = getLiveGenerativeModel(ai, {
  model: "GEMINI_LIVE_API_MODEL_NAME",
  // Configure the model to use a specific voice for its audio response.
  generationConfig: {
    responseModalities: [ResponseModality.AUDIO],
    speechConfig: {
      voiceConfig: {
        prebuiltVoiceConfig: { voiceName: "VOICE_NAME" },
      },
    },
  },
});

// ...
```

## Options / Props

### General limits

| Item | Value |
| --- | --- |
| Input | Text, images (not PDFs), audio, video |
| Output | Text (transcription) and audio (streaming) |
| Supported tools | Function calling, Grounding with Google Search, Grounding with Google Maps |
| Knowledge cutoff | January 2025 |
| Not supported | Structured output, Count Tokens API, `thinkingConfig` |

### Session limits

A session is a persistent connection; exceeding any limit terminates it.

| Limit | Value |
| --- | --- |
| Context window | About 130k tokens |
| Audio-only session | About 15 minutes |
| Video + audio input | About 2 minutes |
| Connection length | About 10 minutes, with a *going away* notification about 60 seconds before the end |

Compress the context window or resume the session to handle these limits ([session management](https://firebase.google.com/docs/ai-logic/live-api/sessions)).

### Rate limits

| Provider | Limits |
| --- | --- |
| Gemini Developer API | Depend on the project's [usage tier](https://ai.google.dev/gemini-api/docs/rate-limits) |
| Agent Platform Gemini API | 1,000 concurrent sessions per Firebase project, 4M tokens per minute |

### Media formats

| Media | Specification |
| --- | --- |
| Image input | `image/png`, `image/jpeg`, `image/webp`, `image/heic`, `image/heif`; up to 3,000 images per prompt, 7 MB per file (inline) |
| Audio input | Raw 16-bit PCM, 16 kHz, little-endian. Supported MIME types: `audio/x-aac`, `audio/flac`, `audio/mp3`, `audio/m4a`, `audio/mpeg`, `audio/mpga`, `audio/mp4`, `audio/ogg`, `audio/pcm`, `audio/wav`, `audio/webm`. Declare the sample rate with a MIME type such as `audio/pcm;rate=16000` |
| Audio output | Raw 16-bit PCM, 24 kHz, little-endian |
| Video input | Discrete frames at 1 FPS, recommended 768x768. `video/x-flv`, `video/quicktime`, `video/mpeg`, `video/mpegs`, `video/mpg`, `video/mp4`, `video/webm`, `video/wmv`, `video/3gpp`. Unsuitable for fast-changing video such as high-speed sports |

### Response voices

30 prebuilt HD voices. Without a voice setting, the default depends on the model: `Fola` for `gemini-4-live`, `Puck` for `gemini-3.8-live`.

| Voice | Description | Gender |
| --- | --- | --- |
| `Achernar` | Soft | Female |
| `Achird` | Friendly | Male |
| `Algenib` | Gravelly | Male |
| `Algieba` | Smooth | Male |
| `Alnilam` | Firm | Male |
| `Aoede` | Breezy | Female |
| `Autonoe` | Bright | Female |
| `Callirrhoe` | Easy-going | Female |
| `Charon` | Informative | Male |
| `Despina` | Smooth | Female |
| `Enceladus` | Breathy | Male |
| `Erinome` | Clear | Female |
| `Fenrir` | Excitable | Male |
| `Gacrux` | Mature | Female |
| `Iapetus` | Clear | Male |
| `Kore` | Firm | Female |
| `Laomedeia` | Upbeat | Female |
| `Leda` | Youthful | Female |
| `Orus` | Firm | Male |
| `Puck` | Upbeat | Male |
| `Pulcherrima` | Forward | Female |
| `Rasalgethi` | Informative | Male |
| `Sadachbia` | Lively | Male |
| `Sadaltager` | Knowledgeable | Male |
| `Schedar` | Even | Male |
| `Sulafat` | Warm | Female |
| `Umbriel` | Easy-going | Male |
| `Vindemiatrix` | Gentle | Female |
| `Zephyr` | Bright | Female |
| `Zubenelgenubi` | Casual | Male |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/live-api/limits-and-specs (retrieved 2026-12-23)
- The official Live API page lists `video/mpegs`, while the official [input file requirements](./input-file-requirements.md) list `video/mpegps`. Both are kept as written; prefer another listed type such as `video/mp4`.
- Corrected: the official limits page says that the default voice is `Puck` for all models; the [configuration guide](https://firebase.google.com/docs/ai-logic/live-api/configuration) gives the default per model, which is used here. `Fola` is not in the table of core prebuilt voices. The guide also lists Extended Voice Library and custom voices for `gemini-4-live` only.
- In the snippet, `VOICE_NAME` and `GEMINI_LIVE_API_MODEL_NAME` are placeholders, and `firebaseApp` plus the `firebase/ai` imports come from your setup.

### Languages

Supported by all audio-generating models: Arabic (Egyptian) `ar-EG`, German (Germany) `de-DE`, English (US) `en-US`, Spanish (US) `es-US`, French (France) `fr-FR`, Hindi (India) `hi-IN`, Indonesian (Indonesia) `id-ID`, Italian (Italy) `it-IT`, Japanese (Japan) `ja-JP`, Korean (Korea) `ko-KR`, Portuguese (Brazil) `pt-BR`, Russian (Russia) `ru-RU`, Dutch (Netherlands) `nl-NL`, Polish (Poland) `pl-PL`, Thai (Thailand) `th-TH`, Turkish (Turkey) `tr-TR`, Vietnamese (Vietnam) `vi-VN`, Romanian (Romania) `ro-RO`, Ukrainian (Ukraine) `uk-UA`, Bengali (Bangladesh) `bn-BD`, English (India) `en-IN & hi-IN bundle`, Marathi (India) `mr-IN`, Tamil (India) `ta-IN`, Telugu (India) `te-IN`.

Additionally supported by audio-generating 3.x models: Afrikaans `af`, Filipino `fil`, Albanian `sq`, Finnish `fi`, Amharic `am`, Galician `gl`, Armenian `hy`, Georgian `ka`, Azerbaijani `az`, Greek `el`, Basque `eu`, Gujarati `gu`, Belarusian `be`, Haitian Creole `ht`, Bulgarian `bg`, Hebrew `he`, Burmese `my`, Hungarian `hu`, Catalan `ca`, Icelandic `is`, Cebuano `ceb`, Javanese `jv`, Chinese, Mandarin `cmn`, Kannada `kn`, Croatian `hr`, Konkani `kok`, Czech `cs`, Lao `lo`, Danish `da`, Latin `la`, Estonian `et`, Latvian `lv`, Lithuanian `lt`, Luxembourgish `lb`, Macedonian `mk`, Maithili `mai`, Malagasy `mg`, Malay `ms`, Malayalam `ml`, Mongolian `mn`, Nepali `ne`, Norwegian, Bokmål `nb`, Norwegian, Nynorsk `nn`, Odia `or`, Pashto `ps`, Persian `fa`, Punjabi `pa`, Serbian `sr`, Sindhi `sd`, Sinhala `si`, Slovak `sk`, Slovenian `sl`, Swahili `sw`, Swedish `sv`, Urdu `ur`.

## Related

- [Gemini Live API](./live-api.md)

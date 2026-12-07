---
source: https://docs.grok.com/developers/sdk/typescript/voice
---

# Text to speech

Synthesize speech with `client.voice.speak()`. It returns a `BinaryResponse` encoded as MP3 unless `output_format` specifies another codec.

## Signature / Usage

```typescript
import { writeFile } from 'node:fs/promises';

const speech = await client.voice.speak({
  text: 'Welcome to SpaceXSI. [pause] How can I help you today?',
  language: 'en',
  voice_id: 'eve',
});

await writeFile('welcome.mp3', await speech.bytes());
```

```typescript
import { type UnsafeSpeechText } from '@grok/sdk';

await client.voice.speak({
  text: 'Hello [new-tag] there.' as UnsafeSpeechText,
  language: 'en',
});
```

```typescript
import {
  INLINE_SPEECH_TAGS,
  checkSpeechText,
  stripInvalidSpeechTags,
} from '@grok/sdk';

const tags = INLINE_SPEECH_TAGS.map(tag => `[${tag}]`).join(', ');
const response = await client.responses.create({
  model: 'grok-4.7',
  input: `Write the opening line of a podcast about volcanoes. You can use these speech tags: ${tags}.`,
});
const line = response.toText();

const problems = checkSpeechText(line); // e.g., ["Unknown speech tag [laff], did you mean [laugh]?"]
if (problems.length > 0) console.warn(problems);

await client.voice.speak({ text: stripInvalidSpeechTags(line), language: 'en' });
```

## Notes

- Speech tags control delivery: inline tags such as `[pause]`, `[long-pause]`, and `[laugh]`, and wrapping tags such as `<whisper>It's a secret.</whisper>`. Because the API does not report malformed tags, TypeScript checks string literals at compile time (typos like `[laff]` get a suggestion; unclosed, unopened, or misnested wrapping tags are caught). Ordinary bracketed text (such as `[they]`) is not flagged unless it matches, hyphenates, or closely resembles a known tag.
- To pass a newly released tag before updating the SDK, cast the string to `UnsafeSpeechText`.
- Compile-time checking applies only to string literals, not arbitrary `string` values. For model-generated or user text, supply valid tags via `INLINE_SPEECH_TAGS` and `WRAPPING_SPEECH_TAGS`, validate with `checkSpeechText()`, and clean with `stripInvalidSpeechTags()`.
- `voice_id` autocompletes built-in voices and accepts any custom voice ID. List built-in voices with `client.voice.list()`, or inspect one with `client.voice.get(voiceId)`. To begin playback before synthesis finishes, stream `speech.body`. Set `with_timestamps: true` to receive JSON containing base64 `audio` and per-character `audio_timestamps` instead of raw audio bytes.
- Guide (codecs, languages, voices): https://docs.grok.com/developers/model-capabilities/audio/text-to-speech
- Source: https://docs.grok.com/developers/sdk/typescript/voice (retrieved 2026-12-07)

## Related

- [Speech to text](./speech-to-text.md)
- [Custom voices](./custom-voices.md)

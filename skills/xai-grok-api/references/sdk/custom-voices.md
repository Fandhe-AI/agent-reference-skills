---
source: https://docs.grok.com/developers/sdk/typescript/voice
---

# Custom voices

Clone a voice from a reference clip of up to 120 seconds with `client.voice.custom.create()`.

## Signature / Usage

```typescript
import { openAsBlob } from 'node:fs';

const voice = await client.voice.custom.create({
  file: await openAsBlob('./reference.wav'),
  name: 'Friendly Narrator',
  language: 'en',
});

console.log(voice.voice_id);
```

## Notes

- Creating custom voices via the API requires an Enterprise plan.
- Pass the returned `voice_id` to `client.voice.speak()` or a realtime voice session. `client.voice.custom` also exposes `list()`, `get()`, `update()`, `delete()`, and `getAudio()` (which downloads the reference clip).
- Guide: https://docs.grok.com/developers/model-capabilities/audio/custom-voices
- Source: https://docs.grok.com/developers/sdk/typescript/voice (retrieved 2026-12-07)

## Related

- [Text to speech](https://docs.grok.com/developers/sdk/typescript/voice)
- [Realtime client secrets](https://docs.grok.com/developers/sdk/typescript/voice)

---
source: https://docs.grok.com/developers/advanced-api-usage/watermarking
---

# Output watermarking

Invisible watermarks in generated text (SynthID Text, opt-in per model) and audio (AudioSeal, on by default), detectable via the `x-watermark` header.

## Signature / Usage

Check whether a text response was watermarked by reading the `x-watermark` header (`true` means watermarked; any other value or no header means not):

```bash
curl -i https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Write a haiku about the ocean."
  }'
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

raw = client.responses.with_raw_response.create(
    model="grok-4.7",
    input="Write a haiku about the ocean.",
)
response = raw.parse()

print(raw.headers.get("x-watermark"))
print(response.output_text)
```

### Request an audio watermark

If your team opted a voice model out, add the `x-watermark: true` header to a single request. If your WebSocket client can't set headers, add `watermark=true` to the URL.

Adapted (not in the official docs): `curl` gets `-f` so an HTTP error body is not saved as the output file.

```bash
curl -f -X POST https://api.x.ai/v1/tts \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "x-watermark: true" \
  -d '{
    "text": "Hello! Welcome to the Text to Speech API.",
    "voice_id": "eve",
    "language": "en"
  }' \
  --output hello.mp3
```

```javascript
const ws = new WebSocket(
  'wss://api.x.ai/v1/realtime?model=grok-voice-latest&watermark=true',
);
```

## Options / Props

### Models with text watermarking available (off by default)

| Model |
|---|
| `grok-4.7` |
| `grok-4.6` |
| `grok-4.5` |
| `grok-4.3` |
| `grok-4.20-reasoning` |
| `grok-4.20-non-reasoning` |
| `grok-4.20-multi-agent` |

## Notes

- Text: applies to every text generation API (Responses, Chat Completions), covering ordinary text, structured outputs, and tool call arguments. Off by default; team admins enable it per model in the Grok Console (Team settings, **Model output watermarking** row, select models, **Save**). It applies to every API key on the team, changes take effect for new requests within 5 minutes, and no code changes are needed. Turning a model off requires confirming that an exception under applicable law applies and that you are solely responsible for any marking or disclosure. Some models may be locked on for the team (contact your team admin, then support@x.ai). Every opt-in and opt-out is recorded in the team audit log.
- How it works: the technique is SynthID Text (Google DeepMind, Nature 2024); it slightly shapes token choice and adds no visible characters. Detection is statistical and reports watermarked, not watermarked, or uncertain; longer text gives a stronger signal. Access to the detection API is granted by application via a form linked from the official page.
- Audio: audio from the voice APIs (Text to Speech, Speech to Speech, including custom voices) is watermarked by default using AudioSeal, added before encoding so every output format includes it. Team admins can opt a voice model out in the Console (**Voice models**), but audio is still watermarked when the end user is in the EU, the EEA, or California (by request IP address) or the request asks for a watermark. For audio the header is `x-watermark: true` or `false`; for WebSocket connections the header is on the response that opening the connection. `x-watermark: false` doesn't remove a location-required watermark; any value other than `true` or `false` returns `400`.
- FAQ: watermarking does not change response quality and its speed effect is negligible; the setting is per model and applies to all team API keys.
- Adapted from the official docs: `-f` is added to the `curl` commands that write the response to a file with `--output`, so an HTTP error (for example `401` or `429`) makes `curl` fail instead of saving the JSON error body under an audio or document file name.
- Source: https://docs.grok.com/developers/advanced-api-usage/watermarking (retrieved 2026-12-07)

## Related

- [Custom moderation controls](./custom-moderation-controls.md)

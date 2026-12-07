---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# GET /v1/custom-voices/{voice_id}/audio

Download the reference audio for a custom voice.

## Signature / Usage

Adapted (not in the official docs): `curl` gets `-f` so an HTTP error body is not saved as the output file.

```bash
curl -sf https://api.x.ai/v1/custom-voices/nlbqfwie/audio \
  -H "Authorization: Bearer $XAI_API_KEY" \
  --output reference.wav
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `voice_id` | string | required | — |

## Notes

- The official page documents no response body schema for this endpoint (the response is the reference audio file).
- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Adapted from the official docs: `-f` is added to the `curl` commands that write the response to a file with `--output`, so an HTTP error (for example `401` or `429`) makes `curl` fail instead of saving the JSON error body under an audio or document file name.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [custom-voices-create.md](./custom-voices-create.md)
- [custom-voices-get.md](./custom-voices-get.md)

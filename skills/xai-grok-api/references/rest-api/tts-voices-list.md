---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# GET /v1/tts/voices

List all available TTS voices.

## Signature / Usage

```bash
curl -s https://api.x.ai/v1/tts/voices \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "voices": [
    {
      "voice_id": "carina",
      "name": "Carina",
      "language": "en"
    },
    {
      "voice_id": "zagan",
      "name": "Zagan",
      "language": "en"
    },
    {
      "voice_id": "helix",
      "name": "Helix",
      "language": "en"
    },
    {
      "voice_id": "orion",
      "name": "Orion",
      "language": "en"
    },
    {
      "voice_id": "luna",
      "name": "Luna",
      "language": "en"
    },
    {
      "voice_id": "iris",
      "name": "Iris",
      "language": "en"
    },
    {
      "voice_id": "altair",
      "name": "Altair",
      "language": "en"
    },
    {
      "voice_id": "zenith",
      "name": "Zenith",
      "language": "en"
    },
    {
      "voice_id": "perseus",
      "name": "Perseus",
      "language": "en"
    },
    {
      "voice_id": "helios",
      "name": "Helios",
      "language": "en"
    },
    {
      "voice_id": "lux",
      "name": "Lux",
      "language": "en"
    },
    {
      "voice_id": "kepler",
      "name": "Kepler",
      "language": "en"
    },
    {
      "voice_id": "rigel",
      "name": "Rigel",
      "language": "en"
    },
    {
      "voice_id": "cosmo",
      "name": "Cosmo",
      "language": "en"
    },
    {
      "voice_id": "celeste",
      "name": "Celeste",
      "language": "en"
    },
    {
      "voice_id": "ursa",
      "name": "Ursa",
      "language": "en"
    },
    {
      "voice_id": "sirius",
      "name": "Sirius",
      "language": "en"
    },
    {
      "voice_id": "lumen",
      "name": "Lumen",
      "language": "en"
    },
    {
      "voice_id": "castor",
      "name": "Castor",
      "language": "en"
    },
    {
      "voice_id": "naksh",
      "name": "Naksh",
      "language": "en"
    },
    {
      "voice_id": "atlas",
      "name": "Atlas",
      "language": "en"
    },
    {
      "voice_id": "ara",
      "name": "Ara",
      "language": "en"
    },
    {
      "voice_id": "eve",
      "name": "Eve",
      "language": "en"
    },
    {
      "voice_id": "leo",
      "name": "Leo",
      "language": "en"
    },
    {
      "voice_id": "rex",
      "name": "Rex",
      "language": "en"
    },
    {
      "voice_id": "sal",
      "name": "Sal",
      "language": "en"
    }
  ]
}
```

## Options / Props

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `voices` | array\<object> | required | List of available voices. |
| `voices[].voice_id` | string | required | Unique identifier for the voice (lowercase). Pass this value as `voice_id` in TTS requests or as the `voice` parameter in Realtime API session configuration. |
| `voices[].name` | string | required | Human-readable display name for the voice. |
| `voices[].language` | string \| null | — | Language code for the voice (e.g. `en`). |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [tts-voices-get.md](./tts-voices-get.md)
- [tts-create.md](./tts-create.md)

---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# DELETE /v1/custom-voices/{voice_id}

Delete a custom voice.

## Signature / Usage

```bash
curl -s -X DELETE https://api.x.ai/v1/custom-voices/nlbqfwie \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "deleted": true
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `voice_id` | string | required | — |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `deleted` | boolean | required | Always `true` on success. |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [custom-voices-create.md](./custom-voices-create.md)
- [custom-voices-update.md](./custom-voices-update.md)

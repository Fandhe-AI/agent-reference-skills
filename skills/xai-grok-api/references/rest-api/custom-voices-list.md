---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# GET /v1/custom-voices

List custom voices owned by your team.

## Signature / Usage

```bash
curl -s https://api.x.ai/v1/custom-voices \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "voices": [
    {
      "voice_id": "nlbqfwie",
      "name": "Friendly Narrator",
      "description": "Warm, conversational tone for narration.",
      "gender": "female",
      "accent": "American",
      "age": "young",
      "language": "en",
      "use_case": "narration",
      "tone": "warm",
      "created_at": "2026-04-26T18:56:34.872993+00:00"
    },
    {
      "voice_id": "k17hrosg",
      "name": "Phone Agent",
      "description": null,
      "gender": "male",
      "accent": null,
      "age": null,
      "language": "en",
      "use_case": "conversational",
      "tone": "professional",
      "created_at": "2026-04-23T06:20:31.784256+00:00"
    }
  ],
  "pagination_token": null
}
```

## Options / Props

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | — | Maximum number of voices to return per page. Range: 1-1000. Default: 100. |
| `pagination_token` | string | — | Token from a previous response's `pagination_token` field. Pass to fetch the next page. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `voices` | array\<object> | required | List of custom voices owned by the calling team. |
| `voices[].*` | — | — | Each element has the same fields as the response of [custom-voices-create.md](./custom-voices-create.md) (`voice_id`, `name`, `description`, `gender`, `accent`, `age`, `language`, `use_case`, `tone`, `created_at`). |
| `pagination_token` | string \| null | — | Opaque token to fetch the next page. Absent when there are no more results. |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [custom-voices-create.md](./custom-voices-create.md)
- [custom-voices-get.md](./custom-voices-get.md)

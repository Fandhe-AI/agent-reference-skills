---
source: https://docs.grok.com/developers/rest-api-reference/inference/other
---

# POST /v1/tokenize-text

Tokenize text with the specified model

## Signature / Usage

```
POST /v1/tokenize-text
```

Request example:

```json
{
  "text": "Hello world!",
  "model": "latest"
}
```

Response example:

```json
{
  "token_ids": [
    {
      "token_id": 13902,
      "string_token": "Hello",
      "token_bytes": [
        72,
        101,
        108,
        108,
        111
      ]
    },
    {
      "token_id": 1749,
      "string_token": " world",
      "token_bytes": [
        32,
        119,
        111,
        114,
        108,
        100
      ]
    },
    {
      "token_id": 161,
      "string_token": "!",
      "token_bytes": [
        33
      ]
    }
  ]
}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | — | The model to tokenize with. |
| `text` | string | — | The text content to be tokenized. |
| `user` | string \| null | — | Optional user identifier. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `token_ids` | array\<object> | required | A list of tokens. |
| `token_ids[].string_token` | string | required | The string of the token. |
| `token_ids[].token_bytes` | array\<integer> | required | The bytes that constituted the token. |
| `token_ids[].token_id` | integer | required | The integer representation of the token for the model. |

## Notes

- The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/other (retrieved 2026-12-07)

## Related

- [api-key-get.md](./api-key-get.md)
- [models-list.md](./models-list.md)

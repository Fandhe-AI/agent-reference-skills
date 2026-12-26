# Create a decision

`POST /v1/decisions` — answer classification or scoring questions about some input; multiple questions per request.

## Signature / Usage

```http
curl https://api.openai.com/v1/decisions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
    "model": "gpt-6-luna",
    "input": "The package arrived with a broken screen.",
    "questions": [
      {
        "type": "predicate",
        "name": "damaged",
        "instructions": "Does the customer report a damaged item?"
      }
    ]
  }'
```

### Response example

```json
{
  "model": "gpt-6-luna",
  "answers": [
    {"type": "predicate", "name": "damaged", "probability": 0.95}
  ],
  "usage": {
    "input_tokens": 42,
    "input_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 0},
    "output_tokens": 0,
    "output_tokens_details": {"reasoning_tokens": 0},
    "total_tokens": 42
  }
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `input` | string or array of input items | — | Required. Evidence for every question: a string (up to 10,485,760 characters) or an ordered array (up to 131,072 items) of user / developer / system / assistant messages, function calls and outputs, or custom tool calls and outputs. |
| `model` | string | — | Required. Only `gpt-6-luna` is supported. |
| `questions` | array | — | Required. 1 to 400 `predicate`, `choice`, or `score` questions; answers come back in the same order. |
| `prompt_cache_key` | string or null | — | Partition prompt cache reuse by a caller-provided key (up to 64 characters). |
| `prompt_cache_options` | object or null | `mode: implicit`, `ttl: 30m` | `mode`: `implicit` or `explicit`; `ttl`: only `30m` is supported. Each request can write up to four breakpoints. |
| `safety_identifier` | string or null | — | Opaque end-user identifier, scoped by the verified org (up to 128 characters). |

### Input parts

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `input_text` | `text`, `prompt_cache_breakpoint?` | — | Text part. |
| `input_image` | `image_url`, `detail?`, `prompt_cache_breakpoint?` | `detail: auto` | `image_url` is a data URL or HTTP(S) URL (file IDs not supported); `detail`: `low` / `high` / `auto` / `original`. |
| `input_json` | `data` | — | Object or array of objects, limited to 32 container levels, 10,000 values, and 256 KiB of compact UTF-8 JSON. |

### Question fields

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `type` | `predicate` \| `choice` \| `score` | — | Question type. |
| `instructions` | string or array of parts | — | Text, or a nonempty array of `input_text` / `input_image` / `input_json` parts. |
| `name` | string | — | Optional in the schema; echoed in the answer. |
| `choices` | array of `{value, description?}` | — | `choice` only: 2 to 255 unique choices; `value` is a string or boolean, and the two are distinct even with the same text. |
| `levels` | array of `{label, description?}` | — | `score` only: 2 to 10 ordered levels. |

### Returns

A `Decision` object: `answers`, `model`, and `usage`.

| Answer type | Fields |
| --- | --- |
| `predicate` | `name`, `probability`, `type` |
| `choice` | `name`, `choice`, `probabilities` (`value`, `probability`), `confidence`, `type` |
| `score` | `name`, `score`, `probabilities` (`value`, `label`, `probability`), `confidence`, `type` |
| `refusal` | `name` (`null` if unnamed), `type` |

`usage` has `input_tokens`, `input_tokens_details` (`cached_tokens`, `cache_write_tokens`), `output_tokens`, `output_tokens_details` (`reasoning_tokens`), and `total_tokens`.

## Notes

- A refusal affects only its question; other questions in the same request can still receive answers.
- Official inconsistency: the guide says to give each question a unique `name`, while the reference marks `name` as optional.
- Source: https://developers.openai.com/api/reference/resources/decisions/methods/create.md (retrieved 2026-12-26).

## Related

- [Decisions API](./overview.md)
- [Question types](./question-types.md)

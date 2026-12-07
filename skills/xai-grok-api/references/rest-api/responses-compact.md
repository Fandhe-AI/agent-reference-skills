---
source: https://docs.grok.com/developers/rest-api-reference/inference/responses
---

# POST /v1/responses/compact

Compacts a full Responses API input window into a shorter canonical window.

## Signature / Usage

```
POST /v1/responses/compact
```

```bash
curl -s https://api.x.ai/v1/responses/compact \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-4.7",
    "input": [
      {"role": "system", "content": "You are a concise and knowledgeable science tutor."},
      {"role": "user", "content": "What is the Higgs boson and why is it important?"},
      {"role": "assistant", "content": "The Higgs boson is an elementary particle in the Standard Model, predicted by Peter Higgs in 1964 and confirmed at CERN in 2012. It is the quantum excitation of the Higgs field, which gives mass to fundamental particles via the Higgs mechanism."},
      {"role": "user", "content": "How does the Higgs mechanism actually work?"},
      {"role": "assistant", "content": "Through spontaneous symmetry breaking. The Higgs field has a nonzero vacuum value, and particles acquire mass in proportion to how strongly they couple to it. Photons do not couple, which is why they remain massless."}
    ]
  }'
```

Response example:

```json
{}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `input` | string \| array\<object \| object \| object \| object \| object> | required | Content of the input passed to a `/v1/response` request. |
| `model` | string | required | Model to use for compaction summarization (required). |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `created_at` | integer | required | Unix timestamp (in seconds) when the compacted conversation was created. |
| `id` | string | required | Unique ID for this compaction (e.g. `cmp_<uuid>`). |
| `model` | string | required | Model used for the compaction summary. |
| `object` | string | required | Always `"response.compaction"`. |
| `output` | array\<object \| object \| object \| object \| object> | required | Compacted output containing a single compaction item. Pass this verbatim as input to the next `/v1/responses` call. |
| `usage` | object | — | — |
| `usage.dropped_message_count` | integer | required | Number of messages dropped/summarized during compaction. |
| `usage.input_tokens` | integer | required | Number of tokens in the original (pre-compaction) input. |
| `usage.input_tokens_details` | object | required | Breakdown of input tokens for a compaction call. |
| `usage.input_tokens_details.cached_tokens` | integer | required | Number of input tokens that were served from the prompt cache. |
| `usage.output_tokens` | integer | required | Number of tokens in the compacted output. |
| `usage.output_tokens_details` | object | required | Breakdown of output tokens for a compaction call. |
| `usage.output_tokens_details.reasoning_tokens` | integer | required | Number of reasoning tokens generated during compaction. |
| `usage.total_tokens` | integer | required | Total number of tokens used (input + output, including reasoning). |

## Notes

- The official page also shows OpenAI SDK (Python / JavaScript) examples; only the curl example is kept here.
- The official response example is an empty object (`{}`).
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/responses (retrieved 2026-12-07)

## Related

- [responses-create.md](./responses-create.md)

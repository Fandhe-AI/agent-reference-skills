# Decisions API

Evaluates text, images, and JSON and returns typed answers (the probability that a condition is true, a choice from a fixed set, or a score against a rubric) through `POST /v1/decisions`. Generally available (changelog 2026-10-22; public beta 2026-10-06). `gpt-6-luna` is the only supported model.

## Signature / Usage

Send this JSON request body to `POST /v1/decisions` to evaluate a support ticket against an order record:

```json
{
  "model": "gpt-6-luna",
  "input": [
    {
      "role": "user",
      "content": [
        {
          "type": "input_text",
          "text": "Evaluate the ticket using the order evidence."
        },
        {
          "type": "input_json",
          "data": {
            "ticket": { "body": "Please refund the duplicate charge." },
            "order": { "charges": [49, 49] }
          }
        }
      ]
    }
  ],
  "questions": [
    {
      "type": "predicate",
      "name": "duplicate_charge",
      "instructions": "Does the ticket describe a duplicate charge supported by the order?"
    }
  ]
}
```

Within message content, `input_json` is supported only for the `user` role. JSON keys such as `role` or `image_url` inside `data` are ordinary data: they don't create messages or fetch images.

### Images in question instructions

Put evidence that all questions share in `input`. To give each question a different image, set its `instructions` to a nonempty array of `input_text` and `input_image` parts. Replace the two example image URLs with publicly accessible images, or use base64 image data URLs:

```json
{
  "model": "gpt-6-luna",
  "input": [
    {
      "role": "user",
      "content": [
        {
          "type": "input_text",
          "text": "The shared image is reference image A."
        },
        {
          "type": "input_image",
          "image_url": "https://example.com/reference.jpg"
        }
      ]
    }
  ],
  "questions": [
    {
      "type": "predicate",
      "name": "candidate_matches_reference",
      "instructions": [
        {
          "type": "input_text",
          "text": "Is candidate image B a derivative or variant of reference image A, including recompression or resizing?"
        },
        {
          "type": "input_image",
          "image_url": "https://example.com/candidate.jpg"
        }
      ]
    }
  ]
}
```

## Options / Props

| Field | Purpose |
| --- | --- |
| `model` | The model that evaluates the request. Currently, only `gpt-6-luna` is supported. |
| `input` | Shared evidence for the questions: a text string or an ordered array of messages, tool calls, and tool outputs. |
| `questions` | What to evaluate, including each question's type, instructions, and any allowed choices or score levels. |

### Input items

| Input item | Supported content |
| --- | --- |
| User message | Text, images, and JSON |
| Developer or system message | Input text only; system messages are treated as developer messages |
| Assistant message | Output text or refusals |
| Function or custom tool output | Text and images, associated with a matching tool call |

Include messages and any function or custom tool calls and outputs in order, and match each tool output to its call with `call_id`. Files, audio, and item references aren't supported, and `file_id` image inputs aren't supported.

## Notes

- Use Decisions when your application needs one of the three answer types. Use Structured Outputs with the Responses API to generate an object that follows your own JSON schema, or function calling when the model should request a tool call with arguments. Decisions returns typed answers; your application runs any actions those answers select.
- Put independent questions in the same `questions` array (1 to 400 per request); for decisions that depend on an earlier answer, send separate requests.
- Use labeled examples from your application to set thresholds; choose them based on the cost of false positives and false negatives.
- Prompt caching: by default an implicit cache breakpoint is placed at the end of shared `input`; the reusable prefix must contain at least 1,024 tokens, and content in `questions` (including question images) is outside it. Use `prompt_cache_key` to partition reuse, `prompt_cache_breakpoint: {"mode": "explicit"}` on shared `input` parts to mark boundaries, and `prompt_cache_options.mode: "explicit"` to use only marked boundaries (with none marked, no caching). Check `usage.input_tokens_details.cached_tokens` / `cache_write_tokens` (both are already included in `usage.input_tokens`).
- Pricing with `gpt-6-luna` (as of 2026-12-26): uncached input $0.10 per 1M tokens, cache hits discounted, cache writes charged, output tokens not charged. Regional processing premiums and long-context input pricing multipliers apply. These rates apply to `/v1/decisions` only.
- Zero Data Retention and HIPAA use are supported for eligible customers; data residency is available in all supported API regions; regional processing is supported in the United States and Europe (EEA + Switzerland).
- Organization usage: `GET /v1/organization/usage/decisions` (admin API key with `api.usage.read`); `num_model_requests` counts requests, not questions.
- Added since the public beta: prompt caching, images in question instructions, `input_json`, 400 questions per request (from 200), hosted HTTP(S) image URLs, conversation history, organization usage reporting, native GPT-Live integration, Private Link. The voice integration is covered by the `openai-realtime-audio` skill.
- Source: https://developers.openai.com/api/docs/guides/decisions.md (retrieved 2026-12-26).

## Related

- [Question types](./question-types.md)
- [Create a decision](./create-decision.md)
- [Structured Outputs](../structured-streaming/structured-outputs.md)
- [Prompt caching](../responses/prompt-caching.md)

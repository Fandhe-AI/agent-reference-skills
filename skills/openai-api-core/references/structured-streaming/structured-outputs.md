# Structured Outputs

Ensures model responses adhere to a supplied JSON Schema. Guarantees reliable type-safety (no need to validate or retry malformed responses), explicit refusals surfaced as a distinct content type, and simpler prompting (no need for strongly worded formatting instructions).

## Signature / Usage

```javascript
const response = await openai.responses.parse({
  model: "gpt-6.3-astra",
  input: [
    { role: "system", content: "Extract event information." },
    { role: "user", content: "Alice and Bob attend a science fair Friday." }
  ],
  text: {
    format: zodTextFormat(CalendarEvent, "event")
  }
});
```

Raw form (without an SDK helper), as a complete Responses API request body:

```json
{
  "model": "gpt-6.3-astra",
  "input": [
    { "role": "system", "content": "You are a helpful math tutor. Guide the user through the solution step by step." },
    { "role": "user", "content": "how can I solve 8x + 7 = -23" }
  ],
  "text": {
    "format": {
      "type": "json_schema",
      "name": "math_reasoning",
      "schema": {
        "type": "object",
        "properties": {
          "steps": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "explanation": { "type": "string" },
                "output": { "type": "string" }
              },
              "required": ["explanation", "output"],
              "additionalProperties": false
            }
          },
          "final_answer": { "type": "string" }
        },
        "required": ["steps", "final_answer"],
        "additionalProperties": false
      },
      "strict": true
    }
  }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `text.format.type` | string | Must be `"json_schema"` to enable Structured Outputs |
| `text.format.name` | string | Required name identifying the schema (e.g. `"math_response"`) |
| `text.format.schema` | object | The JSON Schema the output must conform to |
| `text.format.strict` | boolean | Enables strict schema enforcement (required for the type-safety guarantees) |

## Notes

- Updated 2026-12-23: the example model IDs follow the current official page https://developers.openai.com/api/docs/guides/structured-outputs (`.md` twin retrieved 2026-12-23).
- Requirements when `strict: true`: every field in `properties` must be listed in `required`, and `additionalProperties` must be `false` for every object in the schema; the root schema must be an object type (not `anyOf`).
- Supported schema features: strings (`pattern`, `format`), numbers (`multipleOf`, `maximum`, `exclusiveMaximum`, `minimum`, `exclusiveMinimum`), arrays (`minItems`, `maxItems`), `enum`, `anyOf`, nested objects, recursion.
- Supported string `format` values: `date-time`, `time`, `date`, `duration`, `email`, `hostname`, `ipv4`, `ipv6`, `uuid`.
- Unsupported schema features: `allOf`, `not`, `dependentRequired`, `dependentSchemas`, `if`/`then`/`else` compositions. Supplying `strict: true` with an unsupported JSON Schema returns an error.
- Fine-tuned models additionally do not support: string `minLength` / `maxLength` / `pattern` / `format`; number `minimum` / `maximum` / `multipleOf`; object `patternProperties`; array `minItems` / `maxItems`.
- Available starting with GPT-4o; for new projects start with the current default model. Differs from legacy JSON mode, which guarantees valid JSON but not schema adherence.
- Change the response format mid-conversation (supported GPT-6 and later models, standard single-agent mode): append `{"type": "configuration_update", "text": {"format": <json_schema or text format>}}` to `input` before the next user message and keep the original top-level `text.format` on each request so the earlier prefix stays eligible for prompt caching. Each update replaces the whole format and stays in effect across turns (also when only `reasoning.effort` is updated); to switch back to plain text append `{"type":"configuration_update","text":{"format":{"type":"text"}}}`. Updates accept `json_schema` and `text` only. The response object's `text.format` still reports the original request-level format, so parse with the schema from the latest update. Replayed history must keep each update in its original position; after explicit compaction restate each setting you changed. Source: https://developers.openai.com/api/docs/guides/structured-outputs#change-the-response-format-mid-conversation (retrieved 2026-12-10).
- Safety-based refusals appear as `type: "refusal"` content, making them programmatically detectable instead of silently malformed JSON.
- Works with streaming — partial JSON arrives via `response.output_text.delta` events before the response completes.
- This is an OpenAI API (developers.openai.com) guide; it documents the `text.format` field on the Responses API, not an Agents SDK output-type feature.

## Related

- [Function Calling](./function-calling.md)
- [Streaming API Responses](./streaming-responses.md)

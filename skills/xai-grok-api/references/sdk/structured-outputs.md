---
source: https://docs.grok.com/developers/sdk/typescript/structured-outputs
---

# Structured outputs

Pass a JSON Schema in `text.format` and call `response.toJson()` to parse the completed text output.

## Signature / Usage

```typescript
const response = await client.responses.create({
  model: 'grok-4.7',
  input: 'Give me a city to visit in Japan.',
  text: {
    format: {
      type: 'json_schema',
      name: 'travel_suggestion',
      schema: {
        type: 'object',
        properties: {
          city: { type: 'string' },
          reason: { type: 'string' },
        },
        required: ['city', 'reason'],
        additionalProperties: false,
      },
    },
  },
});

const suggestion = response.toJson();
console.log(suggestion);
```

```typescript
import { z } from 'zod';

const TravelSuggestion = z.object({ city: z.string(), reason: z.string() });

const { city, reason } = response.toJson(TravelSuggestion);
```

## Notes

- Without a schema argument, `toJson()` returns `unknown`. Validate the result before using it at a trust boundary. The non-throwing `response.parsed` getter returns `null` when output is incomplete or not valid JSON.
- Passing a Standard Schema (https://standardschema.dev) validator to `toJson(schema)` validates and infers the output type; it returns the schema's output with coercions and defaults applied, or throws an error listing each validation issue and path. Supported: Zod 3.24 or later; Valibot 1; ArkType 2; Effect Schema 4, wrapped with `Schema.toStandardSchemaV1()`.
- `toJson()` runs synchronously, so async-only validators (such as Yup) and schemas with async refinements are not supported.
- Schema rules and supported keywords: https://docs.grok.com/developers/model-capabilities/text/structured-outputs
- `zod` is covered by its own skill (zod); this page only documents the SDK integration.
- Source: https://docs.grok.com/developers/sdk/typescript/structured-outputs (retrieved 2026-12-07)

## Related

- [Streaming structured output](./streaming-structured-output.md)
- [Working with responses](./working-with-responses.md)

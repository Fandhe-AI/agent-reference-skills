---
source: https://docs.grok.com/developers/sdk/typescript/structured-outputs
---

# Streaming structured output

When streaming a request with a JSON Schema in `text.format`, the `'json'` event receives the parsed value so far as each text delta arrives.

## Signature / Usage

```typescript
const stream = await client.responses.create({
  model: 'grok-4.7',
  input: 'Write a short two-person podcast script about why the sky is blue.',
  reasoning: { effort: 'low' },
  text: {
    format: {
      type: 'json_schema',
      name: 'podcast_script',
      schema: {
        type: 'object',
        properties: {
          title: { type: 'string' },
          lines: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                speaker: { type: 'string', enum: ['host', 'guest'] },
                text: { type: 'string' },
              },
              required: ['speaker', 'text'],
              additionalProperties: false,
            },
          },
        },
        required: ['title', 'lines'],
        additionalProperties: false,
      },
    },
  },
  stream: true,
});

type Line = { speaker: string; text: string };
const print = (line: Line) => console.log(`${line.speaker}: ${line.text}`);
let finished = 0;

const response = await stream
  .on('json', partial => {
    const lines = (partial as { lines?: Array<Line> }).lines ?? [];
    while (finished < lines.length - 1) print(lines[finished++]!);
  })
  .done();

const script = response.toJson() as { title: string; lines: Array<Line> };
for (const line of script.lines.slice(finished)) print(line);
```

```typescript
import { parsePartialJson } from '@grok/sdk';

parsePartialJson('{"title":"Why the'); // { title: "Why the" }
parsePartialJson('{"title":"Why the sky is blue","minutes":1'); // { title: "Why the sky is blue" }
parsePartialJson('{"title":"Why the sky is blue","minutes":12}'); // { title: "Why the sky is blue", minutes: 12 }
parsePartialJson('{"title" "oops"}'); // undefined
```

```typescript
let text = '';
for await (const event of stream) {
  if (event.type === 'response.output_text.delta') {
    text += event.delta;
    console.log(parsePartialJson(text));
  }
}
```

## Notes

- Unfinished strings, arrays, and objects are closed automatically. Strings can stop mid-word, including enum values such as `'gu'` on the way to `'guest'`. Numbers are omitted until complete. In an array, every item before the last element is finished.
- Values from the `'json'` event are not validated against your schema. Always read and validate the final result from `response.toJson()`.
- `parsePartialJson()` parses truncated JSON by closing open strings, arrays, and objects, and returns `undefined` when the text holds no value yet or contains a syntax error. Use it when iterating events in a `for await` loop or parsing forwarded deltas.
- Source: https://docs.grok.com/developers/sdk/typescript/structured-outputs (retrieved 2026-12-07)

## Related

- [Structured outputs](./structured-outputs.md)
- [Streaming](./streaming.md)

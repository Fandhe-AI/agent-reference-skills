# plugin-zod: Inferred types

Set `inferred` to export a `z.infer` type next to each Zod schema (`z.input` / `z.output` types for codec). Lets you omit `@kubb/plugin-ts`.

## Signature / Usage

### Turn on inferred types

With `inferred: true`, each schema gets a `z.infer` type named with the PascalCase schema name plus `SchemaType`, so `petSchema` gets `PetSchemaType`.

```typescript
import { pluginZod } from '@kubb/plugin-zod'

pluginZod({ inferred: true })
```

`src/gen/zod/petSchema.ts`:

```typescript
export const petSchema = z.object({
  id: z.int(),
  name: z.string(),
})

export type PetSchemaType = z.infer<typeof petSchema>
```

To rename the types, see [Prefix inferred types](https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/customization#prefix-inferred-types).

### Type codecs on each side

With `inferred: 'codec'`, Kubb writes `z.input<typeof schema>` for request schemas (bodies and params) and `z.output<typeof schema>` for response schemas.

- Use it with codecs: a request takes the domain value, such as a `Date`, which the schema encodes. A response returns the decoded value.
- Clients and query hooks take their operation types from these instead of `@kubb/plugin-ts`.
- `'direction'` is the deprecated name for `'codec'`.

When a [printer](https://kubb.dev/extensions/kubb-labs/plugin-zod/options#printer) handler returns a different expression per `this.options.direction`, Kubb also writes an `${name}InputSchema` for request bodies, `$ref`s included. Its type gets the `InputSchemaType` suffix:

`src/gen/zod/slotSchema.ts`:

```typescript
export type SlotSchemaType = z.output<typeof slotSchema>

export type SlotInputSchemaType = z.input<typeof slotInputSchema>
```

See [Encode custom types](https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/customization#encode-custom-types) for a full example.

### Response types per status code

`inferred` also writes a `ResponsesSchema` per operation, with one schema per status code, and its type.

`src/gen/zod/listPetsSchema.ts`:

```typescript
export const listPetsResponsesSchema = z.object({
  '200': listPetsStatus200Schema,
})

export type ListPetsResponsesSchemaType = z.infer<typeof listPetsResponsesSchema>
```

[`@kubb/plugin-fetch`](https://kubb.dev/extensions/kubb-labs/plugin-fetch) and [`@kubb/plugin-axios`](https://kubb.dev/extensions/kubb-labs/plugin-axios) key their `RequestResult` on it when `@kubb/plugin-ts` is absent.

### Type guards with inferred types

Guards from [`typeGuards`](https://kubb.dev/extensions/kubb-labs/plugin-zod/options#typeguards) (Zod 4.6 or later) narrow to `z.input`, the value before defaults and transforms run. The generated type, such as `PetSchemaType`, is the output type, so call `parse` to get it. With [`mini: true`](https://kubb.dev/extensions/kubb-labs/plugin-zod/options#mini), the guards call `z.validate` and `z.parse`.

`src/gen/zod/petSchema.ts`:

```typescript
export const isPet = (data: unknown): data is z.input<typeof petSchema> => petSchema.validate(data)
```

## Notes

- Retrieved from the tag, not the live site: on 2026-12-10 the kubb.dev `.md` twin of this page still showed the guard as `data is PetSchemaType`, while the `@kubb/plugin-zod@5.14.0` tag docs show `data is z.input<typeof petSchema>` (the 5.13.6 CHANGELOG narrows `is*` guards to `z.input`)
- Original WARNING: With `'codec'`, set `validator: { request: 'zod', params: 'zod' }` in [`@kubb/plugin-fetch`](https://kubb.dev/extensions/kubb-labs/plugin-fetch/options#validator) or [`@kubb/plugin-axios`](https://kubb.dev/extensions/kubb-labs/plugin-axios/options#validator). Without request validation, the client sends the domain value unencoded.
- Source: https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/inferred-types (`@kubb/plugin-zod@5.14.0`, kubb-labs/plugins tag `@kubb/plugin-zod@5.14.0`, retrieved 2026-12-10)

## Related

- [zod-customization](./zod-customization.md)
- [zod-coercion](./zod-coercion.md)
- [plugin-zod](../plugins/plugin-zod.md)

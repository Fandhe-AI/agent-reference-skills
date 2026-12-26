# plugin-zod: Inferred types

## Signature / Usage

Set `inferred` to export a type next to each Zod schema, so you can skip `@kubb/plugin-ts`.

### Turn on inferred types

With `pluginZod({ inferred: true })`, each schema gets a `z.infer` type named with the PascalCase schema name plus `SchemaType`:

```typescript [src/gen/zod/petSchema.ts]
export const petSchema = z.object({ id: z.int(), name: z.string() })

export type PetSchemaType = z.infer<typeof petSchema>
```

To rename the types, see [Prefix inferred types](./zod-customization.md#prefix-inferred-types).

### Type codecs on each side

With `inferred: 'codec'`, Kubb writes `z.input<typeof schema>` for request schemas (bodies and params) and `z.output<typeof schema>` for response schemas. A request takes the domain value, such as a `Date`, and a response returns the decoded value. Clients and query hooks take their operation types from these instead of `@kubb/plugin-ts`. `'direction'` is the deprecated name for `'codec'`.

> [!WARNING]
> With `'codec'`, set `validator: { request: 'zod', params: 'zod' }` in [`@kubb/plugin-fetch`](../plugins/plugin-fetch.md#validator) or [`@kubb/plugin-axios`](../plugins/plugin-axios.md#validator), or the client sends the domain value unencoded.

When a [printer](../plugins/plugin-zod.md#printer) handler returns a different expression per `this.options.direction`, Kubb also writes an `${name}InputSchema` for request bodies, `$ref`s included, typed as `SlotInputSchemaType = z.input<typeof slotInputSchema>`. See [Encode custom types](./zod-customization.md#encode-custom-types).

### Response types per status code

`inferred` also writes a `ResponsesSchema` per operation, such as `listPetsResponsesSchema = z.object({ '200': listPetsStatus200Schema })`, with its `ListPetsResponsesSchemaType`. [`@kubb/plugin-fetch`](../plugins/plugin-fetch.md) and [`@kubb/plugin-axios`](../plugins/plugin-axios.md) key their `RequestResult` on it when `@kubb/plugin-ts` is absent.

### Type guards

Guards from [`typeGuards`](../plugins/plugin-zod.md#typeguards) (Zod 4.6 or later) narrow to `z.input`, the value before defaults and transforms run. Call `parse` for the output type, such as `PetSchemaType`. With [`mini: true`](../plugins/plugin-zod.md#mini), the guards call `z.validate` and `z.parse`.

## Notes

- Source: https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/inferred-types (`packages/plugin-zod/docs/guides/inferred-types.md` of `@kubb/plugin-zod@5.14.4`, retrieved 2026-12-26)

## Related

- [zod-customization](./zod-customization.md)
- [zod-coercion](./zod-coercion.md)
- [plugin-zod](../plugins/plugin-zod.md)

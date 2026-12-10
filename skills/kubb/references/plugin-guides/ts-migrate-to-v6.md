# plugin-ts: Migrate to v6

Upgrade `@kubb/plugin-ts` from v5 to v6. v6 writes operation types inline where clients, hooks, and mocks use them instead of in a types file. Code that only calls generated functions and hooks needs only regeneration. Code that imports operation types such as `AddPetResponses` or `GetPetByIdStatus200` needs changes.

## Signature / Usage

### Upgrade steps

#### Upgrade the packages

Upgrade `kubb` and `@kubb/plugin-ts` together. v6 needs Kubb 5.27.1 or later:

```bash
npm install --save-dev kubb@latest @kubb/plugin-ts@6
```

#### Regenerate

Regenerating removes the per-operation type files:

```bash
npx kubb generate
```

#### Run the type checker

Each import of a removed operation type is a compile error:

```bash
npx tsc --noEmit
```

#### Fix each error

Find its row in [What to change](#what-to-change). Then check the [behavior changes](#behavior-changes), which compile without errors.

### What to change

| You used                                                                                            | Now                                                                                                                                         |
| --------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| An operation type, such as `AddPetOptions`, `AddPetResponses`, or `GetPetByIdStatus200`             | Import the schema type, such as `Pet`, or set [`operations: 'export'`](https://kubb.dev/extensions/kubb-labs/plugin-ts/options#operations). |
| A responses type passed to `isResponseError`, such as `isResponseError<GetPetByIdResponses>(error)` | Set `operations: 'export'`. Inline mode has no named responses type.                                                                        |
| A per-operation file, such as `types/pet/AddPet.ts`                                                 | Removed. Set `operations: 'export'` to write it again.                                                                                      |
| The `examples` option of a custom printer                                                           | Removed. A type no longer carries its whole schema's `@example`.                                                                            |

To keep the v5 output, set the old default:

```typescript
pluginTs({ operations: 'export' })
```

### Behavior changes

These compile without errors:

| Area     | v5                                                                          | v6                                                                                                                |
| -------- | --------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Output   | One types file per operation.                                               | Only schema types. A single output file, such as `output: { path: 'types.ts' }`, still exports operation types.   |
| Names    | An inlined schema could share a name with a type the file already uses.     | It gets an alias, such as `Options2` next to the client's `Options` or `Response2` next to the fetch `Response`.  |
| Enums    | An enum declared inside an operation got its own declaration.               | A literal union in inline mode.                                                                                   |
| Headers  | Each status code repeated its response headers type.                        | A status code with an earlier code's headers aliases them: `ListPetsStatus429Headers = ListPetsStatus200Headers`. |
| Comments | Property comments ended with `@type`, such as `@type integer \| undefined`. | No `@type` tag.                                                                                                   |
| Comments | A type carried its whole schema's or response body's `@example`.            | Only properties carry `@example`.                                                                                 |

## Notes

- Requires `kubb` 5.27.1 or later (stated in the official upgrade steps).
- Migration (v5 → v6): `operations` now defaults to `'inline'`; `@kubb/plugin-ts` writes only the schema types and clients, hooks, and mocks print operation types where they use them. To keep importing types such as `AddPetResponses`, set `pluginTs({ operations: 'export' })` (6.0.0 CHANGELOG). The 6.0.0 patch entries also require Kubb `^5.27.1`, drop `@example` of a whole schema from a type, drop the trailing `@type` from property comments, and alias a status code's response headers type to an earlier identical one (`ListPetsStatus429Headers = ListPetsStatus200Headers`)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-ts/guides/migrate-to-v6 (`@kubb/plugin-ts@6.0.12`, kubb-labs/plugins tag `@kubb/plugin-ts@6.0.12`, retrieved 2026-12-10)

## Related

- [plugin-ts](../plugins/plugin-ts.md)
- [ts-customization](./ts-customization.md)
- [client-migrate-to-v6](./client-migrate-to-v6.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)

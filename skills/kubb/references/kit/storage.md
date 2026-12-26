# Kit: Storage

## Signature / Usage

A storage backend decides where Kubb writes generated files. Set it with the config's [`storage`](../reference/configuration.md#storage) field.

### Built-in backends

| Backend from `kubb/kit` | `name`     | Writes                                                                 |
| ----------------------- | ---------- | ---------------------------------------------------------------------- |
| `fsStorage()`           | `'fs'`     | The default. To disk, creating folders and skipping unchanged content. |
| `memoryStorage()`       | `'memory'` | A `Map`, for tests, CI checks, and dry runs.                           |

> [!WARNING]
> `output.format`, `output.lint`, and `output.postGenerate` run only for a backend named `'fs'`. Other backends, such as S3, skip them and report [`KUBB_OUTPUT_PASSES_SKIPPED`](../reference/diagnostics.md#kubb_output_passes_skipped).

### `createStorage`

```typescript [Signature]
const createStorage: <TOptions = Record<string, never>>(build: (options: TOptions) => Storage) => (options?: TOptions) => Storage
```

```typescript [memory-storage.ts]
import { createStorage } from 'kubb/kit'

export const memoryStorage = createStorage(() => {
  const store = new Map<string, string>()
  return {
    name: 'memory',
    readItem: async (key) => store.get(key) ?? null,
    writeItem: async (key, value) => void store.set(key, value),
    removeItem: async (key) => void store.delete(key),
    async readKeys(base) {
      const keys = [...store.keys()]
      if (!base) return keys
      const dir = `${base.replace(/\/+$/, '')}/`
      return keys.filter((k) => k.startsWith(dir)).map((k) => k.slice(dir.length))
    },
    async empty(base) {
      const dir = base && `${base.replace(/\/+$/, '')}/`
      for (const k of store.keys()) if (!dir || k.startsWith(dir)) store.delete(k)
    },
  }
})
```

## Options / Props

### `Storage` interface

Every member is required. Keys are absolute file paths. Kubb skips `writeItem` for unchanged content.

| Member         | Signature                                                                              | Does                                                                 |
| -------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `name`         | `string`                                                                               | Name in logs and diagnostics.                                        |
| `readItem()`   | `(key: string) => Promise<string \| null>`                                             | The content, or `null` if missing.                                   |
| `writeItem()`  | `(key: string, value: string, options?: { stored?: string \| null }) => Promise<void>` | `stored` is the previous content, if Kubb read it.                   |
| `removeItem()` | `(key: string) => Promise<void>`                                                       | Deletes an item, if present.                                         |
| `readKeys()`   | `(base?: string) => Promise<string[]>`                                                 | Lists keys, or those inside folder `base`.                           |
| `empty()`      | `(base?: string) => Promise<void>`                                                     | Deletes items inside folder `base`. Without it, the backend decides. |

#### Storage keys

With `base`, `readKeys` returns the keys inside it as relative posix paths, such as `models/pet.ts`, and `empty` removes them. A sibling folder such as `${base}2/` is not inside. Custom backends must match. Without `base`:

| Backend           | `readKeys()` returns                    | `empty()`           |
| ----------------- | --------------------------------------- | ------------------- |
| `fsStorage()`     | Paths relative to the working directory | Does nothing        |
| `memoryStorage()` | The stored absolute keys                | Deletes every entry |

## Notes

- Migration (5.20 → 5.40): the `readKeys(base)` / `empty(base)` contract now matches on a folder boundary (`${base}/`) and returns keys relative to `base` on every backend; the 5.20 example filtered with `k.startsWith(base)`, which also matched a sibling such as `${base}2/`. `fsStorage().readKeys()` lists hidden files, such as those in `src/gen/.kubb`, and `output.clean` deletes them (v5.32.0, #4893). Earlier: `Storage` gained a required `name` member and `writeItem` an optional third argument `{ stored }` (5.11 → 5.20); `kubbStorage` was reduced to `getItem`, `setItem` and `removeItem` in v5.13.0 (#4418).
- Source: https://kubb.dev/docs/5.x/reference/kit/storage (`docs/5.x/reference/kit/storage.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [Engine](./engine.md)

# Zod Codec Example

Generates codecs with `@kubb/plugin-zod` (`inferred: 'codec'` and a custom `printer.nodes` / `customCodecs`) that treat `date` / `date-time` as `Date`, `int64` as `bigint`, and `uri` as `URL`, and runs them on every slot (params, body, response) through the `validator` of `@kubb/plugin-fetch`. The app works with domain values; the wire format stays strings.

## Signature / Usage

### kubb.config.ts

```typescript
import { adapterOas } from '@kubb/adapter-oas'
import { parserTs } from '@kubb/parser-ts'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginZod } from '@kubb/plugin-zod'
import { defineConfig } from 'kubb/config'
import { customCodecs } from './codecs.ts'

export default defineConfig({
  root: '.',
  input: './petStore.yaml',
  output: {
    path: './src/gen',
    clean: true,
    barrel: false,
    format: false,
    lint: false,
  },
  adapter: adapterOas({ server: { index: 0 } }),
  parsers: [parserTs({ extension: { '.ts': '.ts' } })],
  plugins: [
    pluginZod({
      // infer codec types per direction (request & params: domain -> wire, response: wire -> domain)
      inferred: 'codec',
      output: {
        path: './zod',
        barrel: false,
      },
      printer: {
        nodes: customCodecs,
      },
    }),
    pluginFetch({
      // validate every slot with zod so the codecs run on params, body, and response
      validator: {
        request: 'zod',
        params: 'zod',
        response: 'zod',
      },
      output: {
        path: './clients',
        barrel: false,
      },
    }),
  ],
})
```

### codecs.ts

```typescript
import type { PrinterZodNodes } from '@kubb/plugin-zod'

/**
 * Custom codecs, one per format, branching on the direction: request (encode) schemas take the domain value
 * and transform it to the wire value, response (decode) schemas transform the wire value back.
 * - `format: uri` (`url` node): `URL` <-> its string
 * - `format: int64` (`bigint` node): `bigint` <-> its decimal string
 * - `format: date` (`date` node): `Date` <-> `YYYY-MM-DD`
 * - `format: date-time` (`datetime` node): `Date` <-> ISO date-time
 */
export const customCodecs: PrinterZodNodes = {
  url() {
    return this.options.direction === 'encode' ? 'z.instanceof(URL).transform((url) => url.href)' : 'z.url().transform((value) => new URL(value))'
  },
  bigint() {
    return this.options.direction === 'encode' ? 'z.bigint().transform((value) => value.toString())' : 'z.string().transform((value) => BigInt(value))'
  },
  date() {
    return this.options.direction === 'encode'
      ? 'z.date().transform((value) => value.toISOString().slice(0, 10))'
      : 'z.iso.date().transform((value) => new Date(value))'
  },
  datetime() {
    return this.options.direction === 'encode' ? 'z.date().transform((value) => value.toISOString())' : 'z.iso.datetime().transform((value) => new Date(value))'
  },
}
```

### Dependencies

```json
{
  "dependencies": {
    "@kubb/adapter-oas": "catalog:",
    "@kubb/parser-ts": "catalog:",
    "@kubb/plugin-fetch": "workspace:*",
    "@kubb/plugin-zod": "workspace:*",
    "kubb": "catalog:",
    "zod": "^4.6.7"
  },
  "devDependencies": {
    "@types/node": "catalog:",
    "typescript": "catalog:"
  },
  "scripts": {
    "clean": "node -e \"require('node:fs').rmSync('./dist', {recursive:true,force:true})\"",
    "generate": "KUBB_DISABLE_TELEMETRY=1 kubb generate --config kubb.config.ts",
    "start": "node --experimental-strip-types ./src/index.ts",
    "typecheck": "tsc -p ./tsconfig.json --noEmit --emitDeclarationOnly false"
  }
}
```

## Notes

- Source: https://github.com/kubb-labs/plugins/tree/@kubb/plugin-client@6.9.2/examples/zod-codec — `examples/zod-codec` of kubb-labs/plugins at tag `@kubb/plugin-client@6.9.2` (commit a20bfa6e7ab9381c104b94b9e57b500662dcd8a8, fetched 2026-12-26) (`kubb.config.ts`, `codecs.ts`, `package.json`). `catalog:` / `workspace:*` are monorepo specifiers; replace with real versions outside the repo
- Versions outside the monorepo (the releases published with the pinned tags): `kubb` `^5.42.0` (catalog range at the tag), `@kubb/adapter-oas` `^5.42.0` (catalog range at the tag), `@kubb/parser-ts` `^5.42.0` (catalog range at the tag), `@kubb/plugin-fetch` 6.10.1, `@kubb/plugin-zod` 5.14.4; `@types/node` and `typescript`: use your project's version
- `inferred: 'codec'` infers request and parameter types per direction (domain → wire, `z.input`) and response types wire → domain (`z.output`). Each `customCodecs` entry branches on `this.options.direction` (`'encode'` for request, otherwise decode). See [../plugins/plugin-zod.md](../plugins/plugin-zod.md)
- The package declares `node >=22` and `pnpm >=11.0.0`; its `start` script runs `node --experimental-strip-types ./src/index.ts` against an in-memory transport (the generated `src/gen/` output and `src/index.ts` are not reproduced here)
- Unlike [zod.md](./zod.md), which generates schemas with `inferred: true`, this example uses codecs so that values are transformed on the wire boundary; the fetch client must run the Zod validator for the codecs to take effect

## Related

- [zod.md](./zod.md)
- [fetch.md](./fetch.md)
- [../plugins/plugin-zod.md](../plugins/plugin-zod.md)

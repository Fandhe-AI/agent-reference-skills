---
source: https://developers.cloudflare.com/pages/functions/typescript/
---

# Pages Functions types

Copy-paste commands for TypeScript type generation in a `functions/` directory.

## Signature / Usage

### Generate runtime and Env types

```sh
npx wrangler types ./functions/types.d.ts
```

```sh
yarn wrangler types ./functions/types.d.ts
```

```sh
pnpm wrangler types ./functions/types.d.ts
```

Writes runtime types and an `Env` type to `functions/types.d.ts`. Reference it from `functions/tsconfig.json`:

```json
{
	"compilerOptions": {
		"target": "esnext",
		"module": "esnext",
		"lib": ["esnext"],
		"types": ["./types.d.ts"]
	}
}
```

## Notes

- Source inconsistency: the official page previously used `types --path='./functions/types.d.ts'`; it now passes the path as the positional argument. Measured with wrangler 4.172.1: `wrangler types --help` lists `path` as the positional (default `worker-configuration.d.ts`), and the old `--path=` form still wrote `functions/types.d.ts` (it is an accepted but undocumented alias).
- If you use the `nodejs_compat` flag, install `@types/node` and add `"node"` to `types`.
- If the project root has its own `tsconfig.json`, exclude `functions/**/*` there to avoid conflicts.

- Source: https://developers.cloudflare.com/pages/functions/typescript/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [TypeScript for Functions](../references/functions/typescript.md)
- [Bindings](../references/functions/bindings.md)

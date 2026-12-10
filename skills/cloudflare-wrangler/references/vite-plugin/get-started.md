---
source: https://developers.cloudflare.com/workers/vite-plugin/get-started/
---

# Get started

Create a standalone Worker from scratch with Vite and the Cloudflare Vite plugin.

## Signature / Usage

`package.json` (include `"type": "module"`):

```json
{
	"name": "cloudflare-vite-get-started",
	"private": true,
	"version": "0.0.0",
	"type": "module",
	"scripts": {
		"dev": "vite dev",
		"build": "vite build",
		"preview": "npm run build && vite preview",
		"deploy": "npm run build && wrangler deploy"
	}
}
```

Install:

Adapted (not in the official docs): the official command installs the unpinned latest, which is now v2; this page's Wrangler-config flow is v1 only, so the plugin is pinned to `@1`.

```
npm i -D vite @cloudflare/vite-plugin@1 wrangler
```

`vite.config.ts`:

```ts
import { defineConfig } from "vite";
import { cloudflare } from "@cloudflare/vite-plugin";

export default defineConfig({
	plugins: [cloudflare({ viteEnvironment: { name: "worker" } })],
	environments: {
		worker: { build: { sourcemap: true } },
	},
});
```

Worker config (`wrangler.jsonc`):

```jsonc
{
	"$schema": "./node_modules/wrangler/config-schema.json",
	"name": "cloudflare-vite-get-started",
	// Set this to today's date
	"compatibility_date": "2026-11-03",
	"main": "./src/index.ts",
	"upload_source_maps": true
}
```

Equivalent `wrangler.toml`:

```toml
"$schema" = "./node_modules/wrangler/config-schema.json"
name = "cloudflare-vite-get-started"
# Set this to today's date
compatibility_date = "2026-11-03"
main = "./src/index.ts"
upload_source_maps = true
```

`src/index.ts`:

```ts
export default {
	fetch() {
		return new Response(`Running in ${navigator.userAgent}!`);
	},
};
```

## Notes

- v1 only: this page describes `@cloudflare/vite-plugin@1` (Wrangler configuration files, `wrangler deploy`). v2 reads `cloudflare.config.ts` and deploys with `cf deploy`; for v2 see `v2-migration.md`. Source inconsistency: the official page's unpinned install now resolves to v2, which does not read the Wrangler configuration file shown here.
- The plugin looks for `wrangler.jsonc`, `wrangler.json` or `wrangler.toml` in the application root.
- `name` is the Worker name. `viteEnvironment.name` sets the Worker's Vite Environment to `worker`; if omitted, the plugin uses the Worker name. `main` is the Worker entry file.
- The `worker` environment generates source maps; the client environment keeps its existing source map settings.
- A request to the Worker returns "Running in Cloudflare-Workers!".
- Scripts: `npm run dev`, `npm run build`, `npm run preview`, `npm run deploy`.
- Vite itself (config, Environment API, build): see the vite skill. This plugin only adds the Cloudflare Workers runtime integration.
- Vite+ (added in the 2026-12-10 revision): to use Vite with formatting, linting, type checking, and testing in one toolchain, see `vite-plus.md`.
- Source: https://developers.cloudflare.com/workers/vite-plugin/get-started/ (cloudflare-docs production `e254aca`, fetched 2026-12-10)

## Related

- [api.md](./api.md)
- [vite-environments.md](./vite-environments.md)
- [tutorial.md](./tutorial.md)

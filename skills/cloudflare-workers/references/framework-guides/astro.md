---
source: https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/
---

# Astro

Deploy Astro (static or on-demand rendering) to Workers with `@astrojs/cloudflare` and Workers Assets.

## Signature / Usage

```sh
npm create cloudflare@latest -- my-astro-app --framework=astro
```

On-demand rendering, existing project:

```sh
npx astro add cloudflare
```

`public/.assetsignore`:

```txt
_worker.js
_routes.json
```

```jsonc
{
	"name": "my-astro-app",
	"main": "./dist/_worker.js/index.js",
    "upload_source_maps": true,
	// Update to today's date
	// Set this to today's date
	"compatibility_date": "2026-11-14",
	"assets": {
		"binding": "ASSETS",
		"directory": "./dist"
	},
	"observability": {
		"enabled": true
	}
}
```

```sh
npx astro build
npx wrangler@latest deploy
```

Static site (no `main`):

```jsonc
{
	"name": "my-astro-app",
	// Set this to today's date
	"compatibility_date": "2026-11-03",
	"assets": {
		"directory": "./dist"
	}
}
```

Custom 404 page:

```jsonc
{
	"assets": {
		"directory": "./dist",
		"not_found_handling": "404-page"
	}
}
```

Sessions (KV `SESSION` is provisioned automatically on deploy):

```astro
---
export const prerender = false;
const cart = await Astro.session?.get("cart");
---

<a href="/checkout">{cart?.length ?? 0} items</a>
```

Accessing a binding (Astro 6 and `@astrojs/cloudflare` v13 or later):

```astro
---
import { env } from "cloudflare:workers";

export const prerender = false;
const message = await env.MY_KV.get("message");
---

<p>{message ?? "No message stored."}</p>
```

## Notes

- The adapter sets `output: 'server'`; use `export const prerender = true` for pages that do not need SSR. For a purely static site the adapter is not needed.
- Bindings are not usable for a purely static site. With Astro 6 and `@astrojs/cloudflare` v13 or later, import `env` from `cloudflare:workers` to access bindings in server-rendered pages and endpoints (Astro Cloudflare integration docs, https://docs.astro.build/en/guides/integrations-guide/cloudflare/#cloudflare-runtime). To follow the example above, add a KV binding named `MY_KV` and run `wrangler types` to regenerate binding types after updating your Wrangler configuration. If you are migrating from an earlier version that uses `Astro.locals.runtime.env`, see the Astro migration guide (https://docs.astro.build/en/guides/integrations-guide/cloudflare/#removed-astrolocalsruntime-api).
- Customize the session KV binding name with the adapter option `sessionKVBindingName`.
- Autoconfig generates `main` `dist/_worker.js/index.js`, assets `./dist` binding `ASSETS`, and the `@astrojs/cloudflare` adapter in `astro.config.mjs`.
- Node.js: Astro 5.x supports 18.20.8, 20.3.0+, or 22.0.0+; Astro 6.x and 7.x require 22.12.0+.

- The `nodejs_compat` flag is no longer listed in the generated configuration (see [automatic-configuration.md](./automatic-configuration.md) for compatibility dates before `2026-08-04`).
- Related guides: to move an existing Astro project from Vercel see [migrate-from-vercel-astro.md](../static-assets/migrate-from-vercel-astro.md); to add a CMS to an Astro site on Workers see [emdash.md](./emdash.md).
- Source: https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/ (cloudflare-docs production 9849621, fetched 2026-12-10)

## Related

- [overview.md](./overview.md)
- [automatic-configuration.md](./automatic-configuration.md)

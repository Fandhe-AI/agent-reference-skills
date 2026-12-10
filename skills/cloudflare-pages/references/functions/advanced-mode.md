---
source: https://developers.cloudflare.com/pages/functions/advanced-mode/
---

# Advanced mode (`_worker.js`)

Develop Pages Functions with a `_worker.js` file in the output directory instead of the `/functions` directory.

## Signature / Usage

```js
export default {
	async fetch(request, env) {
		const url = new URL(request.url);
		if (url.pathname.startsWith("/api/")) {
			// TODO: Add your custom /api/* logic here.
			return new Response("Ok");
		}
		// Otherwise, serve the static assets.
		// Without this, the Worker will error and no assets will be served.
		return env.ASSETS.fetch(request);
	},
};
```

```ts
// Note: You would need to compile your TS into JS and output it as a `_worker.js` file. We do not read `_worker.ts`

interface Env {
	ASSETS: Fetcher;
}

export default {
	async fetch(request, env): Promise<Response> {
		const url = new URL(request.url);
		if (url.pathname.startsWith("/api/")) {
			// TODO: Add your custom /api/* logic here.
			return new Response("Ok");
		}
		// Otherwise, serve the static assets.
		// Without this, the Worker will error and no assets will be served.
		return env.ASSETS.fetch(request);
	},
} satisfies ExportedHandler<Env>;
```

Wrangler configuration for a Worker that serves static assets with an `ASSETS` binding (Workers, not Pages):

Adapted (not in the official docs): `"$today"` (a docs placeholder that Wrangler does not expand) is replaced by a concrete date; set it to today's date.

```jsonc
{
	"$schema": "./node_modules/wrangler/config-schema.json",
	"name": "my-worker",
	"main": "./src/index.js",
	"compatibility_date": "2026-12-10",
	"assets": {
		"directory": "./public/",
		"binding": "ASSETS",
	},
}
```

## Notes

- Source: https://developers.cloudflare.com/pages/functions/advanced-mode/ (fetched 2026-12-10, cloudflare-docs 9849621)
- Cloudflare recommends Workers (with static assets) for new projects — see the cloudflare-workers skill (static-assets, including migrate-from-pages).
- When `_worker.js` exists, the entire `/functions` directory is ignored, including its routing and middleware. The file must use Module Worker syntax.
- The Function takes full control of all incoming HTTP requests to the domain and must make or forward requests to static assets, otherwise behavior is broken.
- `env` holds environment variables and bindings; `ASSETS` is a default binding to Pages' asset-serving resource; `env.ASSETS.fetch()` serves the requested asset.
- Adapted from the official docs: `"compatibility_date": "$today"` is a docs placeholder that Wrangler does not expand, so it is replaced by the concrete date `2026-12-10`.
- Existing Worker with static assets: instead of moving it to Pages, add Workers Static Assets directly to the Worker (see the cloudflare-workers skill, static-assets). Unlike Pages, Workers have no default `ASSETS` binding; without the `assets.binding` setting above, `env.ASSETS` is `undefined` and requests that reach the Worker return `500`.
- A Pages `_worker.js` runs on every request. In a Worker, a matching static asset is served without running Worker code by default; to run code first (middleware, authentication), set `run_worker_first` to `true` or to an array of route patterns such as `["/admin/*"]`.
- To run a `_worker.js` script inside an existing Pages project, place the Module Worker script in `_worker.js` in the output directory and forward asset requests with `return env.ASSETS.fetch(request);`.
- `passThroughOnException()` does not work in an advanced mode project.
- Place `_worker.js` in the project's output directory and deploy via Git integration for advanced mode to take effect.

## Related

- [api-reference.md](./api-reference.md)
- [get-started.md](./get-started.md)
- [smart-placement.md](./smart-placement.md)

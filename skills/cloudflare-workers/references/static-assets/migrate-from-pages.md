---
source: https://developers.cloudflare.com/workers/static-assets/migration-guides/migrate-from-pages/
---

# Migrate from Pages to Workers

Guide for migrating a Cloudflare Pages project (cloudflare-pages skill; https://developers.cloudflare.com/pages/) to Workers with static assets, plus a feature compatibility matrix.

## Signature / Usage

Before (Pages):

```jsonc
{
	"name": "my-pages-project",
	"pages_build_output_dir": "./dist/client/"
}
```

After (Workers):

```jsonc
{
	"name": "my-worker",
	// Set this to today's date
	"compatibility_date": "2026-12-10",
	"main": "./worker/index.ts",
	"upload_source_maps": true,
	"assets": {
		"directory": "./dist/client/",
		"binding": "ASSETS"
	}
}
```

Serving behavior is explicit in Workers (Pages auto-detected it):

```jsonc
{
	"name": "my-worker",
	// Set this to today's date
	"compatibility_date": "2026-12-10",
	"assets": {
		"directory": "./dist/client/",
		"not_found_handling": "single-page-application"
	}
}
```

Use `"not_found_handling": "404-page"` for custom 404 pages.

## Notes

- Frameworks: switch Pages-specific adapters for the Workers equivalent and follow the framework guide. For supported frameworks without a Workers configuration file, Wrangler can detect your framework, install the Workers adapter, and generate `wrangler.jsonc` with `wrangler setup` (automatic-configuration.md in ../framework-guides/). `wrangler setup` refuses to run while a Pages configuration file with `pages_build_output_dir` is present, and a `functions/` directory also identifies the project as Pages when no framework is detected; for a supported framework save the Pages configuration for rollback and move it out of the project before running setup, otherwise follow the framework guide or migrate the Pages Functions manually.
- Full-stack frameworks (Pages setup -> Workers equivalent): Astro `@astrojs/cloudflare` targeting Pages -> `@astrojs/cloudflare` targeting Workers with `wrangler.jsonc`; SvelteKit `@sveltejs/adapter-cloudflare` targeting Pages -> same adapter with `wrangler.jsonc`; Nuxt Nitro `cloudflare_pages` preset -> Nitro `cloudflare_module` preset with `wrangler.jsonc`; Remix v2 `@remix-run/cloudflare-pages` -> upgrade to React Router v7 with `@cloudflare/vite-plugin`; Next.js `@cloudflare/next-on-pages` -> vinext or OpenNext; Hono `hono/cloudflare-pages` adapter -> standard `hono` Worker entrypoint with `@cloudflare/vite-plugin`; SolidStart Nitro `cloudflare_pages` preset -> Nitro Workers output with `wrangler.jsonc`.
- Mandatory config fields: `name` (can be the same as the Pages project name if it conforms to Workers name restrictions such as max length) and `compatibility_date` (use the Pages Functions date if you had one, otherwise today's date). Replace `pages_build_output_dir` with `assets.directory`.
- If the Worker has only assets and no `main`, remove `"binding": "ASSETS"` (valid only with a Worker script). In Workers the binding name is customizable and must be configured manually (Pages provided an `ASSETS` binding automatically).
- Pages auto-excluded `node_modules`, `.DS_Store`, `.git`; replicate with `.assetsignore` in the assets directory:

```txt
**/node_modules
**/.DS_Store
**/.git
```

- Pages Functions "advanced mode" `_worker.js`: ensure it is not uploaded as a static asset; move it out of the assets directory (recommended) or list it in `.assetsignore`, then point `main` at it and configure the `ASSETS` binding if your script calls `env.ASSETS.fetch()`:

```txt
_worker.js
```

```jsonc
{
	"name": "my-worker",
	"compatibility_date": "2026-12-10",
	"main": "./dist/client/_worker.js",
	"upload_source_maps": true,
	"assets": {
		"directory": "./dist/client/",
		"binding": "ASSETS"
	}
}
```

- Pages Functions `functions/` folder: compile with `wrangler pages functions build`, then point `main` at the output and configure the `ASSETS` binding (the compiled script uses `env.ASSETS.fetch()` when no Function handles a request or middleware passes the request through without a response). The standalone Pages build command does not read compatibility settings from your Workers configuration: pass the original Pages project's compatibility date with `--compatibility-date` and flags with `--compatibility-flags` (both flags exist in `wrangler` 4.172.1). For continued file-based routing the official page suggests another framework such as HonoX.

```sh
npx wrangler pages functions build --outdir=./dist/worker/
```

```jsonc
{
	"name": "my-worker",
	"compatibility_date": "2026-12-10",
	"main": "./dist/worker/index.js",
	"upload_source_maps": true,
	"assets": {
		"directory": "./dist/client/",
		"binding": "ASSETS"
	}
}
```

- `_routes.json` / Functions middleware: Pages ran Functions ahead of static assets and `_routes.json` / middleware customized that; Workers serves a matching static asset before invoking your Worker script unless `assets.run_worker_first` is set (`true` runs the script before assets on every request). With an array of route patterns (such as `["/api", "/api/*", "!/api/docs", "!/api/docs/*"]`), positive matches run your Worker first and negative (`!`) matches go directly to assets; paths matching neither keep the default behavior (a request can still invoke your Worker if no asset matches and `not_found_handling` does not serve a fallback). In Pages `_routes.json`, `/api/*` also matches `/api`, but in `run_worker_first` it does not, so list the bare path separately. Unlike `_routes.json`, an array does not limit Worker invocations to the listed paths: to preserve where Functions and middleware run, apply the original include and exclude rules in your Worker before dispatching to the compiled Functions, and for other requests return `env.ASSETS.fetch(request)`. After migrating routing rules, remove `_routes.json` from the assets directory or add `/_routes.json` to `.assetsignore` (Workers does not exclude it by default).

```jsonc
{
	"name": "my-worker",
	"compatibility_date": "2026-12-10",
	"main": "./dist/worker/index.js",
	"upload_source_maps": true,
	"assets": {
		"directory": "./dist/client/",
		"binding": "ASSETS",
		"run_worker_first": ["/api", "/api/*", "!/api/docs", "!/api/docs/*"]
	}
}
```

- Starting from scratch: use `WorkerEntrypoint` from `cloudflare:workers`.

```ts
import { WorkerEntrypoint } from "cloudflare:workers";

export default class extends WorkerEntrypoint {
	async fetch(request: Request) {
		return new Response("Hello, world!");
	}
}
```

- Translating Pages Functions to a native Worker `fetch(request, env, ctx)` handler: `context.request` -> `request`; `context.env` -> `env` (configure `assets.binding` for `env.ASSETS.fetch(request)`); `context.waitUntil(promise)` -> `ctx.waitUntil(promise)`; `context.passThroughOnException()` -> to preserve an intentional static asset fallback, catch the error and return `env.ASSETS.fetch(request)` (`ctx.passThroughOnException()` falls back to an origin server on a Worker Route, not to Worker assets); `context.next()` -> `env.ASSETS.fetch(request)` (or `await next()` in Hono middleware); `context.params` / `context.data` -> a framework router (such as Hono `c.req.param()` and `c.set()` / `c.get()`) or `URLPattern`. A Pages `_middleware.ts`:

```ts
export const onRequest: PagesFunction = async (context) => {
	const response = await context.next();
	const updated = new Response(response.body, response);
	updated.headers.set("X-Frame-Options", "DENY");
	return updated;
};
```

becomes a Workers `fetch` handler (with `assets.binding` set to `"ASSETS"` and `assets.run_worker_first` configured for the paths you want to intercept):

```ts
interface Env {
	ASSETS: Fetcher;
}

export default {
	async fetch(request: Request, env: Env): Promise<Response> {
		const response = await env.ASSETS.fetch(request);
		const updated = new Response(response.body, response);
		updated.headers.set("X-Frame-Options", "DENY");
		return updated;
	},
} satisfies ExportedHandler<Env>;
```

- Pages Plugins (`@cloudflare/pages-plugin-*`): `wrangler pages functions build` compiles them into the generated Worker as a transition step; when moving to a native Worker, replace them with standard Workers integrations such as the Turnstile siteverify API, validating Cloudflare Access JWTs, or framework middleware.
- Placement, `compatibility_date` and `compatibility_flags` from Pages are redefined in the Wrangler config (e.g. `"compatibility_flags": ["nodejs_compat"]`, `"placement": { "mode": "smart" }`).
- Variables/secrets/bindings go in the Wrangler config, secrets via Wrangler/dashboard and `.dev.vars` locally. With Workers Builds, configure build-time variables separately; Workers does not share runtime and build-time variables.
- Commands: `wrangler pages dev` / `wrangler pages deploy` become `wrangler dev` / `wrangler deploy`. Default dev port changes from `8788` to `8787` (`--port` to customize). With a Vite-powered framework the Cloudflare Vite plugin may offer a simpler development experience.
- Builds: connect the repo to Workers Builds, then disable automatic deployments on the Pages project.
- Build environment variables: `CF_PAGES` -> `WORKERS_CI` (set to `1` during CI builds); `CF_PAGES_BRANCH` -> `WORKERS_CI_BRANCH` (branch name from the push event); `CF_PAGES_COMMIT_SHA` -> `WORKERS_CI_COMMIT_SHA` (full SHA-1 of the commit being built); `CF_PAGES_URL` -> none (Workers Builds does not inject a deployment URL at build time; use a custom environment variable for canonical site URLs, or `WORKERS_CI_BUILD_UUID` to identify a build).
- CI/CD feature mapping: Deploy Hooks -> Workers Builds Deploy Hooks; Build watch paths -> Workers Builds watch paths; Monorepos -> Workers Builds monorepos; Build caching -> Workers Builds caching; Custom branch aliases -> custom domain Preview URLs.
- Preview environment: add `preview_urls` and a `previews` block, enable preview builds in Workers Builds, and if an existing Workers Builds project still uses the previous preview model complete the one-time switch to Worker Previews. Optionally protect Preview URLs with Cloudflare Access. Previews support different runtime settings for preview builds and production builds (Preview settings or the `previews` block). For new Workers created with Workers Builds, preview builds use `wrangler preview` by default; existing projects may need to update their Preview command to `npx wrangler preview`.

```jsonc
{
    "name": "my-worker",
    "compatibility_date": "2026-12-10",
    "main": "./worker/index.ts",
    "upload_source_maps": true,
    "assets": {
        "directory": "./dist/client/"
    },
    "preview_urls": true,
    "previews": {}
}
```

- `_headers` and `_redirects` are supported natively; keep them in the assets directory.
- Caching and Cache Rules: static assets on Workers are cached automatically across Cloudflare's network, and by default matching assets are served without invoking your Worker script. On Pages, zone-level Cache Rules on a custom domain can cache responses from Pages Functions or an advanced mode `_worker.js`; on Workers your Worker runs before the zone cache, so Cache Rules do not cache the responses it generates. To cache eligible Worker-generated responses, enable Workers Cache with `"cache": { "enabled": true }` in Wrangler and set appropriate `Cache-Control` headers (see ../cache-databases/workers-cache.md). Cache Rules still apply to subrequests made with `fetch()`; whether your Worker's cache settings override those rules depends on its compatibility flags (https://developers.cloudflare.com/cache/interaction-cloudflare-products/workers-cache-rules/).
- `pages.dev` becomes a personalized `workers.dev` subdomain; opt in with `"workers_dev": true`.
- Custom domains: if your domain's nameservers are managed by Cloudflare you can configure a custom domain (or a route for a subset of paths); Workers does not support domains whose nameservers are not managed by Cloudflare.
- Migrating a live custom domain: the dashboard cannot add a Workers Custom Domain on a hostname that already has a `CNAME` record (including a Pages custom domain); Wrangler can replace an existing record during Custom Domain setup, so review the DNS change either way. Steps: (1) deploy your Worker and verify it on its `*.workers.dev` subdomain or a Preview URL, recording the existing DNS record and Pages custom domain settings; (2) optionally add a temporary Worker Route matching your custom domain (for example `example.com/*`) while the Pages custom domain is still active to test production traffic, then remove it to return traffic to Pages; (3) for a dashboard cutover delete the Pages `CNAME` in DNS > Records, then remove the custom domain from Pages (plan for a possible interruption); (4) immediately add the Custom Domain to your Worker, remove the temporary Route, and verify. Keep the Pages project until the cutover is verified; to roll back remove the Worker Custom Domain and restore the Pages custom domain and DNS configuration you recorded.
- Rollout: after validating the Worker and migrating all production traffic, delete the Pages project with `npx wrangler pages project delete` (or in the dashboard).
- AI-assisted migration: an experimental prompt is at https://developers.cloudflare.com/workers/prompts/pages-to-workers.txt; you can also connect the Cloudflare documentation MCP server (`https://docs.mcp.cloudflare.com/mcp`) to your coding assistant.
- Compatibility matrix (Workers vs Pages). Workers only: Cloudflare Vite plugin, Gradual Deployments, Remote Development (`--remote`), Quick Editor in Dashboard, serve assets on a path, Workers Logs, Logpush, Tail Workers, Containers, Cron Triggers, Email Workers, Image Resizing, Queue Consumers, Rate Limiting, Secrets Store, non-root routes. Workers with a workaround: Early Hints (send `Link` headers; zone setting on), Branch Deploy Controls (Workers Builds preview builds, less configurable), File-based Routing and Pages Plugins (compile with `wrangler pages functions build` or use a framework). Pages only: custom domains outside Cloudflare zones. Durable Objects and Workflows in Pages need a separate Worker (simpler and recommended in a Static Assets Worker). Custom Branch Aliases: Workers serves each Preview at `<preview-name>.<your-domain>` (preview name defaults to the branch name; Cloudflare creates a wildcard DNS record and certificate) via custom domain Preview URLs. Source maps: Pages Functions source maps require explicit opt-in (`upload_source_maps: true` or `--upload-source-maps`) and only apply to real-time logs; Workers source maps upload by default starting in Wrangler 4.150.0 (earlier versions: set `upload_source_maps: true`) and also support Tail Workers and Workers Issues. Middleware via `run_worker_first`: with an array of patterns a request matching none can still invoke the script if no asset matches and `not_found_handling` does not serve a fallback; requests routed to the Worker script are billed as normal Worker invocations. Supported in both: Rollbacks, Preview URLs, Testing tools, Local Development, custom headers, redirects, Smart Placement, Node.js compatibility, real-time logs, AI, Analytics Engine, Assets, Browser Run, D1, environment variables, Hyperdrive, KV, mTLS, Queue Producers, R2, Secrets, service bindings, Vectorize, and Builds (Monorepos, Build Watch Paths, Build Caching, Deploy Hooks), custom domains and subdomains.

### Deployments and asset availability

- Each Worker version has its own set of static assets. HTML and asset requests can use different versions while a deployment change spreads across the network, or during a gradual deployment; older pages can also request files after a newer release starts serving traffic. Review Version skew and static assets (https://developers.cloudflare.com/workers/versions-and-deployments/version-skew/) when migrating your release process. How long a file stays cached is separate from which versions can serve it; the Pages cache-retention description does not tell you how long Workers stores assets.
- Source: https://developers.cloudflare.com/workers/static-assets/migration-guides/migrate-from-pages/ (cloudflare-docs production 9849621, fetched 2026-12-10)

## Related

- [Migrate from Netlify](./migrate-from-netlify.md)
- [Migrate from Vercel](./migrate-from-vercel.md)
- [Configuration and Bindings](./binding.md)
- [Headers](./headers.md)
- [Redirects](./redirects.md)

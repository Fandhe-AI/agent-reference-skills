---
source: https://developers.cloudflare.com/workers/vite-plugin/existing-worker/
---

# Add a Vite frontend to an existing Worker

Serve a Vite single-page application, HTTP API, and WebSocket endpoint through one development server and one deployed Worker, keeping the existing Worker source and pointing the frontend's Cloudflare configuration at it. This workflow uses Vite plugin v2 and `cf`.

## Signature / Usage

Project layout:

```text
project/
├── worker/index.ts
└── frontend/
    ├── package.json
    ├── index.html
    ├── vite.config.ts
    └── cloudflare.config.ts
```

From `frontend`, install Vite plugin v2 and `cf`:

```sh
npm i -D @cloudflare/vite-plugin@2 cf
```

```ts
// frontend/vite.config.ts
import { defineConfig } from "vite";
import { cloudflare } from "@cloudflare/vite-plugin";

export default defineConfig({ plugins: [cloudflare()] });
```

If your Worker uses `wrangler.jsonc`, migrate it from `frontend` (`--force` lets migration run with uncommitted setup changes; it does not overwrite an existing `cloudflare.config.ts`):

```sh
npx cf migrate --wrangler-config ../worker/wrangler.jsonc --force
```

Set `entrypoint` and `assets` in the configuration (the name and compatibility date are examples):

```ts
// frontend/cloudflare.config.ts
import { defineConfig, defineWorker } from "cf/config";

export default defineConfig({
	worker: defineWorker({
		name: "full-stack-app",
		entrypoint: "../worker/index.ts",
		compatibilityDate: "2026-11-30",
		assets: {
			notFoundHandling: "single-page-application",
			runWorkerFirst: ["/api/*", "/ws"],
		},
	}),
});
```

## Options / Props

How the `runWorkerFirst` patterns route requests:

| Request | Handler |
|---------|---------|
| `/api/hello` | Worker API handler |
| `/api/missing` | Worker API handler; return `404` for unknown routes |
| `/ws` | Worker WebSocket handler |
| `/settings` | SPA fallback serves `index.html` |

## Notes

- Run both Vite and `cf` from `frontend` so they use the same configuration and Build Output directory. Vite plugin v2 does not read Wrangler configuration.
- `cf migrate` writes `cloudflare.config.ts` next to the Wrangler file. Use the generated file as the starting point for `frontend/cloudflare.config.ts` and update relative paths to work from `frontend`. If migration reports that there is no `package.json` next to the Wrangler file, you do not need to create one: the dependencies are already in `frontend/package.json`.
- Keep the existing Worker's name, compatibility date, and flags, and deploy to the same Cloudflare account. Preserve bindings in `worker.env` and Durable Object lifecycle declarations in `worker.exports` (class names and storage backends), and keep the Durable Object class exports in the Worker source.
- The Worker must handle the WebSocket upgrade at `/ws`. `/api/*` does not match bare `/api`, and `/ws` does not match `/ws/` or paths nested under it; add patterns for any other paths your Worker handles.
- From `frontend`, run `npx cf dev` for local development or `npx cf deploy` to build and deploy. The plugin includes the client assets in Build Output, so no second server or build-copy step is needed. `cloudflare.config.ts` has no `assets.directory` field; the plugin uses Vite's client build output.
- The `cf migrate` flags and the `cf/config` exports (`defineConfig`, `defineWorker`) are transcribed from the official page; they are not checked against a `cf` `--help` run.
- Source: https://developers.cloudflare.com/workers/vite-plugin/existing-worker/ (cloudflare-docs production `e254aca`, fetched 2026-12-10)

## Related

- [v2-migration.md](./v2-migration.md)
- [static-assets.md](./static-assets.md)
- [overview.md](./overview.md)

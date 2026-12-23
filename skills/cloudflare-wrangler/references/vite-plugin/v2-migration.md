---
source: https://developers.cloudflare.com/workers/vite-plugin/v2-beta/
---

# Migrate from Vite plugin v1 to v2

Vite plugin v2 (`@cloudflare/vite-plugin@2`) uses `cloudflare.config.ts` for configuration and integrates with the `cf` CLI for deployment. This page lists what changes when moving an existing project from v1.

## Signature / Usage

Install the Vite plugin and `cf` as development dependencies in an existing project:

```sh
npm i -D @cloudflare/vite-plugin@2 cf
# or: yarn add -D @cloudflare/vite-plugin@2 cf
# or: pnpm add -D @cloudflare/vite-plugin@2 cf
```

Add the configuration file and generated declarations to your TypeScript configuration:

```json
{
	"include": ["src", "cloudflare.config.ts", ".cloudflare/types"]
}
```

## Options / Props

| | v1 | v2 |
|---|----|----|
| Worker configuration | Loads `wrangler.jsonc`, `wrangler.json`, or `wrangler.toml` | Loads `cloudflare.config.ts` |
| Deployment | Deploys with `wrangler deploy` | Deploys with `cf deploy` |
| Build Output | Writes per-Worker deployment output under `dist` by default | Always writes structured Build Output to `.cloudflare/output` |
| Vite version | Supports Vite 6 and above | Supports Vite 7 and above |
| Vite environment | Derives the environment name from the Worker name | Uses the `ssr` environment by default |
| Type generation | Run `wrangler types` separately | Generates types by default during development and builds |
| Local secrets | Can use `CLOUDFLARE_ENV` to select env-specific files | Uses Vite's resolved mode and `envDir` to select mode-specific files |

Local testing endpoints that v2 no longer rewrites (update scripts, tests, and integrations that call them directly):

| Legacy endpoint | v2 endpoint |
|-----------------|-------------|
| `/cdn-cgi/handler/scheduled` or `/cdn-cgi/mf/scheduled` | `/cdn-cgi/local/scheduled` |
| `/cdn-cgi/handler/email` | `/cdn-cgi/local/email` |
| `/cdn-cgi/mf/stream/*` | `/__cf_local/stream/*` |
| `/cdn-cgi/mf/imagedelivery/*` | `/__cf_local/imagedelivery/*` |
| `/cdn-cgi/explorer/*` | `/cdn-cgi/local/explorer/*` |

## Notes

- `@cloudflare/vite-plugin` 2.1.0 adds `cloudflare({ containers: false })` to run `vite dev` and `vite preview` without Docker (Durable Objects that use a Container still run, but `ctx.container` is `undefined`; `vite build` is unaffected). Source: https://github.com/cloudflare/workers-sdk/releases/tag/%40cloudflare%2Fvite-plugin%402.1.0
- From 2.1.1 the plugin suggests `npx cf migrate --wrangler-config <file>` for Wrangler configuration files (the earlier `npx cf migrate --bundler vite` suggestion is rejected by `cf` 1.1.0). Source: https://github.com/cloudflare/workers-sdk/releases/tag/%40cloudflare%2Fvite-plugin%402.1.1
- From 2.2.3, `vite build --watch` fails before anything is built; use `vite dev` or rerun `vite build`. Source: https://github.com/cloudflare/workers-sdk/releases/tag/%40cloudflare%2Fvite-plugin%402.2.3
- Configuration: v2 reads `cloudflare.config.ts` and does not load Wrangler configuration files. The `configPath` option has been removed, and the `config`, `auxiliaryWorkers`, and `prerenderWorker` options accept the new camelCase Worker configuration format. To convert an existing Wrangler configuration, use the `cf` migration command (see the official "Migrate from Wrangler to `cf`" page).
- Build and deployment: `vite build` always writes structured Build Output to `.cloudflare/output`. Run `cf deploy` to build and deploy, or `cf deploy --prebuilt` to deploy an existing build without rebuilding. Wrangler cannot deploy applications built with Vite plugin v2, and Wrangler is no longer a runtime or peer dependency of the plugin. When a project configures Containers, `vite build` builds Dockerfile-backed Container images and records them in the Build Output; `vite preview` reuses them.
- Vite environment: the entry Worker now uses the `ssr` Vite environment by default. Update Vite configuration and plugins that target the previous Worker-derived name to use `environments.ssr`, or set `viteEnvironment.name` explicitly in the `cloudflare()` plugin options to keep the previous name.
- Generated types: v2 generates `.cloudflare/types/index.d.ts` during development and builds, inferring bindings from `cloudflare.config.ts` and including runtime types for the configured compatibility date and flags. Use the top-level `types` plugin option to turn off generation or omit runtime types.
- Local secrets and variables: v2 uses Vite's resolved mode and `envDir` to locate `.dev.vars` and `.env` files that provide declared Worker secrets. Use Vite's `--mode` option instead of `CLOUDFLARE_ENV`. Without `--mode`, the mode defaults to `development` in dev and `production` in build. For preview, set the mode during `vite build`; `vite preview` uses the mode recorded in the Build Output. v2 also removes the deprecated `WRANGLER_HYPERDRIVE_LOCAL_CONNECTION_STRING_<BINDING_NAME>` variable: rename Hyperdrive local overrides to `CLOUDFLARE_HYPERDRIVE_LOCAL_CONNECTION_STRING_<BINDING_NAME>`.
- Verified against `@cloudflare/vite-plugin@2.2.3` (npm `latest`, peer dependency `vite` `^7.0.0 || ^8.0.0`): the published `dist/index.d.mts` has no `configPath` option and declares `viteEnvironment`, `config`, `auxiliaryWorkers`, `prerenderWorker`, `types`, and `containers` plugin options.
- The other pages in this category (`api.md`, `programmatic-configuration.md`, `cloudflare-environments.md`, `secrets.md`, `migrating-from-wrangler-dev.md`, etc.) still document the v1 behavior (Wrangler configuration files, `configPath`, `CLOUDFLARE_ENV`), as the official site's pages for them are not rewritten for v2. Use this page for v2 differences.
- Source: https://developers.cloudflare.com/workers/vite-plugin/v2-beta/ (cloudflare-docs production `e254aca`, fetched 2026-12-10)

## Related

- [existing-worker.md](./existing-worker.md)
- [overview.md](./overview.md)
- [get-started.md](./get-started.md)
- [vite-plus.md](./vite-plus.md)

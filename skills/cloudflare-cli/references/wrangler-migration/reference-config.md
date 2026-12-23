---
source: https://developers.cloudflare.com/cf/wrangler/reference/
---

# Wrangler to cf reference: configuration

`cf migrate` converts Wrangler configuration fields to `cloudflare.config.ts`. Use this page to understand what it changed or to finish a conversion by hand.

## Signature / Usage

### Convert Durable Object migrations

`worker.exports` replaces the ordered `migrations` history. `cf migrate` does not convert it.

On the first deployment that switches from `migrations` to `worker.exports`, declare every class whose namespace is live today. Use `storage: "sqlite"` or `storage: "legacy-kv"` to match its existing storage. Do not copy the full migration history. Omit rename and delete operations that have already been applied. If you add them, they become stale tombstones that the deployment reports as safe to remove.

Add a tombstone only for a lifecycle change that has not been applied yet:

```ts
import { defineConfig, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "orders-api",
		entrypoint,
		compatibilityDate: "2026-08-24",
		exports: {
			Counter: exports.durableObject({ storage: "sqlite" }),
			OldCounter: exports.durableObject({
				state: "renamed",
				renamedTo: "Counter",
			}),
			UnusedCounter: exports.durableObject({ state: "deleted" }),
		},
	},
});
```

Keep a tombstone until a deployment response reports that it is stale, then remove it. Use `cf deploy`, rather than a version upload, for a version that creates, deletes, renames, or transfers a Durable Object class. You cannot roll back a Durable Object lifecycle change to a version from before the change.

### Complete example

This finishes the migration of `orders-api`, the Worker used in [migrate.md](./migrate.md):

```ts
import { bindings, defineConfig, exports, triggers } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

type Job = { orderId: string };

export default defineConfig({
	accountId: "<ACCOUNT_ID>",
	worker: {
		name: "orders-api",
		entrypoint,
		compatibilityDate: "2026-08-24",
		compatibilityFlags: ["nodejs_compat"],
		env: {
			ENVIRONMENT: bindings.text("production"),
			DB: bindings.d1({
				name: "orders-db",
				id: "<DATABASE_ID>",
			}),
			JOBS: bindings.queue<Job>({ name: "orders-jobs" }),
			COUNTERS: bindings.durableObject({
				worker: "orders-api",
				exportName: "Counter",
			}),
		},
		exports: {
			Counter: exports.durableObject({ storage: "sqlite" }),
		},
		triggers: [
			triggers.fetch({
				pattern: "api.example.com/*",
				zone: "example.com",
			}),
			triggers.queue({ name: "orders-jobs", maxBatchSize: 10 }),
			triggers.scheduled({ schedule: "0 * * * *" }),
		],
	},
});
```

Compared with the file that `cf migrate` generates, the finished file imports the entrypoint with the `cf-worker` attribute instead of a string path (so the Worker module exports are typed), declares the `Counter` class under `exports` in place of the `migrations` history, types the queue messages with `bindings.queue<Job>()`, and has no `TODO(@cloudflare)` comments or `throw` statement.

## Options / Props

### Configuration fields

Worker settings go under `worker` in `cloudflare.config.ts`, and bindings go under `worker.env`. A required item is a follow-up that you resolve by hand (see [migrate.md](./migrate.md)).

| Wrangler field | `cloudflare.config.ts` | Notes |
| --- | --- | --- |
| `name` | `worker.name` | — |
| `main` | `worker.entrypoint` | Written as a string path. You can replace it with a `cf-worker` import. |
| `compatibility_date` | `worker.compatibilityDate` | — |
| `compatibility_flags` | `worker.compatibilityFlags` | — |
| `account_id` | `accountId` | Top level |
| `compliance_region` | `complianceRegion` | Top level. `fedramp_high` becomes `fedramp-high`. |
| `vars` | `bindings.text()` or `bindings.json()` | Strings use `text()`. Other values use `json()`. |
| `secrets.required` | `bindings.secret()` | — |
| KV, D1, R2, Hyperdrive, and other bindings | The matching `bindings` builder | Preview resource fields are a required item. |
| `federated_credentials` | `bindings.federatedCredential({ provider, ... })` | Pass `provider`. Keys become camelCase, such as `roleArn` and `workloadIdentityProvider`. |
| `oidc_tokens` | `bindings.oidcToken({ audience, alg })` | — |
| `services` | `bindings.worker({ worker })` | A legacy service environment is a required item. |
| `queues.producers` | `bindings.queue({ name })` | — |
| `queues.consumers` | `triggers.queue({ name })` | Consumer settings become camelCase options, such as `maxBatchSize`. |
| Hyperdrive `localConnectionString` | `dev: { connectionString }` on `bindings.hyperdrive()` | — |
| `remote: true` on a binding | `dev: { remote: true }` | — |
| `routes` with `zone_name` | `triggers.fetch({ pattern, zone })` | — |
| `routes` with `zone_id` | `triggers.fetch({ pattern, zone })` | Required item. `zone` accepts a zone name or a zone ID. |
| `routes` with `custom_domain: true` | `worker.domains` | — |
| `triggers.crons` | `triggers.scheduled({ schedule })` | — |
| `durable_objects.bindings` | `bindings.durableObject({ worker, exportName })` | Required item. Review each binding. |
| `migrations` | `worker.exports` | Not converted. Refer to Convert Durable Object migrations. |
| `workflows` | `bindings.workflow()` and `exports.workflow()` | Required item. Refer to [Workflows](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-exports). |
| `containers` | `defineContainer()` in top-level `containers` | Required item. Refer to [Containers](https://developers.cloudflare.com/cf/projects/cloudflare-config/#attach-a-container). |
| `assets.binding` | `bindings.assets()` | — |
| `assets.html_handling`, `not_found_handling`, `run_worker_first` | `worker.assets` | Keys become camelCase, such as `notFoundHandling`. |
| `assets.directory` | Build settings | Refer to Build settings. |
| `observability` | `worker.observability` | Keys become camelCase, such as `headSamplingRate`. |
| `limits` | `worker.limits` | Keys become camelCase, such as `cpuMs`. |
| `placement` | `worker.placement` | — |
| `tail_consumers` | `worker.tailConsumers` | — |
| `workers_dev` | `worker.workersDev` | — |
| `preview_urls` | `worker.previewUrls` | — |
| `env.<NAME>` | A `case` in `switch (ctx.mode)` | Refer to [Convert environments to modes](./reference-commands.md). |
| `previews` | A branch on `ctx.isPreview` | Required item. Review the branch. |
| `site` | — | Not supported. Move the site to [Workers Static Assets](https://developers.cloudflare.com/workers/static-assets/). |
| D1 `migrations_dir`, `migrations_pattern`, `migrations_table` | — | Pass `--dir`, `--pattern`, and `--table` to `cf d1 migrations apply`. |
| `build`, `minify`, `alias`, and other build fields | Build settings | Refer to Build settings. |

### Build settings

Build settings do not go in `cloudflare.config.ts`. Where they go depends on the bundler:

| Wrangler field | Vite bundler: `vite.config.ts` | Wrangler bundler: `wrangler.config.ts` |
| --- | --- | --- |
| `alias` | `resolve.alias` | `alias` |
| `define` | `define` | `define` |
| `minify` | `build.minify` | `minify` |
| `upload_source_maps` | `build.sourcemap` in the Worker's Vite environment | `uploadSourceMaps` |
| `assets.directory` | `publicDir` | `assetsDirectory` |
| `build` | Run the command yourself before `cf build` | `build`, with camelCase keys |
| `dev` | `server` options | `dev`, with camelCase keys |
| `rules`, `tsconfig`, `no_bundle`, `find_additional_modules`, `base_dir`, `preserve_file_names` | Not used. Vite handles module resolution and bundling. | camelCase keys, such as `noBundle` and `baseDir` |

With the Wrangler bundler, `cf migrate` writes these settings to `wrangler.config.ts` for you and adds `types: { generate: false }`. With the Vite bundler, it lists the fields in a required item for you to move. `wrangler.config.ts` is experimental and can change.

## Notes

- Source: https://developers.cloudflare.com/cf/wrangler/reference/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- The two `cloudflare.config.ts` examples are taken from the MDX source at the pinned commit because the rendered page splits them into annotations.
- For transfers between Workers and the full list of states, refer to [Manage Durable Object lifecycle](https://developers.cloudflare.com/cf/projects/cloudflare-config/#manage-durable-object-lifecycle). For isolated Durable Objects in Previews, use [`ctx.exports` with `cf` configuration](https://developers.cloudflare.com/workers/previews/resources/#use-cf-configuration). A named `bindings.durableObject()` binding targets the deployed Worker.
- For every field and builder, refer to [Programmatic configuration](https://developers.cloudflare.com/cf/projects/cloudflare-config/) and the [Configuration explorer](https://developers.cloudflare.com/cf/projects/config-explorer/).
- For Wrangler configuration keys themselves, see the cloudflare-wrangler skill.

## Related

- [reference-commands.md](./reference-commands.md)
- [migrate.md](./migrate.md)
- [first-worker.md](../getting-started/first-worker.md)

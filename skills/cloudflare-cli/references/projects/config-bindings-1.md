---
source: https://developers.cloudflare.com/cf/projects/cloudflare-config/
---

# Declare bindings

## Signature / Usage

Each key under `worker.env` becomes a binding name in Worker code. The builder
method selects the binding's runtime type.

This configuration declares inline values, a D1 database, a Queue, and a
secret:

```ts
import { bindings, defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };
type Job = {
	id: string;
	operation: "index" | "delete";
};

export default defineConfig({
	worker: {
		name: "example-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
		env: {
			API_ORIGIN: bindings.text("https://api.example.com"),
			FEATURES: bindings.json({ search: true }),
			DATABASE: bindings.d1({ name: "application-db" }),
			JOBS: bindings.queue<Job>({ name: "application-jobs" }),
			API_KEY: bindings.secret(),
		},
	},
});
```

The generated `Env` type contains these runtime types:

| Binding      | Inferred runtime type       |
| ------------ | --------------------------- |
| `API_ORIGIN` | `"https://api.example.com"` |
| `FEATURES`   | `{ search: true }`          |
| `DATABASE`   | `D1Database`                |
| `JOBS`       | `Queue<Job>`                |
| `API_KEY`    | `string`                    |

Your Worker receives the inferred type through `env`:

`src/index.ts`:

```ts
export default {
	async fetch(_request, env) {
		await env.JOBS.send({
			id: "example-job",
			operation: "index",
		});

		const result = await env.DATABASE.prepare("SELECT 1").first();
		return Response.json({
			origin: env.API_ORIGIN,
			search: env.FEATURES.search,
			result,
		});
	},
} satisfies ExportedHandler<Env>;
```

The Cloudflare Vite plugin writes `.cloudflare/types/index.d.ts` during
development and builds. Outside the Vite workflow, `cf workers types` writes the
same file.

TypeScript wildcard patterns skip dot-prefixed directories, so include the
generated directory explicitly. The `.ts` extensions in the examples on this
page also need `allowImportingTsExtensions`:

```json title="tsconfig.json"
{
	"compilerOptions": {
		"allowImportingTsExtensions": true,
		"noEmit": true
	},
	"include": ["src", "cloudflare.config.ts", ".cloudflare/types"]
}
```

The builder API includes these methods:

| Area                 | Builder methods                                                                                                                                                            |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Inline values        | `text`, `json`, `secret`                                                                                                                                                   |
| Storage and data     | `d1`, `kv`, `r2`, `hyperdrive`, `analyticsEngineDataset`, `artifacts`, `pipeline`                                                                                          |
| AI and media         | `ai`, `aiSearch`, `aiSearchNamespace`, `agentMemory`, `browser`, `images`, `media`, `stream`, `vectorize`                                                                  |
| Messaging            | `queue`, `sendEmail`                                                                                                                                                       |
| Worker composition   | `assets`, `dispatchNamespace`, `durableObject`, `worker`, `workerLoader`, `workflow`                                                                                       |
| Network and security | `federatedCredential`, `mtlsCertificate`, `oidcToken`, `rateLimit`, `secretsStoreSecret`, `vpcNetwork`, `vpcService`                                                       |
| Platform metadata    | `flagship`, `logfwdr`, `versionMetadata`                                                                                                                                   |

Required options differ by binding. TypeScript completion shows the options
for each builder.

#### Type cross-Worker bindings

`bindings.worker()`, `bindings.durableObject()`, and `bindings.workflow()`
accept a Worker name or a Worker definition. Import a Worker definition to
validate its export names at compile time.

For example, an API Worker can export its definition:

`api/cloudflare.config.ts`:

```ts
import { defineConfig, defineWorker, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export const apiWorker = defineWorker({
	name: "api-worker",
	entrypoint,
	compatibilityDate: "<COMPATIBILITY_DATE>",
	exports: {
		Admin: exports.worker(),
		Counter: exports.durableObject({ storage: "sqlite" }),
	},
});

export default defineConfig({ worker: apiWorker });
```

A second Worker can import that definition:

`web/cloudflare.config.ts`:

```ts
import { bindings, defineConfig } from "cf/config";
import { apiWorker } from "../api/cloudflare.config.ts";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "web-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
		env: {
			API: bindings.worker({
				worker: apiWorker,
				exportName: "Admin",
			}),
			COUNTERS: bindings.durableObject({
				worker: apiWorker,
				exportName: "Counter",
			}),
		},
	},
});
```

Import the other configuration file with its `.ts` extension. Node.js loads
`cloudflare.config.ts` with its own module resolution, which does not add
extensions. An import without the extension fails with a `Cannot find module`
error (`ERR_MODULE_NOT_FOUND`). Because API commands also load the nearest
configuration file, the error breaks ordinary API commands in that directory
too.

TypeScript rejects unknown export names. It also infers the `API` Remote
Procedure Call (RPC) methods and the Durable Object stub type from the imported
entrypoint.

Use a Worker name when the target definition cannot be imported. TypeScript can
validate the binding shape, but it cannot validate the remote export name.

## Notes

- Source: https://developers.cloudflare.com/cf/projects/cloudflare-config/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- Text and code come from the MDX partial `src/content/partials/workers/cloudflare-config.mdx` at the pinned commit. The annotations of the rendered page are omitted.
- Only the TypeScript version of the Worker example is listed. The JavaScript version is omitted.
- The builder method table of the guide does not list `analyticsSql`, `realtimeKit`, `otlp`, or `k2`, which the configuration explorer includes. See [config-bindings-2.md](./config-bindings-2.md).

## Related

- [Binding builder reference](./config-bindings-2.md)
- [Declare exports](./config-exports-1.md)
- [cloudflare.config.ts overview](./config-overview.md)

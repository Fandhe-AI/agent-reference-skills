---
source: https://developers.cloudflare.com/cf/projects/cloudflare-config/
---

# Durable Object lifecycle and Containers

## Signature / Usage

### Manage Durable Object lifecycle

The `exports` map replaces an ordered Durable Object migration history. Keep
live classes in the map. Add temporary tombstones when a class is deleted,
renamed, or transferred.

The key of each entry is the Durable Object class name. The `state` field
selects the valid lifecycle options:

| State                | Purpose                                                                    |
| -------------------- | -------------------------------------------------------------------------- |
| `created` or omitted | Declares a live class with `sqlite` or `legacy-kv` storage                 |
| `deleted`            | Retires a namespace after its class is removed                             |
| `renamed`            | Renames the key to the live class named by `renamedTo`                     |
| `expecting-transfer` | Prepares the destination Worker to receive a namespace from `transferFrom` |
| `transferred`        | Transfers ownership to the same-account Worker named by `transferredTo`    |

Use `sqlite` for new classes. A live or incoming class that uses `sqlite` can
attach a Container definition. You cannot attach a Container to a
`legacy-kv` class or a tombstone.

#### Distinguish exports from bindings

Exports and bindings serve different purposes:

| Configuration         | Purpose                                                               |
| --------------------- | --------------------------------------------------------------------- |
| `exports.Counter`     | Declares the class and manages its namespace lifecycle                |
| `env.COUNTERS`        | Injects a namespace binding under `env.COUNTERS`                      |
| `ctx.exports.Counter` | Accesses a class exported by the same Worker without an `env` binding |

Live Durable Object exports become typed properties on `ctx.exports`. A Worker
does not need an `env` binding to call its own class.

```ts
import { defineConfig, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "counter-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
		compatibilityFlags: ["enable_ctx_exports"],
		exports: {
			Counter: exports.durableObject({ storage: "sqlite" }),
		},
	},
});
```

`src/index.ts`:

```ts
import { DurableObject } from "cloudflare:workers";

export class Counter extends DurableObject {
	getValue() {
		return this.ctx.storage.get<number>("value");
	}
}

export default {
	async fetch(_request, _env, ctx) {
		const id = ctx.exports.Counter.idFromName("global");
		const stub = ctx.exports.Counter.get(id);
		return Response.json({ value: await stub.getValue() });
	},
} satisfies ExportedHandler<Env>;
```

The generated types include live and incoming Durable Object exports.
Tombstones do not appear on `ctx.exports`.

#### Rename or delete a class

A rename keeps the old name as a tombstone. The destination name must appear as
a live entry in the same map. Remove the old class from the Worker code.

```ts
import { defineConfig, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "counter-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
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

Before you delete a namespace, remove every binding to that class. The uploaded
Worker must not export a class marked as `deleted`.

Deployment responses identify stale tombstones that are safe to remove. Keep
each tombstone until it appears in that response, then remove it from the map.
You do not need to retain the complete migration history.

#### Transfer a class between Workers

A namespace transfer uses two deployments. Both Workers must use the same
Cloudflare account.

First, deploy the destination Worker with an incoming live entry:

`destination/cloudflare.config.ts`:

```ts
import { defineConfig, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "destination-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
		exports: {
			Counter: exports.durableObject({
				state: "expecting-transfer",
				storage: "sqlite",
				transferFrom: "source-worker",
			}),
		},
	},
});
```

Then deploy the source Worker with a transfer tombstone:

`source/cloudflare.config.ts`:

```ts
import { defineConfig, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "source-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
		exports: {
			Counter: exports.durableObject({
				state: "transferred",
				transferredTo: "destination-worker",
			}),
		},
	},
});
```

Lifecycle changes take effect when a version is deployed, not when it is
uploaded. Deploy an export-changing version to 100% of traffic before you split
traffic with other versions. The platform rejects split deployments whose
versions disagree about `exports`.

### Attach a Container

Define a Container once. Reference it from a Durable Object export and add it to
the top-level `containers` array.

```ts
import { bindings, defineConfig, defineContainer, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };
const imageProcessor = defineContainer({
	name: "image-processor",
	image: { dockerfile: "./Dockerfile" },
	instanceType: "lite",
	maxInstances: 1,
});

export default defineConfig({
	worker: {
		name: "image-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
		exports: {
			ImageProcessor: exports.durableObject({
				storage: "sqlite",
				container: imageProcessor,
			}),
		},
		env: {
			IMAGE_PROCESSOR: bindings.durableObject({
				worker: "image-worker",
				exportName: "ImageProcessor",
			}),
		},
	},
	containers: [imageProcessor],
});
```

Container names must be unique. Each Container can be linked to only one
Durable Object export.

`cf deploy` applies supported Container application changes.
`cf workers versions create` prepares images for Durable Object-managed
Containers, but it does not apply Container applications.

## Notes

- Source: https://developers.cloudflare.com/cf/projects/cloudflare-config/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- Text and code come from the MDX partial `src/content/partials/workers/cloudflare-config.mdx` at the pinned commit. The annotations of the rendered page are omitted.
- Only the TypeScript version of the Worker example is listed. The JavaScript version is omitted.
- A `deleted` entry retires the namespace of the class. The type description states that the namespace and its data are permanently deleted. Remove every binding to the class first, as described above.

## Related

- [Declare exports](./config-exports-1.md)
- [Export types](./config-explorer.md#exports)
- [Develop, build, and deploy](./projects.md)

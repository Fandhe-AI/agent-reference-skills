---
source: https://developers.cloudflare.com/containers/configuration/wrangler/
---

# Configure Containers

Define Containers in `cloudflare.config.ts` or the Wrangler configuration file. With Wrangler, a Container application needs a `containers` entry, a Durable Object binding, and a Durable Object class export. With `cloudflare.config.ts` (`cf` CLI), it needs a `defineContainer()` definition, a Durable Object class export that references it, and the Container in the top-level `containers` array. The cloudflare-wrangler skill owns the full `containers` key table; this page covers the Containers-docs view.

## Signature / Usage

In `cloudflare.config.ts`:

```ts
import { defineConfig, defineContainer, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

const myContainer = defineContainer({
	name: "my-container",
	image: { dockerfile: "./Dockerfile" },
	maxInstances: 10,
});

export default defineConfig({
	worker: {
		name: "my-container-worker",
		entrypoint,
		compatibilityDate: "$today",
		exports: {
			MyContainer: exports.durableObject({
				storage: "sqlite",
				container: myContainer,
			}),
		},
	},
	containers: [myContainer],
});
```

In Wrangler configuration:

```jsonc
{
	"$schema": "./node_modules/wrangler/config-schema.json",
	"name": "my-container-worker",
	"main": "src/index.ts",
	"upload_source_maps": true,
	// Set this to today's date
	"compatibility_date": "2026-11-03",
	"containers": [
		{
			"class_name": "MyContainer",
			"image": "./Dockerfile",
			"max_instances": 10,
		},
	],
	"durable_objects": {
		"bindings": [
			{
				"name": "MY_CONTAINER",
				"class_name": "MyContainer",
			},
		],
	},
	"exports": {
		"MyContainer": {
			"type": "durable-object",
			"storage": "sqlite",
		},
	},
}
```

```toml
"$schema" = "./node_modules/wrangler/config-schema.json"
name = "my-container-worker"
main = "src/index.ts"
upload_source_maps = true
# Set this to today's date
compatibility_date = "2026-11-03"

[[containers]]
class_name = "MyContainer"
image = "./Dockerfile"
max_instances = 10

[[durable_objects.bindings]]
name = "MY_CONTAINER"
class_name = "MyContainer"

[exports.MyContainer]
type = "durable-object"
storage = "sqlite"
```

## Options / Props

The three sections:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| containers | array | — | Defines the container image and associates it with a Durable Object class through `class_name`. |
| durable_objects.bindings | array | — | Makes the Durable Object namespace available to Worker code (here `env.MY_CONTAINER`). |
| exports | object | — | Declares the Durable Object class and provisions SQLite storage. |

The `containers` entry can also set instance type, maximum running instances, image build, placement constraints, rollouts, and SSH access. Keys the sibling pages in this category document:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| scheduling_policy | string | `"default"` | `"default"` or `"durable_object"`; see scheduling-policy.md. |
| image | string | — | Dockerfile path or image reference. See image-management.md. |
| instance_type | string \| object | `"lite"` | Predefined name or custom `{ vcpu, memory_mib, disk_mb }`. See limits.md. |
| max_instances | number | — | Maximum concurrent instances, enforced in production only. |
| constraints | object | — | `regions` and `jurisdiction`; see placement.md. |
| rollout_active_grace_period, rollout_step_percentage | number, number \| number[] | — | See rollouts.md. |
| ssh, authorized_keys | object, object[] | — | See ssh.md. |

## Notes

- `cloudflare.config.ts`: `defineContainer()` defines the Container application (unique `name`, image configuration); `worker.exports` declares the Durable Object class with SQLite storage and attaches the Container via `container: myContainer` (access the namespace through `ctx.exports.MyContainer` without a separate `worker.env` binding); `containers` includes the definition so `cf deploy` manages it. The key under `worker.exports` must match the exported Durable Object class. `defineContainer()` can also configure the scheduling policy (`"durable-object"`, `"default"`, or `"regional"`), named `images`, `instanceType`, `maxInstances`, `constraints`, `rollout`, `observability`, `ssh`, and `authorizedKeys`.
- `class_name` in `containers` and in `durable_objects.bindings`, and the key in `exports`, must match the exported Durable Object class in your Worker.
- Existing applications using the legacy `migrations` array can keep it. Do not configure `exports` and `migrations` together.
- The cloudflare-wrangler skill (`wrangler.jsonc` keys for containers) is the authoritative key table, including defaults not repeated here (for example the `max_instances` default and the allowed values of `rollout_step_percentage`); where this page and that skill differ, defer to that skill.
- The placement page lists jurisdictions `eu`, `us`, and `fedramp`; the Wrangler key reference lists `eu` and `fedramp`. The wrangler 4.176.0 release notes also list `us` for `constraints.jurisdiction` (https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.176.0), while the key reference is unchanged. Check the cloudflare-wrangler skill before relying on `us`.
- Source: https://developers.cloudflare.com/containers/configuration/wrangler/ (cloudflare-docs production `9849621`, fetched 2026-12-10).

## Related

- [Overview](./overview.md)
- [Scheduling policy](./scheduling-policy.md)
- [Rollouts](./rollouts.md)
- [Placement](./placement.md)
- [Image management](./image-management.md)

---
source: https://developers.cloudflare.com/containers/configuration/rollouts/
---

# Rollouts

A rollout applies a target container application configuration (image, instance type, limits, placement, other settings) after you deploy a Worker that uses Containers. Applies only to the `default` scheduling policy.

## Signature / Usage

Immediate rollout for one deploy (`npx wrangler deploy` form; yarn and pnpm equivalents work too):

```
npx wrangler deploy --containers-rollout=immediate
```

With the Cloudflare CLI:

```
cf deploy --containers-rollout=immediate
```

An active grace period of 300 seconds (five minutes) and steps `[10, 100]`, in `cloudflare.config.ts`:

```ts
import { defineConfig, defineContainer, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

const myContainer = defineContainer({
	name: "my-container",
	image: { dockerfile: "./Dockerfile" },
	maxInstances: 10,
	rollout: {
		activeGracePeriod: 300,
		stepPercentage: [10, 100],
	},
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

The same configuration in Wrangler configuration:

```jsonc
{
	"containers": [
		{
			"max_instances": 10,
			"class_name": "MyContainer",
			"image": "./Dockerfile",
			"rollout_active_grace_period": 300,
			"rollout_step_percentage": [10, 100],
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

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `maxInstances` (`max_instances` in Wrangler) | number | `20` | Maximum concurrent instances. |
| `rollout.stepPercentage` (`rollout_step_percentage` in Wrangler) | number \| number[] | `[10, 100]` when the instance limit is at least 2; otherwise one `100` step | Rollout steps. |
| `rollout.activeGracePeriod` (`rollout_active_grace_period` in Wrangler) | number (seconds) | `0` | Minimum time an instance must already have been connected to its Durable Object before a rollout may replace it. Applies in every mode, including immediate. |
| `--containers-rollout` (flag) | `immediate` \| `none` | omitted (gradual) | `immediate` targets 100% in one step; `none` deploys Worker code only. |

## Notes

- `cf deploy` or `wrangler deploy` builds the image if the container configuration specifies a Dockerfile, uploads and activates the new Worker version, pushes the built image if needed, then starts the rollout. The Worker is active before the image push and rollout begin; the steps are not transactional, so the Worker can stay active if either fails. Success means the rollout started, not that every instance was replaced. The first deploy creates the application directly; a deploy with no effective container change starts no rollout. `--containers-rollout` applies to `wrangler deploy` and `cf deploy` only, not `wrangler versions upload` or `cf workers versions create`.
- While an image change rolls out, new Worker code can still reach instances on the previous image; prefer compatible changes, or use `immediate` to shorten the time old and new instances serve traffic together (not zero); keep the new Worker compatible with both image versions during the rollout.
- Gradual (default): first step targets about 10% (raised so it is at least one instance at the configured maximum instance count), then 100%. Replacement of each instance: skip while inside the grace period; send `SIGTERM`; up to 15 minutes to exit; `SIGKILL` if still running; a new instance starts with the target image. The fleet is not restarted at once.
- Startup often takes seconds; a request needing the new instance may wait or fail on a shorter client or Worker timeout.
- `none` leaves images and running instances unchanged. Wrangler also skips building Dockerfile images with this flag; `cf deploy` still builds the project and needs Docker when the project uses a Dockerfile.
- Rollouts do not change Durable Object storage. Disk is ephemeral.
- Field names and values: `cloudflare.config.ts` (`defineContainer()`, `rollout.stepPercentage`, `rollout.activeGracePeriod`) and the Wrangler key names are both shown above; the cloudflare-wrangler skill owns the Wrangler key table.
- Source: https://developers.cloudflare.com/containers/configuration/rollouts/ (cloudflare-docs production `9849621`, fetched 2026-12-10).

## Related

- [Architecture and lifecycle](./architecture.md)
- [Deploy](./deploy.md)
- [Image management](./image-management.md)
- [Scheduling policy](./scheduling-policy.md)

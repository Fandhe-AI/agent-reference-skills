---
source: https://developers.cloudflare.com/containers/examples/cron/
---

# Cron container

Run a short container task every two minutes from a Cron Trigger; the task prints its scheduled time and exits.

## Signature / Usage

`cloudflare.config.ts` (Cloudflare CLI):

Adapted (not in the official docs): `worker.env` adds `bindings.durableObject(...)` for `env.CRON_CONTAINER`, which the Worker handler reads; the official config declares only `worker.exports`. `entrypoint` imports `./src/index.js`, the file this page creates (the official config says `src/index.ts`).

```ts
import { bindings, defineConfig, defineContainer, exports, triggers } from "cf/config";
import * as entrypoint from "./src/index.js" with { type: "cf-worker" };

const cronContainer = defineContainer({
	name: "cron-container",
	schedulingPolicy: "durable-object",
	images: {
		base: {
			dockerfile: "./Dockerfile",
		},
	},
});

export default defineConfig({
	worker: {
		name: "cron-container",
		entrypoint,
		compatibilityDate: "$today",
		observability: { enabled: true },
		triggers: [triggers.scheduled({ schedule: "*/2 * * * *" })],
		exports: {
			CronContainer: exports.durableObject({
				storage: "sqlite",
				container: cronContainer,
			}),
		},
		env: {
			CRON_CONTAINER: bindings.durableObject({
				worker: "cron-container",
				exportName: "CronContainer",
			}),
		},
	},
	containers: [cronContainer],
});
```

`wrangler.jsonc`:

Adapted (not in the official docs): `main` points to `src/index.js`, the JavaScript file this page creates (the official config says `src/index.ts`). See Notes.

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "cron-container",
  "main": "src/index.js",
  "upload_source_maps": true,
  // Set this to today's date
  "compatibility_date": "2026-11-03",
  "observability": {
    "enabled": true
  },
  "triggers": {
    "crons": [
      "*/2 * * * *"
    ]
  },
  "containers": [
    {
      "class_name": "CronContainer",
      "scheduling_policy": "durable_object",
      "images": {
        "base": {
          "dockerfile": "./Dockerfile"
        }
      }
    }
  ],
  "durable_objects": {
    "bindings": [
      {
        "name": "CRON_CONTAINER",
        "class_name": "CronContainer"
      }
    ]
  },
  "exports": {
    "CronContainer": {
      "type": "durable-object",
      "storage": "sqlite"
    }
  }
}
```

`src/index.js`:

```js
import { DurableObject } from "cloudflare:workers";

export class CronContainer extends DurableObject {
	currentRun;

	run(startTime) {
		this.currentRun ??= this.runOnce(startTime).finally(() => {
			this.currentRun = undefined;
		});
		return this.currentRun;
	}

	async runOnce(startTime) {
		const container = this.ctx.container;
		if (!container.running) {
			container.start({
				image: container.images.base,
				instance: "lite",
				enableInternet: false,
				env: { MESSAGE: `Scheduled time: ${startTime}` },
			});
		}
		await container.monitor();
	}
}

export default {
	fetch() {
		return new Response("This Worker runs a scheduled Container task.");
	},
	async scheduled(controller, env) {
		await env.CRON_CONTAINER.getByName("cron").run(
			new Date(controller.scheduledTime).toISOString(),
		);
	},
};
```

`Dockerfile` (the task):

```dockerfile
FROM alpine:3.20
CMD ["sh", "-c", "printf '%s\\n' \"$MESSAGE\""]
```

Test locally with Wrangler 4.136.0 or later and a Docker-compatible engine:

```sh
npx wrangler dev --test-scheduled
```

In another terminal, trigger the scheduled handler:

```sh
curl 'http://localhost:8787/__scheduled?cron=*/2+*+*+*+*'
```

## Notes

- Adapted from the official docs: the page's `cloudflare.config.ts` declared the Durable Object classes only under `worker.exports`, but the Worker handler reads them from `env`; `worker.env` now carries matching `bindings.durableObject({ worker, exportName })` entries (same shape as `samples/bidirectional-grpc.md`).
- Corrected from the official docs: the Wrangler config sets `"main": "src/index.ts"` while the Worker code is given as `src/index.js`; `main` is aligned to `src/index.js` so the entry point exists.
- All triggers use the same Durable Object. If a run is still active, another trigger waits for it instead of starting a second task. Overlapping runs are not queued and exactly-once execution is not guaranteed; make tasks idempotent when they modify external data.
- `monitor()` reports completion or failure, not HTTP readiness. Keep the task short enough to finish within the Cron Trigger execution limits.
- Check the container logs for the scheduled time. After deployment, Cron Triggers invoke the handler automatically.
- Local test with the Cloudflare CLI: start a Docker-compatible engine, create a project with `cf init`, replace `cloudflare.config.ts`, replace the generated `src/index.ts` with `src/index.js` (delete `src/index.ts`; `cloudflare.config.ts` imports `./src/index.js`), add the `Dockerfile`, run `cf dev`, and in another terminal trigger the scheduled handler: `curl 'http://localhost:5173/cdn-cgi/local/scheduled?cron=*/2+*+*+*+*'`.

## Related

- [Monitor container lifecycle](./status-hooks.md)
- [Durable Object Container API](../references/containers/durable-object-container.md)
- [Local development](../references/containers/local-dev.md)

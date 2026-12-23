---
source: https://developers.cloudflare.com/cf/projects/cloudflare-config/
---

# Declare triggers

## Signature / Usage

Each `triggers` method returns a typed event declaration. Add these values to
the `worker.triggers` array.

```ts
import { defineConfig, triggers } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "example-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
		triggers: [
			triggers.fetch({
				pattern: "api.example.com/*",
				zone: "example.com",
			}),
			triggers.queue({
				name: "application-jobs",
				maxBatchSize: 10,
				maxRetries: 3,
			}),
			triggers.scheduled({ schedule: "0 * * * *" }),
			triggers.email({ addresses: ["support@example.com"] }),
			triggers.connect({ protocol: "tcp", port: 5432 }),
		],
	},
});
```

The builder provides these trigger methods:

| Method      | Event                                          |
| ----------- | ---------------------------------------------- |
| `fetch`     | A route receives HTTP traffic                  |
| `queue`     | A queue delivers messages                      |
| `scheduled` | A cron schedule runs                           |
| `email`     | Email Routing receives matching email          |
| `connect`   | TCP or UDP traffic reaches the configured port |

Set `protocol` to `"tcp"` or `"udp"` in `triggers.connect()`. UDP triggers also
accept `idleTimeoutMs` and `maxPendingBytes`.

Triggers control which events invoke a Worker. They do not create `env`
bindings. TypeScript checks the options for each trigger, while Workers runtime
types provide the handler signatures.

## Notes

- Source: https://developers.cloudflare.com/cf/projects/cloudflare-config/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- Text and code come from the MDX partial `src/content/partials/workers/cloudflare-config.mdx` at the pinned commit. The annotations of the rendered page are omitted.

## Related

- [Trigger types](./config-explorer.md#triggers)
- [Deploy triggers](./projects.md#deploy-triggers)
- [Configure the Worker](./config-worker.md)

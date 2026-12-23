---
source: https://developers.cloudflare.com/cf/projects/cloudflare-config/
---

# Declare exports

## Signature / Usage

The `worker.exports` map describes how the platform manages module exports.
Each key must match the `default` export or a named class exported by the
entrypoint.

Use `exports.worker()` to configure a `WorkerEntrypoint`. It accepts an
optional per-entrypoint cache setting. Use `exports.durableObject()` to declare
a Durable Object class and its lifecycle state. Use `exports.workflow()` to
declare a class that extends `WorkflowEntrypoint`.

```ts
import { defineConfig, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "example-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
		exports: {
			default: exports.worker({ cache: { enabled: false } }),
			Admin: exports.worker({ cache: { enabled: true } }),
			Counter: exports.durableObject({ storage: "sqlite" }),
			OrderWorkflow: exports.workflow({
				name: "order-workflow",
				limits: { steps: 100 },
				concurrency: { limit: 10 },
				defaultRetention: {
					successRetention: "3 days",
					errorRetention: "7 days",
				},
			}),
		},
	},
});
```

The builders describe exported code. They do not create JavaScript exports. The
entrypoint must still export `Admin`, `Counter`, and `OrderWorkflow`.

`exports.workflow()` requires a `name`, which must be unique within the account.
It also accepts `limits.steps`, `concurrency.limit` to cap how many instances
of the Workflow run at the same time (refer to
[Concurrency limits](https://developers.cloudflare.com/workflows/build/concurrency-limits/#per-workflow-concurrency-limits)),
`schedules` for cron schedules that start instances, `defaultRetention`, and
`jurisdiction`.
Retention values accept milliseconds or a duration string, such as `"3 days"`.
`jurisdiction` restricts where the instances of the Workflow run and store data,
and cannot be changed after the Workflow is created. Refer to
[Data location](https://developers.cloudflare.com/workflows/reference/data-location/).

To bind to a Workflow, from the same Worker or another one, use
`bindings.workflow()`. It requires the Workflow's `name`, the `worker` that
defines it (a Worker name or a Worker definition), and the `exportName` of its
class, such as
`bindings.workflow({ name: "order-workflow", worker: "example-worker", exportName: "OrderWorkflow" })`.

## Notes

- Source: https://developers.cloudflare.com/cf/projects/cloudflare-config/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- Text and code come from the MDX partial `src/content/partials/workers/cloudflare-config.mdx` at the pinned commit. The annotations of the rendered page are omitted.

## Related

- [Durable Object lifecycle and Containers](./config-exports-2.md)
- [Export types](./config-explorer.md#exports)
- [Declare bindings](./config-bindings-1.md)

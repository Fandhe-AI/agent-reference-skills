---
source: https://developers.cloudflare.com/agents/platform/limits/
---

# Limits

Concurrency, storage, and compute-time limits for Cloudflare Agents; many are inherited from Workers and Durable Objects.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/agents/runtime/lifecycle/job-queue/ (job duration interacts with these limits: split long work with a heartbeat):

```ts
import { DurableObject } from "cloudflare:workers";
import {
	Lifecycle,
	type LifecycleJobContext,
	type LifecycleJobOutcome,
} from "agents/lifecycle";

const HEARTBEAT_MS = 30_000;

export class ImportAgent extends DurableObject<Env> {
	readonly lifecycle = Lifecycle.install(this);
	#running: Promise<void> | undefined;

	async startImport(): Promise<void> {
		await this.lifecycle.start();
		await this.ctx.storage.put("import:pending", true);
		await this.lifecycle.jobs.push({
			id: "import",
			fn: "import",
			time: Date.now(),
			recoveryLoop: true,
		});
	}

	async onJob({ job }: LifecycleJobContext): Promise<LifecycleJobOutcome> {
		if (job.fn !== "import") return;
		if (!(await this.ctx.storage.get("import:pending"))) return;

		// Start the loop if this wake has none, for example after an eviction.
		this.#running ??= this.#runImport().finally(() => {
			this.#running = undefined;
		});
		this.lifecycle.trackAlarmWork(this.#running);
		return { rescheduleAt: Date.now() + HEARTBEAT_MS };
	}

	async #runImport(): Promise<void> {
		// Resume from the last checkpoint in storage, then clear the flag.
		await this.ctx.storage.delete("import:pending");
	}
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Max concurrent (running) Agents per account | limit | — | Tens of millions+ (each Agent is a unique Durable Object). |
| Max definitions per account | limit | — | ~250,000+ (up to 500 scripts per account; each script can define multiple Agents; a deployed script can be up to 64 MiB (uncompressed) on both the Workers Free and Paid plans; see Worker size limits: https://developers.cloudflare.com/workers/platform/limits/#worker-size). |
| Max state stored per unique Agent | limit | — | 10 GB on Workers Paid (refer to Durable Objects limits). |
| Max size of one SQLite row or stored value | limit | — | 8 MB. |
| Max compute time per Agent | limit | — | 30 seconds, refreshed per HTTP request, scheduled task, or incoming WebSocket message. |
| Wall-clock duration per step | limit | — | Unlimited (for example, waiting on a database call or an LLM response). |

## Notes

- Compute (CPU) time is limited to 30 seconds per Agent but is refreshed when the Agent receives a new HTTP request, runs a scheduled task, or receives a WebSocket message.
- To request a higher limit, open Limits in the Cloudflare dashboard (https://dash.cloudflare.com/?to=/:account/limits-usage, or **Settings** > **Limits** under **Manage account**), select **Request increase**, then choose the product and limit. If the product is listed but the limit is missing, select **Other** and describe the limit. If Cloudflare can increase the limit, they contact you with next steps.
- For a higher limit on an Agent, select **Workers** or **Durable Objects** according to which product sets the limit.
- Workers and Durable Object limits themselves: cloudflare-workers and cloudflare-stateful.
- Changed since the 2026-11-14 pin: the per-Agent state limit was 1 GB and is now 10 GB on Workers Paid; the 8 MB single-row limit is new.
- Source: https://developers.cloudflare.com/agents/platform/limits/ (cloudflare-docs commit 548ef49a0, retrieved 2026-12-23)

## Related

- [What are agents?](./what-are-agents.md)
- [Jobs and alarms](../runtime/job-queue.md)

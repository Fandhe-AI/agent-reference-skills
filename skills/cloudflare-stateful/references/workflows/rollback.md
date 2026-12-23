---
source: https://developers.cloudflare.com/workflows/build/workers-api/, https://developers.cloudflare.com/workflows/build/sleeping-and-retrying/
---

# Rollback handlers

Attach a rollback handler to `step.do()` for saga-style compensation; handlers run in reverse step-start order when the Workflow later fails.

## Signature / Usage

```ts
type WorkflowRollbackContext<T = unknown> = {
	ctx: WorkflowStepContext;
	error: Error;
	output: T | undefined;
};

type WorkflowRollbackHandler<T = unknown> = (
	ctx: WorkflowRollbackContext<T>,
) => Promise<void>;

type WorkflowStepRollbackConfig = Pick<
	WorkflowStepConfig,
	"retries" | "timeout"
>;

type WorkflowStepRollbackOptions<T = unknown> = {
	rollback: WorkflowRollbackHandler<T>;
	rollbackConfig?: WorkflowStepRollbackConfig;
};
```

```ts
import {
	WorkflowEntrypoint,
	type WorkflowEvent,
	type WorkflowStep,
} from "cloudflare:workers";
import { NonRetryableError } from "cloudflare:workflows";

export class OrderWorkflow extends WorkflowEntrypoint<Env> {
	async run(_event: WorkflowEvent<unknown>, step: WorkflowStep) {
		await step.do(
			"reserve inventory",
			async () => {
				const reservation = await reserveInventory();
				return { reservationId: reservation.id };
			},
			{
				rollback: async ({ output }) => {
					if (output === undefined) return;
					const { reservationId } = output as { reservationId: string };
					await releaseInventory(reservationId);
				},
				rollbackConfig: {
					retries: { limit: 3, delay: "10 seconds", backoff: "linear" },
					timeout: "2 minutes",
				},
			},
		);

		await step.do("charge card", async () => {
			throw new NonRetryableError("payment processor rejected the charge");
		});
	}
}
```

## Options / Props

`WorkflowStepRollbackOptions`:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| rollback | `WorkflowRollbackHandler<T>` | — | Compensating action for the step (see Notes) |
| rollbackConfig | `WorkflowStepRollbackConfig` | — | Retry and timeout settings applied to the rollback handler itself |

Rollback handler input (`WorkflowRollbackContext`):

| Name | Type | Default | Description |
|------|------|---------|-------------|
| ctx | `WorkflowStepContext` | — | The original step context |
| error | `Error` | — | Error that caused the Workflow to fail |
| output | `T \| undefined` | — | Value returned by the forward step, `undefined` if the step failed or had not finished when rollback started |

## Notes

- `reserveInventory` and `releaseInventory` are placeholders for your own functions.
- Pass the options object as the final argument to `step.do()`.
- Rollback includes every step that started and registered a handler, not only steps that completed. A step that failed has no output, so its handler receives `output` set to `undefined`. The Workers API page still describes `rollback` as the compensating action for a successful step.
- Workflows runs rollback handlers one at a time. If a handler throws a `NonRetryableError` or runs out of retries, rollback stops; do not rely on the remaining handlers running. `rollback.outcome` on the instance status is then `failed`. In local development, `status()` does not return the `rollback` field.
- To keep one failing handler from blocking the others, catch errors inside the handler. A handler that returns is treated as successful: it is not retried, the next one runs, and `rollback.outcome` does not report the error. Record the error yourself if you need to act on it later.
- Rollback also includes a step that had started but had not finished when the Workflow failed. For example, if one step in a `Promise.all()` fails and you do not catch the error, the Workflow fails while the other steps may still be running; an unfinished step's handler receives `output` set to `undefined`. If the step may have already changed something outside the Workflow, write the handler so that it can find and undo that change without `output`, for example with an identifier that exists before the step runs (such as one from the event payload).
- Rollback handlers can be retried (see `rollbackConfig`), so make them idempotent.
- Throw `NonRetryableError` from a rollback handler to stop retrying it immediately.
- `instance.terminate({ rollback: true })` (or `wrangler workflows instances terminate ... --rollback`) runs registered rollback handlers before the `terminated` state; steps without handlers are skipped. `instance.delete()` and `deleteBatch()` do not run rollback handlers.
- While rollback is running the Workers API still reports `status: "running"`; after the terminal state inspect `rollback` on `InstanceStatus` (see [workflow-instance.md](./workflow-instance.md)).
- Step count for billing does not include rollback handlers or retries.
- Source: https://developers.cloudflare.com/workflows/build/sleeping-and-retrying/index.md (cloudflare-docs production 71961e3c3, fetched 2026-12-24)
- Source: https://developers.cloudflare.com/workflows/build/workers-api/index.md (cloudflare-docs production 71961e3c3, fetched 2026-12-24)

## Related

- [sleeping-and-retrying.md](./sleeping-and-retrying.md)
- [workflow-instance.md](./workflow-instance.md)
- [subscribe-instance-events.md](./subscribe-instance-events.md)

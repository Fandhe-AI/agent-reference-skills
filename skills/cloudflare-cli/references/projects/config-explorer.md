---
source: https://developers.cloudflare.com/cf/projects/config-explorer/
---

# Configuration types

## Signature / Usage

The configuration explorer describes five categories. `defineConfig`, triggers, and exports are listed here. Worker fields are in [config-worker.md](./config-worker.md), and binding builders are in [config-bindings-2.md](./config-bindings-2.md).

Snippet taken from https://developers.cloudflare.com/cf/projects/cloudflare-config/

```ts
import { bindings, defineConfig, triggers } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig(({ mode }) => {
	const isStaging = mode === "staging";
	return {
		accountId: "<ACCOUNT_ID>",
		complianceRegion: "public",
		worker: {
			name: isStaging ? "example-staging" : "example-worker",
			entrypoint,
			compatibilityDate: "<COMPATIBILITY_DATE>",
			env: {
				MESSAGE: bindings.text(isStaging ? "staging" : "production"),
			},
			triggers: [triggers.scheduled({ schedule: "0 * * * *" })],
		},
	};
});
```

## Options / Props

### defineConfig

`isPreview` and `mode` are the context values passed to function-form configuration.

| Field | Kind | Signature | Description |
| --- | --- | --- | --- |
| `isPreview` | Context value | `isPreview: boolean` | Whether the config is evaluated for a [Preview](https://developers.cloudflare.com/workers/previews/). |
| `mode` | Context value | `mode: string \| undefined` | The [mode](./config-overview.md#select-a-mode) that the config is evaluated in, such as `"staging"`, set with the `--mode` flag. Without the flag, Vite defaults to `"development"` when developing and `"production"` when building, the Vitest integration defaults to `"test"`, and other tools leave it `undefined`. |
| `accountId` | Optional | `accountId?: string` | The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ. |
| `complianceRegion` | Optional | `complianceRegion?: "public" \| "fedramp-high"` | The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence. Default: `"public"` |
| `worker` | Optional | `worker?: ConfigInput<WorkerConfig>` | The project's Worker. |
| `containers` | Optional | `containers?: ConfigInput<ContainerConfig>[]` | The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`. |

### Triggers

| Builder | Signature | Description |
| --- | --- | --- |
| `fetch` | `fetch(options: FetchTriggerOptions): FetchTrigger` | A trigger that invokes the Worker's `fetch()` handler for requests that match a [route](https://developers.cloudflare.com/workers/configuration/routing/routes/). |
| `queue` | `queue(options: QueueConsumerTriggerOptions): QueueConsumerTrigger` | A trigger that invokes the Worker's `queue()` handler when messages arrive on a [queue](https://developers.cloudflare.com/queues/). |
| `scheduled` | `scheduled(options: ScheduledTriggerOptions): ScheduledTrigger` | A trigger that invokes the Worker's `scheduled()` handler on a [cron schedule](https://developers.cloudflare.com/workers/configuration/cron-triggers/). |
| `email` | `email(options: EmailTriggerOptions): EmailTrigger` | A trigger that invokes the Worker's `email()` handler for email that [Email Routing](https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/) receives at the given addresses. |
| `connect` | `connect(options: ConnectTriggerOptions): ConnectTrigger` | A trigger that invokes the Worker's [`connect()` handler](https://developers.cloudflare.com/workers/runtime-apis/handlers/connect/) for TCP or UDP connections on a port. |

| Builder | Option | Description |
| --- | --- | --- |
| `fetch` | `pattern: string` (required) | The [route](https://developers.cloudflare.com/workers/configuration/routing/routes/) pattern, such as `"example.com/*"`. |
| `fetch` | `zone: string` (optional) | The name or ID of the zone that the pattern belongs to. Required when the pattern is ambiguous. |
| `queue` | `name: string` (required) | The name of the queue to consume. |
| `queue` | `deadLetterQueue: string` (optional) | The name of the [dead letter queue](https://developers.cloudflare.com/queues/configuration/dead-letter-queues/) for messages that fail to be consumed. |
| `queue` | `maxBatchSize: number` (optional) | The maximum number of messages per batch. |
| `queue` | `maxBatchTimeout: number` (optional) | The maximum number of seconds to wait to fill a batch with messages. |
| `queue` | `maxConcurrency: number` (optional) | The maximum number of concurrent consumer invocations. If unset, the consumer scales to keep up with the message backlog. Refer to [Consumer concurrency](https://developers.cloudflare.com/queues/configuration/consumer-concurrency/). |
| `queue` | `maxRetries: number` (optional) | The maximum number of retries for each message. |
| `queue` | `retryDelay: number` (optional) | The number of seconds to wait before retrying a message. |
| `queue` | `visibilityTimeoutMs: number` (optional) | The number of milliseconds before pulled messages become visible again. |
| `scheduled` | `schedule: string` (required) | The [cron expression](https://developers.cloudflare.com/workers/configuration/cron-triggers/#supported-cron-expressions) that sets the schedule, such as `"0 * * * *"`. |
| `email` | `addresses: string[]` (required) | The [Email Routing](https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/) addresses that the Worker handles. Each entry is a recipient address, such as `"support@example.com"`, or a catch-all, such as `"*@example.com"`. |
| `connect` | `port: number` (required) | The port to listen on. |
| `connect` | `address: string` (optional) | The address to bind to. Default: `"127.0.0.1"` |
| `connect` | `protocol: "tcp"` (required) | The transport protocol. |
| `connect` | `protocol: "udp"` (required) | The transport protocol. |
| `connect` | `idleTimeoutMs: number` (optional) | The idle timeout in milliseconds after which a peer flow is closed. |
| `connect` | `maxPendingBytes: number` (optional) | The maximum number of pending datagram bytes per peer flow. |

### Exports

| Builder | Signature | Description |
| --- | --- | --- |
| `durableObject (created)` | `durableObject<TContainer extends ContainerDefinition \| undefined = undefined>(options: DurableObjectCreatedExportOptions<TContainer>): DurableObjectCreatedExport<TContainer>` | A [Durable Object](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#define-a-durable-object-class) class that the Worker exports. |
| `durableObject (deleted)` | `durableObject(options: DurableObjectDeletedExportOptions): DurableObjectDeletedExport` | A deleted Durable Object class, whose namespace and data are [permanently deleted](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#delete-a-durable-object-class). |
| `durableObject (renamed)` | `durableObject(options: DurableObjectRenamedExportOptions): DurableObjectRenamedExport` | A Durable Object class [renamed](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#rename-a-durable-object-class) to the live class named by `renamedTo`. |
| `durableObject (transferred)` | `durableObject(options: DurableObjectTransferredExportOptions): DurableObjectTransferredExport` | A Durable Object class whose namespace is [transferred](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#transfer-a-durable-object-class-between-workers) to another Worker in the same account. The other Worker must first deploy an `"expecting-transfer"` entry. |
| `durableObject (expecting-transfer)` | `durableObject<TContainer extends ContainerDefinition \| undefined = undefined>(options: DurableObjectExpectingTransferExportOptions<TContainer>): DurableObjectExpectingTransferExport<TContainer>` | A Durable Object class that [receives](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#transfer-a-durable-object-class-between-workers) a namespace from another Worker. It becomes a live class when the other Worker deploys its `"transferred"` entry. |
| `worker` | `worker(options?: WorkerEntrypointExportOptions): WorkerEntrypointExport` | An [entrypoint](https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/rpc/#named-entrypoints) that the Worker exports, either the default export or a `WorkerEntrypoint` class. |
| `workflow` | `workflow(options: WorkflowExportOptions): WorkflowExport` | A [Workflow](https://developers.cloudflare.com/workflows/build/workers-api/#declare-workflows-in-exports) that the Worker exports. The export must be a class that extends `WorkflowEntrypoint`. |

| Builder | Option | Description |
| --- | --- | --- |
| `durableObject (created)` | `state: "created"` (optional) | The lifecycle state of the class. Default: `"created"` |
| `durableObject (created)` | `storage: "sqlite"` (required) | The SQLite storage backend, recommended for new classes. |
| `durableObject (created)` | `container: TContainer` (optional) | The Container application to attach to the Durable Object, from `defineContainer()`. |
| `durableObject (created)` | `storage: "legacy-kv"` (required) | The key-value storage backend, for namespaces that already use it. |
| `durableObject (deleted)` | `state: "deleted"` (required) | The lifecycle state of the class. |
| `durableObject (renamed)` | `state: "renamed"` (required) | The lifecycle state of the class. |
| `durableObject (renamed)` | `renamedTo: string` (required) | The new name of the class, which must have a live entry in `exports`. |
| `durableObject (transferred)` | `state: "transferred"` (required) | The lifecycle state of the class. |
| `durableObject (transferred)` | `transferredTo: string` (required) | The name of the Worker to transfer the namespace to. |
| `durableObject (expecting-transfer)` | `state: "expecting-transfer"` (required) | The lifecycle state of the class. |
| `durableObject (expecting-transfer)` | `transferFrom: string` (required) | The name of the Worker to transfer the namespace from. |
| `durableObject (expecting-transfer)` | `storage: "sqlite"` (required) | The SQLite storage backend, recommended for new classes. |
| `durableObject (expecting-transfer)` | `container: TContainer` (optional) | The Container application to attach to the Durable Object, from `defineContainer()`. |
| `durableObject (expecting-transfer)` | `storage: "legacy-kv"` (required) | The key-value storage backend, for namespaces that already use it. |
| `worker` | `cache: object` (optional) | [Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/#per-entrypoint-caching) settings for the entrypoint, which override the Worker's `cache` settings. |
| `worker` | `cache.enabled: boolean` (required) | Whether caching is enabled. |
| `workflow` | `events: ArtifactsEventSubscription[]` (optional) | The [Artifacts events](https://developers.cloudflare.com/artifacts/guides/event-subscriptions/) that start instances of the Workflow. |
| `workflow` | `events[].type: string` (required) | The event type. |
| `workflow` | `events[].filter: object` (optional) | A filter that limits the subscription to matching repositories. |
| `workflow` | `events[].filter.namespace: string` (optional) | The namespace of the repositories to match. |
| `workflow` | `events[].filter.repoName: string` (optional) | The name of the repository to match. |
| `workflow` | `name: string` (required) | The name of the Workflow. |
| `workflow` | `limits: object` (optional) | Limits for instances of the Workflow. |
| `workflow` | `limits.steps: number` (optional) | The maximum number of [steps](https://developers.cloudflare.com/workflows/build/workers-api/#workflow-step-limits) that an instance can run. |
| `workflow` | `concurrency: object` (optional) | Concurrency settings for the Workflow. |
| `workflow` | `concurrency.limit: number` (optional) | The maximum number of instances that can [run at the same time](https://developers.cloudflare.com/workflows/build/concurrency-limits/#per-workflow-concurrency-limits). |
| `workflow` | `schedules: string \| string[]` (optional) | [Cron schedules](https://developers.cloudflare.com/workflows/build/trigger-workflows/#schedule-a-workflow-directly) that start instances of the Workflow. |
| `workflow` | `defaultRetention: object` (optional) | The [default retention](https://developers.cloudflare.com/workflows/build/workers-api/#default-instance-retention) for instances of the Workflow, used when an instance does not set its own. Values are milliseconds or a duration string, such as `"3 days"`. |
| `workflow` | `defaultRetention.successRetention: number \| string` (optional) | The retention period for instances that completed successfully or were terminated. |
| `workflow` | `defaultRetention.errorRetention: number \| string` (optional) | The retention period for instances that errored. |
| `workflow` | `jurisdiction: "eu" \| "fedramp" \| "us"` (optional) | The [jurisdiction](https://developers.cloudflare.com/workflows/reference/data-location/) that the Workflow's instances run and store data in. It cannot be changed after the Workflow is created. |

Artifacts event types for `events[].type`: `cf.artifacts.repo.created`, `cf.artifacts.repo.deleted`, `cf.artifacts.repo.forked`, `cf.artifacts.repo.imported`, `cf.artifacts.repo.pushed`, `cf.artifacts.repo.cloned`, `cf.artifacts.repo.fetched`, `cf.artifacts.repo.token.created`, `cf.artifacts.repo.token.revoked`.

## Notes

- Source: https://developers.cloudflare.com/cf/projects/config-explorer/ (Generated from `@cloudflare/config` 1.3.1, retrieved 2026-12-23)
- Source: https://registry.npmjs.org/@cloudflare/config/-/config-1.3.1.tgz (`@cloudflare/config` 1.3.1, `dist/public-sxv8fecx.d.mts`, MIT) for nested properties, the Artifacts event types, and the defaults of `connect` `address` and `durableObject` `state`.
- The generated reference file in the `cloudflare-docs` repository records an older `@cloudflare/config` version than the live explorer. The tables follow the live explorer.
- The option tables flatten TypeScript union types, so two rows marked "(required)" for the same option are alternatives (`dist/public-sxv8fecx.d.mts`).
- `connect` takes either `protocol: "tcp"` or `protocol: "udp"`. `idleTimeoutMs` and `maxPendingBytes` exist only with `protocol: "udp"`.
- `durableObject (created)` and `durableObject (expecting-transfer)` take either `storage: "sqlite"` or `storage: "legacy-kv"`. `container` exists only with `storage: "sqlite"`.

## Related

- [Configure the Worker](./config-worker.md)
- [Binding builder reference](./config-bindings-2.md)
- [Declare triggers](./config-triggers.md)
- [Declare exports](./config-exports-1.md)

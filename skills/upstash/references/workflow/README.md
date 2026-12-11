# Workflow

| Name | Description | Path |
|------|-------------|------|
| Agent Patterns | Four Workflow Agents architectural patterns: prompt chaining, evaluator-optimizer, parallelization and orchestrator-workers. | [agents-patterns.md](./agents-patterns.md) |
| Agents | The `@upstash/workflow` Agents API enables building durable AI agent pipelines — individual agents or multi-agent collaborations — with built-in reliability, observability, and integration with AI SDK and LangChain. | [agents.md](./agents.md) |
| REST API: Bulk Actions | List and inspect bulk actions created by filter-based bulk cancels (`/v2/workflows/bulkActions`). | [api-reference-bulk-actions.md](./api-reference-bulk-actions.md) |
| REST API: Dead Letter Queue | List, get, delete, restart and resume DLQ entries (single and bulk) and retry or cancel the failure callback. | [api-reference-dlq.md](./api-reference-dlq.md) |
| REST API: Flow Control Keys | List and inspect flow control keys and global parallelism; pause, resume, pin, unpin and reset rate. | [api-reference-flow-control.md](./api-reference-flow-control.md) |
| REST API: Logs and Notify | List workflow run logs, notify an event (global or per run) and list waiters. | [api-reference-logs-notify.md](./api-reference-logs-notify.md) |
| REST API: Workflow Runs | Trigger, batch trigger, cancel and bulk cancel workflow runs; retry a waiting step now. | [api-reference-runs.md](./api-reference-runs.md) |
| REST API: Signing Keys | Get and rotate the current and next signing keys. | [api-reference-signing-keys.md](./api-reference-signing-keys.md) |
| Best Practices | Rules for writing Upstash Workflow endpoints. The endpoint is called many times per workflow run, so code outside `context.run` must be deterministic and steps must be safe to retry. | [best-practices.md](./best-practices.md) |
| Upstash Workflow Changelog | Condensed history of SDK, server and console changes, including step-level flow control and retries in 1.5.0. | [changelog.md](./changelog.md) |
| client.cancel() | Terminates one or more workflow runs. Supports direct run ID, filter-based, and bulk cancellation. Returns the count of canceled runs. | [client-cancel.md](./client-cancel.md) |
| client.dlq (list / restart / resume / delete / retryFailureFunction) | Programmatic access to the Dead Letter Queue through the Workflow `Client`. | [client-dlq.md](./client-dlq.md) |
| client.logs() | Retrieves paginated workflow run history with optional filtering by state, label, date range, and more. | [client-logs.md](./client-logs.md) |
| client.notify() | Resumes workflows paused at `context.waitForEvent()` by delivering an event and optional payload. Called from outside a workflow (e.g., a webhook handler or API route). | [client-notify.md](./client-notify.md) |
| client.trigger() | Initiates one or more new workflow runs and returns the assigned `workflowRunId`. | [client-trigger.md](./client-trigger.md) |
| client.getWaiters() | Retrieves all waiters currently listening for a given event. A waiter is a workflow run paused at a `context.waitForEvent` step waiting for the specified `eventId`. | [client-waiters.md](./client-waiters.md) |
| Client | Lightweight, stateless client for programmatic workflow management. Used to trigger, cancel, notify, and inspect workflow runs from application code or external services. | [client.md](./client.md) |
| Configure a Run | Set retries, retry delay and flow control when starting a run; per-step overrides on `context.run`. | [configure-run.md](./configure-run.md) |
| context.api (OpenAI / Anthropic / Resend) | The `context.api` namespace provides type-safe built-in integrations for OpenAI, Anthropic, and Resend, as an alternative to `context.call` for third-party requests. | [context-api.md](./context-api.md) |
| context.call() | Makes an HTTP request as a workflow step. Upstash handles the request on the caller's behalf, allowing responses up to 12 hours without consuming compute resources. | [context-call.md](./context-call.md) |
| context.cancel() | Explicitly cancels the current workflow run. Unlike other context methods, it does not define a step. | [context-cancel.md](./context-cancel.md) |
| context.invoke() | Launches another workflow and pauses the calling workflow until the invoked workflow finishes (success, failure, or cancellation). Requires both workflows to be registered in the same `serveMany` route. | [context-invoke.md](./context-invoke.md) |
| context.notify() | Sends an event notification from within a workflow to resume other workflows paused at `context.waitForEvent()`. Optionally includes a `workflowRunId` for lookback support. | [context-notify.md](./context-notify.md) |
| context.run() | Executes custom business logic as a named workflow step. Returns a Promise resolving to any JSON-serializable value. | [context-run.md](./context-run.md) |
| context.sleep() / context.sleepUntil() | Pauses workflow execution for a specified duration or until an absolute timestamp. No compute resources are consumed during the pause. | [context-sleep.md](./context-sleep.md) |
| context.waitForEvent() | Pauses workflow execution until an external event is received via `client.notify()` or `context.notify()`. No compute resources are consumed while waiting. | [context-wait-for-event.md](./context-wait-for-event.md) |
| context.createWebhook() / context.waitForWebhook() | `createWebhook` creates a unique webhook URL that external services can call to resume the workflow; `waitForWebhook` pauses the run until that webhook is called or a timeout is reached. | [context-webhook.md](./context-webhook.md) |
| Workflow Context | The `context` object passed to every workflow route function. Provides metadata about the current run and all step execution APIs. | [context.md](./context.md) |
| Dead Letter Queue (DLQ) | The DLQ automatically captures failed workflow runs that exhausted all retry attempts, preserving their complete execution context for recovery. | [dlq.md](./dlq.md) |
| Failure Function (failureFunction / failureUrl) | Custom logic that runs when a workflow run fails after exhausting all retries, before the run moves to the Dead Letter Queue (DLQ). | [failure-callback.md](./failure-callback.md) |
| Failures & Error Handling | Workflows fail when a step errors after exhausting all retries. Failure handling is configured via `failureFunction` on `serve()` or `failureUrl` (passed to `client.trigger()` in the TypeScript SDK since 1.0.0; the Python SDK keeps it on the `serve` decorator). Failed runs land in the Dead Letter Queue (DLQ). | [failures.md](./failures.md) |
| Flow Control | Limits the rate and concurrency of workflow step execution. When thresholds are exceeded, steps are queued rather than rejected. | [flow-control.md](./flow-control.md) |
| How Workflow Works | Upstash Workflow is an orchestration layer for durable, scalable, cost-efficient multi-step workflows, built on top of Upstash QStash. | [how-it-works.md](./how-it-works.md) |
| Vercel AI SDK Integration | Durable Vercel AI SDK calls by routing the model fetch through `context.call` and wrapping tools in steps. | [integration-aisdk.md](./integration-aisdk.md) |
| Datadog and Prometheus Integrations | Send QStash / Workflow metrics to Datadog or scrape them with Prometheus and Grafana. | [integration-monitoring.md](./integration-monitoring.md) |
| Local Development | Two approaches to run and test Upstash Workflow without using production QStash credentials: automatic dev server mode and manual local tunnel setup. | [local-development.md](./local-development.md) |
| Middlewares | Middlewares intercept workflow lifecycle events and debug messages, for logging, monitoring, error tracking, and custom integrations. Pass them via the `middlewares` option of `serve`. | [middlewares.md](./middlewares.md) |
| Migration Guide (1.0.0 / from @upstash/qstash) | Breaking changes between versions of the Upstash Workflow TypeScript SDK: the January 2026 1.0.0 major release, and the October 2024 move from `@upstash/qstash` to `@upstash/workflow`. | [migrations.md](./migrations.md) |
| Select a Region (Multi-Region) | Upstash Workflow runs on QStash, available in an EU region and a US region. Each region is fully independent (infrastructure, pricing, resources, workflow runs, API tokens, signing keys). | [multi-region.md](./multi-region.md) |
| Upstash Workflow Overview | Durable serverless function orchestration built on QStash. Splits multi-step backend processes into individually managed, automatically retried steps that survive timeouts and outages. | [overview.md](./overview.md) |
| Parallel Steps | Run multiple workflow steps concurrently using `Promise.all()`. Each step executes as a separate HTTP request managed by QStash. | [parallel-steps.md](./parallel-steps.md) |
| Supported Platforms | JavaScript / TypeScript and Python platforms supported natively, and the base `serve` method for others. | [platforms.md](./platforms.md) |
| Pricing and Message Usage | Pay-as-you-go model and the number of QStash messages each step type generates. | [pricing.md](./pricing.md) |
| Quickstart: Astro | Use and deploy Upstash Workflow with Astro. Example source: `examples/astro` in `upstash/workflow-js`. | [quickstart-astro.md](./quickstart-astro.md) |
| Quickstart: Cloudflare Workers | Deploy Upstash Workflow on Cloudflare Workers with Wrangler. | [quickstart-cloudflare.md](./quickstart-cloudflare.md) |
| Quickstart: Express.js | Integrate Upstash Workflow with Express.js. | [quickstart-express.md](./quickstart-express.md) |
| Quickstart: FastAPI (Python) | Use Upstash Workflow with FastAPI via the Python SDK `upstash-workflow`. Example source: `examples/fastapi` in `upstash/workflow-py`. | [quickstart-fastapi.md](./quickstart-fastapi.md) |
| Quickstart: Flask (Python) | Use Upstash Workflow with Flask via the Python SDK `upstash-workflow`. Example source: `examples/flask` in `upstash/workflow-py`. | [quickstart-flask.md](./quickstart-flask.md) |
| Quickstart: Hono | Integrate Upstash Workflow with Hono (e.g., on Cloudflare Workers). | [quickstart-hono.md](./quickstart-hono.md) |
| Quickstart: Next.js + FastAPI | Run a Next.js frontend with a Python FastAPI Workflow API from the `nextjs-fastapi` example. Example source: `examples/nextjs-fastapi` in `upstash/workflow-py`. | [quickstart-nextjs-fastapi.md](./quickstart-nextjs-fastapi.md) |
| Quickstart: Next.js + Flask | Run a Next.js frontend with a Python Flask Workflow API from the `nextjs-flask` example. Example source: `examples/nextjs-flask` in `upstash/workflow-py`. | [quickstart-nextjs-flask.md](./quickstart-nextjs-flask.md) |
| Quickstart: Next.js | Integrate Upstash Workflow with Next.js App Router or Pages Router. | [quickstart-nextjs.md](./quickstart-nextjs.md) |
| Quickstart: Nuxt (H3) | Integrate Upstash Workflow with Nuxt.js using the H3 server adapter. | [quickstart-nuxt.md](./quickstart-nuxt.md) |
| Quickstart: Solid.js | Use and deploy Upstash Workflow with SolidJS. Example source: `examples/solidjs` in `upstash/workflow-js`. | [quickstart-solidjs.md](./quickstart-solidjs.md) |
| Quickstart: SvelteKit | Use and deploy Upstash Workflow with SvelteKit. Example source: `examples/sveltekit` in `upstash/workflow-js`. | [quickstart-svelte.md](./quickstart-svelte.md) |
| Quickstart: TanStack Start | Use Upstash Workflow with TanStack Start, exposing workflow endpoints as API routes. Example source: `examples/tanstack-start` in `upstash/workflow-js`. | [quickstart-tanstack-start.md](./quickstart-tanstack-start.md) |
| Realtime / Human-in-the-Loop | Emit workflow progress to a frontend in real time with Upstash Realtime (powered by Upstash Redis, delivered via Server-Sent Events), and pause for human approval with `context.waitForEvent` + `client.notify`. | [realtime.md](./realtime.md) |
| Redact Private Data | Redact specific fields of a workflow run so they appear as `REDACTED:<SHA256>` in the Upstash Console and API responses. Original values are still delivered to your workflow endpoint. | [redact-fields.md](./redact-fields.md) |
| Reset Your QStash Token | Resetting the QStash token also resets the token Workflow uses; zero-downtime next-token rotation, with a pointer to the QStash guide. | [reset-token.md](./reset-token.md) |
| Retries | Upstash Workflow automatically retries failed steps. Default retry count is 3 with exponential backoff. Retries can be customized at trigger time or suppressed with `WorkflowNonRetryableError`. | [retries.md](./retries.md) |
| Run a Step Now | Release a waiting step early so the run continues immediately. A run waits either because a step is sleeping (`context.sleep` / `context.sleepUntil`) or because a failed step is waiting out its retry delay. | [retry-now.md](./retry-now.md) |
| Scheduled Workflows | Trigger workflows on a recurring schedule using QStash Schedules and cron expressions. Schedules can be created via the Upstash Console or programmatically with the QStash SDK. | [schedule.md](./schedule.md) |
| Security | Upstash Workflow endpoints should be protected against unauthorized invocations. Two approaches are available: built-in signature verification (recommended) and custom authorization. | [security.md](./security.md) |
| serveMany() / createWorkflow() | Exposes multiple workflows under a single catch-all route, enabling type-safe workflow invocation via `context.invoke()` without hardcoded URLs. | [serve-many.md](./serve-many.md) |
| serve() | Establishes an HTTP endpoint that executes a workflow. Accepts a route function defining workflow steps and an optional configuration object. | [serve.md](./serve.md) |
| Singleton Workflows | Ensure at most one run of a workflow is in progress at a time by starting every run with the same `workflowRunId`. A run ID is reserved while its run is in progress and released once the run finishes, fails, or is cancelled. | [singleton.md](./singleton.md) |
| Start a Run | Start a workflow run with `client.trigger` or a plain HTTP request (development only). | [start-run.md](./start-run.md) |
| QStash Token and Read-only Token | Where to get `QSTASH_TOKEN` and what the read-only token can do. | [tokens.md](./tokens.md) |
| Troubleshooting (General / Vercel) | Common Upstash Workflow errors, their causes, and fixes, plus Vercel preview deployment protection. | [troubleshooting.md](./troubleshooting.md) |
| Update a Workflow | How code changes affect in-progress workflow runs. The step order of an existing run cannot be changed. | [update-workflow.md](./update-workflow.md) |
| Wait for Event | Feature that pauses a workflow until an external event is received, without consuming compute resources. Uses `context.waitForEvent()` to pause and `client.notify()` or `context.notify()` to resume. | [wait-for-event.md](./wait-for-event.md) |
| Webhooks | Pause workflow execution until a webhook URL is called (`createWebhook` / `waitForWebhook`), and use workflow endpoints as webhook receivers. | [webhooks.md](./webhooks.md) |

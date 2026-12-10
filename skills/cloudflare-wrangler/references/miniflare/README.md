# miniflare

| Name | Description | Path |
|------|-------------|------|
| Miniflare | Local Workers simulator overview, security warning, versions | [overview.md](./overview.md) |
| Get Started | Install, constructor, dispatch events, HTTPS, cf, logging, full options reference | [get-started.md](./get-started.md) |
| Writing tests | Integration tests with node:test and dispatchFetch | [writing-tests.md](./writing-tests.md) |
| Compatibility Dates | compatibilityDate and compatibilityFlags | [compatibility.md](./compatibility.md) |
| Fetch Events | dispatchFetch, cf object, upstream | [fetch-events.md](./fetch-events.md) |
| Modules | Modules format and modulesRules | [modules.md](./modules.md) |
| Multiple Workers | workers option, service bindings, routes | [multiple-workers.md](./multiple-workers.md) |
| Queues | queueProducers, queueConsumers | [queues.md](./queues.md) |
| Scheduled Events | crons, /cdn-cgi/local/scheduled, worker.scheduled() | [scheduled-events.md](./scheduled-events.md) |
| Web Standards | Mock outbound fetch with createFetchMock | [web-standards.md](./web-standards.md) |
| Variables and Secrets | bindings, text and data blobs | [variables-secrets.md](./variables-secrets.md) |
| WebSockets | WebSocketPair echo server and client | [websockets.md](./websockets.md) |
| Attaching a Debugger | VS Code and WebStorm attach | [debugger.md](./debugger.md) |
| Live Reload | liveReload option | [live-reload.md](./live-reload.md) |
| Migrating from v2 | Miniflare v2 to v3 option and method changes | [migrating-from-v2.md](./migrating-from-v2.md) |
| Cache | Default and named caches, persist, purge | [cache.md](./cache.md) |
| D1 | d1Databases and getD1Database | [d1.md](./d1.md) |
| Durable Objects | durableObjects, persistence, getDurableObjectNamespace | [durable-objects.md](./durable-objects.md) |
| KV | kvNamespaces and getKVNamespace | [kv.md](./kv.md) |
| R2 | r2Buckets and getR2Bucket | [r2.md](./r2.md) |
| Test harness overview | createTestHarness features and guides | [test-harness-overview.md](./test-harness-overview.md) |
| Test harness: Get started | First integration test with Vitest | [test-harness-get-started.md](./test-harness-get-started.md) |
| Test harness: Configure | workers, env, vars, secrets, update, reset, debug, types | [test-harness-configure.md](./test-harness-configure.md) |
| Test harness: Prepare test state | getEnv, D1 migrations, DO storage, mocks, bindingOverrides | [test-harness-prepare-test-state.md](./test-harness-prepare-test-state.md) |
| Test harness: Interact with Workers | fetch, getWorker, logs, Workflow introspection | [test-harness-interact-with-workers.md](./test-harness-interact-with-workers.md) |
| Test harness: Integrations | MSW and Playwright | [test-harness-integrations.md](./test-harness-integrations.md) |
| Test server (cf variant) | `createTestServer()` from `@cloudflare/test-server` for `cloudflare.config.ts` projects | [test-server-cf.md](./test-server-cf.md) |
| Migrate to createTestServer | Moving tests from `createTestHarness()` to `createTestServer()` | [test-server-migrate-from-create-test-harness.md](./test-server-migrate-from-create-test-harness.md) |
| unstable_startWorker() for testing | Deprecated test API | [unstable-startworker.md](./unstable-startworker.md) |

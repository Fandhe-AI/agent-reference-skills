---
source: https://developers.cloudflare.com/workers/testing/test-server/
---

# Test server with `@cloudflare/test-server` (cf variant)

`@cloudflare/test-server` writes integration tests for Workers in any Node.js test runner. It runs each project's Build Output, which `cf build` writes, so tests exercise what you deploy. The package is experimental and its API may change in minor versions. This page is the `cf` variant of the test server pages; the Wrangler variant (`createTestHarness()`) is in the `test-harness-*` pages.

## Signature / Usage

Install and build before every test run (the test server runs Build Output, not source):

```sh
npm i -D @cloudflare/test-server
```

```json
{
	"scripts": {
		"test": "cf build && vitest run"
	}
}
```

Create the server and manage its lifecycle:

```ts
import { createTestServer } from "@cloudflare/test-server";

const server = createTestServer({
	workers: [{ projectDir: "./" }],
});
```

```ts
import { afterAll, afterEach, beforeAll } from "vitest";

beforeAll(async () => {
	// Start the server before all tests
	await server.listen();
});

afterEach(async () => {
	// Recreates storage and restores the original Worker options after each test
	await server.reset();
});

afterAll(async () => {
	// Close the server after all tests
	await server.close();
});
```

```ts
import { test } from "vitest";

test("responds", async ({ expect }) => {
	const response = await server.fetch("/");
	expect(await response.text()).toBe("Hello World");
});
```

Several projects, and several Workers from one build:

```ts
const server = createTestServer({
	workers: [
		{ projectDir: "./workers/web" },
		{ projectDir: "./workers/api" },
	],
});
```

```ts
const server = createTestServer({
	workers: [
		{ projectDir: "./" },
		// Another Worker from the same build
		{ projectDir: "./", name: "admin-worker" },
	],
});
```

Override variables and secrets with `envOverrides` (values use the `bindings` helpers from `cf/config`):

```ts
import { createTestServer } from "@cloudflare/test-server";
import { bindings } from "cf/config";

const server = createTestServer({
	workers: [
		{
			projectDir: "./",
			envOverrides: {
				API_HOST: bindings.text("http://identity.example.com"),
				API_TOKEN: bindings.text("test-token"),
			},
		},
	],
});
```

Configure after setup with `server.update()` before `server.listen()`:

```ts
const server = createTestServer();
let upstream: { url: string; close(): Promise<void> };

beforeAll(async () => {
	upstream = await startLocalApi();

	await server.update({
		workers: [
			{
				projectDir: "./",
				envOverrides: { API_HOST: bindings.text(upstream.url) },
			},
		],
	});

	await server.listen();
});

afterAll(async () => {
	await server.close();
	await upstream.close();
});
```

Typed Worker handles (types come from the Worker's `cloudflare.config.ts` module):

```ts
const apiWorker = server.getWorker<
	typeof import("../workers/api/cloudflare.config.ts")
>("api-worker");
```

```ts
const apiWorker = server.getWorker("api-worker");
const env = await apiWorker.getEnv<{ API_HOST: string }>();
const api = await apiWorker.getExport<{ getMessage(): string }>();
```

Prepare state (D1 migrations, storage, Durable Objects, Workflows):

```ts
const env = await apiWorker.getEnv();

await env.USERS.put("123", JSON.stringify({ name: "Ada" }));
```

```ts
beforeEach(async () => {
	await apiWorker.applyD1Migrations("DATABASE");

	const env = await apiWorker.getEnv();
	await env.DATABASE.prepare(
		"INSERT INTO daily_reports (date, user_ids) VALUES (?, ?)",
	)
		.bind("2026-05-29", JSON.stringify(["123", "456"]))
		.run();
});
```

```ts
const worker = server.getWorker<
	typeof import("../workers/api/cloudflare.config.ts")
>("api-worker");
const storage = await worker.getDurableObjectStorage("Counter", {
	name: "user-123",
});

await storage.exec(
	"INSERT INTO counters (id, value) VALUES (?, ?)",
	"user-123",
	0,
);

await worker.fetch("/counter/user-123");

const rows = await storage.exec<{ value: number }>(
	"SELECT value FROM counters WHERE id = ?",
	"user-123",
);
expect(rows).toEqual([{ value: 1 }]);
```

```ts
await using workflow = await worker.introspectWorkflow("MyWorkflow");

await workflow.modifyAll(async (modifier) => {
	await modifier.disableSleeps([{ name: "wait-for-approval" }]);
});

await worker.fetch("/start-workflow");

const [instance] = await workflow.get();
await instance.waitForStatus("complete");
expect(await instance.getOutput()).toEqual({ approved: true });
```

Mock a binding with a test Worker (`envOverrides` + `bindings.worker()`), or write a small mock inline with `miniflareConfig`:

```ts
import { createTestServer } from "@cloudflare/test-server";
import { bindings } from "cf/config";

const server = createTestServer({
	workers: [
		{
			projectDir: "./workers/web",
			envOverrides: { BROWSER: bindings.worker({ worker: "mock-browser" }) },
		},
		// The test Worker (mock-browser) that replaces the Browser Run binding
		{ projectDir: "./workers/mock-browser" },
	],
});

// Access the test Worker to configure its behavior or assert its state.
const mockBrowser = await server
	.getWorker<
		typeof import("../workers/mock-browser/cloudflare.config.ts")
	>("mock-browser")
	.getExport();

// Configure the screenshot to be returned through the overridden binding.
await mockBrowser.setScreenshot([137, 80, 78, 71]);

const response = await server.fetch("/reports/2026-05-29.png");
expect(await response.bytes()).toEqual(Uint8Array.from([137, 80, 78, 71]));
```

```ts
const server = createTestServer({
	workers: [
		{
			projectDir: "./",
			envOverrides: { AI: bindings.worker({ worker: "mock-ai" }) },
		},
		{
			miniflareConfig: {
				name: "mock-ai",
				compatibilityDate: "2026-06-01",
				manifest: {
					mainModule: "index.js",
					modules: {
						"index.js": {
							type: "esm",
							contents: `
								import { WorkerEntrypoint } from "cloudflare:workers";

								export default class extends WorkerEntrypoint {
									run(model, options) {
										return { response: "Hello from a mock model" };
									}
								}
							`,
						},
					},
				},
			},
		},
	],
});
```

Dispatch requests by route and mock outbound requests with MSW (the Playwright fixture follows the Wrangler variant in `test-harness-integrations.md`, with `createTestServer` and `projectDir` entries):

```ts
const server = createTestServer({
	workers: [
		/** Includes `triggers.fetch({ pattern: "example.com/*" })` */
		{ projectDir: "./workers/web" },
		/** Includes `triggers.fetch({ pattern: "api.example.com/v1/*" })` */
		{ projectDir: "./workers/api" },
	],
});

const primaryResponse = await server.fetch("/");
const apiResponse = await server.fetch("http://api.example.com/v1/users/123");
const webResponse = await server.fetch("http://example.com/users/123");
```

```ts
import { afterAll, afterEach, beforeAll, test } from "vitest";
import { http, HttpResponse } from "msw";
import { setupServer } from "msw/node";
import { createTestServer } from "@cloudflare/test-server";

const network = setupServer();
const server = createTestServer({
	workers: [{ projectDir: "./" }],
});

beforeAll(async () => {
	network.listen({ onUnhandledRequest: "error" });
	await server.listen();
});

afterEach(async () => {
	network.resetHandlers();
	await server.reset();
});

afterAll(async () => {
	network.close();
	await server.close();
});

test("loads a user profile", async ({ expect }) => {
	network.use(
		http.get("http://identity.example.com/profile/:id", ({ params }) => {
			return HttpResponse.json({ id: params.id, name: "Ada" });
		}),
	);

	const worker = server.getWorker();
	const response = await worker.fetch("/users/123");
	expect(await response.json()).toEqual({ id: "123", name: "Ada" });
});
```

## Options / Props

| Option / method | Description |
|-----------------|-------------|
| `workers[].projectDir` | Project root directory whose `cf build` Build Output the server runs. Relative paths resolve from the current working directory, or from the top-level `root` option |
| `workers[].name` | Name of another Worker in the same build; the default Worker is run otherwise |
| `workers[].envOverrides` | Replace variables, secrets, and declared bindings (`bindings.text()` / `json()` for variables and secrets; another Durable Object binding for a Durable Object; a same-type binding or `bindings.worker()` for other bindings) |
| `workers[].miniflareConfig` | Inline Worker: a Miniflare Worker configuration with `manifest` (`mainModule`, `modules`); bindings take values directly, such as `{ type: "text", value }` |
| `containers` | Set to `false` to run without Docker, skipping image pulls; `ctx.container` is then `undefined` in Durable Objects (test server 0.2.0 or later) |
| `remoteBindings` | Whether remote bindings connect to their remote resources. Defaults to `true`; set to `false` to test without Cloudflare credentials (local bindings such as KV, D1 and R2 use local storage; calls to remote-only bindings such as AI and Vectorize throw) (0.2.0 or later) |
| `server.listen()` / `reset()` / `close()` / `update()` / `debug()` / `fetch()` / `getWorker()` / `getLogs()` / `clearLogs()` | Server lifecycle and interaction; `reset()` recreates local storage and restores Workers to the options used when the session started |
| `worker.getEnv()` / `getExport()` | Environment bindings and the default export's RPC methods |
| `worker.applyD1Migrations(binding, { dir, pattern, table })` | Applies `.sql` files from `migrations` by default; throws for a remote D1 database |
| `worker.getDurableObjectStorage(exportName, ...)` / `listDurableObjectIds(exportName)` / `evictDurableObject(exportName, ...)` | Take the Durable Object class's export name (for example `Counter`), not a binding name |
| `worker.introspectWorkflow(exportName)` / `introspectWorkflowInstance(exportName, instanceId)` | Take the Workflow class's export name (for example `MyWorkflow`); a Workflow no longer needs a binding |

## Notes

- Mode: the test server runs the Build Output in the mode it was built with. To test a mode, run `cf build --mode staging`; secrets read their local values from the `.dev.vars` and `.env` files for that mode, as in `cf dev`. There is no `env` option. If you run Vitest in watch mode, run `cf build` again after changing the Worker.
- Secrets: a secret without an override reads its local value from `.dev.vars` or `.env`, but only if `cloudflare.config.ts` declares it with `bindings.secret()`; other keys in those files are ignored. `envOverrides` can only replace bindings the Worker declares.
- Remote bindings use the same credentials as `cf` (a Wrangler login does not carry over): run `cf auth login`, or set `CLOUDFLARE_API_TOKEN` in CI. A Worker whose only remote bindings always run remotely (such as AI) starts without credentials and needs them only when a test calls one.
- Types: without a config type, a handle's environment and exports are `any`. Resource bindings such as D1 and KV use the global types from `@cloudflare/workers-types`; include them in the TypeScript configuration (`"types": ["@cloudflare/workers-types", "node"]`) or they are typed as `any`.
- Outbound `fetch()` from Workers is proxied through `globalThis.fetch()` in the Node environment, so `vi.spyOn(globalThis, "fetch")` or MSW can intercept it (same as the Wrangler variant).
- Verified against `@cloudflare/test-server` 0.3.2 (npm `latest`): the published `dist/index.d.mts` declares `createTestServer(options?: TestServerOptions)`, `TestServerOptions.root`, worker entries with `projectDir`, `name`, `envOverrides`, and `miniflareConfig`, the `containers` and `remoteBindings` options, and `WorkerHandle` methods `getEnv`, `getExport`, `applyD1Migrations`, `getDurableObjectStorage`, `introspectWorkflow`, and `introspectWorkflowInstance`.
- `containers` / `remoteBindings` come from the release notes: https://github.com/cloudflare/workers-sdk/releases/tag/%40cloudflare%2Ftest-server%400.2.0
- Source: https://developers.cloudflare.com/workers/testing/test-server/ (cloudflare-docs production `71961e3`, fetched 2026-12-24)

## Related

- [test-server-migrate-from-create-test-harness.md](./test-server-migrate-from-create-test-harness.md)
- [test-harness-overview.md](./test-harness-overview.md)
- [test-harness-prepare-test-state.md](./test-harness-prepare-test-state.md)

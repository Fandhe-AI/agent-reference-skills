---
source: https://developers.cloudflare.com/workers/testing/test-server/migrate-from-create-test-harness/
---

# Migrate from createTestHarness() to createTestServer()

Wrangler's `createTestHarness()` only supports Wrangler configuration files. If you are moving a project to `cf` and `cloudflare.config.ts`, use `@cloudflare/test-server` for integration tests instead. Every suite needs the first two steps; the rest apply only if your tests use what the heading describes.

## Signature / Usage

Install the package, update imports, and rename the types (`TestHarnessOptions` becomes `TestServerOptions`):

```diff
- import { createTestHarness, type TestHarness } from "wrangler";
+ import { createTestServer, type TestServer } from "@cloudflare/test-server";
```

Run each project's Build Output (build with `cf build` before the tests run), replacing `configPath` with `projectDir`:

```diff
- const server = createTestHarness({
+ const server = createTestServer({
	workers: [
-		{ configPath: "./workers/web/wrangler.jsonc" },
-		{ configPath: "./workers/api/dist/api_worker/wrangler.json" },
-		{ configPath: "./workers/api/dist/admin_worker/wrangler.json" },
+		{ projectDir: "./workers/web" },
+		{ projectDir: "./workers/api" },
+		{ projectDir: "./workers/api", name: "admin-worker" },
	],
});
```

```diff
- { configPath: "./wrangler.jsonc", env: "staging" }
+ // After `cf build --mode staging`
+ { projectDir: "./" }
```

Replace `vars`, `secrets`, and `bindingOverrides` with `envOverrides`:

```diff
+ import { bindings } from "cf/config";

{
-	configPath: "./workers/web/wrangler.jsonc",
-	vars: { API_HOST: "http://localhost:8787" },
-	secrets: { API_TOKEN: "test-token" },
-	bindingOverrides: { BROWSER: "mock-browser" },
+	projectDir: "./workers/web",
+	envOverrides: {
+		API_HOST: bindings.text("http://localhost:8787"),
+		API_TOKEN: bindings.text("test-token"),
+		BROWSER: bindings.worker({ worker: "mock-browser" }),
+	},
}
```

Write inline Workers as Miniflare configuration:

```diff
{
-	config: {
-		name: "mock-ai",
-		main: "./mocks/ai.ts",
-		compatibility_date: "2026-06-01",
-	},
+	miniflareConfig: {
+		name: "mock-ai",
+		compatibilityDate: "2026-06-01",
+		manifest: {
+			mainModule: "index.js",
+			modules: {
+				"index.js": {
+					type: "esm",
+					contents: `
+						import { WorkerEntrypoint } from "cloudflare:workers";
+
+						export default class extends WorkerEntrypoint {
+							run() {
+								return { response: "Hello from a mock model" };
+							}
+						}
+					`,
+				},
+			},
+		},
+	},
}
```

Declare the secrets that tests read from files:

```ts
// cloudflare.config.ts
env: {
	API_TOKEN: bindings.secret(),
},
```

Pass export names to Durable Object and Workflow helpers, pass D1 migration options, and expect uncaught errors as `500` responses:

```diff
- const storage = await worker.getDurableObjectStorage("COUNTER", { name: "user-123" });
+ const storage = await worker.getDurableObjectStorage("Counter", { name: "user-123" });

- await using workflow = await worker.introspectWorkflow("MY_WORKFLOW");
+ await using workflow = await worker.introspectWorkflow("MyWorkflow");
```

```diff
- await worker.applyD1Migrations("DATABASE"); // migrations_dir from wrangler.jsonc
+ await worker.applyD1Migrations("DATABASE", { dir: "./db/migrations" });
```

```diff
- await expect(server.fetch("/boom")).rejects.toThrow();
+ const response = await server.fetch("/boom");
+ expect(response.status).toBe(500);
```

Update Worker handle types (`getWorker()` takes the type of the Worker's `cloudflare.config.ts` module):

```diff
- const api = server.getWorker<ApiEnv, typeof import("../workers/api/index")>("api-worker");
+ const api = server.getWorker<typeof import("../workers/api/cloudflare.config.ts")>("api-worker");
```

## Options / Props

| `createTestHarness()` | `createTestServer()` |
|-----------------------|----------------------|
| `configPath` | `projectDir` (project root; build with `cf build`); `name` selects another Worker from the same build |
| `env` / `prebuiltWorkerDir` | none; build the project in the mode to test (`cf build --mode <mode>`) |
| `vars`, `secrets`, `bindingOverrides` | `envOverrides` (only for bindings the Worker declares; cannot add or remove one) |
| `config` (inline Wrangler config for a Worker) | `miniflareConfig` (Miniflare Worker configuration) |
| Binding names for DO / Workflow helpers | Export names (`Counter`, `MyWorkflow`) |
| `getWorker<Env, Module>()` | `getWorker<ConfigModule>()` |

## Notes

- `envOverrides` replacements must be able to stand in for the original: a variable or secret needs `bindings.text()` or `bindings.json()`; a Durable Object needs another Durable Object binding; any other binding needs a binding of the same type (such as a local KV namespace in place of a remote one), or `bindings.worker()` to mock it.
- If an inline mock is complex or shared across tests, make it a Worker project, build it with `cf build`, and list it with `projectDir`; an auxiliary Worker in another project's build works the same way. Inline Workers do not read `.dev.vars` or `.env`, so give each binding its value directly (for example `{ type: "text", value }`).
- Wrangler binds every key in `.dev.vars` and `.env` unless `secrets.required` is set; the test server reads only secrets that `cloudflare.config.ts` declares with `bindings.secret()` (other keys are ignored and do not override variables).
- Remote bindings use the same credentials as `cf`: log in with `cf auth login`, or set `CLOUDFLARE_API_TOKEN` in CI. A Worker whose only remote bindings always run remotely (such as AI) starts without credentials.
- `applyD1Migrations()` no longer reads migration settings from the Wrangler configuration: pass `dir`, `pattern`, and `table` (`dir` defaults to `./migrations` in the project directory). It throws for a remote D1 database; to migrate a local database, replace the binding in `envOverrides`, such as `DATABASE: bindings.d1()`.
- A Workflow no longer needs a binding to be introspected. Without a config type, a handle's environment and exports are `any`; type them with `getEnv<Env>()` and `getExport<Export>()`.
- Unlike `createTestHarness()`, `server.update()` can add or remove Workers. The package is ESM-only.
- Source: https://developers.cloudflare.com/workers/testing/test-server/migrate-from-create-test-harness/ (cloudflare-docs production `e254aca`, fetched 2026-12-10)

## Related

- [test-server-cf.md](./test-server-cf.md)
- [test-harness-overview.md](./test-harness-overview.md)

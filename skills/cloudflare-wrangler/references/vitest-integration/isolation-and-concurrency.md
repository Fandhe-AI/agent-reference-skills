---
source: https://developers.cloudflare.com/workers/testing/vitest-integration/isolation-and-concurrency/
---

# Isolation and concurrency

How the Workers Vitest integration runs tests, isolates them from each other, and imports modules.

## Signature / Usage

Make test files share storage (for example integration tests that depend on shared state):

```sh
vitest --max-workers=1 --no-isolate
```

Snippet taken from https://developers.cloudflare.com/workers/testing/vitest-integration/isolation-and-concurrency/ (flags quoted in prose: "use the Vitest flags `--max-workers=1 --no-isolate`").

## Notes

Run sequence:

1. Read and evaluate the configuration file using Node.js.
2. Run any `globalSetup` files using Node.js.
3. Collect and sequence test files.
4. For each Vitest project, depending on its configured isolation and concurrency, start one or more `workerd` processes, each running one or more Workers.
5. Run `setupFiles` and test files in `workerd` using the appropriate Workers.
6. Watch for changes and re-run test files using the same Workers if the configuration has not changed.

Isolation model:

- By default, storage isolation is per test file, not per individual test. Writes to local KV, R2, D1, Durable Objects, or the Cache API from one test file are not visible to other test files. Storage is not reset between individual `test()` / `it()` blocks within the same file.
- Workers and their module caches are reused between test runs where possible. A copy of all auxiliary `workers` exists in each `workerd` process.
- Test files run concurrently by default.

Modules:

- Each Worker has its own module cache; Vitest invalidates parts of it at the start of each run based on changed files.
- The plugin automatically injects the `nodejs_compat`, `no_nodejs_compat_v2` and `export_commonjs_default` compatibility flags (minimal setup that lets Vitest run). If you already define a Node.js compatibility flag, the plugin does not add those flags.

Caution: because `nodejs_compat` is enabled by default in tests, a Worker may behave differently when deployed. If your configuration has no `nodejs_compat` / `nodejs_compat_v2` flag and you import a Node.js module, tests may pass but deploying (REST API or Wrangler upload) will error. If you use unsupported Node.js globals (e.g. `process`), upload succeeds but production code can fail. Either avoid Node.js APIs or add the `nodejs_compat` flag to your Wrangler configuration.

The docs' contrived example (config without `nodejs_compat`, `src/index.ts` using `process`, test passing):

```typescript
export default {
	async fetch(request, env, ctx): Promise<Response> {
		process.env.TEST = "test";
		return new Response(process.env.TEST);
	},
} satisfies ExportedHandler<Env>;
```

```typescript
it('responds with "test"', async () => {
	const response = await exports.default.fetch("https://example.com/");
	expect(await response.text()).toMatchInlineSnapshot(`"test"`);
});
```

- Docs inconsistency: the original JSONC example contains a `# no nodejs_compat flags here` line (not valid JSONC comment syntax) and the flag is written as `\[`no_nodejs_compat_v2`]` without a link; the exact injected flag set is as stated above.
- Caution: in the Vitest 3 integration (`@cloudflare/vitest-pool-workers` v0.12.x), `isolatedStorage` rolled back storage after each test. The Vitest 4 integration (v0.13.0 and later, and `@cloudflare/vitest-plugin`) ignores the removed `isolatedStorage` and `singleWorker` options at runtime; TypeScript reports them as unknown properties when specified directly in a type-checked `cloudflareTest()` options object literal. Data written by one test remains visible to later tests in the same file unless you clean it up or scope each test to its own records or keys. To share local storage across test files, use `--max-workers=1 --no-isolate`.

### Clean up state between tests in the same file

- Delete only data created by the test: remove test-created D1 rows, KV keys, or R2 objects in `afterEach()`; this preserves schemas and shared fixtures.
- Use unique IDs or key prefixes per test: generate an ID with `crypto.randomUUID()` for Durable Object names (`idFromName()`), KV keys, or R2 object keys, and scope queries and listings to the test's own data.
- Reset local storage between sequential tests: call `reset()` from `cloudflare:test` with `@cloudflare/vitest-pool-workers` v0.15.0 or later, or with `@cloudflare/vitest-plugin`. It clears stored data, including D1 tables and migration history; it does not restore seeded data or clear remote bindings. Reapply D1 migrations in `beforeEach()`, not just once in `beforeAll()` or a setup file.
- Split tests into separate files: with default isolation on, move tests that require independent storage into separate `*.test.ts` files.
- Do not use `reset()` or whole-table deletes between concurrent tests in the same file: cleanup can remove data another test is still using. Set `remoteBindings: false` in `cloudflareTest()` if your configuration uses remote bindings; with a remote D1 binding, SQL writes and deletes affect the remote database.

```ts
import { env } from "cloudflare:workers";
import { afterEach, describe, expect, it } from "vitest";

describe("D1 row cleanup", { concurrent: false }, () => {
	const itemId = crypto.randomUUID();

	afterEach(async () => {
		await env.DB.prepare("DELETE FROM items WHERE id = ?").bind(itemId).run();
	});

	it("writes a test row", async () => {
		await env.DB.prepare("INSERT INTO items (id, name) VALUES (?, ?)")
			.bind(itemId, "first")
			.run();

		const item = await env.DB.prepare("SELECT name FROM items WHERE id = ?")
			.bind(itemId)
			.first();
		expect(item).toEqual({ name: "first" });
	});

	it("does not see the previous test's row", async () => {
		const item = await env.DB.prepare("SELECT name FROM items WHERE id = ?")
			.bind(itemId)
			.first();
		expect(item).toBeNull();
	});
});
```

```ts
import { applyD1Migrations, reset } from "cloudflare:test";
import { env } from "cloudflare:workers";
import { afterEach, beforeEach, describe, expect, it } from "vitest";

describe("local storage reset", { concurrent: false }, () => {
	beforeEach(async () => {
		await applyD1Migrations(env.DB, env.TEST_MIGRATIONS);
	});

	afterEach(async () => {
		await reset();
	});

	it("writes to KV and D1", async () => {
		await env.KV.put("status", "ready");
		await env.DB.prepare("INSERT INTO items (id, name) VALUES (?, ?)")
			.bind("1", "first")
			.run();

		expect(await env.KV.get("status")).toBe("ready");
		expect(await env.DB.prepare("SELECT name FROM items").first()).toEqual({
			name: "first",
		});
	});

	it("starts with empty KV and a fresh D1 table", async () => {
		expect(await env.KV.get("status")).toBeNull();

		const { results } = await env.DB.prepare("SELECT * FROM items").all();
		expect(results).toHaveLength(0);
	});
});
```

The first example assumes local `DB`, `KV`, and `BUCKET` bindings and an `items` table with `id` and `name` text columns; the second assumes a `TEST_MIGRATIONS` binding populated with `readD1Migrations()` whose migrations create an empty `items` table. The official page's first example also exercises a `COUNTER` Durable Object, `KV`, and `BUCKET` with unique IDs; that part is omitted here.
- Source: https://developers.cloudflare.com/workers/testing/vitest-integration/isolation-and-concurrency/ (cloudflare-docs production `e254aca`, fetched 2026-12-10)

## Related

- [configuration.md](./configuration.md)
- [known-issues.md](./known-issues.md)

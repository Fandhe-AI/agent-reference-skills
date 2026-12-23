---
source: https://developers.cloudflare.com/workers/testing/vitest-integration/
---

# Vitest integration overview

Cloudflare recommends the Workers Vitest integration for unit testing Workers and Pages Functions projects. The `@cloudflare/vitest-plugin` Vite plugin runs Vitest tests inside the Workers runtime.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/workers/testing/vitest-integration/write-your-first-test/#define-vitest-configuration.

```ts
import { cloudflareTest } from "@cloudflare/vitest-plugin";
import { defineConfig } from "vitest/config";

export default defineConfig({
	plugins: [
		cloudflareTest({
			wrangler: { configPath: "./wrangler.jsonc" },
		}),
	],
});
```

## Notes

- The integration supports both unit tests and integration tests.
- Provides direct access to Workers runtime APIs and bindings.
- Implements isolated per-test-file storage.
- Runs tests in a local Workers runtime using Miniflare.
- Leverages Vitest's hot-module reloading for near instant reruns.
- Supports projects with multiple Workers.
- Vitest itself (test API, config, mocking): see the vitest skill. This package only provides the Workers runtime pool/plugin.
- Relationship of `@cloudflare/vitest-pool-workers` and `@cloudflare/vitest-plugin`: the overview page only says "If you use `@cloudflare/vitest-pool-workers`, refer to Migrate to Vitest plugin". The migration page states "`@cloudflare/vitest-plugin` replaces `@cloudflare/vitest-pool-workers`. The package API and Vitest configuration are unchanged." See [migrate-to-vitest-plugin.md](./migrate-to-vitest-plugin.md).
### Offline and local binding support

`@cloudflare/vitest-plugin` runs tests inside a local `workerd` runtime. Miniflare simulates many storage and compute bindings without a network connection; other bindings have limited local support or need a remote connection unless you mock them.

| Binding | Offline support in Vitest | Notes and testing strategy |
|---------|---------------------------|----------------------------|
| KV, D1, R2, Durable Objects, Queues, Workflows | Simulated locally | Use `cloudflare:test` helpers to apply D1 migrations, run Durable Object alarms, or inspect Workflows |
| Service Bindings, Rate Limiting | Simulated locally | For service bindings, configure auxiliary Workers under `miniflare.workers` or override handlers with `miniflare.serviceBindings` |
| Email (`send_email`) | Simulated locally, no delivery | Miniflare logs outgoing emails and saves message content and attachments to local files; spy on `send()` to check payloads or mock errors |
| Static Assets (`ASSETS`) | Direct binding calls | Call `env.ASSETS.fetch()` to serve configured local files; `exports.default.fetch()` calls the Worker handler directly and skips asset routing; use `createTestHarness()` to test asset-first routing |
| Images | Limited local simulation | The local simulator supports `.info()` and a subset of transformations (resizing, rotation); use `remote: true` for the full Images API |
| Browser Run | Local Chrome or mock | Local Chrome has limited feature support; for offline CI, cache Chrome before disconnecting and use local test pages, or mock the binding |
| Hyperdrive | Direct connection to a local database | Use `localConnectionString`, or mock your database client; a remote binding uses your deployed Hyperdrive configuration |
| Workers AI, Media Transformations | Remote only (mock offline) | Connect remotely by default; set `remote: true` to suppress the configuration warning; remote calls can incur usage charges |
| Federated credentials, OIDC tokens | No local signer (mock offline) | Inject a fake binding before calling your Worker (see below) |
| Vectorize, mTLS | Remote only (mock offline) | Set `remote: true` to connect; omitting `remote` warns and leaves the binding unavailable |

For the full per-binding breakdown see `../local-development/bindings-per-env.md`.

#### Run tests offline in CI

To run binding tests in CI without Cloudflare credentials or remote usage charges, disable the remote binding proxy and mock calls to remote-only bindings. For a fully offline run, also mock outbound `fetch()` requests (see `mock-outbound-requests.md`) or use local resources; disabling the proxy does not block network access. Set `remoteBindings: false` in `cloudflareTest()` to stop Vitest from starting a remote proxy session. Do not set `remote: false` on Workers AI, Media Transformations, Vectorize, or mTLS bindings: Wrangler rejects it because those bindings have no local implementation. Then use `vi.spyOn()` only if the binding exists on `env`. If a binding is missing, inject a fake binding instead (or use `withEnv()` from `cloudflare:workers`).

```ts
import { cloudflareTest } from "@cloudflare/vitest-plugin";
import { defineConfig } from "vitest/config";

export default defineConfig({
	plugins: [
		cloudflareTest({
			remoteBindings: false,
			wrangler: { configPath: "./wrangler.jsonc" },
		}),
	],
});
```

```ts
import { env, exports } from "cloudflare:workers";
import { afterEach, expect, it, vi } from "vitest";

afterEach(() => {
	vi.restoreAllMocks();
});

it("returns embeddings from the Workers AI mock", async () => {
  const embeddings = {
    shape: [2, 2],
    data: [
      [0.1, 0.2],
      [0.3, 0.4],
    ],
  };
  const run = vi.spyOn(env.AI, "run").mockResolvedValue(embeddings);

  const response = await exports.default.fetch("https://example.com/ai");

  expect(run).toHaveBeenCalledExactlyOnceWith("@cf/baai/bge-base-en-v1.5", {
    text: [
      "This is a story about an orange cloud",
      "This is a story about a llama",
    ],
  });
  expect(await response.json()).toEqual(embeddings);
});

it("returns a mutation ID from the Vectorize mock", async () => {
  const result = { mutationId: "test-mutation" };
  const upsert = vi.spyOn(env.VECTORIZE, "upsert").mockResolvedValue(result);

  const response = await exports.default.fetch("https://example.com/vectorize");

  expect(upsert).toHaveBeenCalledExactlyOnceWith([
    expect.objectContaining({ id: "123" }),
    expect.objectContaining({ id: "456" }),
  ]);
  expect(await response.json()).toEqual(result);
});
```

The test file uses the `/ai` and `/vectorize` routes from the AI and Vectorize Vitest recipe (https://github.com/cloudflare/workers-sdk/tree/main/fixtures/vitest-plugin-examples/ai-vectorize). For integration tests that need full static asset routing or a dedicated mock Worker for a binding, use `createTestHarness()` with `bindingOverrides` (see `../miniflare/test-harness-prepare-test-state.md`).
#### Test federated credentials and OIDC tokens offline

When a binding is `undefined`, there is no method to spy on. Disable remote bindings and pass a fake binding to the handler instead. This test calls the S3 example from the federated credentials overview (https://developers.cloudflare.com/workers/configuration/federated-credentials/) and checks both the requested object and the status the Worker returns.

```ts
import { expect, it, vi } from "vitest";
import worker from "../src/index";

it("reports the S3 status for the latest order", async () => {
	const request = new Request("https://example.com/");
	const getObject = vi.fn().mockResolvedValue(new Response(null, { status: 404 }));
	const fake = { fetch: getObject, handle: vi.fn() };
	const response = await worker.fetch(request, { ORDERS_AWS: fake });

	expect(getObject).toHaveBeenCalledExactlyOnceWith(
		"https://orders-bucket.s3.eu-west-1.amazonaws.com/latest.json",
	);
	expect(await response.json()).toEqual({ s3Status: 404 });
});
```

If your handler imports `env` from `cloudflare:workers` instead of accepting an `env` argument, import `withEnv` from the same module and call `await withEnv({ ORDERS_AWS: fake }, () => worker.fetch(request))`.

For other providers, fake `fetch()`. For the AWS SDK, fake `handle()`. For OIDC tokens, supply a mocked `getToken` that resolves to a dummy string and mock the outbound request.

- `@cloudflare/vitest-plugin` 1.13.2 (npm `latest`) has `vitest` `^4.1.0 || ^5.0.0` as its peer dependency (checked in the published `package.json`); its `exports` map has only `.` and `./types`.
- Source: https://developers.cloudflare.com/workers/testing/vitest-integration/ (cloudflare-docs production `71961e3`, fetched 2026-12-24)

## Related

- [write-your-first-test.md](./write-your-first-test.md)
- [configuration.md](./configuration.md)
- [test-apis.md](./test-apis.md)
- [testing-overview.md](./testing-overview.md)

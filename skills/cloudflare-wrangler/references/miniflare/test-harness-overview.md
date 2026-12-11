---
source: https://developers.cloudflare.com/workers/testing/test-server/
---

# Integration test harness (createTestHarness)

`createTestHarness()` is a Wrangler API for integration testing from any Node.js test runner. It runs one or more Workers from Wrangler projects or Vite projects using the Cloudflare Vite plugin.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/workers/testing/test-server/get-started/.

```ts
import { createTestHarness } from "wrangler";

const server = createTestHarness({
	workers: [{ configPath: "./wrangler.jsonc" }],
});
```

## Notes

- Features: runs production build output from Wrangler or the Cloudflare Vite plugin; dispatches requests and events to one or more Workers; provides access to bindings and local storage; captures logs and diagnostic output from the Workers runtime.
- Complete example (Wrangler variant): https://github.com/cloudflare/workers-sdk/tree/wrangler@4.168.0/fixtures/create-test-harness-example
- API reference lives in the Wrangler API docs (`createTestHarness`).
- Test runner APIs (describe/it/expect): see the vitest skill.
- Renamed in the 2026-12-10 revision: the official "Integration test harness" pages moved from `/workers/testing/test-harness/` to `/workers/testing/test-server/` ("Integration test server"). Each page now has two variants: Wrangler (`createTestHarness()` from `wrangler`, documented on this and the other `test-harness-*` pages) and Cloudflare CLI (`cf`) (`createTestServer()` from `@cloudflare/test-server`, for `cloudflare.config.ts` projects; see `test-server-cf.md` and `test-server-migrate-from-create-test-harness.md`). Wrangler 4.172.1 still exports `createTestHarness`.
- The Wrangler variant's page set additionally gained a "Migrate from createTestHarness()" guide for moving to the `cf` variant.
- Source: https://developers.cloudflare.com/workers/testing/test-server/ (cloudflare-docs production `e254aca`, fetched 2026-12-10)

## Related

- [test-harness-get-started.md](./test-harness-get-started.md)
- [test-harness-configure.md](./test-harness-configure.md)
- [test-harness-prepare-test-state.md](./test-harness-prepare-test-state.md)
- [test-harness-interact-with-workers.md](./test-harness-interact-with-workers.md)
- [test-harness-integrations.md](./test-harness-integrations.md)
- [../commands/api.md](../commands/api.md)

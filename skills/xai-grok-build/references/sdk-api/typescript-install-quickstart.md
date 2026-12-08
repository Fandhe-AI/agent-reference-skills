---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# TypeScript SDK: Installation and Quick Start

Install `@cursor/sdk`, understand runtime support and single-file bundles, and run a first local agent.

## Signature / Usage

```bash
npm install @cursor/sdk
```

```typescript
import { Agent } from "@cursor/sdk";

const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  local: { cwd: process.cwd() },
});

const run = await agent.send("Summarize what this repository does");

for await (const event of run.stream()) {
  console.log(event);
}
```

### Single-file bundles and compiled executables

```bash
bun build --compile main.ts --outfile my-agent
```

## Options / Props

| Entry | Contents |
| :--- | :--- |
| `@cursor/sdk/bundled` | Everything `@cursor/sdk` exports. |
| `@cursor/sdk/bundled/sqlite` | `SqliteLocalAgentStore`, matching `@cursor/sdk/sqlite`. |

## Notes

- The package name starts with `@`. The bare `cursor/sdk` doesn't exist on npm.
- Requires Node.js 22.13 or later. Ships per-platform `@cursor/sdk-<os>-<arch>` binaries for sandboxing and ripgrep, so it is a Node-first package.
- Importing `@cursor/sdk` does not eagerly load the local agent stack. The local executor loads on the first local `acquire`.
- `@cursor/sdk` publishes self-contained `.d.ts` files. After upgrading, re-run your typecheck.
- The default build loads parts of itself lazily at runtime; single-file bundlers can't follow those loads, so a compiled app can fail on first `Agent.create()` with an error like `Cannot find module './986.js'`. The SDK also ships a flat, single-file build with the same public API. Under Bun, `@cursor/sdk` resolves to the flat build on its own.
- The flat build runs on Bun, including executables from `bun build --compile`. It loads on Node too, but the SQLite store is unavailable there, so configure `JsonlLocalAgentStore` through `local.store` or `Agent.create()` throws a `ConfigurationError`.
- `zod`, `@bufbuild/protobuf`, and the `@connectrpc/*` packages resolve from your own install.
- Native binaries can't live inside a JavaScript bundle. Place `node_modules/@cursor/sdk-<os>-<arch>/` next to your compiled executable and the SDK finds it there. Without it, search falls back to `rg` on `PATH`, and enabling `sandboxOptions` throws a `ConfigurationError`.
- The quickstart agent approves tool calls automatically: the default local agent runs tool calls (shell, edit, write, etc.) without asking for approval in headless mode. To gate tool calls, configure hooks (such as `beforeShellExecution` or `preToolUse`) or run with `local.sandboxOptions.enabled: true`.
- Each event is a discriminated `SDKMessage`. For a one-shot prompt see `Agent.prompt()`.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-07)

## Related

- [Overview](./overview.md)
- [Creating agents](./typescript-create-agent.md)
- Runs and streaming (https://docs.grok.com/build/agents-window/sdk/typescript; added to this skill in a later split PR)
- Sandbox, auto-review and hooks (https://docs.grok.com/build/agents-window/sdk/typescript; added to this skill in a later split PR)

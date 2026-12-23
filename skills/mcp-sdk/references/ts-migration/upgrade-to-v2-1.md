---
source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/migration/upgrade-to-v2.md
---

# Upgrading from v1.x to v2 (1/2)

## Signature / Usage

This page covers the quick path, the codemod, and the manual changes for packaging, imports and transports, the low-level protocol and `ctx`, server registration, and HTTP headers. [Upgrade to v2 (2/2)](./upgrade-to-v2-2.md) covers errors, auth, types and schemas, behavioral changes, enhancements, unchanged APIs, and where to get help.

This guide covers upgrading from `@modelcontextprotocol/sdk` (v1.x) to the v2 packages. It is written for shell-capable agents and humans alike: run the codemod first, then work through the manual sections for what the codemod can't rewrite.

If you are already on v2 and want to adopt the **2026-07-28 protocol revision**, see [support-2026-07-28.md](./support-2026-07-28.md) instead.

### TL;DR — quick path

1. **Prerequisites.** Node.js 20+. v2 is ESM-first but ships a CommonJS build too, so both `import` and `require('@modelcontextprotocol/…')` resolve natively.
2. **Run the codemod.**
    ```bash
    npx @modelcontextprotocol/codemod@latest v1-to-v2 .
    ```
    Run it at the **package root** (`.`), not `./src` — it also rewrites `package.json`, and real projects import the SDK from `test/`, `scripts/`, and fixtures too.
3. **Grep for markers.** Anything the codemod recognized but could not safely rewrite is marked in place:
    ```bash
    grep -rn '@mcp-codemod-error' .
    ```
4. **Type-check.** `tsc --noEmit` (or your build). Remaining errors map to the [manual sections](#manual-changes-what-the-codemod-does-not-handle) below.
5. **Format.** The codemod rewrites the AST without reformatting — run your formatter on the changed files (`prettier --write` / `eslint --fix` / `biome format --write`); the codemod prints the exact command after it runs.
6. **Run your tests.**
7. **Decide whether to serve the 2026-07-28 revision.** The upgrade alone does not: a server that still calls `server.connect(new StdioServerTransport())` or hands requests to a `*StreamableHTTPServerTransport` serves 2025-era clients only, and a client pinned to 2026-07-28 cannot connect to it. To serve both, move the entry point to `serveStdio(() => createServer())` or `createMcpHandler(() => createServer())`. A server that uses HTTP sessions keeps its transport for 2025-era clients and routes to it with `isLegacyRequest`, in front of `createMcpHandler(factory, { legacy: 'reject' })`. `createMcpHandler` checks no `Host` or `Origin` header, so a server that set `enableDnsRebindingProtection` mounts host and origin validation in front of it; see [Serving the 2026-07-28 revision](./support-2026-07-28.md#serving-the-2026-07-28-revision).

Migrating a large codebase gradually instead of in one pass? See [Migrating in stages (large codebases)](#migrating-in-stages-large-codebases).

### What the codemod handles

The codemod ([`@modelcontextprotocol/codemod`](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/README.md)) mechanically applies every rename whose mapping is fixed. The mappings are the **source of truth** — they live in the codemod package and are not reproduced here:

| Mapping | Source file |
| --- | --- |
| `@modelcontextprotocol/sdk/...` import paths → v2 packages | [`mappings/importMap.ts`](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/src/migrations/v1-to-v2/mappings/importMap.ts) |
| Symbol renames (`McpError` → `ProtocolError`, `JSONRPCError` → `JSONRPCErrorResponse`, …) | [`mappings/symbolMap.ts`](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/src/migrations/v1-to-v2/mappings/symbolMap.ts) |
| `setRequestHandler(Schema, …)` → `setRequestHandler('method/string', …)` | [`mappings/schemaToMethodMap.ts`](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/src/migrations/v1-to-v2/mappings/schemaToMethodMap.ts) |
| `extra.*` → `ctx.mcpReq.*` / `ctx.http?.*` property remap | [`mappings/contextPropertyMap.ts`](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/src/migrations/v1-to-v2/mappings/contextPropertyMap.ts) |

In addition the codemod:

- Updates `package.json` dependencies (`@modelcontextprotocol/sdk` → the v2 packages your imports actually use).
- Rewrites `.tool()` / `.prompt()` / `.resource()` to `registerTool` / `registerPrompt` / `registerResource` and wraps `inputSchema` / `outputSchema` / `argsSchema` / `uriSchema` raw Zod shapes with `z.object()`, adding `import { z } from 'zod'` when the file has no `z` binding.
- Drops the result-schema argument from `client.request()` / `client.callTool()` for spec methods.
- Routes the spec Zod `*Schema` constants imported from `sdk/types.js` to `@modelcontextprotocol/core` (mixed imports are split; `.parse()` / `.safeParse()` calls are left untouched). Task-handler schema constants (`GetTaskRequestSchema` etc.) used as `setRequestHandler` args are **not** rewritten — the experimental tasks feature was removed (SEP-2663), so each such registration is marked with an action-required diagnostic instead (see [Experimental tasks interception removed](./upgrade-to-v2-2.md#experimental-tasks-interception-removed)).
- Renames `ErrorCode` → `ProtocolErrorCode` and routes the local-only members (`RequestTimeout`, `ConnectionClosed`) to `SdkErrorCode` — rewriting an all-SDK condition's `instanceof ProtocolError` guard to `SdkError`, and marking guards that mix the two enums.
- Renames every `StreamableHTTPError` reference to `SdkHttpError` and adds the import (constructor calls are marked for review — argument shape changed).
- Replaces `IsomorphicHeaders` with the Web Standard `Headers` type and drops the import (a warning notes `Headers` uses `.get()`/`.set()`, not bracket access).
- Rewrites `SchemaInput<T>` → `StandardSchemaWithJSON.InferInput<T>`.
- Renames `RequestHandlerExtra` → `ServerContext` / `ClientContext` and the `extra` parameter to `ctx`.
- Rewrites `vi.mock` / `jest.mock` and dynamic `import()` paths.
- Renames the `ResourceTemplate` **type** imported from `@modelcontextprotocol/sdk/types.js` to `ResourceTemplateType` (the spec wire type). The `ResourceTemplate` URI-template helper **class** from `server/mcp.js` keeps its name and is not renamed.
- Drops `@modelcontextprotocol/sdk/server/zod-compat.js` imports.
- Inverts optional completable nesting — `completable(schema.optional(), cb)` becomes `completable(schema, cb).optional()` (see [Standard Schema objects](#standard-schema-objects-raw-shapes-deprecated)); shapes it cannot invert get an `@mcp-codemod-error` marker.
- Rewrites `Protocol` / `mergeCapabilities` imports from `shared/protocol.js` to the client or server package root, like the module's other symbols.

### What the codemod does NOT handle

Each of these maps to a manual section below. The codemod marks every site it recognized but could not safely rewrite with an `@mcp-codemod-error` comment.

- **Node 20 / ESM** — pre-flight, not a code rewrite. → [Packaging & runtime](#packaging--runtime)
- **Header-read `.get()` rewrite** — `IsomorphicHeaders` is renamed to `Headers` and `extra.requestInfo?.headers[…]` is remapped to `ctx.http?.req?.headers[…]`, but converting that bracket access to `.get()` is manual. (Headers you _pass in_ via `requestInit.headers` need no rewrite — plain objects remain valid.) → [HTTP & headers](#http--headers)
- **`ctx.mcpReq.send()` schema-arg drop** — the codemod drops the schema arg from `client.request()` / `client.callTool()` but leaves nested `ctx.mcpReq.send()` calls alone. → [Low-level protocol](#low-level-protocol--handler-context-ctx)
- **OAuth error-class consolidation** — `instanceof InvalidGrantError` → `OAuthError` + `OAuthErrorCode` is a judgment rewrite. → [Auth](./upgrade-to-v2-2.md#auth)
- **`SdkErrorCode` branch selection** — the codemod renames `StreamableHTTPError` → `SdkHttpError`; deciding which `SdkErrorCode` branch a given catch should match is judgment. → [Errors](./upgrade-to-v2-2.md#errors)
- **Namespace schema access** — `import * as t from '…/types.js'` + `t.CallToolResultSchema.parse(…)` can't be split per-symbol; the codemod flags it action-required — re-import the schema from `@modelcontextprotocol/core` by hand. → [Types & schemas](./upgrade-to-v2-2.md#types--schemas)
- **Import-less (injected) SDK surfaces** — the codemod is import-driven: a file that receives the SDK surface as a parameter (dependency injection, factory seams) and has no SDK import is never rewritten, and the v1 idioms there fail at **runtime**, not compile time — e.g. the v1 schema-first `setRequestHandler(Schema, …)` form throws a `TypeError` at registration. Grep such seams for v1 API tokens beyond import statements (`setRequestHandler(`, `ErrorCode.`, `extra.`) and apply the [handler-registration](#setrequesthandler--setnotificationhandler-use-method-strings) and [Errors](./upgrade-to-v2-2.md#errors) sections by hand. → [Low-level protocol](#low-level-protocol--handler-context-ctx)
- **Behavioral adaptation** — list auto-aggregation, capability empties, lazy validator compilation, output-schema validation rules. → [Behavioral changes](./upgrade-to-v2-2.md#behavioral-changes)

### Manual changes (what the codemod does not handle)

#### Packaging & runtime

The single `@modelcontextprotocol/sdk` package is split:

| v1 | v2 |
| --- | --- |
| `@modelcontextprotocol/sdk` | `@modelcontextprotocol/client` (client implementation) |
| | `@modelcontextprotocol/server` (server implementation) |
| | `@modelcontextprotocol/core` (public Zod `*Schema` constants) |
| | `@modelcontextprotocol/core-internal` (internal — never import directly) |
| Built-in HTTP framework support | `@modelcontextprotocol/node` / `@modelcontextprotocol/express` / `@modelcontextprotocol/hono` / `@modelcontextprotocol/fastify` |

`@modelcontextprotocol/client` and `@modelcontextprotocol/server` both re-export shared types from `@modelcontextprotocol/core-internal`, so import types and error classes from whichever package you already depend on. `@modelcontextprotocol/core-internal` is `private: true` and is not published — **do not import from it directly.** `@modelcontextprotocol/core` is the public Zod-schema package (raw `*Schema` constants only); see [Zod `*Schema` constants moved to `@modelcontextprotocol/core`](./upgrade-to-v2-2.md#zod-schema-constants-moved-to-modelcontextprotocolcore) below.

After the codemod runs, review the manifest summary it prints: the swap rewrites the **nearest** manifest found walking up from the target directory — one manifest total. Workspace-member manifests in a monorepo are never modified; instead the codemod lists each member that still declares the v1 SDK together with the exact dependency changes it needs (remove the v1 entry, add the v2 packages that member's imports use) — apply those edits yourself, then install. The v2 additions are computed from the final import state of each package's sources, so already-migrated sources still receive the v2 packages they need when the v1 dependency is removed. In a hoisted monorepo (members without their own SDK dependency), member usage counts toward the manifest that declares the v1 SDK, and the summary notes which members contributed. See [Monorepo workspace members](#monorepo-workspace-members) for how to decide each member's packages.

##### Monorepo workspace members

Declare in every member exactly what its own sources import: files importing `@modelcontextprotocol/server` (or its subpaths) need `@modelcontextprotocol/server`; client imports need `@modelcontextprotocol/client`; raw `*Schema` constants need `@modelcontextprotocol/core`; a framework adapter import (`@modelcontextprotocol/express` etc.) needs the adapter package **plus the framework itself** in that member (the adapter declares it as a peer dependency). Place a package in `dependencies` when shipped runtime code imports it and in `devDependencies` when only tests, fixtures, or local tooling do — when in doubt, use the section where the member previously declared `@modelcontextprotocol/sdk`.

A member that never declared the v1 SDK and resolved it through the root can keep root-level declarations (the codemod's root rewrite already adds the union of the contributing members' v2 packages — its hoisting note names them) or move to per-member declarations; per-member is recommended, since the v2 package split makes each member's actual needs explicit. To answer "which packages does this member need" directly, run the codemod against that member's directory with `--dry-run`: the manifest summary is computed from that member's own imports. (The authoritative import-path routing lives in the codemod's [mapping file](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/src/migrations/v1-to-v2/mappings/importMap.ts).)

The framework adapter packages declare their framework as a **peer dependency** (`express`, `hono`, `fastify`); v1 shipped them as direct deps. The codemod adds the `@modelcontextprotocol/*` packages your imports use, but does not add the framework peer — install it explicitly (`pnpm add express` etc.). `@modelcontextprotocol/node` depends on `@hono/node-server` at runtime (Node HTTP ↔ Web Standard conversion) and installs `hono` as a regular dependency only because `@hono/node-server` requires it as a peer — the adapter does not use the `hono` framework itself.

v2 requires **Node.js 20+**. It is ESM-first but ships a **CommonJS build alongside ESM**, so CommonJS projects can `require('@modelcontextprotocol/…')` directly — no dynamic `import()` shim required.

Repo-local tooling that encodes the literal v1 package name — dependency-pin lints, version allowlists, CI checks, scripts — fails after the manifest swap and is invisible to the codemod (it rewrites sources and manifests, not bespoke gates). Grep for `@modelcontextprotocol/sdk` outside `src/` before declaring the migration done. While grepping, also remove v1-era double casts on SDK types (`as unknown as Transport` and similar, usually annotated to a v1 issue) — v2's types satisfy those contracts directly, and a surviving cast keeps suppressing type checking that would otherwise catch real errors.

Tooling that pins SDK **dist text** (reading a constant out of a built file with `require.resolve` + a regex) breaks in two stacked ways: the literal usually lives in a content-hashed sibling chunk (`dist/sse-<hash>.mjs`), not the subpath's entry module, so fixed-path reads do not survive a rebuild — scan the package's `dist/` directory for the literal instead; and the emitted quote style differs from v1, so a quote-anchored pattern misses silently — match either quote. The build layout also changed: v2 emits `.mjs`/`.cjs` siblings in a flat `dist/`, so v1's `/dist/cjs/` ↔ `/dist/esm/` flavor-pair path swaps have no equivalent.

##### Registry availability

All v2 packages are published on the public npm registry. Two notes:

- As of `2.0.0-beta.1` all v2 packages share one version number (earlier alphas did not). The codemod writes ranges that match what is published, so prefer its manifest output over hand-pinning every package.
- Environments that resolve through a corporate or private registry mirror may not have synced the newer scoped packages yet (the symptom is "not found" for a package that exists on npmjs.org). Point the install at the public registry (`npm install --registry=https://registry.npmjs.org/` or the equivalent `.npmrc` entry), ask your mirror's operators to sync the `@modelcontextprotocol` scope, or — where neither is possible — build a tarball from a checkout of this repository (`pnpm install && pnpm build`, then `pnpm pack` in the package directory) and reference it with a committed `file:` dependency.

##### CommonJS test runners (Jest)

v2 ships a CommonJS build, so CJS test runners resolve the packages natively through the `require` export condition — Jest (including `next/jest` setups) no longer needs a `moduleNameMapper` workaround to import `@modelcontextprotocol/*`. If you carried a v1-era mapping that pinned these packages to their `dist/*.mjs` files, remove it. Vitest and native Node ESM are unaffected.

##### Bundlers: nested `zod` copies in zod@3-pinned monorepos

v1's `zod ^3.25 || ^4.0` peer range deduplicated onto a workspace's hoisted zod@3. The v2 packages depend on `zod ^4.2.0`, so in a workspace that pins zod@3 the dependency cannot dedupe — each installed v2 package resolves its own nested zod@4 copy. Two bundler consequences:

- **Path-substring vendor pins capture the nested copies.** Bundler rules that match zod by module path — `manualChunks` pins, vendor-chunk matchers, bundle budgets keyed on a `zod/` path segment — also match `@modelcontextprotocol/*/node_modules/zod`, which can pull the nested copies into an eagerly-loaded vendor chunk and trip a budget gate. Exclude the SDK-nested paths from such pins so the copies ride with the SDK's own (typically lazy) chunks.
- **Ballpark size cost.** Measured on a large production SPA, adding the v2 client and server packages (with their nested zod@4 copies) alongside a hoisted zod@3 cost roughly +83 KB gzipped of total JS (about +0.7% whole-app). Upgrading the workspace to `zod ^4.2.0` re-dedupes and removes the duplication.

##### Migrating in stages (large codebases)

The v1 package and the v2 packages have **different names**, so both can be installed in one manifest at the same time — nothing forces a one-shot swap. The safe order for an incremental migration: (1) add the v2 packages (and the `zod ^4.2.0` bump) while **keeping** `@modelcontextprotocol/sdk`; (2) rewrite sources incrementally, directory-by-directory or package-by-package; (3) remove the v1 dependency only when nothing imports it any more (`grep -rn "@modelcontextprotocol/sdk" --include="*.ts"`, plus a look at `package.json`). The inverse order strands files: swapping the manifest first leaves every not-yet-rewritten import failing module resolution (TS2307) until it is updated.

Two caveats for the transition window. First, a codemod run against a subdirectory still updates the nearest manifest walking up — including removing the v1 dependency — so during a staged pass review or revert that edit until the final stage (or preview with `--dry-run`). Second, v1 and v2 modules each have their own classes and types: objects must not flow between v1-imported and v2-imported code (`instanceof` and nominal types do not cross — the same boundary described for dual-role processes in [Errors](./upgrade-to-v2-2.md#errors)), so stage along process or transport boundaries where the two sides share only the wire format; the two sides negotiate a protocol version through the ordinary 2025-era `initialize` handshake and settle on the newest revision both packages support (currently 2025-11-25 — published v1 1.29.x and v2 ship the same supported-version list).

Dependencies you do not control (vendored fixtures, third-party packages) that still declare `@modelcontextprotocol/sdk` resolve their own v1 copy and need no action. For `peerDependencies` declarations, keep the v1 package installed to satisfy the range — or point the name at a chosen version via your package manager's `overrides`/`resolutions` — until those packages migrate. The same boundary rule applies: objects must not flow between their v1-imported code and your v2-imported code.

**Dependencies that compile against the host's v1 SDK.** A stricter variant of the above: a workspace or vendored package that ships TypeScript **source** importing `@modelcontextprotocol/sdk` — resolved from the host's `node_modules` rather than its own — pins the host. Keep the v1 package installed as a real dependency (not merely a surviving transitive) until that package migrates. The host files that construct or hand objects to such a package are part of its v1 boundary and must stay on v1 imports — and the codemod cannot see that distinction: it rewrites them like any other file (e.g. converting a `setRequestHandler(Schema, …)` call into the v2 method-string form against what is still a v1 `Server`, which then fails at runtime). Run the codemod with `--ignore` glob patterns covering those interfacing files, and migrate them together with the dependency later. The boundary rule above applies unchanged: objects from the dependency's v1 modules must never flow into v2-imported code.

##### Library authors: peer-depending on the SDK

If your package declares `@modelcontextprotocol/sdk` as a `peerDependency`, the v2 packages are differently **named**, so swapping the peer declaration is itself a breaking change for every consumer — ship it as a semver-major. You can migrate ahead of your consumers only if no SDK object crosses your public API (the v1/v2 boundary rule above applies to your exports too: a v1-constructed `Client` or error instance handed to v2-importing consumer code fails `instanceof` and nominal checks). Until your consumers migrate, they can keep resolving your peer range with the v1 package installed alongside their own v2 packages — the two coexist under different names.

#### Imports & transports

The codemod rewrites every `@modelcontextprotocol/sdk/...` import path via [`importMap.ts`](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/src/migrations/v1-to-v2/mappings/importMap.ts). A few transports need a decision the codemod can't make:

- **`StreamableHTTPServerTransport` → which runtime?** The codemod renames it to `NodeStreamableHTTPServerTransport` from `@modelcontextprotocol/node`. If you deploy to a web-standard runtime (Cloudflare Workers, Deno, Bun), use `WebStandardStreamableHTTPServerTransport` from `@modelcontextprotocol/server` instead. **Decision rule:** if your handler receives a Node `IncomingMessage` / `ServerResponse`, use `@modelcontextprotocol/node`; if it receives a web-standard `Request` and returns a `Response`, use `@modelcontextprotocol/server`.
- **stdio transports moved to a `./stdio` subpath.** Import `StdioClientTransport`, `getDefaultEnvironment`, `DEFAULT_INHERITED_ENV_VARS`, and `StdioServerParameters` from `@modelcontextprotocol/client/stdio`; import `StdioServerTransport` from `@modelcontextprotocol/server/stdio`. The package root barrels do **not** export these (the root entries are runtime-neutral so browser/Workers bundlers can consume them). The stdio utilities `ReadBuffer`, `serializeMessage`, `deserializeMessage` stay in the root barrel.
- **Zod `*Schema` constants → `@modelcontextprotocol/core`.** A mixed `import { CallToolResult, CallToolResultSchema } from '…/types.js'` is split by the codemod — see [Types & schemas](./upgrade-to-v2-2.md#types--schemas).

    ```typescript
    // v1
    import { StdioClientTransport } from '@modelcontextprotocol/sdk/client/stdio.js';
    // v2
    import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';
    ```

- **`SSEServerTransport`** is removed. Migrate to Streamable HTTP. A frozen v1 copy is available from `@modelcontextprotocol/server-legacy/sse` as a temporary bridge.
- **`WebSocketClientTransport`** is removed (WebSocket is not a spec transport). Use `StreamableHTTPClientTransport` for remote servers or `StdioClientTransport` for local servers; the `Transport` interface is exported if you need a custom implementation.
- **`InMemoryTransport`** is now exported from `@modelcontextprotocol/client` and `@modelcontextprotocol/server` (both re-export it). The two packages bundle separate copies with private state, so the halves of a linked pair must come from the **same package's** import — pick one package per file (per linked pair) rather than mixing the client's `InMemoryTransport` with the server's:

    ```typescript
    // v1
    import { InMemoryTransport } from '@modelcontextprotocol/sdk/inMemory.js';
    // v2
    import { InMemoryTransport } from '@modelcontextprotocol/server'; // or /client
    ```

- **`EventStore`, `StreamId`, `EventId`** are exported from `@modelcontextprotocol/server` only (v1 re-exported them alongside the transport from `sdk/server/streamableHttp.js`; `@modelcontextprotocol/node` does not).
- **Client fetch middleware moved to the root barrel.** `createMiddleware`, `applyMiddlewares`, `withLogging`, `withOAuth`, and the `Middleware` type (v1: `sdk/client/middleware.js`) are now exported from `@modelcontextprotocol/client` directly, as is `FetchLike` (v1: `sdk/shared/transport.js`). The call signatures are unchanged from v1 (`Middleware` is still `(next: FetchLike) => FetchLike`) — only the import path changes.
- **Server auth split.** Resource Server helpers (`requireBearerAuth`, `mcpAuthMetadataRouter`, `getOAuthProtectedResourceMetadataUrl`, `OAuthTokenVerifier`) → `@modelcontextprotocol/express`; the runtime-neutral core (`requireBearerAuth` for web-standard `fetch` hosts, `verifyBearerToken`, `bearerAuthChallengeResponse`, `OAuthTokenVerifier`, and the discovery serving `oauthMetadataResponse` / `buildOAuthProtectedResourceMetadata` / `getOAuthProtectedResourceMetadataUrl`) is also exported from `@modelcontextprotocol/server`. Authorization Server helpers (`mcpAuthRouter`, `OAuthServerProvider`, `ProxyOAuthServerProvider`, `allowedMethods`, `authenticateClient`, `metadataHandler`, `createOAuthMetadata`, `authorizationHandler` / `tokenHandler` / `revocationHandler` / `clientRegistrationHandler`) → `@modelcontextprotocol/server-legacy/auth` (deprecated, frozen v1 copy); migrate AS to a dedicated IdP/OAuth library. `AuthInfo` is now re-exported by `@modelcontextprotocol/client` and `@modelcontextprotocol/server`.

    The codemod's [`importMap.ts`](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/src/migrations/v1-to-v2/mappings/importMap.ts) routes every `…/server/auth/**` deep path (including `…/server/auth/middleware/{bearerAuth,allowedMethods,clientAuth}.js`, `…/server/auth/handlers/*.js`, `…/server/auth/providers/proxyProvider.js`) to `@modelcontextprotocol/server-legacy/auth`, and `…/server/express.js` / `…/server/middleware/hostHeaderValidation.js` to `@modelcontextprotocol/express`. The AS→`server-legacy` routing is conservative — re-point RS-only call sites (`requireBearerAuth`, `mcpAuthMetadataRouter`) at `@modelcontextprotocol/express` by hand. Staying on the frozen `server-legacy/auth` copy is a supported interim choice when you deliberately want the v1 middleware behavior. If you re-point at `@modelcontextprotocol/express` by hand, also add that package — plus its `express` peer dependency — to your manifest: the codemod's manifest summary reflects only the imports it wrote, not re-points you make afterwards.

#### Low-level protocol & handler context (`ctx`)

The second parameter to every request handler — previously the flat `RequestHandlerExtra` object named `extra` — is now a structured **context** object named `ctx`. This is the `ctx` that appears throughout the rest of this guide.

The codemod renames the parameter and remaps property access via [`contextPropertyMap.ts`](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/src/migrations/v1-to-v2/mappings/contextPropertyMap.ts). A few mappings need optional-chaining adjustment (the `http` group is `undefined` on stdio):

| v1 (`extra.*`) | v2 (`ctx.*`) | Note |
| --- | --- | --- |
| `extra.signal` | `ctx.mcpReq.signal` | |
| `extra.requestId` | `ctx.mcpReq.id` | |
| `extra._meta` | `ctx.mcpReq._meta` | |
| `extra.sendRequest(...)` | `ctx.mcpReq.send(...)` | |
| `extra.sendNotification(...)` | `ctx.mcpReq.notify(...)` | |
| `extra.sessionId` | `ctx.sessionId` | |
| `extra.authInfo` | `ctx.http?.authInfo` | optional — `undefined` on stdio |
| `extra.requestInfo` | `ctx.http?.req` | a standard Web `Request`; `ServerContext` only |
| `extra.closeSSEStream` | `ctx.http?.closeSSE` | `ServerContext` only; the member itself is also optional — defined only when the transport has an `eventStore` AND the client's negotiated protocol version supports resumable close (2025-11-25+); an `eventStore` transport serving a 2025-06-18 client still leaves it `undefined`. Call as `ctx.http?.closeSSE?.()` |
| `extra.closeStandaloneSSEStream` | `ctx.http?.closeStandaloneSSE` | `ServerContext` only; member optional as above — `ctx.http?.closeStandaloneSSE?.()` |
| `extra.taskStore` / `taskId` / `taskRequestedTtl` | _removed_ | see [Experimental tasks](./upgrade-to-v2-2.md#experimental-tasks-interception-removed) |

The transport-level seam behind `ctx.http?.authInfo` is unchanged from v1: a transport that passes `{ authInfo }` as the second argument to `onmessage(message, extra)` — e.g. an `InMemoryTransport` test seam — still surfaces it as `ctx.http?.authInfo` on any transport, and `ctx.http` is defined whenever `authInfo` is supplied, even without an HTTP transport.

`BaseContext` is the common base; `ServerContext` and `ClientContext` extend it. None of the three takes type parameters — v1's `RequestHandlerExtra<TRequest, TNotification>` arguments selected request/notification unions that the v2 context carries intrinsically, so their removal loses no type information; review only handlers that passed custom (non-standard) unions, whose `sendRequest` / `sendNotification` typing was narrowed by them. `ServerContext.mcpReq` adds convenience methods that replace calling `server.*` from inside a handler:

| `ctx.mcpReq.*` (new) | Replaces (inside a handler) |
| --- | --- |
| `ctx.mcpReq.log(level, data, logger?)` | `server.sendLoggingMessage(...)` — ⚠ **`@deprecated`**, see [§Deprecated in v2](#deprecated-in-v2-sep-2577); the notification also becomes request-related on every era — see [§`ctx.mcpReq.log()` is request-related on every era](./upgrade-to-v2-2.md#ctxmcpreqlog-is-request-related-on-every-era) |
| `ctx.mcpReq.elicitInput(params, options?)` | `server.elicitInput(...)` |
| `ctx.mcpReq.requestSampling(params, options?)` | `server.createMessage(...)` — ⚠ **`@deprecated`**, see [§Deprecated in v2](#deprecated-in-v2-sep-2577) |

##### Deprecated in v2 (SEP-2577)

The roots, sampling, and logging subsystems are deprecated as of protocol version 2026-07-28 (SEP-2577). Everything below is **still fully functional in v2** and marked `@deprecated` for removal in a later major; on a 2026-07-28 connection prefer the [multi-round-trip `input_required` pattern](./support-2026-07-28.md#multi-round-trip-requests) instead.

- **Runtime APIs**: `Server.createMessage` / `listRoots` / `sendLoggingMessage`, `McpServer.sendLoggingMessage`, `Client.setLoggingLevel` / `sendRootsListChanged`, and the `ctx.mcpReq.log` / `ctx.mcpReq.requestSampling` handler-context helpers. Outside a handler, `McpServer` users reach the `Server.*` methods via the unchanged [`mcpServer.server` accessor](./upgrade-to-v2-2.md#unchanged-apis).
- **Capability fields**: the `roots`, `sampling`, and `logging` capability schema fields.
- **Type stacks**: the full Logging stack (`LoggingLevel`, `SetLevelRequest`, `LoggingMessageNotification` and params), the full Sampling stack (`CreateMessageRequest`/`Result`, `SamplingMessage`, `ModelPreferences`/`ModelHint`, `ToolChoice`, `ToolUseContent`/`ToolResultContent`, the `includeContext` enum values), and the full Roots stack (`Root`, `ListRootsRequest`/`Result`, `RootsListChangedNotification`).
- **`registerClient`** (Dynamic Client Registration) — deprecated via spec PR [modelcontextprotocol#2858](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2858) rather than SEP-2577 (listed here because the `@deprecated` annotations landed in the same sweep); prefer Client ID Metadata Documents per SEP-991.

The deprecation is annotation-only — JSDoc `@deprecated` markers were added, nothing else: every deprecated runtime API keeps its v1 call signature (e.g. `Server.sendLoggingMessage(params, sessionId?)` keeps the two-argument form) and its wire behavior, and remains functional for at least the twelve-month deprecation window.

##### `setRequestHandler` / `setNotificationHandler` use method strings

The low-level handler registration takes a **method string** instead of a Zod schema. The codemod rewrites every spec-method registration via [`schemaToMethodMap.ts`](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/src/migrations/v1-to-v2/mappings/schemaToMethodMap.ts).

```typescript
// v1
server.setRequestHandler(CallToolRequestSchema, async (request, extra) => { ... });
// v2
server.setRequestHandler('tools/call', async (request, ctx) => { ... });
```

**Custom (non-spec) methods** use the 3-arg form `(method, { params, result? }, handler)` where `params` and `result` are any [Standard Schema](https://standardschema.dev). The handler receives the parsed `params` directly (not the full request envelope); `_meta` is at `ctx.mcpReq._meta`. The 3-arg notification handler is `(params, notification) => void`.

```typescript
server.setRequestHandler('acme/search', { params: SearchParams, result: SearchResult }, async (params, ctx) => { ... });
```

The custom form also covers **spec method names carried with custom payloads**: a v1 integration that reused a spec method string for its own payload shape (e.g. `notifications/message` notifications carrying a proprietary params object) registers it with the 3-arg form and its own schema. The overloads are selected by the arguments' shape, not by the method name — a schemas object as the second argument always selects the custom form, which validates against **your** schema (the spec schema is not applied) and hands the handler the parsed params rather than the envelope.

**Spec notifications** use the 2-arg form `setNotificationHandler(method, handler)`. Unlike the 3-arg custom form, the spec-form handler receives the **full notification envelope** (`{ method, params }`), parsed against the spec schema — read `notification.params`:

```typescript
client.setNotificationHandler('notifications/tools/list_changed', async notification => {
    console.log(notification.method, notification.params);
});
```

The two overloads are selected by the method string's **type**: the spec form binds the method to the `NotificationMethod` union (`RequestMethod` on the request side — both exported), so a method string computed at runtime must be typed as `NotificationMethod` to select it; an untyped `string` lands on the custom-schema overload and fails to compile without a schemas argument. `Parameters<Client['setNotificationHandler']>[0]` also resolves to the custom `string` overload by design — name `NotificationMethod` directly instead. The request side has the same trap one slot over: `Parameters<Client['setRequestHandler']>` (and `typeof`-indexed casts over the overload set) resolve against the 3-arg custom-method overload, so index `[1]` is the `{ params, result }` schemas object, **not** the handler — v1 signature-erasing handler casts derived positionally change meaning with no runtime symptom. Name the exported types (`RequestMethod` and your own handler/param types) instead of deriving them positionally. Generic helpers that v1 parameterized on a notification schema need this conversion by hand; the codemod only warns on them.

**Handler returns are spec-typed.** In v1 the handler's return type flowed from the schema you registered; v2 types it from the method name (`'tools/list'` → `ListToolsResult`, and so on). Tool tables kept as plain object literals surface two recurring compile errors: an unannotated literal widens `type: 'object'` to `string` and no longer satisfies the spec type's `type: 'object'` literal member (fix: `type: 'object' as const`, or annotate the table as `Tool[]`); and a heterogeneous table whose inferred union carries `prop?: undefined` members does not satisfy the spec types' `Record<string, JSONValue>` index signatures, since `undefined` is not a `JSONValue` (fix: annotate the handler's return type — `async (req): Promise<ListToolsResult> => …` — or the table itself, so each literal is checked against the target type instead of being inferred and widened first).

##### `request()`, `ctx.mcpReq.send()`, and `callTool()` no longer require a schema for spec methods

For **spec** methods, drop the result-schema argument; the SDK resolves it from the method name. The codemod drops it from `client.request()` and `client.callTool()`; drop it from `ctx.mcpReq.send()` by hand.

```typescript
// v1
import { CreateMessageResultSchema } from '@modelcontextprotocol/sdk/types.js';
server.setRequestHandler(CallToolRequestSchema, async (request, extra) => {
    const r = await extra.sendRequest({ method: 'sampling/createMessage', params: { ... } }, CreateMessageResultSchema);
    return { content: [{ type: 'text', text: 'done' }] };
});

// v2
server.setRequestHandler('tools/call', async (request, ctx) => {
    const r = await ctx.mcpReq.send({ method: 'sampling/createMessage', params: { ... } });
    return { content: [{ type: 'text', text: 'done' }] };
});
```

For **custom (non-spec)** methods, keep the result-schema argument: `await client.request({ method: 'acme/search', params }, SearchResult)` — only drop the schema when calling a spec method.

**Forwarding arbitrary methods (gateways / proxies).** Dropping the schema changes semantics, not just the signature: a schema-less spec-method call now **enforces** the spec result schema (a non-conforming upstream result is rejected locally with `SdkError(SdkErrorCode.InvalidResult)` and a conforming one is re-serialized in schema key order), and a schema-less call for a **non-spec** method throws a `TypeError` at the call site (`'…' is not a spec method; pass a result schema`). A relay that forwards `{ method, params }` it does not understand must keep passing an explicit result schema. The v1 idiom survives with an import-path change:

```typescript
import { ResultSchema } from '@modelcontextprotocol/core';
const result = await upstream.request({ method, params }, ResultSchema); // v1-identical passthrough
```

For byte-exact forwarding (member order preserved), pass your own accept-anything Standard Schema instead. Check call sites whose `method` is **not a literal** — the codemod may have dropped the schema argument there; restore it.

The **inbound half** — a relay re-emitting an upstream JSON-RPC error from its own handler — has a supported surface too: reconstruct the typed error with `ProtocolError.fromError(code, message, data)` and throw it; the encode seam serializes it back to the wire shape (see [Typed `ProtocolError` subclasses](./upgrade-to-v2-2.md#typed-protocolerror-subclasses)). Note this is typed reconstruction, not byte-exact relay: legacy codes are normalized at the encode seam (`-32002` re-emits as `-32602`) and the typed subclasses keep only their schema-defined `data` members, so extra upstream data keys are dropped. Throwing a plain object carrying `.code` / `.message` / `.data` happens to work today, but it is unspecified behavior — prefer `fromError`.

The return type is inferred from the method name via `ResultTypeMap` (e.g. `client.request({ method: 'tools/call', ... })` returns `Promise<CallToolResult>`). v1 call sites that passed `CreateMessageResultWithToolsSchema` explicitly need no replacement: the schema-less send resolves to `CreateMessageResult | CreateMessageResultWithTools`, and validation selects the with-tools variant when the request set `tools` or `toolChoice`.

#### Server registration API

The deprecated variadic `.tool()`, `.prompt()`, `.resource()` are removed. Use `registerTool` / `registerPrompt` / `registerResource` with an explicit config object. The codemod converts the call shape and wraps `inputSchema` / `outputSchema` / `argsSchema` / `uriSchema` raw shapes.

```typescript
// v1 — raw shape, variadic
server.tool('greet', 'Greet a user', { name: z.string() }, async ({ name }) => {
    return { content: [{ type: 'text', text: `Hello, ${name}!` }] };
});

// v2 — config object, Standard Schema
server.registerTool('greet', { description: 'Greet a user', inputSchema: z.object({ name: z.string() }) }, async ({ name }) => {
    return { content: [{ type: 'text', text: `Hello, ${name}!` }] };
});
```

`registerResource` requires a `metadata` argument — pass `{}` if you have none.

A tool or prompt registered **without** an `inputSchema` / `argsSchema` passes the context as its callback's single argument — v1 passed `(extra)`, v2 passes `(ctx)`:

```typescript
server.registerTool('ping', { description: 'Liveness check' }, async ctx => ({ content: [] }));
```

A one-parameter callback typechecks under either reading, so remember that the first parameter here is the context object, not an args object.

##### Checking `structuredContent` against `outputSchema` is opt-in

`registerTool` types `structuredContent` as `unknown`, as earlier v2 releases did. To check a callback's successful result at compile time, type it as `ToolCallback<typeof inputSchema, typeof outputSchema>`, or its result as `ToolResultFor<typeof outputSchema>`. `isError: true` and input-required results are not checked. Runtime validation always runs.

##### Standard Schema objects (raw shapes deprecated)

v2 expects schema objects implementing the [Standard Schema spec](https://standardschema.dev/) for `inputSchema`, `outputSchema`, and `argsSchema`. Raw `{ field: z.string() }` shapes are still **accepted via `@deprecated` overloads** on `registerTool`/`registerPrompt` (auto-wrapped with `z.object()`), and `completable()` accepts any `StandardSchemaV1`; prefer wrapping explicitly. Zod v4, ArkType, and Valibot all implement the spec.

For **optional completable arguments**, apply `.optional()` to the _result_ of `completable()` — `completable(z.string(), cb).optional()`, not `completable(z.string().optional(), cb)`. v2 resolves completion metadata on the schema found after unwrapping an outer optional wrapper, so the v1 nesting returns empty completion lists — nothing errors — and if no argument carries completion metadata in the v2 position, the server does not advertise the `completions` capability at all. The codemod inverts the common nesting automatically and flags shapes it cannot rewrite.

**Zod v3 is no longer supported** (v1 peer was `^3.25 || ^4.0`). Check the **declared range** in your `package.json`, not just the installed version: a zod-3 range that satisfied the v1 peer installs and typechecks cleanly under v2 and only fails at runtime — and quietly: registration does not convert the schema, the server starts and connects normally, and the first `tools/list` (so `client.listTools()`) answers with an error pointing at `fromJsonSchema()` while the process keeps running. (Only the deprecated unwrapped raw-shape form with zod-3 field values throws at registration, with a message pointing at `zod/v4`.) Zod **≥4.2.0** self-converts via `~standard.jsonSchema` — the supported path. Zod **4.0–4.1** lacks it, so the SDK falls back to its bundled Zod's `z.toJSONSchema()` with a one-time `[mcp-sdk]` console warning; and because `.describe()` field descriptions live in the _authoring_ Zod's registry, the fallback **drops them** from the generated JSON Schema. Fix ladder: (1) upgrade to `zod ^4.2.0`; (2) if you must pin an older or separate Zod, attach a `~standard.jsonSchema` provider backed by _your_ Zod's `toJSONSchema` so conversion (and descriptions) run through your instance; (3) author the schema as raw JSON Schema via `fromJsonSchema()`. (Raw shapes are wrapped with the SDK's **bundled** Zod — built with a foreign Zod they fail at registration or at the first `tools/list`; pass `z.object()`-wrapped schemas from your own Zod instead.)

In a monorepo that pins zod@3 workspace-wide and cannot bump, step (1) can be applied **per workspace member**: add a zod-4 alias dependency to the migrating member only — `"zod-v4": "npm:zod@^4.2.0"` in that member's `package.json` — and author SDK-bound schemas with it (`import { z } from 'zod-v4'`), leaving the rest of the workspace, and the member's own zod-3 consumer schemas, untouched. The alias copy does not need to be the same instance as the SDK's bundled zod: conversion runs through the **authoring** instance's `~standard.jsonSchema`, so `.describe()` descriptions are preserved and the emitted dialect is 2020-12. Keep the two z's apart — schemas authored with the alias are for the SDK; they do not compose with the workspace's zod-3 schemas. (For the bundle-side effects of the same pin, see [Bundlers: nested `zod` copies](#bundlers-nested-zod-copies-in-zod3-pinned-monorepos).)

**Hosts that forward consumer-authored schemas.** The ladder assumes you author the schemas yourself. A host API that accepts raw shapes or schemas written by **its own consumers** — plugin systems, agent frameworks — cannot control the authoring zod version or instance, and v1's built-in conversion of foreign shapes is gone. Convert on the host side and register the result with `fromJsonSchema()`: zod-4 input via zod's own `z.toJSONSchema(z.object(shape), { io: 'input', target: 'draft-2020-12' })` (the conversion is runtime-structural, so a zod ≥4.2 in the host handles schemas built by a different zod-4 copy), zod-3 input via the [`zod-to-json-schema`](https://www.npmjs.com/package/zod-to-json-schema) package. Its default draft-07 `$schema` stamp is fine as-is — the default validator [honors declared draft-07/06 dialects](./upgrade-to-v2-2.md#json-schema-2020-12-posture-sep-1613-sep-2106).

How a too-old zod surfaces depends on which entry point your code imports. With main-entry `import { z } from 'zod'` on a zod-3 range, the project **typechecks cleanly and fails at the first `tools/list`** (the quiet runtime path above). With `import * as z from 'zod/v4'` — or any zod whose _typings_ predate `~standard.jsonSchema` (zod 4.0–4.1, and zod 3.25.x via the `zod/v4` subpath) — the same code **runs** through the bundled fallback but **fails to compile**: `registerTool`/`registerPrompt` reject the schema with `TS2769: No overload matches this call` listing both overloads. The real cause is buried in the Standard Schema overload's elaboration (listed first) — `Property 'jsonSchema' is missing in type …` (that property is `~standard.jsonSchema`, added in zod 4.2.0) — and a follow-on implicit-`any` error on the handler's arguments usually appears below it. If you see that two-overload error on a registration call with a zod schema, check the installed zod version before anything else; both symptoms resolve identically with step (1) of the ladder.

Projects that must stay below zod 4.2 and accept the documented runtime fallback can resolve the remaining registration compile errors with an explicit assertion to the registration schema type — `inputSchema: schema as unknown as StandardSchemaWithJSON<Input, Output>` — or a small typed wrapper that attaches a `~standard.jsonSchema` provider (step (2) of the ladder, which changes runtime conversion but not the schema's static type) and returns the asserted type. The fallback caveats (one-time warning, dropped `.describe()` descriptions) still apply unless the provider is attached.

The forced zod-4 bump also surfaces zod's **own** type-level API changes in consumer annotations: `z.ZodTypeDef` no longer exists and `z.ZodType`'s generic parameters changed, so v3-era annotations like `z.ZodType<Output, z.ZodTypeDef, Input>` fail to compile — see [zod's v3-to-v4 changelog](https://zod.dev/v4/changelog). Consumer-only schemas can keep compiling via zod's v3 compat subpath (`zod/v3`), but anything passed to the SDK must be a zod-4 (or other Standard Schema) schema.

The deprecated raw-shape overloads exist only on `registerTool` / `registerPrompt`. `RegisteredTool.update()` / `RegisteredPrompt.update()` take **schema objects** (`paramsSchema` / `outputSchema`: `StandardSchemaWithJSON`) — a raw shape passed to `update()` is not auto-wrapped; wrap it with `z.object()` yourself.

```typescript
import * as z from 'zod/v4';
server.registerTool('greet', { inputSchema: z.object({ name: z.string() }) }, handler);

// ArkType works too
import { type } from 'arktype';
server.registerTool('greet', { inputSchema: type({ name: 'string' }) }, handler);

// Raw JSON Schema via fromJsonSchema (validator defaults to runtime-appropriate choice)
import { fromJsonSchema } from '@modelcontextprotocol/server';
server.registerTool('greet', { inputSchema: fromJsonSchema({ type: 'object', properties: { name: { type: 'string' } } }) }, handler);

// No-parameter tools: z.object({})
```

Removed Zod-specific helpers (the codemod marks each call site `@mcp-codemod-error`): `schemaToJson` — use `fromJsonSchema()` from `@modelcontextprotocol/server` for raw JSON Schema, or your schema library's native JSON-Schema conversion; `parseSchemaAsync` — use your schema library's validation directly (e.g. Zod's `.safeParseAsync()`); `getSchemaShape` / `getSchemaDescription` / `isOptionalSchema` / `unwrapOptionalSchema` have no replacement (internal Zod introspection). `SchemaInput<T>` → `StandardSchemaWithJSON.InferInput<T>` is rewritten mechanically by the codemod. The internal `standardSchemaToJsonSchema` / `validateStandardSchema` helpers are **not** part of the public surface — do not import them.

v1's second compat module, `server/zod-json-schema-compat.js` (`toJsonSchemaCompat`), is also removed — and the codemod does **not** rewrite its import (expect `TS2307`). If you build `Tool` / `Prompt` advertisements yourself, use your schema library's native conversion: zod 4's `z.toJSONSchema(schema, { io: 'input', target: 'draft-2020-12' })` produces the dialect v2 advertises.

#### HTTP & headers

Header **reads** use the Web Standard `Headers` object (`IsomorphicHeaders` is removed): `ctx.http?.req` is a standard Web `Request`, so `ctx.http?.req?.headers` takes `.get()` instead of bracket access.

```typescript
// v1
const transport = new StreamableHTTPClientTransport(url, {
    requestInit: { headers: { Authorization: 'Bearer token' } }
});
const sessionId = extra.requestInfo?.headers['mcp-session-id'];

// v2 — requestInit is unchanged; only the header *read* changes
const transport = new StreamableHTTPClientTransport(url, {
    requestInit: { headers: { Authorization: 'Bearer token' } }
});
const sessionId = ctx.http?.req?.headers.get('mcp-session-id');
const debug = new URL(ctx.http!.req!.url).searchParams.get('debug');
```

On the **write** side, `requestInit` on `StreamableHTTPClientTransport` / `SSEClientTransport` options is a standard fetch `RequestInit`, so `headers` accepts any `HeadersInit` — a plain object record (as above), a tuple array, or a `Headers` instance all keep working unchanged; the transports normalize whichever form they receive. Wrapping with `new Headers()` is optional, not required.

`StreamableHTTPClientTransport` now **appends** any custom `requestInit.headers.Accept` value to the spec-required `application/json, text/event-stream` (v1 let it replace them). The required media types are always present; additional types are kept for proxy/gateway routing.

Transport-managed headers now take precedence over same-named entries in `requestInit.headers`: `Authorization` when `authProvider` yields a token, `mcp-protocol-version`, and (Streamable HTTP) `mcp-session-id`. v1 let the configured header win, so a static `Authorization` placeholder kept overriding the OAuth token even after the provider obtained one. A configured `Authorization` value is still sent while the provider has no token, which is what lets a static API key fall back to OAuth.

`hostHeaderValidation()` and `localhostHostValidation()` moved to `@modelcontextprotocol/express`. The `(allowedHostnames: string[])` signature is the same as every released v1.x — only the import path changes. Framework-agnostic helpers (`validateHostHeader`, `localhostAllowedHostnames`, `hostHeaderValidationResponse`) are in `@modelcontextprotocol/server`.

Server entries validate the request `Content-Type` by its **parsed media type**, not a substring: every POST whose media type is not `application/json` answers `415 Unsupported Media Type`. Previously any value merely containing the substring passed (for example `text/plain; a=application/json`), case variants were wrongly rejected, and the 2026-07-28 entry did not inspect `Content-Type` at all — so hand-rolled clients that omit the header (or send a non-JSON type) must now set `Content-Type: application/json`. Parameters (`; charset=utf-8`) and unambiguous values with malformed parameter sections (`application/json;`) keep working; SDK clients always sent the correct header and are unaffected. Custom entries that compose `classifyInboundRequest` / `PerRequestHTTPServerTransport` directly must apply the same validation themselves — use the exported `isJsonContentType(header)`.

## Notes

- Omitted: the Contents list and the table of per-subsystem reference files (not part of the published page).
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/migration/upgrade-to-v2.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/packaging-runtime.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/protocol-ctx.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/http-headers.md (pinned to v2.6.0, retrieved 2026-12-23)

## Related

- [Upgrade to v2 (2/2)](./upgrade-to-v2-2.md)
- [Migration guides](./overview.md)
- [Support 2026-07-28](./support-2026-07-28.md)
- [Packages](../ts-get-started/packages.md)

---
source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/migration/upgrade-to-v2.md
---

# Upgrading from v1.x to v2 (2/2)

## Signature / Usage

This page covers errors, auth, types and schemas, behavioral changes, enhancements, unchanged APIs, and where to get help. [Upgrade to v2 (1/2)](./upgrade-to-v2-1.md) covers the quick path, the codemod, packaging, imports and transports, the low-level protocol and `ctx`, server registration, and HTTP headers.

### Manual changes (what the codemod does not handle), continued

#### Errors

The SDK now distinguishes three error kinds:

1. **`ProtocolError`** (renamed from `McpError`) — protocol errors that cross the wire as JSON-RPC error responses. Uses `ProtocolErrorCode` (renamed from `ErrorCode`).
2. **`SdkError`** — local SDK errors that never cross the wire. Uses `SdkErrorCode`.
3. **`SdkHttpError`** (extends `SdkError`) — HTTP transport errors with typed `.status` and `.statusText`.

These classes (and `OAuthError`, the client's `SseError`, `UnauthorizedError`, and the OAuth-client-flow error family) brand-match under `instanceof`, so checks work across separately bundled copies of the SDK — e.g. a process using both `@modelcontextprotocol/client` and `@modelcontextprotocol/server`. Each branded hierarchy also exposes the same check as an explicit static guard (`SdkError.isInstance(err)`, `ProtocolError.isInstance(err)`, …) that narrows in TypeScript — use whichever style your codebase prefers; both read the same brand. Fine print (applies equally to `instanceof` and `isInstance`):

- **Version skew** — matching needs _both_ copies at a brand-aware release; against an older copy, behavior degrades to plain prototype `instanceof` (false across bundles). During mixed-version rollouts, recognize errors without class identity: match `error.name` plus the class's discriminant field (`code`, `status`), or reconstruct typed protocol errors with `ProtocolError.fromError(code, message, data)`.
- **Worker boundaries** — `structuredClone`/`postMessage` drop the (symbol-keyed) brand, so a rehydrated error no longer brand-matches; recognize forwarded errors by `code`/`data` instead.
- **Brands assert identity, not shape** — a matched instance from another SDK version may lack newer fields; read fields defensively.
- **Re-bundling with property mangling** (`mangle.props` and similar) breaks the brand statics; default esbuild/webpack/terser settings are safe.

The codemod renames `McpError` → `ProtocolError`, `ErrorCode` → `ProtocolErrorCode` (routing `RequestTimeout` / `ConnectionClosed` to `SdkErrorCode`), and `StreamableHTTPError` → `SdkHttpError`. After the codemod runs, your `instanceof` checks already name the v2 classes — what's left is choosing which `SdkErrorCode` / class to match per scenario:

| Scenario | v1 | v2 |
| --- | --- | --- |
| Request timeout | `McpError` + `ErrorCode.RequestTimeout` | `SdkError` + `SdkErrorCode.RequestTimeout` |
| Connection closed | `McpError` + `ErrorCode.ConnectionClosed` | `SdkError` + `SdkErrorCode.ConnectionClosed` |
| Capability not supported | `new Error(...)` | `SdkError` + `SdkErrorCode.CapabilityNotSupported` |
| Not connected | `new Error('Not connected')` | `SdkError` + `SdkErrorCode.NotConnected` |
| Response result fails schema | raw `ZodError` | `SdkError` + `SdkErrorCode.InvalidResult` |
| Invalid params (server response) | `McpError` + `ErrorCode.InvalidParams` | `ProtocolError` + `ProtocolErrorCode.InvalidParams` |
| HTTP transport error | `StreamableHTTPError` | `SdkHttpError` + `SdkErrorCode.ClientHttp*` |
| Failed to open SSE stream | `StreamableHTTPError` | `SdkHttpError` + `SdkErrorCode.ClientHttpFailedToOpenStream` |
| 401 after re-auth (circuit break) | `StreamableHTTPError` | `SdkHttpError` + `SdkErrorCode.ClientHttpAuthentication` |
| `SSEClientTransport.send()` 401 after re-auth | `UnauthorizedError` | `SdkHttpError` + `SdkErrorCode.ClientHttpAuthentication` |
| 403 `insufficient_scope` after step-up retry cap | `StreamableHTTPError` | `SdkHttpError` + `SdkErrorCode.ClientHttpForbidden` |
| Unexpected content type | `StreamableHTTPError` | `SdkError` + `SdkErrorCode.ClientHttpUnexpectedContent` |
| Session termination failed | `StreamableHTTPError` | `SdkHttpError` + `SdkErrorCode.ClientHttpFailedToTerminateSession` |

```typescript
// v1
if (error instanceof McpError && error.code === ErrorCode.RequestTimeout) { ... }
if (error instanceof StreamableHTTPError) { console.log('HTTP status:', error.code); }

// v2
import { SdkError, SdkHttpError, SdkErrorCode, ProtocolError, ProtocolErrorCode } from '@modelcontextprotocol/client';
if (error instanceof SdkError && error.code === SdkErrorCode.RequestTimeout) { ... }
if (error instanceof SdkHttpError) {
    console.log('HTTP status:', error.status, error.statusText);
    switch (error.code) {
        case SdkErrorCode.ClientHttpAuthentication:
        case SdkErrorCode.ClientHttpForbidden:
        case SdkErrorCode.ClientHttpFailedToOpenStream:
        case SdkErrorCode.ClientHttpNotImplemented:
            break;
    }
}
```

`StreamableHTTPError` is removed.

**Status read off `.code` by duck-typing.** Code that classified HTTP failures by the status without an `instanceof` — `if ('code' in e && e.code === 403)` — silently stops matching: on `SdkHttpError` the HTTP status moved to `.status` (its `.code` is a `SdkErrorCode` string). The codemod renames `instanceof StreamableHTTPError`, but a status read that never named the class is invisible to it. Watch the inconsistency: `SseError` still carries its HTTP status on numeric `.code`, so one duck-typed `.code === 401` that caught both transports in v1 now catches only SSE.

```typescript
// v1 — one duck-typed check caught both Streamable HTTP and SSE
if ('code' in e && (e.code === 401 || e.code === 403)) reauth();
// v2 — match each explicitly
if (e instanceof SdkHttpError && (e.status === 401 || e.status === 403)) reauth(); // Streamable HTTP
if (e instanceof SseError && (e.code === 401 || e.code === 403)) reauth(); // SSE still uses .code
```

Silent at runtime (no compile error) — grep for `.code ===` status comparisons.

**Classification keyed on the error class name.** The same import-free classifiers often match by name instead of code: telemetry and allowlists keyed on `error.name` or `error.constructor.name` against `'McpError'` / `'StreamableHTTPError'` silently stop matching — the v2 classes are named `ProtocolError`, `SdkError`, and `SdkHttpError`, and all three assign `.name` accordingly. One v1 asymmetry disappears along the way: v1's `StreamableHTTPError` never assigned `.name` (instances reported `'Error'`), so `.name`-keyed matchers saw only `'McpError'`; v2's `SdkHttpError` reports `'SdkHttpError'`, and assertions pinning `.name === 'Error'` on transport errors need re-baselining. Add the v2 names to your match lists; during a [staged migration](./upgrade-to-v2-1.md#migrating-in-stages-large-codebases) keep the v1 names alongside for as long as the v1 package remains installed.

**Status read out of the message text.** Per transport: the Streamable HTTP message text never carried the status (v1 put it on `.code`, v2 puts it on `.status` — read `error.status`), and v2's SSE transport still embeds it exactly as v1 did (`Error POSTing to endpoint (HTTP 404): …`). The silent break is **switching transports while keeping a message regex**: a status pattern written against SSE matches nothing on Streamable HTTP. Read `error.status` instead of parsing text.

**Raw numeric code comparisons.** The codemod rewrites `ErrorCode.X` symbol references, but a check against the raw JSON-RPC number — `(e as { code?: unknown }).code === -32000` — is invisible to it and silently never matches in v2, because the two SDK-local codes it usually targeted are now **string** `SdkErrorCode` values:

| v1 numeric | v2 |
| --- | --- |
| `-32000` (ConnectionClosed) | `SdkError` + `SdkErrorCode.ConnectionClosed` |
| `-32001` (RequestTimeout) | `SdkError` + `SdkErrorCode.RequestTimeout` |

- Requests that require a session but omit the `Mcp-Session-Id` header still respond `400` with JSON-RPC `-32000` (`Bad Request: Mcp-Session-Id header is required`), unchanged from v1 — as with `-32001`, the code is an SDK convention; key off the HTTP status.

Replace the literal with the named code. Loud (`TS2367`) when the compared value is typed `SdkErrorCode`; silent when the left side is `unknown` or a cast — grep for `=== -32000` / `=== -32001`.

**Dual-role processes: `instanceof` against copies without brand matching.** `@modelcontextprotocol/client` and `@modelcontextprotocol/server` each bundle their own copy of these error classes. On brand-aware releases `instanceof` matches across them (see above); if one copy predates brand matching (mixed versions), an error constructed by one package fails `instanceof` against the class imported from the other, silently. When an error may originate from such a copy, match on stable fields instead of class identity: `error.code` values (`SdkErrorCode` strings for SDK errors, numeric JSON-RPC codes for protocol errors, `OAuthErrorCode` strings for OAuth errors) plus presence checks like `'status' in e`, or reconstruct typed protocol errors with `ProtocolError.fromError(code, message, data)` — it does not depend on class identity.

**Constructing the error (test stubs, custom transports).** v1 `new StreamableHTTPError(code, message)` becomes `new SdkHttpError(code, message, data)`: the first argument is now a `SdkErrorCode` string (pick the branch from the scenario table above) and the HTTP status moves into the third argument — `new SdkHttpError(SdkErrorCode.ClientHttpNotImplemented, 'Not Found', { status: 404, statusText: 'Not Found' })`. v1's implicit `Streamable HTTP error: ` message prefix is gone; pass the full message you want.

##### `SdkErrorCode` enum (complete)

| Code | When thrown |
| --- | --- |
| `NotConnected` | Transport is not connected |
| `AlreadyConnected` | Transport is already connected |
| `NotInitialized` | Protocol is not initialized |
| `CapabilityNotSupported` | Required capability is not supported |
| `RequestTimeout` | Request timed out waiting for response |
| `ConnectionClosed` | Connection was closed |
| `SendFailed` | Failed to send message |
| `InvalidResult` | Response result failed local schema validation |
| `UnsupportedResultType` | A 2026-era response carried an unrecognized `resultType` |
| `InputRequiredRoundsExceeded` | Multi-round-trip auto-fulfilment hit `maxRounds` |
| `ListPaginationExceeded` | No-arg `list*()` aggregate walk hit `listMaxPages` |
| `MethodNotSupportedByProtocolVersion` | Outbound spec method does not exist on the negotiated protocol version |
| `EraNegotiationFailed` | `connect()` could not negotiate a protocol era (probe failed / no overlap) |
| `ClientHttpNotImplemented` | HTTP POST request failed |
| `ClientHttpAuthentication` | Server returned 401 after re-authentication |
| `ClientHttpForbidden` | Server returned 403 `insufficient_scope` after step-up retry cap |
| `ClientHttpUnexpectedContent` | Unexpected content type in HTTP response |
| `ClientHttpFailedToOpenStream` | Failed to open SSE stream |
| `ClientHttpFailedToTerminateSession` | Failed to terminate session |

##### Typed `ProtocolError` subclasses

`ResourceNotFoundError` (carries `.uri`) and `MissingRequiredClientCapabilityError` (carries `data.requiredCapabilities`) are new typed `ProtocolError` subclasses. `resources/read` for an unknown URI now answers `-32602` on every protocol revision (v1.x already emitted `-32602`; an interim `-32002` from earlier v2 alphas is mapped at the encode seam — `2.0.0-alpha.3` and earlier predate the mapping and still emit `-32002` on the wire, so accept both if peers may run those alphas; `2.0.0-alpha.4` and later emit `-32602`). The encode-seam mapping applies to **your own throws too**: a handler that deliberately throws `ProtocolError(ProtocolErrorCode.ResourceNotFound, …)` reaches peers as `-32602` — a server can no longer emit `-32002` on the wire. `ProtocolErrorCode.ResourceNotFound` (`-32002`) stays importable as receive-tolerated vocabulary — accept both `-32602` and `-32002` from peers. `ProtocolError.fromError(code, message, data)` reconstructs the typed subclass from code + data alone — the version-agnostic path: it also works on plain wire shapes and against SDK copies that predate brand-matched `instanceof`. The default message text changed alongside: v1's unknown-resource error read `Resource <uri> not found`; v2's `ResourceNotFoundError` default is `Resource not found: <uri>` (the code is unchanged). Tests pinning the exact string need re-baselining — prefer matching `error.code` plus a URI substring (or the typed `error.uri`).

Custom **non-spec** codes pass through untouched: a handler that throws a `ProtocolError` with a custom code (e.g. `-1`) and `data` reaches the peer as a JSON-RPC error with that code and `data` unchanged — the encode seam rewrites only the legacy `-32002` code; `data` is sent verbatim for every thrown error (the typed subclasses shape their `data` at construction, not at encode time). Construct via `ProtocolError.fromError(code, message, data)`.

#### Auth

##### OAuth error consolidation

The individual OAuth error classes are replaced with a single `OAuthError` + `OAuthErrorCode`. The `OAUTH_ERRORS` constant is removed. The codemod does not rewrite `instanceof` checks on these classes — switch on `error.code` instead.

| v1 class | v2 equivalent |
| --- | --- |
| `InvalidRequestError` | `OAuthError` + `OAuthErrorCode.InvalidRequest` |
| `InvalidClientError` | `OAuthError` + `OAuthErrorCode.InvalidClient` |
| `InvalidGrantError` | `OAuthError` + `OAuthErrorCode.InvalidGrant` |
| `UnauthorizedClientError` | `OAuthError` + `OAuthErrorCode.UnauthorizedClient` |
| `UnsupportedGrantTypeError` | `OAuthError` + `OAuthErrorCode.UnsupportedGrantType` |
| `InvalidScopeError` | `OAuthError` + `OAuthErrorCode.InvalidScope` |
| `AccessDeniedError` | `OAuthError` + `OAuthErrorCode.AccessDenied` |
| `ServerError` | `OAuthError` + `OAuthErrorCode.ServerError` |
| `TemporarilyUnavailableError` | `OAuthError` + `OAuthErrorCode.TemporarilyUnavailable` |
| `UnsupportedResponseTypeError` | `OAuthError` + `OAuthErrorCode.UnsupportedResponseType` |
| `UnsupportedTokenTypeError` | `OAuthError` + `OAuthErrorCode.UnsupportedTokenType` |
| `InvalidTokenError` | `OAuthError` + `OAuthErrorCode.InvalidToken` |
| `MethodNotAllowedError` | `OAuthError` + `OAuthErrorCode.MethodNotAllowed` |
| `TooManyRequestsError` | `OAuthError` + `OAuthErrorCode.TooManyRequests` |
| `InvalidClientMetadataError` | `OAuthError` + `OAuthErrorCode.InvalidClientMetadata` |
| `InsufficientScopeError` | `OAuthError` + `OAuthErrorCode.InsufficientScope` ¹ |
| `InvalidTargetError` | `OAuthError` + `OAuthErrorCode.InvalidTarget` |
| `CustomOAuthError` | `new OAuthError(customCode, message)` |

¹ Unrelated to the new transport-layer `InsufficientScopeError` (SEP-2350) exported from `@modelcontextprotocol/client`, which carries an RFC 6750 challenge from the resource server and extends `OAuthClientFlowError`, **not** `OAuthError`. Do not rewrite that one.

```typescript
// v1
if (error instanceof InvalidClientError) { ... }
// v2
import { OAuthError, OAuthErrorCode } from '@modelcontextprotocol/client';
if (error instanceof OAuthError && error.code === OAuthErrorCode.InvalidClient) { ... }
```

⚠ **Token verifiers must throw the v2 `OAuthError`.** `requireBearerAuth` (from `@modelcontextprotocol/express`, or from `@modelcontextprotocol/server` on web-standard hosts) classifies the error your `OAuthTokenVerifier.verifyAccessToken()` throws: a v2 `OAuthError(OAuthErrorCode.InvalidToken)` produces the proper `401` + `WWW-Authenticate` challenge, while the legacy `InvalidTokenError` (from `server-legacy`) or a generic `Error` falls through as unexpected — **invalid tokens become HTTP `500`**. When you re-point `requireBearerAuth` at `@modelcontextprotocol/express`, migrate the error classes your verifier throws in the same change.

A frozen copy of the v1 classes (and `mcpAuthRouter`) is available from `@modelcontextprotocol/server-legacy/auth` during migration.

##### `AuthProvider` — non-OAuth bearer auth and the widened `authProvider` option

The transport `authProvider` option is widened to `AuthProvider | OAuthClientProvider`. **`AuthProvider`** is a new minimal interface — `{ token(): Promise<string | undefined>; onUnauthorized?(ctx): Promise<void> }` — for static-token / non-OAuth bearer auth. Transports call `token()` before every request and `onUnauthorized()` on 401 (then retry once). Existing `OAuthClientProvider` implementations need no changes — transports adapt them internally via the new `adaptOAuthProvider()` export. Also exported: `isOAuthClientProvider()` (type guard) and `handleOAuthUnauthorized()` (the standard OAuth `onUnauthorized` behavior, for composing your own adapter).

##### OAuth client flow — behavioral changes

- **Resolved scope passed to DCR (SEP-835).** `auth()` now computes the resolved scope once (WWW-Authenticate → PRM `scopes_supported` → `clientMetadata.scope`) and passes it to **both** the DCR POST body and the authorization request. `registerClient()` gained an optional `scope` parameter that overrides `clientMetadata.scope` in the registration body.
- **OAuth error on HTTP 200.** `exchangeAuthorization()` / `refreshAuthorization()` now throw `OAuthError` when the AS returns HTTP 200 with a JSON `{error: ...}` body (e.g. GitHub). v1 surfaced this as a Zod parse failure on the tokens schema.
- **Metadata discovery falls through on 502.** `discoverAuthorizationServerMetadata()` treats `502 Bad Gateway` like 4xx — fall through to the next candidate URL instead of throwing (fixes path-aware discovery behind reverse proxies). Other 5xx still throw.
- **Scoped credential invalidation on `invalid_client` / `unauthorized_client`.** The `auth()` retry for these errors now issues two scoped calls — `invalidateCredentials('client')` then `invalidateCredentials('tokens')` — instead of v1's single `invalidateCredentials('all')`, deliberately preserving the stored discovery state so the callback-leg check on retry does not mask the original error. A provider whose `invalidateCredentials()` implementation special-cases the `'all'` scope must handle the split calls.
- **Token persistence failures after a refresh now propagate.** v1 wrapped both `refreshAuthorization()` and the `saveTokens()` that persists its result in one `try`/`catch`, so a provider's persistence error was discarded alongside AS-side refresh failures and `auth()` fell through to a fresh authorization request, returning `'REDIRECT'`. Only the refresh call is guarded now — persisting runs after it and rejects to the caller. Against an AS that rotates refresh tokens this was destructive rather than merely quiet: the exchange has already succeeded, so the old refresh token is invalidated server-side the moment the new one is issued, and dropping the new token set leaves nothing usable on either side. A provider whose `saveTokens()` can throw (transient storage errors, file-lock contention) must handle the rejection from `auth()` — and from the transport 401-retry paths built on it — where v1 silently re-authorized. Refresh failures themselves keep their control flow: a `ServerError` or an unknown error still falls through to a new authorization request, and `invalid_grant` / `invalid_client` / `unauthorized_client` are still recovered by discarding stored credentials and retrying. Both routes now emit a `console.warn` naming the cause, so an unexplained re-auth prompt can be traced to the failure that triggered it.

##### OAuth client flow errors (new)

The OAuth client flow now throws dedicated classes from `@modelcontextprotocol/client` (all extend `OAuthClientFlowError`, **not** `OAuthError` — `auth()`'s `OAuthError` retry path will not catch them):

| Throw site | v2 class |
| --- | --- |
| `registerClient()` rejected by AS (⚠ `@deprecated` — see [§Deprecated in v2](./upgrade-to-v2-1.md#deprecated-in-v2-sep-2577)) | `RegistrationRejectedError` (`status`, `body`, `submittedMetadata`) |
| Token-exchange / refresh / `fetchToken` / Cross-App grant on a non-`https:` token endpoint | `InsecureTokenEndpointError` (`tokenEndpoint`) |
| RFC 9207 `iss` mismatch / RFC 8414 §3.3 issuer-echo mismatch | `IssuerMismatchError` (`kind`, `expected`, `received`) |
| Transport 403 `insufficient_scope` with `onInsufficientScope: 'throw'`, or default mode without an `OAuthClientProvider` | `InsufficientScopeError` (`requiredScope`, `resourceMetadataUrl`, `errorDescription`) |
| `auth()` callback leg: discovery resolves a different AS than the recorded redirect target | `AuthorizationServerMismatchError` (`recordedIssuer`, `currentIssuer`) |
| `auth()` on a provider that cannot re-register, or `fetchToken()`: client information stamped for a different AS | `AuthorizationServerMismatchError` (`recordedIssuer`, `currentIssuer`) |

##### Connect-time OAuth retry (`UnauthorizedError`)

`UnauthorizedError` survives in v2 (exported from `@modelcontextprotocol/client` — its only appearance in the error table above is the removed `SSEClientTransport.send()` 401 path), and the v1 connect-time pattern carries over: catch it from `connect()`, complete the browser flow, call `transport.finishAuth(…)`, reconnect.

```typescript
try {
    await client.connect(transport);
} catch (error) {
    if (!(error instanceof UnauthorizedError)) throw error;
    // provider.redirectToAuthorization() has been called; complete the flow,
    // then reconnect on a FRESH transport (a started transport cannot be restarted).
    await transport.finishAuth(new URL(callbackUrl).searchParams);
    await client.connect(new StreamableHTTPClientTransport(url, { authProvider: provider }));
}
```

This direct `instanceof` check works in every version-negotiation mode: under the probing modes (`versionNegotiation: { mode: 'auto' }`, with or without a pin) the connect-time `UnauthorizedError` also propagates unchanged from `connect()`. Older releases wrapped it as `SdkError(SdkErrorCode.EraNegotiationFailed)` with the error at `error.data.cause` — that unwrap is no longer needed. See the [client OAuth guide](../ts-clients/oauth.md).

##### `auth()` options are now `AuthOptions`

The inline options object on `auth()` is now the named `AuthOptions` type. New fields: `iss?: string` (the form-urldecoded `iss` from the authorization callback — pass it alongside `authorizationCode` for RFC 9207 validation), `skipIssuerMetadataValidation?: boolean` (security-weakening opt-out of the RFC 8414 §3.3 issuer-echo check), and `forceReauthorization?: boolean` (skip the refresh-token branch — set by the transport's step-up path; hosts driving step-up themselves set it under the same condition).

##### Authorization-server mix-up defense (RFC 9207 / RFC 8414 §3.3) — action required

`transport.finishAuth()` and `auth()` now validate `iss` from the authorization callback against the issuer recorded from validated AS metadata. A mismatched `iss` throws `IssuerMismatchError` before the code is exchanged regardless of advertised support; a **missing** `iss` throws only when the AS advertised `authorization_response_iss_parameter_supported: true`.

Pass the callback URL's `URLSearchParams` so the SDK can read `iss` alongside `code`. The SDK does **not** validate `state`; compare it yourself before calling `finishAuth`:

```typescript
const params = new URL(callbackUrl).searchParams;
if (params.get('state') !== expectedState) throw new Error('state mismatch');
await transport.finishAuth(params); // SDK reads `code` + `iss`
```

`transport.finishAuth(code, iss)` remains supported. Do **not** display `error` / `error_description` / `error_uri` from a callback that failed `iss` validation — those values are attacker-controlled in a mix-up attack.

`discoverAuthorizationServerMetadata()` now rejects metadata whose `issuer` does not exactly match the URL it was fetched for (RFC 8414 §3.3). Set `skipIssuerMetadataValidation: true` only as a temporary workaround for a known-misconfigured AS.

(`@modelcontextprotocol/server-legacy` AS implementers: `mcpAuthRouter()` now advertises `authorization_response_iss_parameter_supported: true` by default and the bundled authorize handler appends `iss` to every redirect issued via `res.redirect(...)` on the supplied `res`. If you emit `Location` another way, append `params.issuer` as `iss` yourself; if your callback is issued by an upstream AS you proxy to, set `authorizationResponseIssParameterSupported = false` so the metadata does not over-claim.)

##### Dynamic Client Registration defaults (SEP-837, SEP-2207)

`auth()` now resolves `provider.clientMetadata` once via `resolveClientMetadata()` and applies defaults to the DCR body: `grant_types` defaults to `['authorization_code', 'refresh_token']`; `application_type` is derived from `redirect_uris` (loopback / custom URI scheme → `'native'`, else `'web'`). A field you set explicitly is never overwritten. The `grant_types` default applies to the DCR body only — it does **not** drive the `offline_access` / `prompt=consent` augmentation on the authorize request; statically-registered and CIMD clients that want that augmentation must set `clientMetadata.grant_types` explicitly. Non-interactive providers (no `redirectUrl`) get no `grant_types` default. Direct `registerClient()` callers (⚠ `@deprecated` — see [§Deprecated in v2](./upgrade-to-v2-1.md#deprecated-in-v2-sep-2577)) wanting the same defaults pass `resolveClientMetadata(provider)` as `clientMetadata`. DCR rejection now throws `RegistrationRejectedError` (carrying `status`, `body`, `submittedMetadata`).

##### Token endpoint must use TLS (SEP-2207)

`exchangeAuthorization()`, `refreshAuthorization()`, `fetchToken()`, and the Cross-App Access helpers throw `InsecureTokenEndpointError` when the token endpoint is not `https:` (loopback `localhost` / `*.localhost` / `127.0.0.1` / `::1` exempt). `auth()` surfaces this on every path including refresh — switch any plain-`http:` AS on a non-loopback host to TLS; there is no opt-out. Storage confidentiality of `refresh_token` remains your `saveTokens()` implementation's responsibility.

##### Scope step-up on `403 insufficient_scope` (SEP-2350)

`StreamableHTTPClientTransport` accepts `onInsufficientScope: 'reauthorize' | 'throw'` (default `'reauthorize'`). On `'reauthorize'` the transport re-authorizes with the **union** of the previously-requested and challenged scope (`computeScopeUnion`); when that union strictly exceeds the current token's granted scope (`isStrictScopeSuperset`), the SDK bypasses the refresh-token branch and forces a fresh authorization request. On `'throw'` the transport raises `InsufficientScopeError` and does not re-authorize — set this for `client_credentials` / m2m clients where re-authorization can't widen scope, or to gate the consent prompt behind UX. Step-up retries are hard-capped per send (`maxStepUpRetries`, default 1). With a non-OAuth [`AuthProvider`](#authprovider--non-oauth-bearer-auth-and-the-widened-authprovider-option), a `403 insufficient_scope` now throws `InsufficientScopeError` instead of the previous `SdkHttpError(ClientHttpNotImplemented)`. The GET listen-stream open path applies the same handling as the POST send path.

##### Credentials bound to the issuing authorization server (SEP-2352)

`auth()` stamps an `issuer` field onto every value it passes to `saveTokens()` / `saveClientInformation()` and threads `{ issuer }` as the `ctx` argument to those methods plus `tokens()` / `clientInformation()`. On read, a stored value whose `issuer` names a different AS is treated as `undefined` and the flow re-registers / re-authorizes (or throws `AuthorizationServerMismatchError` when the provider has no `saveClientInformation()`). **Round-trip the stored object verbatim and you're protected** — single-slot storage works. Dropping the stamp is easy to miss: a `saveTokens()` implementation that rebuilds the object field-by-field and drops `issuer` leaves the value unstamped — reads still succeed and refresh keeps working, the per-AS issuer check simply does not apply to that credential, and every read logs an `[mcp-sdk]` warning (`auth()` re-stamps on first use where the provider can persist it). If you see that warning repeating after upgrading, check this first. To hold credentials for several authorization servers at once, key your storage on `ctx.issuer` (treat **`ctx === undefined` as "return the most-recently-saved token set"** — the transport's per-request `Authorization: Bearer` read calls `tokens()` with no `ctx`). `OAuthTokensSchema` / `OAuthClientInformationSchema` keep the optional `issuer`, so reading storage back through them is fine; the `StoredOAuthTokens` / `StoredOAuthClientInformation` aliases name the stored shape.

`OAuthClientProvider.saveAuthorizationServerUrl()` / `authorizationServerUrl()` are `@deprecated` (still written for back-compat, never read by the SDK). The bundled `ClientCredentialsProvider`, `PrivateKeyJwtProvider`, `StaticPrivateKeyJwtProvider`, and `CrossAppAccessProvider` gain `expectedIssuer?: string` (omitting it is deprecated) and no longer define `saveClientInformation()`. Implement `discoveryState()` / `saveDiscoveryState()` so the callback leg can verify it is exchanging the code at the same AS the redirect targeted; without it the SDK `console.warn`s once per callback (`discoveryState` must persist with the same durability as `codeVerifier`). Both methods are optional on `OAuthClientProvider` and may be sync or async; `OAuthDiscoveryState` (exported from `@modelcontextprotocol/client`) extends `OAuthServerInfo` with the optional `resourceMetadataUrl` the protected-resource metadata was found at:

```typescript
import type { OAuthDiscoveryState } from '@modelcontextprotocol/client';

// On OAuthClientProvider:
saveDiscoveryState?(state: OAuthDiscoveryState): void | Promise<void>;
discoveryState?(): OAuthDiscoveryState | undefined | Promise<OAuthDiscoveryState | undefined>;
```

##### Conformance obligations for `OAuthClientProvider` implementers

The SDK enforces every authorization MUST that lands in SDK code. The following live in **your** implementation and the SDK structurally cannot enforce them:

- **Round-trip the `issuer` stamp** on persisted credentials (SEP-2352). Persist the value verbatim from `saveTokens` / `saveClientInformation` and return it verbatim.
- **Pass `expectedIssuer`** when constructing static-credential providers (SEP-2352).
- **Keep refresh tokens confidential in storage** (SEP-2207) — OS keychain or encrypted-at-rest store, never `localStorage` / plain files / logs.
- **Extract `iss` from the callback URL** and pass it to `finishAuth` (SEP-2468); when `IssuerMismatchError` is thrown, do not render the callback's `error*` values.
- **Set `application_type` correctly** when overriding the heuristic (SEP-837).
- **Track cross-request step-up failures yourself** (SEP-2350) — `maxStepUpRetries` is per request; per-session backoff is host state.
- **Persist discovery state**: implement `discoveryState()` / `saveDiscoveryState()` so the authorization-server metadata your tokens were issued against survives restarts.
- **Choose the insufficient-scope behavior**: keep the default `onInsufficientScope: 'reauthorize'`, or handle `InsufficientScopeError` yourself.
- **Resource-server operators: do not advertise `offline_access`** in `WWW-Authenticate` `scope` or PRM `scopes_supported` (SEP-2207).

#### Types & schemas

##### Zod `*Schema` constants moved to `@modelcontextprotocol/core`

The Zod schemas (`CallToolResultSchema`, `ListToolsResultSchema`, …) that v1 exported from `types.js` now live in a separate **`@modelcontextprotocol/core`** package. Neither `@modelcontextprotocol/client` nor `@modelcontextprotocol/server` re-exports them — both packages stay Zod-free in their public surface.

The v1→v2 change is just an import-path swap — `.parse()` / `.safeParse()` keep working unchanged:

```typescript
// v1
import { CallToolResultSchema } from '@modelcontextprotocol/sdk/types.js';
if (CallToolResultSchema.safeParse(value).success) { ... }

// v2 — same Zod schema, new package
import { CallToolResultSchema } from '@modelcontextprotocol/core';
if (CallToolResultSchema.safeParse(value).success) { ... }
```

`@modelcontextprotocol/core` is the canonical home for the spec's Zod schema constants (and the OAuth/OpenID metadata schemas). It is runtime-neutral (its only dependency is `zod`) and arrives transitively as the shared runtime schema graph of `client` / `server` — add it to your own `dependencies` only when you import the raw schemas directly.

If you would rather keep your project Zod-free, the **`isSpecType` / `specTypeSchemas`** alternatives are exported from `@modelcontextprotocol/client` and `…/server`:

```typescript
import { isSpecType, specTypeSchemas } from '@modelcontextprotocol/client';
if (isSpecType.CallToolResult(value)) { ... }
const blocks = mixed.filter(isSpecType.ContentBlock);
const result = specTypeSchemas.CallToolResult['~standard'].validate(value);
```

`isSpecType` and `specTypeSchemas` are keyed by `SpecTypeName` — a literal union of every named type in the MCP spec — so you get autocomplete and a compile error on typos. `specTypeSchemas.X` is a `StandardSchemaV1Sync<In, Out>` (`validate()` is synchronous). `validate()` returns `{ value }` or `{ issues }` and never throws — unlike `.parse()` on the real schema; code that caught a `ZodError` should inspect `result.issues` (or keep `.parse()` on the schema imported from `@modelcontextprotocol/core`). The pre-existing `isCallToolResult(value)` guard still works.

**`specTypeSchemas.X` is `StandardSchemaV1`, not `ZodType`.** Zod-specific composition — `.extend()`, `.pick()`, `.omit()`, `.merge()`, `.shape`, `.passthrough()`, `.parseAsync()` — does **not** compile on a `specTypeSchemas` entry; reach for the real Zod schema from `@modelcontextprotocol/core` when you need to derive a tolerant variant of a spec schema (e.g. `ListToolsResultSchema.extend({ tools: ToolSchema.omit({ outputSchema: true }).array() })`). The Zod-specific `AnySchema` / `SchemaOutput` types from `…/zod-compat.js` are removed — replace with `StandardSchemaV1` / `StandardSchemaV1.InferOutput<T>` (the codemod's removal message says the same).

**Composing two core schemas.** Zod composition needs a shared zod: deriving from a single core schema (as above) and combining core schemas with your own `z` typecheck when your `zod` resolves to the **same copy** `@modelcontextprotocol/core` uses (a `zod ^4.2.0` range that dedupes). When it cannot — a zod@3-pinned project nests core's own zod@4 — v1 idioms that combined two spec schemas with your `z` no longer compile: core does not export its zod instance, and a foreign zod's `z.union(…)` / `.or(…)` rejects core's schema types. For accept-either result parsing, skip composition: request with the `ResultSchema` passthrough (the same one the [gateway note](./upgrade-to-v2-1.md#request-ctxmcpreqsend-and-calltool-no-longer-require-a-schema-for-spec-methods) uses) and discriminate with sequential `safeParse`:

```typescript
// v1 — one composed schema
const result = await client.request(req, z.union([CompatibilityCallToolResultSchema, CreateTaskResultSchema]));

// v2 — passthrough request, then sequential discrimination
import { CompatibilityCallToolResultSchema, CreateTaskResultSchema, ResultSchema } from '@modelcontextprotocol/core';
const raw = await client.request(req, ResultSchema);
const asTask = CreateTaskResultSchema.safeParse(raw);
const result = asTask.success ? asTask.data : CompatibilityCallToolResultSchema.parse(raw);
```

Order the candidates from most to least specific, and `.parse()` the last one so a result that matches no candidate still fails loudly.

The role-aggregate unions (`ClientRequest`, `ServerResult`, `ServerRequest`, `ClientResult`, `ClientNotification`, `ServerNotification`) and the typed-method maps (`RequestMethod`, `RequestTypeMap`, `ResultTypeMap`, `NotificationTypeMap`) no longer include task vocabulary; the deprecated `Task*` types remain importable on their own. (One published-alpha qualification, like the `-32002` note in [Errors](#errors): the `2.0.0-alpha.3` and earlier typings predate this — the typed maps there still carry the `tasks/*` entries, and `ResultTypeMap['tools/call']` still unions `CreateTaskResult`, so a `client.request({ method: 'tools/call', … })` result does not assign to `Promise<CallToolResult>`. If pinned to those alphas, narrow with the `isCallToolResult` guard — the recommended discrimination tool anyway, per the next paragraph; `2.0.0-alpha.4` and later are unaffected.)

**Discriminating result shapes: use guards, not the `in` operator.** The v2 zod-inferred result types are passthrough objects — every union member carries an index signature — so v1-idiomatic property discrimination such as `if ('content' in result) { … } else { result.toolResult }` no longer narrows: the `in` check is satisfiable by every member, and the else branch can collapse to `never` (surfacing as `TS2339` on the property you then read). Use the exported guards instead: `isCallToolResult(result)`, or `isSpecType.GetPromptResult(result)` and friends for any other spec type ([above](#zod-schema-constants-moved-to-modelcontextprotocolcore)). An adjacent trap when keeping a union for later narrowing: a `const` **annotation** is control-flow-narrowed straight back to the initializer's type — after `const r: A | B = await fn()`, `r` has `fn`'s return type, not the union — so when you need the wider union (e.g. a `CompatibilityCallToolResult` branch), apply an `as A | B` assertion instead of an annotation.

##### Removed type aliases

| Removed | Replacement |
| --- | --- |
| `JSONRPCError` | `JSONRPCErrorResponse` |
| `JSONRPCErrorSchema` | `JSONRPCErrorResponseSchema` |
| `isJSONRPCError` | `isJSONRPCErrorResponse` |
| `isJSONRPCResponse` (deprecated in v1) | `isJSONRPCResultResponse` ² |
| `JSONRPCResponseSchema` (result-only in v1) | `JSONRPCResultResponseSchema` ² |
| `JSONRPCResponse` (result-only in v1) | `JSONRPCResultResponse` ² |
| `ResourceReference` / `ResourceReferenceSchema` | `ResourceTemplateReference` / `ResourceTemplateReferenceSchema` |
| `IsomorphicHeaders` | Web Standard `Headers` |
| `RequestHandlerExtra` | `ServerContext` / `ClientContext` / `BaseContext` |
| `ResourceTemplate` (the spec wire **type** from `sdk/types.js`) | `ResourceTemplateType` ³ |

² v2 introduces **new** `isJSONRPCResponse` / `JSONRPCResponse` / `JSONRPCResponseSchema` with corrected semantics — they match **both** result and error responses (the schema is `z.union([JSONRPCResultResponseSchema, JSONRPCErrorResponseSchema])`). v1's symbols only matched results. To preserve v1 behavior, rename to `isJSONRPCResultResponse` / `JSONRPCResultResponse` / `JSONRPCResultResponseSchema` (the codemod does this).

³ The `ResourceTemplate` URI-template helper **class** (from `sdk/server/mcp.js`) is **unchanged** — keep `new ResourceTemplate(...)` as-is. Only the like-named spec wire type from `types.js` was renamed to `ResourceTemplateType` to resolve the v1 collision; the codemod scopes the rename to imports from `sdk/types.js` only.

All other symbols from `@modelcontextprotocol/sdk/types.js` retain their original names — import the TypeScript types, error classes, enums, and type guards from `@modelcontextprotocol/client` or `@modelcontextprotocol/server`, and the Zod `*Schema` constants from `@modelcontextprotocol/core`.

One type-level narrowing to note: client/server capability `experimental` payloads are now typed as JSON-compatible objects (nested JSON values) rather than arbitrary objects. A payload typed `Record<string, unknown>` no longer assigns (`TS2322`) — give the source a JSON-compatible type or cast at the boundary.

The `Protocol` base class and `mergeCapabilities` moved: import them from the `@modelcontextprotocol/client` or `@modelcontextprotocol/server` package root instead of `shared/protocol.js`. Most code should not use `Protocol` directly — `Client` and `Server` are the supported surfaces, and for observing unmatched inbound requests prefer `client.fallbackRequestHandler` / `server.fallbackRequestHandler`. The codemod rewrites `Protocol` and `mergeCapabilities` imports to the package root, like the module's other symbols. One caveat: the client and server packages each bundle their own compiled copy of the class, so the two roots' `Protocol` exports are distinct classes — import it from one package consistently within a process.

##### JSON Schema 2020-12 posture (SEP-1613, SEP-2106)

The default validator dispatches on the schema's declared `$schema`: absent or 2020-12 validates as **JSON Schema 2020-12** — on Node via `Ajv2020` instead of v1's draft-07 `Ajv` (the Cloudflare Workers default was already 2020-12) — a declared 2019-09 `$schema` validates with 2019-09 semantics (`Ajv2019`), and a declared draft-07 or draft-06 `$schema` validates with draft-07 semantics. Schemas declaring any other `$schema` are rejected with `Error("…unsupported dialect…")`. Two known draft-07 engine differences: the Node engine (classic Ajv, same as v1's default) evaluates keywords adjacent to `$ref`, stricter than draft-07's ignore-siblings rule, while the browser/Workers engine ignores them per spec; and the browser/Workers engine does not resolve a `$ref` inside a `dependencies` entry whose key collides with a JSON Schema keyword (`type`, `default`, `format`, …) — validation throws `Unresolved $ref` when that dependency triggers (surfaced as the SDK's typed validation error), while the Node engine handles the same schema correctly.

`CallToolResult.structuredContent` is widened from `{ [k: string]: unknown }` to `unknown` (SEP-2106 lifts the `type:"object"` root restriction). The presence check is `!== undefined`, not falsy (`null` / `0` / `false` / `""` are legal values now). External `$ref` is not dereferenced (unchanged from v1; Ajv throws `MissingRefError` at compile, surfaced per-tool on `callTool`).

| v1 pattern | Mechanical fix |
| --- | --- |
| `result.structuredContent.<key>` / `result.structuredContent?.<k>` | narrow first: `const sc = result.structuredContent; if (typeof sc === 'object' && sc !== null && '<k>' in sc) { sc.<k> }` |
| `if (!result.structuredContent)` | `if (result.structuredContent === undefined)` |
| draft-07 idioms **without** a declared `$schema` (a declared draft-07/06 `$schema` dispatches automatically) | `new AjvJsonSchemaValidator(new Ajv({ strict: false, validateFormats: true, validateSchema: false, allErrors: true }))` (import `Ajv`, `addFormats`, `AjvJsonSchemaValidator` from `…/validators/ajv`) |
| undeclared draft-07 idioms via `fromJsonSchema(schema)` | `fromJsonSchema(schema, new AjvJsonSchemaValidator(ajv))` — the `McpServer`/`Client` `jsonSchemaValidator` option does **not** reach `fromJsonSchema`-authored schemas |
| `outputSchema` / `inputSchema` with absolute-URI `$ref` | inline under `$defs` and reference with `#/$defs/Name` |

A tool may now register an `outputSchema` whose root is `type:"array"`, `type:"string"`, etc.; toward 2025-era clients the codec wraps it in a `{result:…}` envelope, and toward every era a non-object `structuredContent` with no `text` block of its own gets a `JSON.stringify(...)` `text` block auto-appended. See [support-2026-07-28.md › Per-era wire codecs](./support-2026-07-28.md#per-era-wire-codecs) for how the codec applies these per era.

**Your advertised tool schemas change shape on the wire.** The same `registerTool` calls produce `tools/list` entries whose generated `inputSchema` differs from v1: JSON Schema 2020-12 idioms (zod 4 conversion), different `additionalProperties` handling (no `additionalProperties: false` by default; passthrough objects emit `"additionalProperties": {}` instead of `true`), and no `execution.taskSupport` member. Golden tests, transcript pins, and strict client-side validators of your advertised tool list need re-baselining — the new shapes are spec-conformant.

#### Behavioral changes

These are runtime-behavior changes that may affect tests and assertions; no source rewrite required unless noted.

##### Error-shape changes (every era)

- **Unchanged, for re-baselining relief:** timeout rejections still carry `data.timeout` / `data.maxTotalTimeout` exactly as v1 `McpError` did — v1 assertions on those survive verbatim. The cancelled-on-timeout signal is unchanged on legacy-era connections and on stdio/in-memory at any era; on 2026-era Streamable HTTP the cancel signal is the per-request stream close instead of a `notifications/cancelled` POST (see [support-2026-07-28.md](./support-2026-07-28.md)). The one exemption is the `initialize` handshake: an aborted or timed-out `connect()` still rejects locally, but no `notifications/cancelled` goes on the wire — the spec forbids cancelling `initialize`, and v1 sent one anyway. v1 tests asserting that notification need re-baselining.
- **Also unchanged: SSE reconnection exhaustion.** `StreamableHTTPClientTransport`'s standalone GET-stream reconnection behavior and its exhaustion signal carry over from v1: when retries run out, the transport emits `onerror` with a plain `Error` whose message is `Maximum reconnection attempts (N) exceeded.` — there is no typed error class for this condition, so monitors that match the message text keep working.
- **Also unchanged: elicitation response validation.** `elicitInput`'s local validation of elicitation responses against `requestedSchema`, the resulting `-32602` error message wording (`Elicitation response content does not match requested schema: …`), and the `McpServer` / `Client` `jsonSchemaValidator` option carry over from v1 — tests pinning the local-validation message and custom validator wiring need no re-baselining.
- **Unknown / disabled tool calls now reject** with `ProtocolError(-32602 InvalidParams)` instead of resolving `CallToolResult{isError: true}`. v1 callers that checked `result.isError` for an unknown tool will get an unhandled rejection — catch the rejected promise instead.
- **The `MCP error <code>: ` message prefix is gone.** v1 prefixed relayed JSON-RPC error messages (`MCP error -32602: …`); v2's `ProtocolError.message` carries the peer's message verbatim. Tests and log scrapers that matched the prefix or the numeric code in rendered text should match `error.code` instead.
- **In-flight request handlers are aborted on transport close** — `ctx.mcpReq.signal` fires (v1 let them run to completion). `InMemoryTransport.close()` no longer double-fires `onclose` on the initiating side.
- **`Protocol.request()` with an already-aborted signal** rejects with `SdkError(SdkErrorCode.RequestTimeout, reason)` instead of throwing the raw `signal.reason`, matching the in-flight-abort path.
- **OAuth discovery (`discoverOAuthProtectedResourceMetadata` / `discoverOAuthMetadata`, transitively `auth()`) throws on fetch `TypeError`** (DNS failure, `ECONNREFUSED`, invalid URL) in Node and Cloudflare Workers instead of swallowing it as a CORS miss → `undefined`. The CORS-swallow remains browser-only.

##### Client connection & dispatch

- **`connect()` skips the `initialize` handshake when the transport already exposes a `sessionId`** — it assumes it is reconnecting to an existing session (unchanged from v1.x, where the same guard has existed since 1.10.0; recorded here because the far-away symptom keeps surprising migrators). A custom or test transport that sets `sessionId` at construction silently skips initialization: `getServerCapabilities()` stays `undefined` and the list verbs return empty results. Expose `sessionId` only after the first request has been sent.
- **The typed verbs dispatch after async pre-work.** `Protocol.request()` itself still hands the frame to the transport before its first `await` (v1-compatible). The typed verbs on top of it — `callTool()` and the cacheable list verbs — perform async work first (header-mirroring scan, response-cache freshness, output-validator resolution), so an abort fired in the same tick can land before the frame is ever sent: the call rejects with `SdkError(RequestTimeout, reason)` and **no `notifications/cancelled` is emitted** (nothing was in flight). v1 sent the frame synchronously from these verbs. Once the frame is on the wire, aborting still sends `notifications/cancelled` before rejecting.
- **Protocol-version pinning is a first-class option.** `ProtocolOptions.supportedProtocolVersions` pins the legacy `initialize` handshake: the **first** pre-2026 entry in the list is offered (list order is preference order), a counter-offer is accepted only if it is one of the list's pre-2026 entries, and a list with no pre-2026 entry makes the handshake throw. Under `versionNegotiation: 'auto'` the modern probe candidates are the list's modern entries when it has any (otherwise the SDK's default modern set); a `{ pin }` is honored as given and is not checked against the list (see [support-2026-07-28.md](./support-2026-07-28.md#client-side-versionnegotiation)). v1 had no public equivalent (`SUPPORTED_PROTOCOL_VERSIONS` was a fixed constant) — replace any workaround that patched the offered version with this option.
- **Also unchanged: HTTP 405 tolerances.** A `405` answering the standalone GET stream open is benign (the client proceeds without the stream), and a `405` answering the session DELETE resolves `terminateSession()` normally — stateless-topology servers that decline both verbs keep working without changes, as in v1.

##### stdio transport

- A configurable `maxBufferSize` (default **10 MB**) caps the stdio read buffer. A single message that would push the buffer past the limit emits `onerror` and **closes the connection** (v1 buffered unbounded). Configure via `new StdioClientTransport({ ..., maxBufferSize })` / `new StdioServerTransport(stdin, stdout, { maxBufferSize })`.
- `ReadBuffer.readMessage()` now **silently skips non-JSON stdout lines** instead of throwing `SyntaxError` → `onerror`. Hot-reload tools (tsx, nodemon) that write debug output to stdout no longer break the transport. Lines that parse as JSON but fail JSON-RPC schema validation still throw.
- `StdioClientTransport` always sets `windowsHide: true` when spawning the server process on Windows (previously Electron-only). Prevents stray console windows in non-Electron Windows hosts.
- Outbound write failures — e.g. the host closing the stdout pipe while a send is pending — now reject the pending `send()` and close the transport through `onerror`/`onclose` instead of surfacing an unhandled stream error; lifecycle tests that pinned a crash-class exit observe a clean shutdown instead.

##### Client list methods

- `listPrompts()`, `listResources()`, `listResourceTemplates()`, `listTools()` return **empty results** when the server didn't advertise the corresponding capability, instead of sending the request. Set `enforceStrictCapabilities: true` in `ClientOptions` to restore the v1 throw.
- Called **without a `cursor`**, the same methods now **auto-aggregate every page** and return an aggregate with no `nextCursor`. Passing `{ cursor }` still fetches one page. Manual pagination loops keep working (the first iteration returns everything); replace them with the bare no-arg call. The walk is capped at `ClientOptions.listMaxPages` (default 64); overrun throws `SdkError(ListPaginationExceeded)`. There is no way to fetch only the **first** page through the typed verbs — for page-level observation (pagination tooling, per-page stats) drop to `client.request({ method: 'tools/list', params })`, which never aggregates.
- Output-schema validator compilation is now **lazy** — validators compile on the first `callTool()` against the cached `tools/list` entry, not eagerly inside `listTools()`. In v1, `listTools()` threw on an uncompilable `outputSchema`; now `listTools()` succeeds and the compile failure surfaces when `callTool()` is invoked on the affected tool, as `ProtocolError(InvalidParams, "Tool 'X' has an invalid outputSchema: …")`, before the request is sent. Validation is never silently skipped.
- On a 2026-07-28 connection the cacheable verbs honour the server-stamped `ttlMs` / `cacheScope` (SEP-2549) and may return a still-fresh cached entry without a round trip. Per-call override: `{ cacheMode: 'refresh' | 'bypass' }`. New `ClientOptions`: `cachePartition`, `defaultCacheTtlMs`. `ResponseCacheStore` gained `delete(key)`; `InMemoryResponseCacheStore` is now bounded (`{ maxEntries }`, default 512). `CacheEntry.value` (and the `set()` entry value) is the JSON-serialized result document (`string`, not `unknown`): persist and return it verbatim, `JSON.parse` it to inspect.

##### Server (Streamable HTTP transport)

- Resumability behavior (SSE priming events, `closeSSE` / `closeStandaloneSSE` callbacks) is only enabled for protocol versions in the transport's supported-versions list that are `>= 2025-11-25`. Unknown future version strings in an `initialize` request body no longer enable it.
- Session-ID mismatch still responds `404` with JSON-RPC `-32001` (`Session not found`), unchanged from v1. This `-32001` is an SDK convention, not spec-assigned; client code should key off the HTTP `404` status, not `-32001`.

##### Server (deprecated accessors and app-factory Origin validation)

- `Server.getClientCapabilities()`, `getClientVersion()`, `getNegotiatedProtocolVersion()` are `@deprecated` but functional. On 2026-07-28 requests, prefer `ctx.mcpReq.envelope`.
- `createMcpExpressApp()` / `createMcpHonoApp()` / `createMcpFastifyApp()` with a localhost-class `host` now also validate the `Origin` header by default. Browser-served clients on a non-localhost origin need `allowedOrigins: [...]` (replaces the default localhost allowlist; validation cannot be disabled for localhost binds). Requests without an `Origin` header are unaffected; a present `Origin` that cannot be parsed — including the opaque **`Origin: null`** sent by sandboxed iframes, `file://` pages, and cross-origin redirects — is **rejected with 403** and cannot be allowlisted via `allowedOrigins`. Framework-agnostic helpers (`validateOriginHeader`, `localhostAllowedOrigins`, `originValidationResponse`) are in `@modelcontextprotocol/server`; `@modelcontextprotocol/node` ships `hostHeaderValidation` / `originValidation` request guards for plain `node:http`.

##### Server (McpServer / Streamable HTTP behavior)

- **Eager capability-handler install.** `McpServer` now installs list/read/call handlers for every primitive capability declared in `ServerOptions.capabilities`, even with zero registrations. `new McpServer(info, { capabilities: { tools: {} } })` with no registered tools answers `tools/list` with `{ tools: [] }` instead of `-32601 Method not found`. Low-level `Server` users remain responsible for registering handlers for declared capabilities — with one exception: declaring the `logging` capability (in the constructor's capabilities or via pre-connect `registerCapabilities()`) installs the `logging/setLevel` handler on the low-level `Server` too, so `logging/setLevel` requests that answered `-32601` in v1 now resolve. Eager install also rewrites the **advertised** capability objects: a declared `tools: {}` / `resources: {}` / `prompts: {}` is advertised with `listChanged: true` at construction, so capability pins and initialize-result golden tests need re-baselining. To advertise without the default, set `listChanged: false` explicitly; capabilities declared on the low-level `Server` are advertised verbatim.
- **`WebStandardStreamableHTTPServerTransport` store-first `eventStore` semantics.** Request-related events emitted after `closeSSE()` — and the final response when no per-request stream is connected — are now persisted to the configured `eventStore` for replay (v1 dropped them / threw `"No connection established"`). Without an `eventStore`, the same condition surfaces via `onerror` and the request id is retired. `NodeStreamableHTTPServerTransport` is a thin wrapper over `WebStandardStreamableHTTPServerTransport`, so this — like every behavioral note on the web-standard transport — applies to the Node transport too.
- **`registerResource` reserves the `cacheHint` config key.** It is validated (`RangeError` on invalid values) and stripped from the resource's list metadata; v1 passed it through verbatim as ordinary metadata. Untyped callers that previously smuggled a `cacheHint` key through resource metadata should rename it.

##### `ctx.mcpReq.log()` is request-related on every era

`ctx.mcpReq.log()` now emits its `notifications/message` request-related (it rides the in-flight exchange like progress) on every era. On a 2025-era sessionful Streamable HTTP transport this moves handler-emitted logs from the standalone GET stream onto the per-request POST response stream — a spec-conformance correction. The session-scoped `logging/setLevel` filter applies as before on 2025-era connections. (On 2026-07-28 requests, the per-request `_meta.logLevel` envelope key is the filter — see [support-2026-07-28.md](./support-2026-07-28.md#serving-the-2026-07-28-revision).)

##### Wire tightening (every era)

- **`CallToolResult.content` keeps the v1 parse tolerance on the legacy era.** An inbound result without `content` defaults to `[]` (deployed servers omit it alongside `structuredContent`); 2026-07-28 connections stay strict. Authoring is era-independent: the TypeScript surface requires `content` on handler results, except successful results of a `registerTool` tool with a typed `outputSchema`, which may omit it. `McpServer` gives any content-less tool result that carries `structuredContent` a JSON text block of that value; a content-less result without `structuredContent` is normalized to `content: []` before it reaches the wire. One sharpening remains: a content-less body carrying another result family's vocabulary (a task handle or an `input_required` round) is still rejected loudly — tolerance never turns a different result kind into a silent empty success. A body whose only foreign key was `resultType` strips to an empty object and defaults, exactly as v1 parsed a payload-free body.
- **`ElicitResult.content` values are typed and validated as `string | number | boolean | string[]`.** v1's TypeScript surface accepted `Record<string, unknown>` content values; an elicitation handler returning arbitrary objects now fails to compile (and fails schema validation) — narrow to the primitives the elicitation spec allows.
- **Custom (3-arg) handlers receive `_meta`.** `setRequestHandler(method, {params}, handler)` used to delete `params._meta` before validation; it now passes `_meta` through (minus the reserved `io.modelcontextprotocol/*` envelope keys). If your params schema is strict, add an optional `_meta` member.
- **`specTypeSchemas` validate the neutral model.** Result entries no longer accept `resultType`; the validators for the 2025-only task message types and `RequestMetaEnvelope` left the public set (`SpecTypeName` narrowed accordingly).
- **Sampling `hasTools` discriminant** now keys on `tools || toolChoice` (previously `tools` only) when selecting the with-tools `CreateMessageResult` variant, on every era.
- **Inbound frames that fail message-shape validation are not answered.** v2 routes every inbound frame through typed message guards; a frame that matches no JSON-RPC shape (e.g. a hand-built ping with an explicitly-`undefined` `id`, or non-object `params`) is dropped and surfaces only via `onerror` (`Unknown message type: …`) — no response is sent. v1-era test fences that await a reply to a hand-written raw frame hang instead of resolving; send through the typed surface (`client.ping()`, `client.request()`) instead.

##### Experimental tasks interception removed

The 2025-11 task side-channel through `Protocol` is removed (was always `@experimental`). No mechanical migration; remove usages. Gone: `ProtocolOptions.tasks`, `protocol.taskManager`, `RequestOptions.task` / `relatedTask`, `BaseContext.task`, `assertTaskCapability` / `assertTaskHandlerCapability`, `*.experimental.tasks.*` accessors and `Experimental{Client,Server,McpServer}Tasks`, `requestStream` / `callToolStream` / `createMessageStream` / `elicitInputStream` and the `ResponseMessage` types they yielded, `registerToolTask`, `ToolTaskHandler`, `TaskRequestHandler`, `CreateTaskRequestHandler`, `TaskMessageQueue`, `InMemoryTaskMessageQueue`, `BaseQueuedMessage` / `Queued*`, `CreateTaskServerContext`, `TaskServerContext`, `TaskToolExecution`, `TaskStore`, `InMemoryTaskStore`, `CreateTaskOptions`, `isTerminal`, and the `new McpServer(info, { taskStore, taskMessageQueue })` constructor option keys (the codemod emits an action-required diagnostic at each — remove the option).

The task **wire types** remain importable as `@deprecated` vocabulary for 2025-11-25 interop — see [support-2026-07-28.md](./support-2026-07-28.md#tasks-deprecated-wire-vocabulary).

##### Specification clarifications adopted (no SDK behavior change)

The 2026-07-28 specification revision includes a number of documentation-only clarifications recorded here so an audit of the revision's changelog against this guide is complete; nothing in this list requires code changes: per-operation timeout guidance removal (`RequestOptions.timeout` / `DEFAULT_REQUEST_TIMEOUT_MSEC` unchanged); stdio shutdown wording; transports-as-bindings reframe; `resources/read` wording (the `file://` path-sanitization MUST is server-author guidance — your handler must reject traversal / symlink escapes itself); `PromptMessage` resource links (already in `ContentBlock`); completion `ref/resource` URI templates; pagination empty-string cursors (already passed through verbatim); sampling host-requirement docs; elicitation statefulness wording; cosmetic schema/JSDoc sweeps.

### Enhancements

#### Automatic JSON Schema validator selection by runtime

The SDK auto-selects the validator: Node.js → AJV; Cloudflare Workers (workerd) → `@cfworker/json-schema`. Cloudflare Workers users can remove explicit `jsonSchemaValidator` configuration. You don't need to install `ajv`, `ajv-formats`, or `@cfworker/json-schema` for the default path. To customize the built-in backend, import the named class from the explicit subpath (`@modelcontextprotocol/{client,server}/validators/ajv` or `…/cf-worker`) — importing from a subpath means the corresponding peer dep must be in your `package.json`.

#### `Client.connect(transport, { prior })` — connect from a cached era verdict

Probe once, persist `client.getDiscoverResult()` (`JSON.stringify`), and feed it to every worker as `client.connect(transport, { prior: { kind: 'modern', discover } })`. New exported types `ConnectOptions` (extends `RequestOptions` with `prior?: PriorDiscovery`) and `PriorDiscovery` — a cached era verdict: the modern arm wraps a `DiscoverResult` (zero round trips), the legacy arm (`{ kind: 'legacy' }`) skips the probe and runs the plain `initialize` handshake for servers known to be pre-2026. Freshness is the supplying host's responsibility — date cached legacy verdicts in your own storage and stop supplying them past your policy horizon (a stale one succeeds silently against an upgraded server).

#### Serving the 2026-07-28 revision

`createMcpHandler`, `serveStdio`, `versionNegotiation`, multi-round-trip requests (`requestState`), client cancellation via stream-close, `subscriptions/listen`, `Mcp-Param-*` headers, and per-era wire codecs are covered in **[support-2026-07-28.md](./support-2026-07-28.md)** — they are net-new in v2, not v1→v2 breaks.

### Unchanged APIs

The following are unchanged between v1 and v2 apart from the import path — except where an entry notes its own signature change:

- `Client` constructor and `connect`, `close`, and the typed verbs (`listTools`, `listPrompts`, `listResources`, `readResource`, …) — note `callTool()` and `request()` signatures changed (schema parameter dropped for spec methods).
- `McpServer` constructor, `server.connect(transport)`, `server.close()`, and the `McpServer.server` accessor — still the supported way to call the low-level `Server`'s push verbs (`createMessage` / `listRoots` / `sendLoggingMessage` — ⚠ `@deprecated`, see [§Deprecated in v2](./upgrade-to-v2-1.md#deprecated-in-v2-sep-2577)) outside a handler context.
- The server Streamable HTTP transports' **constructor options** (`sessionIdGenerator`, `onsessioninitialized`, `onsessionclosed`, `enableJsonResponse`, `eventStore`, `retryInterval`) and the `handleRequest` surface — only the class name and import moved: `StreamableHTTPServerTransport` is now `NodeStreamableHTTPServerTransport` from `@modelcontextprotocol/node`, a thin wrapper over `WebStandardStreamableHTTPServerTransport` from `@modelcontextprotocol/server`, which exposes the same options ([decision rule](./upgrade-to-v2-1.md#imports--transports)). The transport-level `closeSSEStream(requestId)` / `closeStandaloneSSEStream()` methods keep their v1 names too — only the handler-context accessors moved to `ctx.http` ([remap table](./upgrade-to-v2-1.md#low-level-protocol--handler-context-ctx)).
- `UriTemplate` (v1: `@modelcontextprotocol/sdk/shared/uriTemplate.js`) — `expand` / `match` semantics carry over; import it from `@modelcontextprotocol/server` or `@modelcontextprotocol/client` (top-level export; the codemod rewrites the path).
- `StreamableHTTPClientTransport`, `SSEClientTransport` constructors and options — including resumability: the per-request `resumptionToken` / `onresumptiontoken` request options carry over from v1 unchanged ([Resume a dropped stream](../ts-serving/sessions-state-scaling.md#resume-a-dropped-stream)).
- `StdioClientTransport` and `StdioServerTransport` — **import path moved** to the `./stdio` subpath and gained an optional `maxBufferSize` ([Imports & transports](./upgrade-to-v2-1.md#imports--transports)).
- The **`Transport` interface contract** — `start` / `send` / `close`, `onmessage` / `onclose` / `onerror`, optional `sessionId` and `setProtocolVersion`, `TransportSendOptions`, `MessageExtraInfo`. Hand-rolled v1 transports (recording wrappers, test doubles, decorators) compile and run against v2 with only the import path updated. v2 adds **optional** members only — `hasPerRequestStream` and `setSupportedProtocolVersions` on the interface, `requestSignal` / `headers` / `onRequestStreamEnd` on `TransportSendOptions` — which matter only for 2026-era per-request-stream cancellation and `Mcp-Param-*` header attachment ([support-2026-07-28.md](./support-2026-07-28.md)).
- All TypeScript **type** definitions from `types.ts` (except the aliases listed under [Removed type aliases](#removed-type-aliases) and the `experimental` capability payload narrowing — see [Types & schemas](#types--schemas)).
- Tool, prompt, and resource callback return types.

> The `Server` (low-level) constructor and **most** of its methods are unchanged, but `setRequestHandler` / `setNotificationHandler` and `request()` signatures changed ([Low-level protocol](./upgrade-to-v2-1.md#low-level-protocol--handler-context-ctx)). In particular, `Server.createElicitationCompletionNotifier()` is unchanged — including its construction-time client-capability check — for 2025-era URL-mode elicitation ([support-2026-07-28.md](./support-2026-07-28.md)). The Zod `*Schema` constants are **not** part of the unchanged surface — they moved to `@modelcontextprotocol/core` ([Types & schemas](#types--schemas)).

### Need help?

- The codemod's [`@mcp-codemod-error`](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/README.md) markers point at every site it could not safely rewrite.
- The [Troubleshooting](../ts-advanced/troubleshooting.md) page covers common errors and their fixes.
- Runnable [examples](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.6.0/examples) for every subsystem.

## Notes

- Corrected from the official docs: the "Dual-role processes" paragraph in the source says `instanceof` never crosses the client and server packages, which contradicts the "Errors" introduction. At v2.6.0 the error classes brand-match across bundled copies ([crossBundleBrand.ts](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/core-internal/src/errors/crossBundleBrand.ts)), so the failure is limited to copies that predate brand matching.
- Omitted: the request to open a GitHub issue in "Need help?".
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/migration/upgrade-to-v2.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/auth.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/types-schemas.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/behavioral-changes.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/enhancements.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/unchanged-apis.md (pinned to v2.6.0, retrieved 2026-12-23)

## Related

- [Upgrade to v2 (1/2)](./upgrade-to-v2-1.md)
- [Migration guides](./overview.md)
- [Troubleshooting](../ts-advanced/troubleshooting.md)
- [OAuth](../ts-clients/oauth.md)

# Client ID Metadata Document (CIMD)

Lets an OAuth client identify itself without registering first. The client's `client_id` is the exact HTTPS URL of a metadata document it hosts. Better Auth validates the document and persists the client through the OAuth Provider's canonical registration path (CIMD draft-02).

## Signature / Usage

```bash
npm install @better-auth/cimd
```

```ts
import { betterAuth } from "better-auth";
import { jwt } from "better-auth/plugins";
import { oauthProvider } from "@better-auth/oauth-provider";
import { cimd } from "@better-auth/cimd";
import { fetchClientMetadataResource } from "@better-auth/cimd/node";

export const auth = betterAuth({
  plugins: [
    jwt(),
    oauthProvider({
      loginPage: "/login",
      consentPage: "/consent",
      scopes: ["openid", "profile", "email", "offline_access"],
    }),
    cimd({
      fetchClientMetadataResource,
    }),
  ],
});
```

MCP composition (MCP 2026-07-28 normatively references CIMD draft-00; the explicit profile adds MCP's required `client_name` and `redirect_uris`):

```ts
plugins: [
  mcp({
    resource: "https://mcp.example.com/mcp",
    scopes: ["mcp:tools"],
  }),
  cimd({
    fetchClientMetadataResource,
    metadataProfile: "mcp-2026-07-28",
  }),
];
```

Full configuration:

```ts
cimd({
  fetchClientMetadataResource,
  metadataRevalidationInterval: "10m",
  maxCacheEntries: 1000,
  metadataFetchPolicy: {
    minimumFetchInterval: 1,
    maximumConcurrentFetches: 16,
    maximumConcurrentFetchesPerOrigin: 4,
    maximumFetchesPerMinute: 120,
    maximumFetchesPerOriginPerMinute: 30,
  },
  originBoundFields: ["post_logout_redirect_uris"],
  isMetadataDocumentUrlAllowed(clientIdUrl) {
    return new URL(clientIdUrl).hostname.endsWith(".trusted.example");
  },
  onClientCreated({ client, clientMetadataDocument, context }) {
    // Assign local trust or audit state.
  },
  onClientRefreshed({ client, previousClient, clientMetadataDocument, context }) {
    // Compare the previous and current records and apply operator policy.
  },
});
```

Explicit discovery composition:

```ts
oauthProvider({
  extensions: [
    {
      clientDiscovery: createCimdClientDiscovery({
        fetchClientMetadataResource,
        metadataRevalidationInterval: "60m",
      }),
    },
  ],
});
```

Example metadata document (`https://client.example.com/client-metadata.json`):

```json
{
  "client_id": "https://client.example.com/client-metadata.json",
  "grant_types": ["client_credentials"],
  "token_endpoint_auth_method": "private_key_jwt",
  "jwks_uri": "https://client.example.com/jwks.json"
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| fetchClientMetadataResource | `(input: RequestInfo \| URL, init?: RequestInit) => Promise<Response>` | required | Runtime-owned transport for metadata documents and discovery-owned resources. Must resolve once, reject RFC 6890 special-use addresses, pin the approved address, and refuse redirects. |
| metadataProfile | `"mcp-2026-07-28"` | — | Adds the metadata requirements of MCP 2026-07-28, which normatively pins CIMD draft-00. |
| metadataRevalidationInterval | `number \| string` | `"60m"` | Maximum and fallback cache freshness lifetime. Expired entries are revalidated on next client resolution; no background fetch. Numbers are seconds; strings are duration expressions. |
| maxCacheEntries | `number` | `1000` | Maximum validated metadata documents retained by this plugin instance. |
| metadataFetchPolicy | `{ minimumFetchInterval?; maximumConcurrentFetches?; maximumConcurrentFetchesPerOrigin?; maximumFetchesPerMinute?; maximumFetchesPerOriginPerMinute? }` | `{ minimumFetchInterval: 1, maximumConcurrentFetches: 16, maximumConcurrentFetchesPerOrigin: 4, maximumFetchesPerMinute: 120, maximumFetchesPerOriginPerMinute: 30 }` | Reject-immediately request-amplification limits. Numeric `minimumFetchInterval` is seconds and paces retries after failed fetches. Minute limits use a rolling 60-second window. `0` disables failed-fetch pacing only. |
| originBoundFields | `string[]` | `["post_logout_redirect_uris"]` | Metadata URL fields that must share the `client_id` origin. Only `post_logout_redirect_uris` is bound by default. `redirect_uris` is excluded because authorization still requires exact redirect URI matching. The informative URIs `client_uri`, `logo_uri`, `tos_uri`, and `policy_uri` are never bound by default. HTTP(S) loopback redirect URLs are exempt in both fields. In `redirect_uris`, any private-use redirect is exempt. In `post_logout_redirect_uris`, only the authority-free private-use form, such as `com.example.app:/logout`, is exempt. |
| metadataStaleIfError | `number \| string` | — | How long after its last validation a stored client is still served when refreshing its metadata document fails transiently. At most 24 hours. Numbers are seconds; strings are duration expressions. |
| isCrossOriginJwksUriAllowed | `({ clientId, jwksUri }, context) => boolean \| Promise<boolean>` | always reject | Allows a `jwks_uri` that is on neither the `client_id` origin nor a trusted origin. Called only for such a `jwks_uri`: at registration, on refresh, when an administrator updates the client, and before each client assertion. Only a resolved `true` allows it. |
| isMetadataDocumentUrlAllowed | `(clientIdUrl, context) => boolean \| Promise<boolean>` | always allow | Application policy evaluated before the required transport runs. |
| onClientCreated | `(event: CimdClientCreatedEvent) => void \| Promise<void>` | — | Best-effort notification after initial persistence. |
| onClientRefreshed | `(event: CimdClientRefreshedEvent) => void \| Promise<void>` | — | Best-effort refresh notification. `previousClient` lets operators detect security-relevant metadata changes. |

## Notes

- `fetchClientMetadataResource` is required. The Node.js implementation in `@better-auth/cimd/node` resolves the hostname once, rejects non-public-routable results, connects only to the validated addresses on an isolated connection (trying the next one when an address is unreachable; v1.7.10 docs: pins one approved address), preserves Host and TLS certificate identity, never follows redirects, and supports only `GET` and `HEAD`. A metadata URL whose host is a public IP literal skips DNS and connects directly; the certificate must then name the IP address, and a non-public literal is rejected. The transport stops waiting for DNS when the abort signal fires, but the system resolver cannot cancel a started lookup, so at most 16 lookups can be outstanding in the process (abandoned ones included); while 16 are outstanding a fetch to any hostname fails at once, answered like a metadata fetch governor limit with HTTP 429 `temporarily_unavailable`, with no `minimumFetchInterval` backoff but still counted against the rolling fetch budgets. Bun, Deno, Workers, and other runtimes must provide an equivalent secure transport.
- Do not perform a DNS check and then call `globalThis.fetch`; that re-resolves the hostname and is vulnerable to DNS rebinding.
- MCP profile requires `client_id`, `client_name`, and a non-empty `redirect_uris` array. DCR remains disabled unless the OAuth Provider explicitly enables it.
- Draft-02 validation: `client_id` must equal the requested metadata URL (simple string comparison; explicit default ports are significant). URLs must be HTTPS without credentials, fragments, dot segments, special-use hosts, and must have an explicit path. `client_name` and `redirect_uris` are optional for generic clients.
- Declaring `client_credentials` grants no machine scopes: new discovered clients persist an empty server-owned `clientCredentialsScopes` ceiling until an administrator assigns scopes; refresh preserves it.
- Supported auth methods for discovered clients: `none` and `private_key_jwt`. Inline `jwks` must be `{ "keys": [...] }`; EC keys P-256/P-384/P-521, OKP keys Ed25519. `backchannel_logout_uri` and `backchannel_logout_session_required` are rejected. Server-owned fields cannot be supplied by the document.
- Discovered clients are stored in `oauthClient` with `clientDiscoveryId: "cimd"`, preventing takeover of managed or DCR clients whose IDs begin with `https://`.
- Cache semantics are shared-cache: `s-maxage` over `max-age` and `Expires`; `no-store`, `private`, and `Vary: *` prevent caching. Refresh is fail closed: a network, validation, or persistence failure preserves previous state but rejects the current OAuth request.
- Limits: five-second timeout, streaming 5 KB metadata-document limit, 64 KiB discovery-owned JWKS limit, JSON / `application/*+json` media types, redirects rejected. Loopback Client Identifier URLs are not supported.
- Validation follows draft-02; where draft-03 changed a rule, the official page cites the draft-03 section it follows. `client_uri` is no longer origin-bound by default: CIMD draft-03 §4.4 forbids an authorization server from requiring `client_uri` to share the origin of the `client_id` or of any redirect URI, so adding it to `originBoundFields` is your own policy that contradicts the draft and makes clients whose website is on another origin fail to register. Each informative URI must still be a credential-free HTTP(S) URL on a public host. `client_name` and these URLs are claims by the client, not proof of its identity; on your consent page show the `client_id` host and serve a logo only from a copy you fetched and trust (see `oauth-provider-sign-in-flow.md`).
- Key set origin: by default a discovered client's `jwks_uri` must be on the origin of its `client_id` URL or in `trustedOrigins`; otherwise it is rejected with `jwks_uri must belong to a trusted origin or the Client ID Metadata Document origin`. That fetch does not go through `isMetadataDocumentUrlAllowed` or `metadataFetchPolicy`, so the origin rule limits where a document can make your server send requests. To accept a client that publishes its document and keys on different hosts, return `true` from `isCrossOriginJwksUriAllowed` for that client origin and key origin together (`({ clientId, jwksUri }) => new URL(clientId).origin === "https://client.example.com" && new URL(jwksUri).origin === "https://keys.example.com"`); a function that allows a key origin for every `client_id` lets any document make your server fetch any URL on that origin. Do not add the key origin to `trustedOrigins` instead, since that trusts it app-wide for redirects and request-origin checks. It is called only when the default rule rejects, at first registration, each refresh, an administrator update (such as setting `client_credentials_scopes`), and before each client assertion (keep it fast). `false`, a thrown error, or a rejected promise keeps the rejection; the other `jwks_uri` checks (HTTPS, no credentials, no fragment, public host) run first, and keys are still fetched through `fetchClientMetadataResource`.
- Refresh details (v1.7.30 docs): for the fields the document owns, a refresh stores what the current document lists and clears a value the document stops listing (`client_name`, `contacts`, `jwks`, `jwks_uri`, `post_logout_redirect_uris`, `dpop_bound_access_tokens`); fields that registration fills with a default get the default again (`token_endpoint_auth_method` becomes `none`, `grant_types` becomes `authorization_code`, `response_types` becomes `code` while the grants include `authorization_code`, and is cleared otherwise). A stored `subject_type` stays when the document omits it (a document that states another one still changes it), and server-owned settings (`disabled`, `skipConsent`, `enableEndSession`, `requirePKCE`, `clientCredentialsScopes`) are never read from the document and are kept. A fetched document that a caller fails to save keeps the `minimumFetchInterval` backoff and is dropped from the cache. A fetched document that can be cached is cached once validated, before it is saved; each caller saves it with its own context until one save succeeds, saves are not ordered across callers, and each save that updates a stored client runs `onClientRefreshed`. A caller joining another caller's fetch waits at most 10 seconds, and a fetch that has run for 10 seconds is discarded when any new fetch starts, so it neither caches nor saves (unless it finishes before any newer fetch for that client started, in which case it is saved as if not discarded); the caller then resolves the client again, joining a newer fetch or starting one under the same limits, which fails with `temporarily_unavailable` when no concurrency slot is free.
- Transient refresh failures: refresh remains fail closed unless `metadataStaleIfError` (modeled on RFC 5861 §4 stale-if-error; CIMD draft-03 §6.1 says a transient failure should not invalidate established trust) applies, e.g. `cimd({ fetchClientMetadataResource, metadataStaleIfError: "6h" })`. A failed refresh then returns the stored client unchanged and logs a warning when its `updatedAt` is within the bound and the failure is transient: the plugin's 5-second fetch timeout (when the transport reports its request had reached the host; the Node transport does, a custom transport rejects with an error whose `code` is `ERR_CIMD_REQUEST_ABORTED`, and only after DNS resolution), HTTP 500, 502, 503, or 504, or a connection failure whose error (or `cause` chain) has the code `EAI_AGAIN`, `ECONNRESET`, `ECONNREFUSED`, `ETIMEDOUT`, `EHOSTUNREACH`, `ENETUNREACH`, `EPIPE`, `UND_ERR_CONNECT_TIMEOUT`, `UND_ERR_HEADERS_TIMEOUT`, `UND_ERR_BODY_TIMEOUT`, or `UND_ERR_SOCKET`. Only a successful refresh advances `updatedAt` (an administrator's edit does not), the document is fetched at most once a minute while a stored client is served, and its cache directives including `no-store` do not apply. A `metadataFetchPolicy` limit or the Node transport's DNS lookup limit can also serve the stored client within the age limit when the last transient failure for that client occurred within five minutes; otherwise the refusal returns `temporarily_unavailable`. A terminal failure (a retrieved document that was rejected: other status, a redirect, or an invalid document; the OAuth provider refusing to save the refreshed document; or a refused `client_id` URL) rejects the request and stops this instance from serving the stored client until a refresh succeeds, so an owner can revoke a client by removing its document; other transport errors such as `ENOTFOUND` reject without stopping stale serving. While a stored client is served, document changes (new redirect URIs, keys, or domain owner) are not seen, and terminal failures are recorded in memory, so another or restarted instance can still serve the stored client; choose the shortest bound that covers expected outages. For a `private_key_jwt` client with a `jwks_uri`, the option can extend the existing ten-minute fallback for cached keys (measured from the last successful key fetch; keys are cached in memory only).
- Source: https://www.better-auth.com/docs/plugins/cimd (better-auth v1.7.30 docs)

## Related

- [OAuth Provider](./oauth-provider.md)
- [MCP](./mcp.md)

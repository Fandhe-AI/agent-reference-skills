# Security

Comprehensive reference for Better Auth's security guidelines and best practices.

## Signature / Usage

```typescript
betterAuth({
  trustedOrigins: [
    "https://example.com",
    "https://*.example.com",       // HTTPS only, all subdomains
    "exp://192.168.*.*:*/**",      // custom scheme with path
  ],
  advanced: {
    trustedProxyHeaders: true,     // derive base URL from proxy headers
  },
})
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `trustedOrigins` | `string[] \| async function` | — | Origins allowed to prevent CSRF and open redirects; supports wildcard patterns and custom schemes |
| `advanced.disableCSRFCheck` | `boolean` | `false` | Disable all CSRF protection, including origin validation and Fetch Metadata checks |
| `advanced.disableOriginCheck` | `boolean` | `false` | Disable `trustedOrigins` validation for `callbackURL`, `redirectTo`, `errorCallbackURL`, `newUserCallbackURL`; also disables CSRF protection for backward compatibility |
| `advanced.ipAddress.ipAddressHeaders` | `string[]` | `["x-forwarded-for"]` | Header names to read the client IP address from; list only headers that your proxy or server code sets on every request (replacing any client-sent value) |
| `advanced.trustedProxyHeaders` | `boolean` | — | Derive base URL from `X-Forwarded-Host` / `X-Forwarded-Proto` headers, supporting multi-domain deployments |
| `advanced.crossSubDomainCookies` | `object` | — | Configure cookie sharing across subdomains |
| `emailAndPassword.password` | `object` | `scrypt` | Custom `hash`/`verify` functions for password hashing |
| `secrets` | `Array<{ version: number; value: string }>` | — | Versioned secrets for non-destructive `BETTER_AUTH_SECRET` rotation |

## Notes

- **Password hashing**: `scrypt` by default, memory-hard and CPU-intensive to resist brute-force attacks. Customizable via the `emailAndPassword.password` option's `hash`/`verify` functions.
- **Secret rotation**: non-destructive rotation of `BETTER_AUTH_SECRET` via versioned `secrets` or the `BETTER_AUTH_SECRETS` env var. Encrypted data carries version identifiers; decryption uses direct key lookup without trial attempts. Rotation is non-destructive within the same encryption format and purpose. Legacy (bare-hex) data stays decryptable via the original secret as a fallback within the same purpose, with lazy re-encryption on subsequent writes — no migrations required for ordinary rotation. Upgrading from shared encryption keys to purpose-specific keys changes the format of pending OAuth and SAML state cookies and OAuth Proxy payloads; keeping the original secret does not preserve these pending flows, so upgrade participating servers together and restart sign-in and account-linking flows that began before the cutover (see `storeStateStrategy` in options.md and oauth-proxy.md).
- **Session management**: default lifespan 7 days (customizable); `updateAge` threshold 1 day by default, automatically extending expiration on use; sessions stored in database or secondary storage. Users can revoke sessions to log out from specific devices/browsers.
- **CSRF protection** combines five safeguards: only requests with non-simple headers or `Content-Type: application/json` are accepted (some routes intentionally accept `application/x-www-form-urlencoded` and rely on origin validation, Fetch Metadata checks, and protocol-specific state or nonce validation); the `Origin` header is validated against the base URL and `trustedOrigins` (a same-origin form submission from a page with `Referrer-Policy: no-referrer` can carry `Origin: null`; when `Sec-Fetch-Site` confirms same-origin, the request URL's origin is validated against `trustedOrigins` instead, and requests without that evidence or targeting an untrusted origin stay rejected); session cookies default to `SameSite=Lax` (override via `defaultCookieAttributes`); "first-login CSRF" protection via `Sec-Fetch-Site`/`Sec-Fetch-Mode`/`Sec-Fetch-Dest` headers blocks cross-site navigation requests without cookies (it applies to routes a browser can call as a simple request: the sign-in and sign-up email routes, which accept form submissions, and routes that take no request body, such as anonymous sign-in), falling back to origin validation when Fetch Metadata headers are absent; GET requests are assumed read-only, and mutations like OAuth callbacks validate `nonce`/`state` parameters.
- **OAuth & state management**: OAuth state and PKCE values are stored in the database to prevent CSRF attacks and code injection; values are automatically removed once the flow completes.
- **Cookie security**: HTTPS does not encrypt cookie contents by itself: the `Secure` attribute (applied automatically for HTTPS base URLs / production) only restricts sending the cookie to HTTPS; the session token cookie is signed with the secret to prevent tampering, and the optional `session_data` cache cookie is signed (`compact`/`jwt`) or encrypted only with the `jwe` strategy (see cookies.md); `HttpOnly` prevents client-side JS access; `SameSite=lax` by default; cross-subdomain sharing configurable via `crossSubDomainCookies`; cookie names are customizable to minimize fingerprinting risk.
- The custom password hashing option is documented as `emailAndPassword.password` (not a top-level `password`), matching email-password.md and options.md (Adapted from the official docs).
- **Rate limiting**: built-in protection against brute-force attacks across all routes, with stricter limits on high-risk endpoints.
- **IP address & proxy headers**: IP detection defaults to the `X-Forwarded-For` header, which clients can set themselves. Per-client limits only work when (a) your proxy or server code sets the address in a header on every request and replaces any value the client sent (list it in `ipAddress.ipAddressHeaders`), or (b) your proxies append to `X-Forwarded-For` and you list them in `advanced.ipAddress.trustedProxies`. See concepts/rate-limit.md ("Connecting IP Address") for how to configure each setup. When `trustedProxyHeaders` is enabled, the base URL is derived from `X-Forwarded-Host`/`X-Forwarded-Proto` (for dynamic `baseURL` with `allowedHosts` these headers are ignored unless it is enabled — changed in 1.7); resolution priority is static `baseURL` > env vars (`BETTER_AUTH_URL`, `NEXT_PUBLIC_BETTER_AUTH_URL`) > proxy headers (when enabled) > request URL origin fallback. Only enable when proxy headers are trustworthy and reverse proxies are configured correctly.
- **Trusted origins**: prevent CSRF attacks and open redirects. Remove `localhost` from production instances. Supports wildcard patterns (`*.example.com`, `https://*.example.com`, `http://*.dev.example.com`) and custom schemes for mobile/extensions (`myapp://`, `chrome-extension://EXTENSION_ID`, `exp://**`, `exp://10.0.0.*:*/**`). Can also be an async function evaluated per request — this has performance implications for dynamic fetching. Relative callback and redirect URLs support standard path, query, and fragment syntax but must begin with a single `/`; protocol-relative URLs (`//...`), backslashes, control characters, and encoded path separators in the path are rejected.
- **Email enumeration protection**: when `requireEmailVerification` is enabled or `autoSignIn` is `false`, sign-up endpoints return identical `200` responses regardless of email registration status (OWASP best practice); timing attacks are mitigated through password hash simulation on duplicate attempts.
- **Security reporting**: discovered vulnerabilities should be reported to `security@better-auth.com` for prompt remediation, with credit given for validated discoveries.
- Better Auth implements defense-in-depth through multiple layers — encryption, origin validation, state management, rate limiting, and Fetch Metadata protection — requiring careful configuration of `trustedOrigins` and proxy headers for production deployments.
- Cookie security bullet corrected: HTTPS/`Secure` does not encrypt cookies; the session token cookie is signed, and only the optional `session_data` cache cookie with the `jwe` strategy is encrypted. The official summary said encryption is enabled by default for HTTPS (Adapted from the official docs)

### Your own routes that call `auth.api`

These checks (CSRF, origin) run only for requests that reach `auth.handler`. A direct `auth.api` call skips them, even when you pass the browser's headers. It also skips the `trustedOrigins` check on `callbackURL`, `errorCallbackURL`, `newUserCallbackURL`, and `redirectTo`, so validate any of those your route takes from the request. If your own route changes state for a cookie-authenticated browser request, reject it unless its `Origin` is trusted:

```typescript
const origin = request.headers.get("origin");
const context = await auth.$context;
if (!origin || !context.isTrustedOrigin(origin)) {
  return new Response(null, { status: 403 });
}
```

`isTrustedOrigin` checks the origins resolved at startup. If your `trustedOrigins` function adds origins based on the request, include those in the check, or forward the request to `auth.handler` when the endpoint has an HTTP route.

- Source: https://www.better-auth.com/docs/reference/security (better-auth v1.7.30 docs)

## Related

- [options](./options.md)

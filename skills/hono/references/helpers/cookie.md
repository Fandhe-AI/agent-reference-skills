# Cookie Helper

Read, write, and delete HTTP cookies with optional cookie prefixes.

## Signature / Usage

```ts
import {
  getCookie, setCookie, deleteCookie,
  getSignedCookie, setSignedCookie,
  generateCookie, generateSignedCookie,
} from 'hono/cookie'

app.get('/', (c) => {
  const all = getCookie(c)                          // all cookies
  const value = getCookie(c, 'name')                // single cookie
  const secure = getCookie(c, 'name', 'secure')     // with prefix

  setCookie(c, 'session', 'abc123', {
    path: '/',
    httpOnly: true,
    secure: true,
    maxAge: 3600,
    sameSite: 'Lax',
  })

  const deleted = deleteCookie(c, 'session', { path: '/' })
})
```

## Options / Props

### `getCookie(c, name?, prefix?)`

| Parameter | Type | Description |
|-----------|------|-------------|
| `c` | `Context` | Hono context |
| `name` | `string` (optional) | Cookie name; omit to get all cookies |
| `prefix` | `'secure' \| 'host'` (optional) | Cookie prefix for security attributes |

Returns: `string` (single cookie) or `Record<string, string>` (all cookies).

### `setCookie(c, name, value, options?)`

| Option | Type | Description |
|--------|------|-------------|
| `domain` | `string` | Cookie domain |
| `expires` | `Date` | Expiry date |
| `httpOnly` | `boolean` | HTTP-only flag |
| `maxAge` | `number` | Max age in seconds (must be ≤ 400 days) |
| `path` | `string` | Cookie path |
| `secure` | `boolean` | Secure flag |
| `sameSite` | `'Strict' \| 'Lax' \| 'None'` | SameSite policy |
| `priority` | `'Low' \| 'Medium' \| 'High'` | Cookie priority |
| `prefix` | `'secure' \| 'host'` | Cookie prefix |
| `partitioned` | `boolean` | Partitioned (CHIPS) attribute |

### `deleteCookie(c, name, options?)`

Options: `path`, `secure`, `domain`. Returns the deleted cookie value.

### `getSignedCookie(c, secret, name?, prefix?)` / `setSignedCookie(c, name, value, secret, options?)`

Signed cookies use HMAC SHA-256. `getSignedCookie` returns `false` if its signature fails verification.

```ts
await setSignedCookie(c, 'user', 'alice', 'mysecret', { httpOnly: true })
const user = await getSignedCookie(c, 'mysecret', 'user')
// returns false if tampered
```

### `generateCookie(name, value, options?)` / `generateSignedCookie(name, value, secret, options?)`

Generate cookie strings without setting them in response headers. Useful for constructing `Set-Cookie` headers manually.

```ts
const cookieStr = generateCookie('session', 'abc123', { httpOnly: true })
const signedStr = await generateSignedCookie('session', 'abc123', 'secret')
```

## Notes

- `getSignedCookie` distinguishes two cases: a cookie that has a signature but fails verification returns `false`; a cookie without a valid signature format is treated as not being a signed cookie and returns `undefined` (same as a missing cookie). This applies to single-name and all-cookies retrieval. Both are falsy, so `if (!value)` handles both
- `maxAge` values greater than 400 days will throw an error per RFC best practices
- `sameSite` and `priority` options are validated against their allowed values; invalid values throw a `TypeError`
- Cookie prefix rules: `__Secure-` requires `secure: true`; `__Host-` requires `secure: true`, `path: '/'`, and no `domain`
- Since v4.13.17 the `__Secure-` and `__Host-` prefixes are matched case-insensitively (also in `CookieConstraint`). Source: https://github.com/honojs/hono/releases/tag/v4.13.17
- v5: `setSignedCookie()`, `getSignedCookie()`, `serializeSigned()` and `parseSigned()` sign the cookie name together with the value. A value signed for one cookie name no longer verifies under another name, and signed cookies issued by v4 fail verification in v5 (treated as missing, so set them again; the same secret can be kept). See guides/migrating-to-v5.md.
- Since v4.13.20 a lone double quote is not accepted as a cookie value (https://github.com/honojs/hono/releases/tag/v4.13.20).
- Source: https://hono.dev/docs/helpers/cookie (honojs/website@b82c004, retrieved 2026-12-10)
- Since v5.0.5 signed cookies accept only the exact (canonical Base64) signature spelling that Hono writes. Source: https://github.com/honojs/hono/releases/tag/v5.0.5

## Related

- [JWT Helper](./jwt.md)

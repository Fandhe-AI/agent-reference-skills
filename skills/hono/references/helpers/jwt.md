# JWT Helper

Sign, verify, and decode JSON Web Tokens (HS256 by default).

## Signature / Usage

```ts
import { sign, verify, decode } from 'hono/jwt'

// Sign
const token = await sign({ sub: 'user123', exp: Math.floor(Date.now() / 1000) + 300 }, 'secret')

// Verify (throws on invalid/expired token)
const payload = await verify(token, 'secret', 'HS256')

// Decode without verification
const { header, payload } = decode(token)
```

## Options / Props

### `sign(payload, secret, alg?)`

| Parameter | Type | Description |
|-----------|------|-------------|
| `payload` | `unknown` | Data to encode |
| `secret` | `string` | Signing key |
| `alg` | `string` (optional) | Algorithm; defaults to `'HS256'` |

Returns: `Promise<string>` — signed JWT.

### `verify(token, secret, alg, issuer?)`

| Parameter | Type | Description |
|-----------|------|-------------|
| `token` | `string` | JWT to validate |
| `secret` | `string` | Verification key |
| `alg` | `string` | Algorithm used when signing |
| `issuer` | `string \| RegExp` (optional) | Expected `iss` claim |
| `aud` | `string \| string[] \| RegExp` (optional) | Expected audience; if set, the token must include a matching `aud` |
| `typ` | `string \| string[]` (optional) | Expected `typ` header, e.g. `at+jwt`; if unset, only `JWT` or no `typ` is accepted |

Returns: `Promise<any>` — decoded payload if valid; throws otherwise.

Validates: `exp`, `nbf`, `iat`, `iss`.

### `decode(token)`

| Parameter | Type | Description |
|-----------|------|-------------|
| `token` | `string` | JWT to decode |

Returns: `{ header: any; payload: any }` — decoded without signature verification.

## Notes

- `typ` is available from Hono v4.13.19.
- `decode` does **not** verify the signature; use only for inspection/debugging
- For route-level auth, prefer the `hono/jwt` middleware over calling `verify` manually
- Source: https://hono.dev/docs/helpers/jwt (honojs/website@b82c004, retrieved 2026-12-10)

## Related

- [Cookie Helper](./cookie.md)

# JWT Middleware

Validates JSON Web Tokens from the `Authorization` header. Stores the decoded payload in context via `c.get('jwtPayload')`.

## Signature / Usage

```ts
import { jwt } from 'hono/jwt'
import type { JwtVariables } from 'hono/jwt'

type Env = { Variables: JwtVariables }

const app = new Hono<Env>()
app.use('/api/*', jwt({ secret: 'it-is-very-secret', alg: 'HS256' }))
app.get('/api/page', (c) => {
  const payload = c.get('jwtPayload')
  return c.json(payload)
})
```

## Options / Props

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `secret` | `string` | Yes | Secret key for token verification |
| `alg` | `string` | Yes | Algorithm used for verifying. Supported: `HS256`, `HS384`, `HS512`, `RS256`, `RS384`, `RS512`, `PS256`, `PS384`, `PS512`, `ES256`, `ES384`, `ES512`, `EdDSA` |
| `cookie` | `string` | No | Cookie key to retrieve the JWT from instead of the header |
| `headerName` | `string` | No | Custom header name (default: `Authorization`) |
| `realm` | `string` | No | `realm` of the `WWW-Authenticate` challenge header on `401` responses (default: the request URL) |
| `verification` | `VerifyOptions` | No | Claim validation config (see below) |
| `verification.iss` | `string \| RegExp` | No | Expected issuer; `iss` is not checked if unset |
| `verification.aud` | `string \| string[] \| RegExp` | No | Expected audience; if set, the token must carry a matching `aud` |
| `verification.nbf` | `boolean` | No | Verify "not before" claim (default: `true`) |
| `verification.iat` | `boolean` | No | Verify "issued at" claim (default: `true`) |
| `verification.exp` | `boolean` | No | Verify expiration time (default: `true`) |
| `verification.typ` | `string \| string[]` | No | Expected `typ` header (e.g. `at+jwt`, RFC 9068). If set, the token must have one of these values and a token without `typ` is rejected; if unset, only `JWT` or no `typ` is accepted |

## Notes

- The `Authorization` header must include the `Bearer` scheme exactly (e.g. `Bearer <token>`). Other schemes are rejected with a `401`. This validation was tightened in v4.12.21.
- Corrected from the previous revision of this page: `alg` is required (the official page marks it `required` and `hono@5.0.0` types it as non-optional), and the claim options are under `verification` (not `verifyOptions`). Examples now pass `alg: 'HS256'`, as the official page does.
- `verification.typ` is new in Hono v4.13.19 (https://github.com/honojs/hono/releases/tag/v4.13.19). Since v4.13.21 a JWT signature must be in the canonical Base64URL form (padding or non-zero unused bits are rejected; https://github.com/honojs/hono/releases/tag/v4.13.21).
- For dynamic secrets (e.g. from `c.env`), wrap the middleware in a custom handler function.
- Source: https://hono.dev/docs/middleware/builtin/jwt (honojs/website@b82c004, retrieved 2026-12-10)

## Related

- [Bearer Auth](./bearer-auth.md)
- [JWK](./jwk.md)
- [JWT Helper](../helpers/jwt.md)

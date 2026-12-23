# JWT

The JWT plugin enables authenticating users with JWT tokens for services that cannot use sessions. It provides an endpoint to obtain a JWT token and a JWKS endpoint for token verification.

Not a replacement for sessions — use it for services that require JWT tokens.

## Signature / Usage

### Setup (server side)

```typescript
import { betterAuth } from "better-auth"
import { jwt } from "better-auth/plugins"

export const auth = betterAuth({
    plugins: [
        jwt(),
    ]
})
```

Migration:

```bash
npx auth migrate
# or
npx auth generate
```

### Setup (client side)

```typescript
import { createAuthClient } from "better-auth/client"
import { jwtClient } from "better-auth/client/plugins"

export const authClient = createAuthClient({
    plugins: [
        jwtClient()
    ]
})
```

### Get token (client)

```typescript
const { data, error } = await authClient.token()
if (data) {
    const jwtToken = data.token
}
```

### HTTP endpoint

`GET /api/auth/token`

Response: `{ "token": "ey..." }`

### Via session header

```typescript
await authClient.getSession({
    fetchOptions: {
        onSuccess: (ctx) => {
            const jwt = ctx.response.headers.get("set-auth-jwt")
        }
    }
})
```

### JWKS endpoint

`GET /api/auth/jwks`

```json
{
    "keys": [{
        "crv": "Ed25519",
        "x": "bDHiLTt7u-VIU7rfmcltcFhaHKLVvWFy-_csKZARUEU",
        "kty": "OKP",
        "kid": "c5c7995d-0037-4553-8aee-b5b620b89b23"
    }]
}
```

### Token verification (remote JWKS, using Jose)

```typescript
import { jwtVerify, createRemoteJWKSet } from 'jose'

async function validateToken(token: string) {
    const JWKS = createRemoteJWKSet(
        new URL('http://localhost:3000/api/auth/jwks')
    )
    const { payload } = await jwtVerify(token, JWKS, {
        issuer: 'http://localhost:3000',
        audience: 'http://localhost:3000',
    })
    return payload
}
```

### Token verification (local JWKS)

```typescript
import { jwtVerify, createLocalJWKSet } from 'jose'

async function validateToken(token: string) {
    const storedJWKS = { keys: [{ /* JWKS from /api/auth/jwks */ }] }
    const JWKS = createLocalJWKSet(storedJWKS)
    const { payload } = await jwtVerify(token, JWKS, {
        issuer: 'http://localhost:3000',
        audience: 'http://localhost:3000',
    })
    return payload
}
```

### Session cookie cache

Set `sessionCookieCache` to `true` to sign JWT session cookie cache values with the plugin's locally managed keys. This requires `session.cookieCache.strategy` to be `"jwt"`.

```typescript
jwt({
    sessionCookieCache: true
})
```

The `/token` endpoint and `set-auth-jwt` header produce JWKS-verifiable JWTs for external services and are separate from Better Auth's primary `session_token` cookie. With `session.cookieCache.strategy = "jwt"`, the `session_data` cookie still uses HS256 with your Better Auth secret by default; `sessionCookieCache: true` makes that cookie-cache JWT verifiable with the plugin's JWKS too.

### Algorithm selection

```typescript
jwt({
    jwks: {
        keyPairConfig: {
            alg: "EdDSA",
            crv: "Ed25519"
        }
    }
})
```

### Private key encryption

```typescript
jwt({
    jwks: {
        disablePrivateKeyEncryption: true  // default: false (AES256 GCM)
    }
})
```

### Key rotation

```typescript
jwt({
    jwks: {
        rotationInterval: 60 * 60 * 24 * 30,  // 30 days (seconds)
        gracePeriod: 60 * 60 * 24 * 30         // 30 days (seconds)
    }
})
```

### Modifying the JWT payload

```typescript
jwt({
    jwt: {
        definePayload: ({ user }) => ({
            id: user.id,
            email: user.email,
            role: user.role
        })
    }
})
```

### Issuer, Audience, Subject, Expiration

```typescript
jwt({
    jwt: {
        issuer: "https://example.com",
        audience: "https://example.com",
        expirationTime: "1h",
        getSubject: (session) => session.user.email  // default: user id
    }
})
```

Default: BASE_URL is used for issuer and audience. Default expiration is 15 minutes. Without a configured `baseURL`, direct `auth.api` calls have no issuer or audience to use and the plugin logs a warning; set `baseURL`, or set `issuer` and `audience` here.

### Custom JWKS path

```typescript
// Server
jwt({ jwks: { jwksPath: "/.well-known/jwks.json" } })

// Client (must match the server)
jwtClient({ jwks: { jwksPath: "/.well-known/jwks.json" } })
```

### OAuth Provider Mode

When you use the OAuth Provider or MCP plugin, disable both ways the JWT plugin hands session JWTs to the browser: the `/token` endpoint and the `set-auth-jwt` header. OAuth clients get tokens from `/oauth2/token` and claims from `/oauth2/userinfo`, so they need neither.

Session JWTs are signed with the same keys as OAuth access tokens, and by default carry the auth server's URL as both `iss` and `aud`. A resource server that checks only signature, issuer, and audience can therefore accept a signed-in user's session JWT as an access token, without any client, consent, or scope. Disabling both paths removes that token from the browser. Resource servers should also reject tokens that are not OAuth access tokens (see the OAuth Provider resource-server docs, "Protect your API").

```typescript
import { betterAuth } from "better-auth";
import { jwt } from "better-auth/plugins";

betterAuth({
  disabledPaths: [
    "/token",
  ],
  plugins: [jwt({
    disableSettingJwtHeader: true,
  })]
})
```

### Remote JWKS URL

```typescript
jwt({
    jwks: {
        remoteUrl: "https://example.com/.well-known/jwks.json",
        keyPairConfig: { alg: 'ES256' },
    }
})
```

### Custom signing

```typescript
jwt({
    jwks: {
        remoteUrl: "https://example.com/.well-known/jwks.json",
        keyPairConfig: { alg: 'EdDSA' },
    },
    jwt: {
        sign: async (jwtPayload, header) => {
            return await new SignJWT(jwtPayload)
                .setProtectedHeader({ alg: "EdDSA", kid: process.env.currentKid, typ: "JWT", ...header }) // header carries typ: "at+jwt" for OAuth access tokens
                .sign(process.env.clientPrivateKey)
        },
    },
})
```

### Custom adapter

```typescript
jwt({
  adapter: {
    getJwks: async (ctx) => {
      // Custom implementation to get all JWKS
      // This overrides the default database query
      return await yourCustomStorage.getAllKeys()
    },
    createJwk: async (data, ctx) => {
      // Custom implementation to create a new key
      // This overrides the default database insert
      return await yourCustomStorage.createKey(data)
    }
  }
})
```

The plugin uses the key returned by `createJwk` immediately for signing. Both `createJwk` and `getJwks` must return `privateKey` in the same format as originally provided to `createJwk`.

## Options / Props

| Algorithm | Curve/options | Default |
|---|---|---|
| EdDSA | crv: Ed25519, Ed448 | Ed25519 |
| ES256 | N/A | - |
| ES512 | N/A | - |
| RS256 | modulusLength (number, at least 2048) | 3072 |
| PS256 | modulusLength (number, at least 2048) | 3072 |
| ECDH-ES | crv: P-256, P-384, P-521 | P-256 |

## Notes

- The private key is encrypted with AES256 GCM by default. Keeping encryption enabled is recommended for security
- JWKS is cached indefinitely and only refreshed when the key ID (kid) differs
- When used with the OAuth Provider or MCP plugin, disable the `/token` endpoint (`disabledPaths: ["/token"]`) and set `disableSettingJwtHeader: true`; otherwise a session JWT can be accepted by a resource server as an access token (see OAuth Provider Mode)
- Custom `jwt.sign` (v1.7.30 docs): the callback receives an optional second `header` argument (`{ typ?: string; cty?: string }` in the published types, plus an optional third `signingConfig` argument) that you should apply to the signed header. The OAuth provider passes `typ: "at+jwt"` for access tokens, and resource servers that check `typ`, as RFC 9068 §4 requires, reject an access token without it. In 1.8, the provider's own endpoints reject it too, and so does `requireMcpAuth` unless you set `jwksUrl`.
- OAuth Provider mode (v1.7.30 docs): when the OAuth provider signs tokens with the JWT plugin, verifiers in the same process as the auth server (the provider's introspection, revocation, and end-session endpoints, `oauthProviderResourceClient(auth)`, and `requireMcpAuth`) read the keys directly instead of requesting `/jwks`, unless `jwks.remoteUrl` is set; the read skips the router, so hooks and rate limits on `/jwks` do not apply to it. Passing an explicit `jwksUrl` to `oauthProviderResourceClient(auth)` or `requireMcpAuth` fetches the keys over HTTP instead. Access tokens are JWTs only when the client requests a `resource` and `disableJwtPlugin` is off; otherwise they are opaque and have no signing keys to read, so verify them by introspection with `remoteVerify` in `oauthProviderResourceClient` or `createMcpProtectedRequestHandler` (`requireMcpAuth` verifies JWT access tokens only).
- In 1.7, the provider's own endpoints recognize a JWT access token by its `azp` claim, not by its `typ` header. Introspection, UserInfo, and `requireMcpAuth` accept a JWT signed with these keys that carries `azp` and an accepted `aud` (UserInfo also requires the `openid` scope and a `sub` that names an existing user), so a JWT that your code signs with `auth.api.signJWT` and that carries `azp` can work as an access token for that client, with the `scope` its payload names. Never sign a payload that carries `azp`, and remove `azp` from any payload built from input you did not write. The gap is closed in 1.8: introspection and UserInfo require `typ: "at+jwt"`, and so does `requireMcpAuth` unless you set `jwksUrl` (with `jwksUrl` set, `requireMcpAuth` still verifies the token locally and requires only `azp`).
- Custom adapter `getJwks`: when a verifier in the same process reads the keys, `getJwks` receives the request being verified in `ctx.request` and `ctx.headers` (introspection, revocation, end-session, and `requireMcpAuth`); `oauthProviderResourceClient(auth)` does not pass its request, so there `ctx` carries only the auth context in `ctx.context`. Because `getJwks` can return different keys for each request (such as per tenant), these verifiers do not cache its result and call it on every verification, so cache inside your store if reads are expensive, keyed by whatever your store selects keys by.
- Changed in v1.7.31 (#13145): new `RS256` and `PS256` keys default to a 3072-bit modulus instead of 2048-bit. Existing keys are unchanged, and `keyPairConfig.modulusLength` still sets the size.
- Custom adapter `createJwk`: the arguments are `(data, ctx)`. Earlier docs showed `(ctx, webKey)`, which was a documentation error; the v1.7.30 types already used `(data, ctx)`.
- Source: https://www.better-auth.com/docs/plugins/jwt (better-auth v1.7.31 docs)

### DB schema

jwks table:

| Field | Type | Key | Description |
|---|---|---|---|
| id | string | PK | Unique identifier |
| publicKey | string | - | Public part of the Web Key |
| privateKey | string | - | Private part of the Web Key |
| alg | string | ? | The JWS algorithm this web key signs with |
| crv | string | ? | The elliptic curve this web key was generated on |
| createdAt | Date | - | Creation timestamp |
| expiresAt | Date | ? | Expiration date |
- Local verification calls `createLocalJWKSet(storedJWKS)` with the JWKS object itself; the official sample read `storedJWKS.data?.keys`, which does not exist on a plain JWKS (Adapted from the official docs)
- The RSA algorithm identifier is `RS256` (JOSE); `RSA256` is not a valid `alg` value (Adapted from the official docs)

## Related

- [oauth-provider.md](./oauth-provider.md)
- [oidc-provider.md](./oidc-provider.md)

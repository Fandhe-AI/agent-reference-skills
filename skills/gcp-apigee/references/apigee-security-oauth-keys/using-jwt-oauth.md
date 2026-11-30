---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/using-jwt-oauth
---

# Using JWT OAuth token operations

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). The JWT operations of the OAuthV2 policy generate, verify and refresh access tokens that conform to IETF RFC 9068 (JWT Profile for OAuth 2.0 Access Tokens), as an alternative to opaque access tokens. A JWT consists of a Base64-encoded header, payload and signature separated by dots. You can use JWT access tokens with all supported OAuthV2 grant types.

## Signature / Usage

### Generate a token signed with an HMAC algorithm

Specify `<Algorithm>` as HS256, HS384 or HS512 and provide `<SecretKey>`.

```xml
<OAuthV2 name="generate-policy">
  <Operation>GenerateJWTAccessToken</Operation>
  <SupportedGrantTypes>
    <GrantType>client_credentials</GrantType>
  </SupportedGrantTypes>
  <GenerateResponse enabled="true"/>
  <Algorithm>HS512</Algorithm>
  <SecretKey>
    <Value ref="private.mysecretkey"/>
  </SecretKey>
  <ExpiresIn ref="kvm.oauth.expires_in">3600000</ExpiresIn>
</OAuthV2>
```

### Generate a token signed with an RSA algorithm

Specify RS256, RS384 or RS512 in `<Algorithm>` and provide the private key in `<PrivateKey>`.

```xml
<OAuthV2 name="generate-policy">
  <Operation>GenerateJWTAccessToken</Operation>
  <SupportedGrantTypes>
    <GrantType>client_credentials</GrantType>
  </SupportedGrantTypes>
  <GenerateResponse enabled="true"/>
  <Algorithm>RS256</Algorithm>
  <PrivateKey>
    <Value ref="private.rsa-privatekey-1"/>
  </PrivateKey>
  <ExpiresIn ref="kvm.oauth.expires_in">3600000</ExpiresIn>
</OAuthV2>
```

### Generate a token with the implicit grant type

`GenerateJWTAccessTokenImplicitGrant` gives the token the implicit grant type automatically, so `<SupportedGrantTypes>` is not required; `<Algorithm>` is required. The operation does not authenticate the user: before this policy runs, the proxy must authenticate the user (see the implicit grant in access-tokens.md) and reject the request when that fails.

```xml
<OAuthV2 name="generate-policy">
  <Operation>GenerateJWTAccessTokenImplicitGrant</Operation>
  <GenerateResponse enabled="true"/>
  <Algorithm>RS256</Algorithm>
  <PrivateKey>
    <Value ref="private.rsa-privatekey-1"/>
  </PrivateKey>
  <ExpiresIn ref="kvm.oauth.expires_in">3600000</ExpiresIn>
</OAuthV2>
```

### Verify a JWT access token

HMAC (the policy must use `<SecretKey>`):

```xml
<OAuthV2 name="OAuthV2-verify-jwt">
  <Operation>VerifyJWTAccessToken</Operation>
  <Algorithm>HS512</Algorithm>
  <SecretKey>
    <Value ref="private.mysecretkey"/>
  </SecretKey>
</OAuthV2>
```

RSA (the policy must use `<PublicKey>`, the key matching the signing private key, and the same algorithm as the generating policy; the RSA examples on this page sign with RS256):

Adapted (not in the official docs): `<Algorithm>RS512</Algorithm>` changed to `<Algorithm>RS256</Algorithm>`.

```xml
<OAuthV2 name="OAuthV2-verify-jwt">
  <Operation>VerifyJWTAccessToken</Operation>
  <Algorithm>RS256</Algorithm>
  <PublicKey>
    <Value ref="propertyset.non-secrets.rsa-publickey-1"/>
  </PublicKey>
</OAuthV2>
```

### Refresh a JWT access token

The refresh operation generates a new JWT with an updated expiry time, keeping other claims the same. The refresh token lifetime must be at least 1 day (`86400000` ms) under the Apigee limits; a value supplied through `kvm.oauth.expires_in` must also meet that minimum. HMAC (`<SecretKey>` and `<Algorithm>` required):

Adapted (not in the official docs): the `<RefreshTokenExpiresIn>` value changed from `3600000` (1 hour) to `86400000` (1 day).

```xml
<OAuthV2 name="RefreshAccessToken">
    <Operation>RefreshJWTAccessToken</Operation>
    <GenerateResponse enabled="true"/>
    <Algorithm>HS512</Algorithm>
    <SecretKey>
      <Value ref="private.mysecretkey"/>
    </SecretKey>
    <RefreshTokenExpiresIn ref="kvm.oauth.expires_in">86400000</RefreshTokenExpiresIn>
</OAuthV2>
```

RSA:

Adapted (not in the official docs): the `<RefreshTokenExpiresIn>` value changed from `3600000` (1 hour) to `86400000` (1 day).

```xml
<OAuthV2 name="RefreshAccessToken">
    <Operation>RefreshJWTAccessToken</Operation>
    <GenerateResponse enabled="true"/>
    <Algorithm>RS256</Algorithm>
    <PrivateKey>
      <Value ref="private.rsa-privatekey-1"/>
    </PrivateKey>
    <RefreshTokenExpiresIn ref="kvm.oauth.expires_in">86400000</RefreshTokenExpiresIn>
</OAuthV2>
```

### Sample token response

For generate and refresh, `access_token` is a serialized JWT; a refresh token, returned only for grant types that support refresh tokens (password and authorization code, not the `client_credentials` grant of the generate examples above), is a traditional opaque token.

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6ImF0K0pXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c",
  "token_type": "Bearer",
  "developer.email": "developer@example.org",
  "token_type": "Bearer",
  "issued_at": "1658352381404",
  "expires_in": 1799,
  "refresh_token": "rVSmm3QaNa0xBVFbUISz1NZI15akvgLJ",
  "refresh_token_issued_at": "1658352381404",
  "refresh_token_expires_in": 86399,
  "refresh_token_status": "Approved",
  "refresh_count": "0",
  "organization_name": "cerruti",
  "api_product_list_json": [ "TestingProduct" ]
}
```

## Options / Props

### JWT header

| Claim | Value |
|---|---|
| `typ` | Always `at+JWT`. |
| `alg` | Signing algorithm. Apigee supports RSA and HMAC algorithms: RS256, RS384, RS512 and HS256, HS384, HS512. |

### JWT payload claims

| Claim | Description | Provided by |
|---|---|---|
| `iss` | The token issuer, set as `(http\|https)://{domain-name-for-proxy}/{proxy-basePath}`, for example `https://api.mycompany.com/auth/v2`. | Apigee |
| `sub` | Either the Client ID or the ID of the resource owner (password or authorization grant types). If the `appEndUserId` parameter is in the request, that value is used. Control where it is set with the `<AppEndUser>` element of the OAuthV2 policy. | API developer |
| `jti` | A unique ID, a UUID-backed random string. | Apigee |
| `exp` | The expiry time, in epoch time (seconds). | Apigee |
| `iat` | The issued-at time, in epoch time (seconds). | Apigee |
| `client_id` | The unique identifier of the client application. | API developer |
| `scope` | The OAuth scope assigned to the token. | API developer |

### JWT-specific policy elements

| Element | Type | Notes |
|---|---|---|
| Algorithm | Static value | Specifies the algorithm used to sign the token. |
| SecretKey | Referenced value | Secret key used to verify or sign tokens with an HMAC algorithm: HS (256/384/512). |
| PrivateKey | Referenced value | Private key used to generate the token. Use only with an RSA algorithm: RS (256/384/512). |
| PublicKey | Referenced value | Public key used to verify the token. Use only with an RSA algorithm: RS (256/384/512). |

### Policy elements not supported with JWT tokens

| Element | Notes |
|---|---|
| ExternalAuthorization | When generating a JWT access token, the OAuthV2 policy validates the client ID and secret. |
| ExternalAccessToken | The token is signed by Apigee and claims are provided by Apigee by default or through policy configuration. The policy does support `ExternalRefreshToken`, which can aid in migration use cases. |
| RFCCompliantRequestResponse | The generation and refresh of JWT access tokens is RFC compliant by default. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/using-jwt-oauth (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Apigee and Apigee hybrid ("This feature is available for both Apigee and Apigee hybrid").
- Secret keys and RSA private keys are secrets: the source's best practice is for the API proxy to retrieve them from an environment-scoped key value map (KVM) (https://docs.cloud.google.com/apigee/docs/api-platform/cache/key-value-maps). The public key is not a secret; options include an environment-scoped property set (https://docs.cloud.google.com/apigee/docs/api-platform/cache/property-sets) or a KVM. The examples reference them as `private.mysecretkey`, `private.rsa-privatekey-1` and `propertyset.non-secrets.rsa-publickey-1`.
- The policy response also includes an opaque refresh token for grant types where refresh tokens are supported; only the password and auth code grant types support them. Include the Authorization header in requests sent to the proxy containing the OAuthV2 policy.
- Encrypted JWTs are not supported.
- You cannot revoke a JWT access token: it remains valid until it expires. You can revoke a refresh token that is associated with a JWT access token.
- Generation, verification and refresh must be handled by Apigee. An external application that has the public or secret key can decode the JWT but has no information about the API products identified by the `client_id` claim, so it cannot take part in API proxy authorization.
- Source inconsistency: the sample response contains `"token_type"` twice, and the source's header description writes `"at+JWT` with an unbalanced quote.
- The example grant type is `client_credentials`; any supported grant type works with these operations (policy reference: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/oauthv2-policy).
- Relevant standard: https://datatracker.ietf.org/doc/html/rfc9068.
- Corrected from the official docs: both RefreshJWTAccessToken samples set `<RefreshTokenExpiresIn ref="kvm.oauth.expires_in">3600000</RefreshTokenExpiresIn>` (1 hour), while the Apigee limits page (https://docs.cloud.google.com/apigee/docs/api-platform/reference/limits, retrieved 2026-11-30) lists "OAuth refresh token expiration" as ">= 1 day, <= 2 years", currently enforced for Apigee and Apigee hybrid. See [limits.md](../apigee-reference-proxy-config/limits.md). The samples use `86400000` (1 day).
- Corrected from the official docs: the RSA verification example uses `<Algorithm>RS512</Algorithm>`, while every RSA generate and refresh example signs with `<Algorithm>RS256</Algorithm>`, so a token from those examples would not verify. The verification example uses RS256.
- Corrected from the official docs: the sample response text says "For generate and refresh, `access_token` is a serialized JWT and the refresh token is a traditional opaque token.", while the generate examples use `client_credentials`, which does not mint a refresh token (see access-tokens.md); the sentence is limited to grant types that support refresh tokens.
- The implicit-grant requirement to authenticate the user before the token is issued is not on the source page. The OAuth introduction (https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/oauth-introduction, retrieved 2026-11-30) says: "Avoid exposing unauthenticated API endpoints that issue access tokens, OAuth tokens, JWTs, or other security tokens, or return sensitive data in production environments."

## Related

- [access-tokens.md](./access-tokens.md)
- [working-scopes.md](./working-scopes.md)
- [oauth-introduction.md](./oauth-introduction.md)

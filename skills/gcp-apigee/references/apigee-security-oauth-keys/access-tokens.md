---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/access-tokens
---

# Get OAuth 2.0 access tokens and authorization codes

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It shows how to get OAuth 2.0 access tokens and authorization codes with Apigee and how to create OAuthV2 policies for each grant type. The examples are the most basic configurations; the OAuthV2 policy has many optional elements.

## Signature / Usage

### Authorization code grant: token request

Adapted (not in the official docs): `redirect_uri=http://example-callback.com` changed to `redirect_uri=https://example-callback.com`.

```bash
curl -i -H 'Content-Type: application/x-www-form-urlencoded' \
   -H 'Authorization: Basic c3FIOG9vSGV4VHo4QzAyg5T1JvNnJoZ3ExaVNyQWw6WjRsanRKZG5lQk9qUE1BVQ' \
   -X POST 'https://apitest.acme.com/oauth/token' \
   -d 'code=I9dMGHAN&grant_type=authorization_code&redirect_uri=https://example-callback.com'
```

```xml
<OAuthV2 name="GenerateAccessToken">
    <Operation>GenerateAccessToken</Operation>
    <ExpiresIn>1800000</ExpiresIn>
    <RefreshTokenExpiresIn>86400000</RefreshTokenExpiresIn>
    <SupportedGrantTypes>
      <GrantType>authorization_code</GrantType>
    </SupportedGrantTypes>
    <GenerateResponse enabled="true"/>
</OAuthV2>
```

With `<GenerateResponse>` set to false the policy populates flow variables instead of returning a response:

```text
oauthv2accesstoken.{policy-name}.access_token
oauthv2accesstoken.{policy-name}.expires_in //--in seconds
oauthv2accesstoken.{policy-name}.refresh_token
oauthv2accesstoken.{policy-name}.refresh_token_expires_in //--in seconds
oauthv2accesstoken.{policy-name}.refresh_token_issued_at
oauthv2accesstoken.{policy-name}.refresh_token_status
```

### Client credentials grant

```bash
curl -H "Content-Type: application/x-www-form-urlencoded" \
  -H "Authorization: Basic c3FIOG9vSGV4VHo4QzAyg5T1JvNnJoZ3ExaVNyQWw6WjRsanRKZG5lQk9qUE1BVQ" \
  -X POST "https://apitest.acme.com/oauth/token" \
  -d "grant_type=client_credentials"
```

```xml
<OAuthV2 name="GenerateAccessToken">
    <Operation>GenerateAccessToken</Operation>
    <ExpiresIn>1800000</ExpiresIn> <!-- 30 minutes -->
    <SupportedGrantTypes>
      <GrantType>client_credentials</GrantType>
    </SupportedGrantTypes>
    <GenerateResponse enabled="true"/>
</OAuthV2>
```

### Password grant

Adapted (not in the official docs): removed `-k`, which turns off TLS certificate verification, and `-v`, which prints the `Authorization` header.

```bash
curl -H "Content-Type: application/x-www-form-urlencoded" \
  -H "Authorization: Basic c3FIOG9vSGV4VHo4QzAyg5T1JvNnJoZ3ExaVNyQWw6WjRsanRKZG5lQk9qUE1BVQ" \
  -X POST "https://apitest.acme.com/oauth/token" \
  -d "grant_type=password&username=a_username&password=a_password"
```

The OAuthV2 policy does not authenticate the user: for `username` and `password` it only verifies that they are present. Before this policy runs, the proxy must validate the user's credentials against your identity provider or credential store (the source names an LDAP or JavaScript policy) and reject the request when validation fails. Without that step, any app with valid client credentials gets an access token for any username and password.

Adapted (not in the official docs): the refresh token lifetime changed from 8 hours (`28800000`) to 1 day (`86400000`), the minimum in the Apigee limits.

```xml
<OAuthV2 name="GenerateAccessToken">
    <Operation>GenerateAccessToken</Operation>
    <ExpiresIn>1800000</ExpiresIn> <!-- 30 minutes -->
    <RefreshTokenExpiresIn>86400000</RefreshTokenExpiresIn> <!-- 1 day -->
    <SupportedGrantTypes>
      <GrantType>password</GrantType>
    </SupportedGrantTypes>
    <GenerateResponse enabled="true"/>
</OAuthV2>
```

### Implicit grant

The `GenerateAccessTokenImplicitGrant` operation issues the token without authenticating the user. Before this policy runs, the proxy must authenticate the user and record consent (the source says user credentials are typically validated against a credential store using an LDAP service callout or JavaScript policy) and reject the request when that fails.

The implicit request and the authorization code request pass the app's client ID (consumer key) in the URL, never the Base64 Basic credential, which also contains the client secret.

Adapted (not in the official docs): `client_id=c3FIOG9vSGV4VHo4QzAyg5T1JvNnJoZ3ExaVNyQWw6WjRsanRKZG5lQk9qUE1BVQ` replaced with `client_id=CLIENT_ID`, and `http://callback-example.com` with `https://callback-example.com`.

```bash
$ curl -X POST -H 'Content-Type: application/x-www-form-urlencoded' \
  'https://apitest.acme.com/oauth/implicit?response_type=token&client_id=CLIENT_ID&redirect_uri=https://callback-example.com'
```

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<OAuthV2 name="GenerateAccessTokenImplicit">
    <DisplayName>GenerateAccessTokenImplicit</DisplayName>
    <Operation>GenerateAccessTokenImplicitGrant</Operation>
    <GenerateResponse enabled="true"/>
</OAuthV2>
```

### Get an authorization code

The `GenerateAuthorizationCode` operation does not authenticate the user. Call it only after the proxy has verified the login and consent result from your login app or user authentication service, and reject the request otherwise (see oauth-v2-policy-authorization-code-grant-type.md).

Adapted (not in the official docs): `client_id=c3FIOG9vSGV4VHo4QzAyg5T1JvNnJoZ3ExaVNyQWw6WjRsanRKZG5lQk9qUE1BVQ` replaced with `client_id=CLIENT_ID`, and `http://my-callback.com` with `https://my-callback.com`.

```bash
curl -X POST -H "Content-Type: application/x-www-form-urlencoded" \
  "https://apitest.acme.com/oauth/authorize?response_type=code&client_id=CLIENT_ID&redirect_uri=https://my-callback.com"
```

```xml
<OAuthV2 name="GenerateAuthorizationCode">
    <Operation>GenerateAuthorizationCode</Operation>
    <GenerateResponse enabled="true"/>
</OAuthV2>
```

### Refresh an access token

```bash
$ curl -X POST \
  -H "Content-type: application/x-www-form-urlencoded" \
  -H "Authorization: Basic c3FIOG9vSGV4VHo4QzAyg5T1JvNnJoZ3ExaVNyQWw6WjRsanRKZG5lQk9qUE1BVQ" \
  https://apitest.acme.com/oauth/refresh \
  -d "grant_type=refresh_token&refresh_token=yVSL38WpuN3Kzn1UTMoE6AQ4ANZM"
```

Adapted (not in the official docs): the refresh token lifetime changed from 8 hours (`28800000`) to 1 day (`86400000`).

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<OAuthV2 name="RefreshAccessToken">
    <Operation>RefreshAccessToken</Operation>
    <GenerateResponse enabled="true"/>
    <ExpiresIn>1800000</ExpiresIn> <!-- 30 minutes -->
    <RefreshTokenExpiresIn>86400000</RefreshTokenExpiresIn> <!-- 1 day -->
</OAuthV2>
```

### Encode basic authentication credentials

Base64-encode `client_id:client_secret`, then use the value in the Basic header:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export CREDENTIALS="$(echo -n 'ns4fQc14Zg4hKFCNaSzArVuwszX95X:ZIjFyTsNgQNyxI' | base64)"
```

## Options / Props

### Request parameters by grant type

| Grant type | Required parameters | Optional parameters | Authorization |
|---|---|---|---|
| authorization_code (token) | `grant_type` = `authorization_code`; `code`; `redirect_uri` (required if it was in the authorization code request, otherwise the app's Callback URL is used) | `state`, `scope` | Client ID and Client Secret as Basic header or form parameters `client_id` / `client_secret` |
| client_credentials | `grant_type` = `client_credentials` | `state`, `scope` | Same as above |
| password | `grant_type` = `password`; `username`; `password` | `state`, `scope` | Same as above |
| implicit | `response_type` = `token`; `client_id`; `redirect_uri` (mandatory if no Callback URI was registered; otherwise must match exactly) | `state`, `scope` | No Authorization header; pass the client ID as a request parameter |
| authorization code request | `response_type` = `code`; `client_id`; `redirect_uri` (optional if a full, not partial, Callback URI is registered) | `state`, `scope` | No Authorization header; the client ID must be supplied |
| refresh_token | `grant_type` = `refresh_token`; `refresh_token` | `state`, `scope` | The client ID of the registered app must be supplied; the source's table says no Authorization header is required, while its example below sends the Basic header (see Notes); no re-authentication of the user |

### OAuthV2 operations

| Grant | Opaque token operation | JWT operation |
|---|---|---|
| authorization_code, client_credentials, password | `GenerateAccessToken` | `GenerateJWTAccessToken` |
| implicit | `GenerateAccessTokenImplicitGrant` | `GenerateJWTAccessTokenImplicitGrant` |
| refresh | `RefreshAccessToken` | `RefreshJWTAccessToken` |

### Flow variables

| Variables | Set when |
|---|---|
| `oauthv2accesstoken.{policy-name}.access_token`, `.expires_in` (seconds), `.refresh_token`, `.refresh_token_expires_in` (seconds), `.refresh_token_issued_at`, `.refresh_token_status` | `<GenerateResponse>` is false (client_credentials and implicit set only `access_token` and `expires_in`) |
| `oauthv2authcode.{policy-name}.code`, `.scope`, `.redirect_uri`, `.client_id` | Authorization code generated with `<GenerateResponse>` false |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/access-tokens (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- By default the parameters must be `x-www-form-urlencoded` in the request body (query parameters for implicit and the authorization code request); change this with the `<GrantType>`, `<Code>`, `<RedirectUri>`, `<Username>`, `<Password>`, `<ResponseType>`, `<ClientId>`, `<RefreshToken>` elements of the OAuthV2 policy.
- `<ExpiresIn>` and `<RefreshTokenExpiresIn>` are in milliseconds in the policy, while `expires_in` is in seconds in the response. Returned expiry values are 1 second less than configured because of transit time and a margin of safety.
- The authorization_code, password and refresh_token grants mint a refresh token; client_credentials and implicit do not. After a new refresh token is minted, the original is no longer valid. Attributes of an existing token cannot be appended, deleted or modified during `RefreshAccessToken`; use the SetOAuthV2Info policy.
- A custom attribute set in the OAuthV2 policy is returned as `oauthv2.{policy_name}.{attribute_name}`; an access token generated from an auth code inherits the custom variables set in the auth code.
- Corrected from the official docs: the source says only that "User credentials are typically validated against a credential store using an LDAP or JavaScript policy." (password grant) and "... using an LDAP service callout or JavaScript policy." (implicit grant), and its examples show the OAuthV2 policy alone. The OAuthV2 policy reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/oauthv2-policy, retrieved 2026-11-30) says for `<UserName>` and `<PassWord>`: "The OAuthV2 policy doesn't do anything else with these credential values; Apigee is simply verifying that they are present. It is up to the API developer to retrieve the values request and send them to an identity provider before the token generation policy executes." The OAuth introduction (https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/oauth-introduction, retrieved 2026-11-30) says: "Avoid exposing unauthenticated API endpoints that issue access tokens, OAuth tokens, JWTs, or other security tokens, or return sensitive data in production environments." The password, implicit and authorization code sections on this page state the user authentication as a required step before the policy runs.
- Apigee hashes all OAuth access and refresh tokens in the database; you use non-hashed tokens in API calls.
- The source recommends passing client_id and client_secret as an HTTP Basic Authorization header (IETF RFC 2617); form parameters are also accepted. The curl examples contain the source's example credentials; keep real secrets out of shell history and source control.
- Corrected from the official docs: the authorization code token request, the implicit request and the authorization code request use plain `http://` callback URLs (`http://example-callback.com`, `http://callback-example.com`, `http://my-callback.com`), so the code or token would be delivered without TLS; they use `https://`.
- Corrected from the official docs: the implicit and authorization code requests put `client_id=c3FIOG9vSGV4VHo4QzAyg5T1JvNnJoZ3ExaVNyQWw6WjRsanRKZG5lQk9qUE1BVQ`, the same value as the Basic credential (Base64 of `client_id:client_secret`, see "Encode basic authentication credentials"), into the URL, which would expose the client secret in URLs and logs. They use the client ID alone (`CLIENT_ID`), as the request-parameters table describes.
- Corrected from the official docs: the password example was `curl -v -k -H ...`; `-k` was removed, and `-v` was removed because it prints the `Authorization: Basic` header (the request also carries the user's password).
- Corrected from the official docs: the password and refresh examples set `<RefreshTokenExpiresIn>28800000</RefreshTokenExpiresIn> <!-- 8 hours -->`, while the Apigee limits page (https://docs.cloud.google.com/apigee/docs/api-platform/reference/limits, retrieved 2026-11-30) lists "OAuth refresh token expiration" as ">= 1 day, <= 2 years", currently enforced for Apigee and Apigee hybrid. See [limits.md](../apigee-reference-proxy-config/limits.md). The examples use `86400000` (1 day).
- Source inconsistency: the request-parameters table says the refresh_token grant "Does not require the Authorization header, however the client ID of the registered client app must" be supplied, while the source's refresh example sends `-H "Authorization: Basic ..."`. The refresh_token row of the table on this page states both.
- Not reproduced: the sample endpoint flows (conditions on `/token`, `/implicit`, `/refresh`), the JSON response examples (they contain `//--in seconds` comments, so they are not valid JSON), the implicit redirect example, and the pseudo-code and token request that follow the encoding step.

## Related

- [oauth-introduction.md](./oauth-introduction.md)
- [oauth-20-client-credentials-grant-type.md](./oauth-20-client-credentials-grant-type.md)
- [oauth-v2-policy-authorization-code-grant-type.md](./oauth-v2-policy-authorization-code-grant-type.md)
- [working-scopes.md](./working-scopes.md)
- [using-jwt-oauth.md](./using-jwt-oauth.md)

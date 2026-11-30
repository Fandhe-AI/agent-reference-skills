---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/oauthv2-policy
---

# OAuthV2 policy

OAuthV2 is a multi-faceted extensible policy for performing OAuth 2.0 grant type operations; it is the primary policy used to configure OAuth 2.0 endpoints on Apigee. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). Which elements you need depends on the `<Operation>`.

## Signature / Usage

### VerifyAccessToken

Verifies that an access token submitted to Apigee is valid. By default the token is read from the `Authorization` header (Bearer prefix stripped). Only OAuth 2.0 Bearer Tokens are supported (not MAC tokens).

```xml
<OAuthV2 name="OAuthV2-Verify-Access-Token">
    <Operation>VerifyAccessToken</Operation>
</OAuthV2>
```

Attach the policy to the ProxyEndpoint request PreFlow to protect every request:

Adapted (not in the official docs): the Step names the policy above, `OAuthV2-Verify-Access-Token`; the source's Step names `VerifyOAuthAccessToken`, a policy defined in a different sample.

```xml
<PreFlow>
  <Request>
    <Step><Name>OAuthV2-Verify-Access-Token</Name></Step>
  </Request>
</PreFlow>
```

### Element reference sample (GenerateAccessToken)

```xml
<OAuthV2 name="GenerateAccessToken">
  <!-- This policy generates an OAuth 2.0 access token using the client_credentials grant type -->
  <Operation>GenerateAccessToken</Operation>
  <!-- This is in millseconds, so expire in an hour -->
  <ExpiresIn>3600000</ExpiresIn>
  <SupportedGrantTypes>
    <GrantType>client_credentials</GrantType>
  </SupportedGrantTypes>
  <GrantType>request.queryparam.grant_type</GrantType>
  <GenerateResponse/>
</OAuthV2>
```

### Token location

```xml
<OAuthV2 name="OAuthV2-Verify-Access-Token-in-QueryParam">
    <Operation>VerifyAccessToken</Operation>
    <AccessToken>request.queryparam.token</AccessToken>
</OAuthV2>
```

```xml
<OAuthV2 name="OAuthV2-Verify-Access-Token-Alternative-Header">
    <Operation>VerifyAccessToken</Operation>
    <AccessToken>request.header.token</AccessToken>
    <AccessTokenPrefix>KEY</AccessTokenPrefix>
</OAuthV2>
```

With `<AccessTokenPrefix>KEY</AccessTokenPrefix>` the policy strips the word `KEY` and a space from the `token` header; if the prefix is absent the policy throws a fault. If `<AccessToken>` is set without `<AccessTokenPrefix>`, the whole variable value is the token.

### Custom attributes, expiry and caching

```xml
<Attributes>
    <Attribute name="employee_id" ref="employee.id" display="false"/>
    <Attribute name="employee_name" ref="employee.name" display="false"/>
</Attributes>
```

```xml
<ExpiresIn ref="kvm.oauth.expires_in">
    3600000 <!--default value in milliseconds-->
</ExpiresIn>
```

```xml
<CacheExpiryInSeconds ref="propertyset.settings.token-ttl">60</CacheExpiryInSeconds>
```

### Scopes on verification

```xml
<Scope>A B</Scope>
```

In a VerifyAccessToken policy the value must be hard-coded scope names (no variables); verification succeeds if at least one listed scope is present in the token.

### Request variable locations

Only one location can be configured per parameter.

```text
  ...
  <GrantType>request.header.grant_type</GrantType>
  <Code>request.header.code</Code>
  <ClientId>request.header.client_id</ClientId>
  <RedirectUri>request.header.redirect_uri</RedirectUri>
  <Scope>request.header.scope</Scope>
  ...
```

### Responses

With `<GenerateResponse>` true, a GenerateAccessToken response looks like this (`expires_in` in seconds):

```json
{
  "issued_at" : "1467841035013",
  "scope" : "read",
  "application_name" : "e31b8d06-d538-4f6b-9fe3-8796c11dc930",
  "refresh_token_issued_at" : "1467841035013",
  "status" : "approved",
  "refresh_token_status" : "approved",
  "api_product_list" : "[Product1, nhl_product]",
  "expires_in" : "1799",
  "developer.email" : "edward@slalom.org",
  "token_type" : "BearerToken",
  "refresh_token" : "rVSmm3QaNa0xBVFbUISz1NZI15akvgLJ",
  "client_id" : "Adfsdvoc7KX5Gezz9le745UEql5dDmj",
  "access_token" : "AnoHsh2oZ6EFWF4h0KrA0gC5og3a",
  "organization_name" : "cerruti",
  "refresh_token_expires_in" : "0",
  "refresh_count" : "0"
}
```

Error format for operations that generate tokens and codes (when `<GenerateResponse>` is true):

```json
{"ErrorCode" : "invalid_client", "Error" :"ClientId is Invalid"}
```

### Fault rule

Adapted (not in the official docs): the outer condition uses the `oauthV2.policy_name.failed` variables of the `GenerateAccessToken` and `OAuthV2-Verify-Access-Token` policies on this page instead of `oauthV2.failed`.

```xml
<FaultRule name="OAuthV2 Faults">
    <Step>
        <Name>AM-InvalidClientResponse</Name>
        <Condition>(fault.name = "invalid_client") OR (fault.name = "InvalidClientIdentifier")</Condition>
    </Step>
    <Step>
        <Name>AM-InvalidTokenResponse</Name>
        <Condition>(fault.name = "invalid_access_token")</Condition>
    </Step>
    <Condition>(oauthV2.GenerateAccessToken.failed = true) OR (oauthV2.OAuthV2-Verify-Access-Token.failed = true) </Condition>
</FaultRule>
```

## Options / Props

### `<OAuthV2>` attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal policy name: letters, numbers, spaces, hyphens, underscores, periods; at most 255 characters. Use `<DisplayName>` for a natural-language label in the UI. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues flow execution after a failure. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off even if attached to a flow. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Operations (`<Operation>`)

If `<Operation>` is omitted, Apigee uses `<SupportedGrantTypes>`; if neither is given, only authorization_code requests succeed. Presence: Optional; type String.

| Value | Description |
|---|---|
| `GenerateAccessToken` | Generates an access token. |
| `GenerateAccessTokenImplicitGrant` | Generates an access token for the implicit grant type. |
| `GenerateAuthorizationCode` | Generates an auth code (authorization code grant type). |
| `RefreshAccessToken` | Exchanges a refresh token for a new access token. |
| `VerifyAccessToken` | Verifies that an access token sent in a request is valid. |
| `InvalidateToken` | Revokes an access token. OAuth tokens are cached for three minutes (180 seconds); a revoked token may still succeed for up to three minutes. |
| `ValidateToken` | Reinstates ("approves") a previously revoked access token. |
| `GenerateJWTAccessToken` | Generates an access token with a signed JWT. |
| `GenerateJWTAccessTokenImplicitGrant` | Generates a signed-JWT access token for the implicit grant type. |
| `VerifyJWTAccessToken` | Verifies a signed JWT access token. |
| `RefreshJWTAccessToken` | Exchanges a refresh token for a new JWT access token. |

### Elements

| Element | Default | Presence / Type | Valid values and behavior | Used with |
|---|---|---|---|---|
| `<DisplayName>` | `name` attribute | Optional, String | UI label. | all |
| `<AccessToken>` | N/A | Optional, String | Any variable name holding the token. | VerifyAccessToken |
| `<AccessTokenPrefix>` | -none- | Optional, String | Any string; effective only with `<AccessToken>`. | VerifyAccessToken |
| `<Algorithm>` | N/A | Required for the JWT operations, String | HS256, HS384, HS512, RS256, RS384, RS512 | GenerateJWTAccessToken, VerifyJWTAccessToken, RefreshJWTAccessToken |
| `<AppEndUser>` | N/A | Optional, String | Any flow variable at runtime; lets you retrieve or revoke tokens by end user ID. | authorization_code, implicit, password, client_credentials |
| `<Attributes>/<Attribute>` | N/A | Optional | `name`, `ref`, `display` (default `true`). Up to 18 custom attributes; attributes on an authorization code are inherited by its access token. | all grant types, GenerateAuthorizationCode |
| `<CacheExpiryInSeconds>` | 180 seconds | Optional, Integer | Supported range 1 to 180; `ref` attribute (flow variable wins over default). Lower values reduce performance. | VerifyAccessToken |
| `<ClientId>` | `request.formparam.client_id` | Optional, String | Only `request.formparam.client_id` is supported. | authorization_code, password, implicit, client_credentials, GenerateAuthorizationCode |
| `<Code>` | `request.formparam.code` | Optional, String | Any flow variable. | authorization_code |
| `<ExpiresIn>` | System-level default | Optional, Integer | Positive non-zero integer in milliseconds; `expires_in` in the token and flow variables is in seconds. | authorization_code, implicit, password, client_credentials, refresh_token, GenerateAuthorizationCode |
| `<ExternalAccessToken>` | N/A | N/A | Variable holding a token not generated by Apigee. | N/A |
| `<ExternalAuthorization>` | false | Optional, Boolean | `true` or `false`; `true` for third-party OAuth tokens. | authorization_code, password, client_credentials |
| `<ExternalAuthorizationCode>` | N/A | N/A | Variable holding an auth code not generated by Apigee. | N/A |
| `<ExternalRefreshToken>` | N/A | N/A | Variable holding a refresh token not generated by Apigee. | N/A |
| `<GenerateResponse>` | true | Optional, string | `true` or `false`; `false` populates flow variables instead of sending a response. | implicit, password, client_credentials, refresh_token, GenerateAuthorizationCode |
| `<GenerateErrorResponse>` | false | Optional, string | `true` or `false`; `true` returns a response if `continueOnError` is `true`. | implicit, password, client_credentials, refresh_token, GenerateAuthorizationCode |
| `<GrantType>` | `request.formparam.grant_type` | Optional, string | A variable (header, query parameter or form parameter). | authorization_code, password, implicit, client_credentials, refresh_token |
| `<PassWord>` | `request.formparam.password` | Optional, String | Any flow variable; Apigee only checks it is present. | password |
| `<PrivateKey>/<Value>` | N/A | String | Flow variable (`ref`) holding a PEM-encoded RSA private key; only with RS256, RS384, RS512. | JWT operations |
| `<PublicKey>/<Value>` | N/A | String | Flow variable or string (`ref`); only with RS256, RS384, RS512. To verify an RSA-signed JWT use Certificate, JWKS or Value. | JWT operations |
| `<RedirectUri>` | `request.formparam.redirect_uri` | Optional, String | Any flow variable. | authorization_code, implicit, GenerateAuthorizationCode |
| `<RefreshToken>` | `request.formparam.refresh_token` | Optional, String | Any flow variable. | refresh_token |
| `<RefreshTokenExpiresIn>` | 2592000000 ms (30 days) (effective May 31, 2023) | Optional, Integer | Positive non-zero integer in milliseconds; supports `ref`. | authorization_code, password, refresh_token |
| `<ResponseType>` | `request.formparam.response_type` | Optional, String | `code` (authorization code) or `token` (implicit). | implicit, GenerateAuthorizationCode |
| `<ReuseRefreshToken>` | `false` | optional, boolean | `true` reuses the refresh token until it expires; `false` issues a new one. | refresh_token |
| `<RFCCompliantRequestResponse>` | `false` | Optional, Boolean | `true` or `false`. | All |
| `<SecretKey>/<Value>` | N/A | Required for HMAC algorithms, String | Flow variable (`ref`); only with HS256, HS384, HS512. Minimum key length: 32 bytes (HS256), 48 bytes (HS384), 64 bytes (HS512); a weaker key causes a runtime error. | JWT operations |
| `<Scope>` | No scope | Optional, String | Generate policies: a flow variable. VerifyAccessToken: space-separated scope names. | authorization_code, implicit, password, client_credentials, GenerateAuthorizationCode, VerifyAccessToken |
| `<State>` | No state | Optional, String | Any flow variable; typically a CSRF safeguard. | All, GenerateAuthorizationCode |
| `<StoreToken>` | false | Optional, Boolean | `true` or `false`; set `true` when `<ExternalAuthorization>` is `true` to store the external token. | authorization_code, password, client_credentials |
| `<SupportedGrantTypes>/<GrantType>` | authorization_code and implicit | Required, String | client_credentials, authorization_code, password, implicit | N/A |
| `<Tokens>/<Token>` | N/A | N/A | Flow variable holding the token to revoke or approve (for example `request.queryparam.access_token`). | ValidateToken, InvalidateToken |
| `<UserName>` | `request.formparam.username` | Optional, String | Any variable setting; Apigee only checks it is present. | password |

### RFC-compliant behavior (`<RFCCompliantRequestResponse>`)

| Element | Value is false or absent | Value is true |
|---|---|---|
| `Cache-Control` HTTP header | None supplied | Responses carry `Cache-Control` with `no-store` for responses containing tokens, credentials or other sensitive information, plus `Pragma: no-cache`. |
| `token_type` in a valid token response | `BearerToken` | `Bearer` |
| `expires_in` and `refresh_token_expires_in` | Numeric value is quoted, for example `"3600"` | Serialized as a number, for example `3600` |
| Error for an expired refresh token (`grant_type = refresh_token`) | `ErrorCode` / `Error` properties (`"Refresh Token expired"`) | `error` / `error_description` properties (`invalid_grant`, `refresh token expired`) |

### Flow variables: VerifyAccessToken

Token-specific variables:

| Variable | Description |
|---|---|
| `organization_name` | Organization where the proxy is executing. |
| `developer.id` | ID of the developer or AppGroup associated with the client app. |
| `developer.app.name` | Name of the developer or AppGroup app. |
| `client_id` | Client ID of the registered client app. |
| `grant_type` | Grant type of the request. Not supported for `VerifyJWTAccessToken`. |
| `token_type` | Token type of the request. |
| `access_token` | The access token being verified. |
| `accesstoken.{custom_attribute}` | A named custom attribute in the access token. |
| `issued_at` | Issue date in Unix epoch time in milliseconds. |
| `expires_in` | Expiration time in seconds. |
| `status` | Status of the access token (for example approved or revoked). |
| `scope` | Scope associated with the access token, if any. |
| `apiproduct.<custom_attribute_name>` | A custom attribute of the API product. |
| `apiproduct.name` | Name of the API product. |
| `revoke_reason` | (Apigee hybrid only) Why the token is revoked: `REVOKED_BY_APP`, `REVOKED_BY_ENDUSER`, `REVOKED_BY_APP_ENDUSER` or `TOKEN_REVOKED`. Not supported for `VerifyJWTAccessToken`. |

| Group | Variables |
|---|---|
| App-specific (developer app associated with the token) | `app.name`, `app.id`, `app.accessType`, `app.callbackUrl`, `app.status` (approved or revoked), `app.scopes`, `app.appFamily`, `app.apiproducts`, `app.appParentStatus`, `app.appType` (for example Developer), `app.appParentId`, `app.created_by`, `app.created_at`, `app.last_modified_at`, `app.last_modified_by`, `app.{custom_attributes}` |
| Developer-specific (populated if `app.appType` is "Developer") | `developer.id`, `developer.userName`, `developer.firstName`, `developer.lastName`, `developer.email`, `developer.status` (active or inactive), `developer.apps` (high latency when the developer has more than 10 apps), `developer.created_by`, `developer.created_at`, `developer.last_modified_at`, `developer.last_modified_by`, `developer.{custom_attributes}` |

AppGroup-specific variables:

| Variable | Description |
|---|---|
| `appgroup.displayName` | The AppGroup display name. |
| `appgroup.name` | Name of the AppGroup. |
| `appgroup.id` | The AppGroup ID; generated internally and not guaranteed to stay the same over time. Do not use it as a Quota identifier, KVM key or identifier sent to targets. |
| `appOwnerStatus` | Status of the app owner: 'active', 'inactive', or 'login_lock'. |
| `created_at`, `created_by`, `last_modified_at`, `last_modified_by` | Creation and modification time stamps and email addresses. |
| `{appgroup_custom_attributes}` | Any custom AppGroup attribute. |

### Flow variables: token and code generation

| Operation | Prefix | Variables |
|---|---|---|
| GenerateAuthorizationCode | `oauthv2authcode.{policy_name}.{variable_name}` (example `oauthv2authcode.GenerateCodePolicy.code`) | `code`, `redirect_uri`, `scope`, `client_id` |
| GenerateAccessToken, RefreshAccessToken | `oauthv2accesstoken.{policy_name}.{variable_name}` (example `oauthv2accesstoken.GenerateTokenPolicy.access_token`) | `access_token`, `client_id`, `expires_in` (seconds), `scope`, `status`, `token_type` (`BearerToken`), `developer.email`, `organization_name`, `api_product_list`, `refresh_count`, `refresh_token` (not generated for client credentials), `refresh_token_expires_in` (seconds), `refresh_token_issued_at`, `refresh_token_status` |
| GenerateAccessTokenImplicitGrant | `oauthv2accesstoken.{policy_name}.{variable_name}` | `oauthv2accesstoken.access_token`, `oauthv2accesstoken.{policy_name}.expires_in` (seconds) |

### Runtime errors

| Fault code | HTTP status | Cause | Thrown by operations |
|---|---|---|---|
| `steps.oauth.v2.access_token_expired` | `401` | The access token is expired. | VerifyAccessToken, InvalidateToken |
| `steps.oauth.v2.access_token_not_approved` | `401` | The access token was revoked. | VerifyAccessToken |
| `steps.oauth.v2.apiproduct_doesnot_exist` | `401` | The requested API product does not exist in any API product associated with the token. | VerifyAccessToken |
| `steps.oauth.v2.FailedToResolveAccessToken` | `500` | The variable in `<AccessToken>` could not be resolved. | GenerateAccessToken |
| `steps.oauth.v2.FailedToResolveAuthorizationCode` | `500` | The variable in `<Code>` could not be resolved. | GenerateAuthorizationCode |
| `steps.oauth.v2.FailedToResolveClientId` | `500` | The variable in `<ClientId>` could not be resolved. | GenerateAccessToken, GenerateAuthorizationCode, GenerateAccessTokenImplicitGrant, RefreshAccessToken |
| `steps.oauth.v2.FailedToResolveRefreshToken` | `500` | The variable in `<RefreshToken>` could not be resolved. | RefreshAccessToken |
| `steps.oauth.v2.FailedToResolveToken` | `500` | The variable in `<Tokens>` could not be resolved. | ValidateToken, InvalidateToken |
| `steps.oauth.v2.InsufficientScope` | 403 | The token's scope does not match the scope in the verify policy. | VerifyAccessToken |
| `steps.oauth.v2.invalid_client` | `401` | Returned when `<GenerateResponse>` is true and the client ID is invalid. Catch both `invalid_client` and `InvalidClientIdentifier` in fault rules. | GenerateAccessToken, RefreshAccessToken |
| `steps.oauth.v2.InvalidRequest` | 400 | Missing or incorrect request parameters. If `<GenerateResponse>` is false, use fault variables for details. | GenerateAccessToken, GenerateAuthorizationCode, GenerateAccessTokenImplicitGrant, RefreshAccessToken |
| `steps.oauth.v2.InvalidAccessToken` | `401` | The authorization header does not have the word `Bearer`, which is required. | VerifyAccessToken |
| `steps.oauth.v2.InvalidAPICallAsNoApiProductMatchFound` | `401` | The executing API proxy or operation is not in the product associated with the access token. | VerifyAccessToken |
| `steps.oauth.v2.InvalidClientIdentifier` | `500` | Returned when `<GenerateResponse>` is false and the client ID is invalid. | GenerateAccessToken, RefreshAccessToken |
| `steps.oauth.v2.InvalidParameter` | `500` | The policy must specify either an access token or an authorization code, but not both. | GenerateAuthorizationCode, GenerateAccessTokenImplicitGrant |
| `steps.oauth.v2.InvalidTokenType` | `500` | The token type in `<Tokens>/<Token>` (for example `refreshtoken`) is wrong. | ValidateToken, InvalidateToken |
| `steps.oauth.v2.MissingParameter` | `500` | The response type is `token`, but no grant types are specified. | GenerateAuthorizationCode, GenerateAccessTokenImplicitGrant |
| `steps.oauth.v2.UnSupportedGrantType` | `500` | The grant type is not listed in `<SupportedGrantTypes>`. | GenerateAccessToken, GenerateAuthorizationCode, GenerateAccessTokenImplicitGrant, RefreshAccessToken |

### JWT runtime errors (`oauth.v2.*`, HTTP `401`)

| Fault code | Cause | Thrown by operations |
|---|---|---|
| `oauth.v2.JWTSigningFailed` | The policy was unable to sign the JWT. | GenerateJWTAccessToken |
| `oauth.v2.InvalidValueForJWTAlgorithm` | The algorithm is not present in the JWT access token or the value is not supported. | GenerateJWTAccessToken, VerifyJWTAccessToken |
| `oauth.v2.InsufficientKeyLength` | In generation of JWT, a key less than the minimum size for HS384 or HS512. | GenerateJWTAccessToken, VerifyJWTAccessToken |
| `oauth.v2.JWTAlgorithmMismatch` | The algorithm in the Generate policy did not match the Verify policy. | VerifyJWTAccessToken |
| `oauth.v2.JWTDecodingFailed` | The policy was unable to decode the JWT; it is possibly corrupted. | VerifyJWTAccessToken |
| `oauth.v2.MissingMandatoryClaimsInJWT` | Required claims are not present in the JWT access token. | VerifyJWTAccessToken |
| `oauth.v2.InvalidJWTSignature` | The signature could not be verified or is invalid. | VerifyJWTAccessToken |
| `oauth.v2.InvalidTypeInJWTHeader` | The JWT's type is not `at+Jwt`. | VerifyJWTAccessToken |

### Deployment errors

| Error name | Cause |
|---|---|
| `InvalidValueForExpiresIn` | `<ExpiresIn>` requires a positive integer. |
| `InvalidValueForRefreshTokenExpiresIn` | `<RefreshTokenExpiresIn>` requires a positive integer. |
| `InvalidGrantType` | An invalid grant type is in `<SupportedGrantTypes>`. |
| `ExpiresInNotApplicableForOperation` | The operation does not support expiration (for example `VerifyToken`). |
| `RefreshTokenExpiresInNotApplicableForOperation` | The operation does not support refresh token expiration. |
| `GrantTypesNotApplicableForOperation` | The grant types in `<SupportedGrantTypes>` are not supported for the operation. |
| `OperationRequired` | An `<Operation>` element is required. |
| `InvalidOperation` | `<Operation>` must be a valid operation. |
| `TokenValueRequired` | A `<Token>` value is required in `<Tokens>`. |
| `InvalidValueForAlgorithm` | `<Algorithm>` is not among the available algorithms or is missing. |
| `MissingKeyConfiguration` | The required `<SecretKey>`, `<PrivateKey>` or `<PublicKey>` is missing for the algorithm. |
| `EmptyValueElementForKeyConfiguration` | The child `<Value>` is not defined in the key element. |
| `InvalidKeyConfiguration` | `<PrivateKey>` is not used with RSA algorithms or `<SecretKey>` is not used with HS algorithms. |
| `EmptyRefAttributeForKeyconfiguration` | The `ref` attribute of `<Value>` is empty. |
| `InvalidVariableNameForKey` | The variable in the `ref` of `<Value>` does not contain the `private` prefix. |

### Fault variables

| Variable | Description | Example |
|---|---|---|
| `fault.name="fault_name"` | Last part of the fault code. | `fault.name = "InvalidRequest"` |
| `oauthV2.policy_name.failed` | Set for the policy that threw the fault. | `oauthV2.GenerateAccesstoken.failed = true` |
| `oauthV2.policy_name.fault.name` | Fault name; for VerifyAccessToken it includes the suffix `keymanagement.service`. | `oauthV2.GenerateAccesstoken.fault.name = InvalidRequest` |
| `oauthV2.policy_name.fault.cause` | Cause text. | `oauthV2.GenerateAccesstoken.cause = Required param : grant_type` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/oauthv2-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Apigee and Apigee hybrid. This is an Extensible policy; use may have cost or utilization implications depending on your Apigee license (see https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/reference-overview-policy#policy-types).
- For a Standard policy that integrates Google Cloud IAM, see the VerifyIAM policy: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-iam-policy
- Fault variables are populated only when `<GenerateResponse>` is `false`; with `true` the policy returns a response immediately and these variables are not populated. JWT token generation and refresh flows return errors per RFC 6749 section 5.2 (https://datatracker.ietf.org/doc/html/rfc6749#section-5.2); the JWT error table covers the verification flow.
- Deprecated: the `async` attribute ("This attribute is deprecated.").
- Source inconsistency: the `<PrivateKey>/<Value>` text says to use it only for RS256, RS384 or RS512, but its Presence row says "Required when the `Algorithm` element value is one of HS256, HS384, or HS512." Verify against the `<SecretKey>` and `<Algorithm>` rows.
- Permissive: with no Callback URL registered for the developer app, `<RedirectUri>` is required and Apigee accepts ANY URL; the source says this can present a security issue and should only be used with trusted client apps, and recommends always requiring a registered Callback URL otherwise. If a Callback URL is registered and `redirect_uri` is present they must match; for an exact (not forward) match set the organization property `features.isStrictOAuthUriValidation = true` (default false, enabled by contacting Google Cloud Customer Care).
- Permissive: `<GenerateResponse>` with `GenerateAccessToken` can return a response not fully compliant with OAuth 2.0 unless `<RFCCompliantRequestResponse>` is `true`. Custom attributes appear in responses by default; `display="false"` is not persisted, so hidden attributes can reappear in refresh-token and code-to-token responses.
- Revoked tokens: OAuth tokens are cached for three minutes (180 seconds), so a revoked token may still succeed for up to three minutes. Apigee keeps access tokens, KMS entities (apps, developers, API products) and their custom attributes in cache for a minimum of 180 seconds after access, so `<ExpiresIn>` cannot expire an access token in under 180 seconds. Apigee does not support forcing expiration of an existing token.
- Storage: OAuthV2 access and refresh tokens are hashed by default in the runtime Cassandra database. Expired tokens are purged 3 days (259200 seconds) after both the access token and the refresh token (if it exists) have expired.
- Keys: store JWT keys in an environment-scoped property set or key value map (KVM) to protect secrets. The sample generateAccessToken policy (password grant on the response flow) carries literal sample credentials; do not hard-code real credentials.
- Warning in source: `VerifyAPIKey` and `OAuthV2` policies may experience increased p90+ latencies when QPS is very low (single-digit) and Message Processors are over-provisioned, attributed to inefficient cache utilization.
- Omitted: the response-flow example (a password-grant `generateAccessToken` policy plus a JavaScript policy that sets the `Authorization` request header), the `curl` command for passing a bearer token and the alternate verification response-error block (its braces are unbalanced in the source). The source also shows links to grant-type walkthroughs under https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/access-tokens and JWT operations under https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/using-jwt-oauth.
- Adapted from the official docs: the source's PreFlow sample attaches `<Step><Name>VerifyOAuthAccessToken</Name></Step>`, which refers to a policy named `VerifyOAuthAccessToken` (`<OAuthV2 name="VerifyOAuthAccessToken">`) in another sample of the source; the PreFlow on this page names the policy sample above it, `OAuthV2-Verify-Access-Token`, because a Step must name a policy that exists in the proxy.
- Source inconsistency: the `<Operation>` default says "If neither `<Operation>` nor `<SupportedGrantTypes>` are specified, the default grant type is authorization_code. That is, authorization_code grant type requests will succeed, but all others will fail.", while the `<SupportedGrantTypes>` element says "If no supported grant types are specified, then the only allowed grant types are `authorization_code` and `implicit`."
- Source inconsistency: for `<GenerateResponse>` the source says "If set to `false` or if the `<GenerateResponse>` element is omitted, no response is sent.", while the element's default is listed as `true` and the text also says "If set to `true` or if the `enabled` attribute is omitted, the policy generates and returns a response."
- Known issue in source: for `steps.oauth.v2.UnSupportedGrantType` the source says "There is currently a bug where unsupported grant type errors are not thrown correctly. If an unsupported grant type error occurs, the proxy does not enter the Error Flow, as expected."
- For a complete list of OAuth HTTP errors see https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/oauth-http-status-code-reference. For error handling trap `errorcode`, not `faultstring`.
- Corrected from the official docs: the fault rule's outer condition `(oauthV2.failed = true)` does not follow the `oauthV2.policy_name.failed` fault variable in the table above. It now checks `oauthV2.GenerateAccessToken.failed` and `oauthV2.OAuthV2-Verify-Access-Token.failed`, the policies on this page whose operations raise the inner fault names: `invalid_client` / `InvalidClientIdentifier` come from `GenerateAccessToken` / `RefreshAccessToken`, and `invalid_access_token` (`keymanagement.service.invalid_access_token`) from `VerifyAccessToken`. Replace them with the names of the OAuthV2 policies you handle. The fault variables table keeps the source's example name `GenerateAccesstoken` (lowercase `t`); a policy name in a condition must match the `name` attribute exactly.
- User authentication: for `<UserName>` and `<PassWord>` the source says "The OAuthV2 policy doesn't do anything else with these credential values; Apigee is simply verifying that they are present. It is up to the API developer to retrieve the values request and send them to an identity provider before the token generation policy executes." The password, implicit and authorization code flows therefore need the user's authentication (and, for the authorization code, the login app's result) verified by other policies before the generating policy runs, and the request rejected when it fails; see access-tokens.md and oauth-v2-policy-authorization-code-grant-type.md in `apigee-security-oauth-keys`.

## Related

- [verify-api-key-policy.md](./verify-api-key-policy.md)
- [basic-authentication-policy.md](./basic-authentication-policy.md)

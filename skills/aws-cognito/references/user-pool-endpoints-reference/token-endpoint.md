---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html
---

# The token endpoint

## Signature / Usage

The OAuth 2.0 [token endpoint](https://www.rfc-editor.org/rfc/rfc6749#section-3.2) at `/oauth2/token` issues JSON web tokens (JWTs) to applications that want to complete authorization-code and client-credentials grant flows. These tokens are the end result of authentication with a user pool. They contain information about the user (ID token), the user's level of access (access token), and the user's entitlement to persist their signed-in session (refresh token). OpenID Connect (OIDC) relying-party libraries handle requests to and response payloads from this endpoint. Tokens provide verifiable proof of authentication, profile information, and a mechanism for access to back-end systems.

The token endpoint returns an `Access-Control-Allow-Origin: *` response header. You can call the token endpoint cross-origin from a browser-based application. For example, you can complete an authorization code grant with Proof Key for Code Exchange (PKCE) from a public client. Amazon Cognito does not support custom cross-origin resource sharing (CORS) origin policies on this endpoint. For more information, see the CORS policies section of [User pool managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html).

Your user pool OAuth 2.0 authorization server issues JSON web tokens (JWTs) from the token endpoint to the following types of sessions:

1. Users who have completed a request for an authorization code grant. Successful redemption of a code returns ID, access, and refresh tokens.

1. Machine-to-machine (M2M) sessions that have completed a client-credentials grant. Successful authorization with the client secret returns an access token.

1. Users who have previously signed in and received refresh tokens. Refresh token authentication returns new ID and access tokens.

> [!NOTE]
> Users who sign in with an authorization code grant in managed login or through federation can always refresh their tokens from the token endpoint. Users who sign in with the API operations `InitiateAuth` and `AdminInitiateAuth` can refresh their tokens with the token endpoint when [remembered devices](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html) is *not* active in your user pool. If remembered devices is active, refresh tokens with the [relevant API or SDK token-refresh operation](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-refresh-token.html#using-the-refresh-token-api) for your app client.

The token endpoint becomes publicly available when you add a domain to your user pool. It accepts HTTP POST requests. For application security, use PKCE with your authorization code sign-in events. PKCE verifies that the user passing an authorization code is that same user who authenticated. For more information about PKCE, see [IETF RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636).

You can learn more about the user pool app clients and their grant types, client secrets, allowed scopes, and client IDs at [Application-specific settings with app clients](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html). You can learn more about M2M authorization, client credentials grants, and authorization with access token scopes at [Scopes, M2M, and resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html).

To retrieve information about a user from their access token, pass it to your [userInfo endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/userinfo-endpoint.html) or to a [GetUser](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_GetUser.html) API request. The access token must contain the appropriate scopes for these requests.

### How Amazon Cognito differs from the OIDC specification

Amazon Cognito doesn't implement the OpenID Connect `offline_access` scope model for controlling refresh-token issuance. Instead, the token endpoint returns a refresh token when the `grant_type` is `authorization_code` (and, with refresh token rotation active, also when it is `refresh_token`), and you control refresh-token lifetime through the app client's refresh-token validity setting rather than by requesting `offline_access`. Requesting the `offline_access` scope has no effect, and omitting it does not suppress the refresh token.

### Format a POST request to the token endpoint

The `/oauth2/token` endpoint only supports `HTTPS POST`. This endpoint is not user-interactive. Handle token requests with an [OpenID Connect (OIDC) library](https://openid.net/developers/certified-openid-connect-implementations/) in your application.

The token endpoint supports `client_secret_basic` and `client_secret_post` authentication. For more information about the OIDC specification, see [Client Authentication](https://openid.net/specs/openid-connect-core-1_0.html#ClientAuthentication). For more information about the token endpoint from the OpenID Connect specification, see [Token Endpoint](http://openid.net/specs/openid-connect-core-1_0.html#TokenEndpoint).

### Examples of negative responses

Malformed requests generate errors from the token endpoint. The following is a general map of the response body when token requests generate an error.

```
HTTP/1.1 400 Bad Request
Content-Type: application/json;charset=UTF-8

{
"error":"invalid_request|invalid_client|invalid_grant|unauthorized_client|unsupported_grant_type"
}
```

## Options / Props

### Request parameters in header

| Request parameters in header | Details |
| --- | --- |
| **`Authorization`** | If the client was issued a secret, the client can pass its `client_id` and `client_secret` in the authorization header as `client_secret_basic` HTTP authorization. You can also include the `client_id` and `client_secret` in the request body as `client_secret_post` authorization.<br>The authorization header string is [Basic](https://en.wikipedia.org/wiki/Basic_access_authentication#Client_side) `Base64Encode(client_id:client_secret)`. The following example is an authorization header for app client `djc98u3jiedmi283eu928` with client secret `abcdef01234567890`, using the Base64-encoded version of the string `djc98u3jiedmi283eu928:abcdef01234567890`: |
| **`Content-Type`** | Set the value of this parameter to `'application/x-www-form-urlencoded'`. |

```
Authorization: Basic ZGpjOTh1M2ppZWRtaTI4M2V1OTI4OmFiY2RlZjAxMjM0NTY3ODkw
```

### Request parameters in body

| Request parameters in body | Details |
| --- | --- |
| **`grant_type`** | *Required.*<br>The type of OIDC grant that you want to request.<br>Must be `authorization_code` or `refresh_token` or `client_credentials`. You can request an access token for a custom scope from the token endpoint when you enabled the requested scope in your app client configuration. For machine-to-machine (M2M) authentication with the client credentials grant, the following conditions also apply:<br>- You configured your app client with a client secret.<br>- You enabled the app client for the client credentials grant. You can enable this grant in one of the following ways:<br>- For hosted-domain machine-to-machine (M2M) authentication, add `client_credentials` to the app client's `AllowedOAuthFlows`.<br>- For domainless M2M authentication, add `ALLOW_CLIENT_TOKEN_AUTH` to the app client's `ExplicitAuthFlows`. This flow requires a client secret and must be the app client's only authentication flow.<br>If you enable neither of these options, the token endpoint returns an unauthorized-class error.<br>The token endpoint returns a refresh token when the `grant_type` is `authorization_code`. When [refresh token rotation](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-refresh-token.html#using-the-refresh-token-rotation) is active, a `grant_type` of `refresh_token` also returns a new refresh token. |
| **`client_id`** | *Optional. Not required when you provide the app client ID in the `Authorization` header.*<br>The ID of an app client in your user pool. Specify the same app client that authenticated your user.<br>You must provide this parameter if the client is public and does not have a secret, or with `client_secret` in `client_secret_post` authorization. |
| **`client_secret`** | *Optional. Not required when you provide the client secret in the `Authorization` header and when the app client doesn't have a secret.*<br>The app client secret, if the app client has one, for `client_secret_post` authorization. |
| **`scope`** | *Optional.*<br>Can be a combination of any scopes that are associated with your app client. If the request includes a scope that is defined on a resource server, Amazon Cognito checks whether that scope is allowed for the requested app client. If the scope isn't allowed, Amazon Cognito rejects the entire request rather than issuing a token for the remaining scopes. A request that combines allowed and unallowed scopes fails for the same reason.<br>Amazon Cognito rejects an unusable scope rather than dropping it and returning a token for the rest. A rejected request returns `HTTP 400` with an error in the response body. The error value depends on why the scope was unusable. When a scope exists but isn't allowed for the app client, Amazon Cognito returns `invalid_grant`. When a scope refers to a resource server or custom scope that doesn't exist, Amazon Cognito returns `invalid_scope`. If you don't provide this request parameter, the authorization server returns an access token `scope` claim with all authorization scopes that you enabled in your app client configuration. You can request any of the scopes allowed for the requested app client: standard scopes, custom scopes from resource servers, and the `aws.cognito.signin.user.admin` user self-service scope. |
| **`redirect_uri`** | *Optional. Not required for client-credentials grants.*<br>Must be the same `redirect_uri` that was used to get `authorization_code` in `/oauth2/authorize`.<br>For loopback redirect URIs, this is the runtime value including its port (for example, `http://localhost:124/redirect`), not the registered URI.<br>You must provide this parameter if `grant_type` is `authorization_code`. |
| **`refresh_token`** | *Optional. Used only when the user already has a refresh token and needs new ID and access tokens.*<br>To generate new access and ID tokens for a user's session, set the value of `refresh_token` to a valid refresh token that the requested app client issued.<br>Returns a new refresh token with new ID and access token when [refresh token rotation](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-refresh-token.html#using-the-refresh-token-rotation) is active, otherwise returns only ID and access tokens. If the original access token was [bound to an API resource](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html#cognito-user-pools-resource-binding), the new access token maintains the requested API url in the `aud` claim. |
| **`code`** | *Optional. Only required in authorization-code grants.*<br>The authorization code from an authorization code grant. You must provide this parameter if your token request included a `grant_type` of `authorization_code`. |
| **`aws_client_metadata`** | *Optional.*<br>Information that you want to pass to the [Pre token generation Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-token-generation.html) in [machine-to-machine (M2M)](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html) authorization flows. Your application can collect context information about the session and pass it in this parameter. When you pass `aws_client_metadata` in URL-encoded JSON format, Amazon Cognito includes it in the input event to your trigger Lambda function. Your pre token trigger event version or global Lambda trigger version must be configured for version three or later. Although Amazon Cognito accepts requests to this endpoint in authorization code and client credentials M2M flows, your user pool only passes `aws_client_metadata` to the pre token generation trigger from client credentials requests. |
| **`code_verifier`** | Optional. Required only if you provided `code_challenge_method` and `code_challenge` parameters in your initial authorization request.<br>The generated code verifier that your application calculated the `code_challenge` from in an authorization code grant request with [PKCE](https://docs.aws.amazon.com/cognito/latest/developerguide/using-pkce-in-authorization-code.html). |

### Examples of negative responses

| Examples of negative responses | Details |
| --- | --- |
| **`invalid_request`** | The request is missing a required parameter, includes an unsupported parameter value (other than `unsupported_grant_type`), or is otherwise malformed. For example, `grant_type` is `refresh_token` but `refresh_token` is not included. |
| **`invalid_client`** | Client authentication failed. For example, when the client includes `client_id` and `client_secret` in the authorization header, but there's no such client with that `client_id` and `client_secret`. |
| **`invalid_grant`** | Refresh token has been revoked.<br>Authorization code has been consumed already or does not exist.<br>App client doesn't have read access to all [attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html) in the requested scope. For example, your app requests the `email` scope and your app client can read the `email` attribute, but not `email_verified`. |
| **`unauthorized_client`** | Client is not allowed for code grant flow or for refreshing tokens.<br>A token request with a `redirect_uri` that does not match the value from the authorization request, returns `unauthorized_client` with an `error_description` of `invalid_redirect`. |
| **`unsupported_grant_type`** | Returned if `grant_type` is anything other than `authorization_code` or `refresh_token` or `client_credentials`. |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Corrected from the official docs: the source says "under the following conditions:"; https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html (retrieved 2026-12-11) shows, in the `scope` row of the same page, "You can request any of the scopes allowed for the requested app client: standard scopes, custom scopes from resource servers, and the `aws.cognito.signin.user.admin` user self-service scope.", and https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html (retrieved 2026-12-11) shows that the `scope` of an authorize request "Can be a combination of any system-reserved scopes or custom scopes that are associated with a client.", so the client secret and client credentials conditions are written as conditions for M2M authentication with the client credentials grant.
- Corrected from the official docs: the source says "returns a refresh token only when the `grant_type` is `authorization_code`."; https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html (retrieved 2026-12-11) shows, in the `refresh_token` row of the same page, that the token endpoint "Returns a new refresh token with new ID and access token when [refresh token rotation](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-refresh-token.html#using-the-refresh-token-rotation) is active", and https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-refresh-token.html (retrieved 2026-12-11) shows "When this setting is enabled, each successful request in all forms of token refresh returns a new ID, access, *and* refresh token."
- Corrected from the official docs: the source says "whenever the `grant_type` is `authorization_code`"; https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html (retrieved 2026-12-11) shows, in the `refresh_token` row of the same page, that a refresh token request "Returns a new refresh token with new ID and access token when [refresh token rotation](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-refresh-token.html#using-the-refresh-token-rotation) is active", so the sentence also names `refresh_token` with refresh token rotation active.
- Corrected from the official docs: the source says "your authorization request included"; https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html (retrieved 2026-12-11) lists **`grant_type`** under "Request parameters in body" of the token endpoint request ("Must be `authorization_code` or `refresh_token` or `client_credentials`."), and https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html (retrieved 2026-12-11) has no `grant_type` request parameter (the authorize request uses `response_type`), so the `code` row names the token request.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; the callout is written as a GitHub alert; list markers `+` are written as `-`; definition lists are written as tables; the wording is unchanged.
- Omitted: the example sections "Exchanging an authorization code for tokens", "Client credentials with basic authorization", "Client credentials with POST body authorization", "Authorization code grant with PKCE", "Token refresh without refresh token rotation" and "Token refresh with refresh token rotation" (their text and request / response examples). The requests that carry an `Authorization: Basic` header send `client_id={{1example23456789}}` in the body, while the header example of this page encodes app client `djc98u3jiedmi283eu928`; the requests also write headers as `Content-Type='application/x-www-form-urlencoded'&` and end a request line with `>`; the response of "Token refresh without refresh token rotation" ends with `{{3600` / `}}}`; and the POST body example sends the scope `my_resource_server_identifier%2Fmy_custom_scope` while the trigger event of the same example shows `resourceServerIdentifier1/my_custom_scope`. These examples are not consistent requests as written.
- Distinction: this page describes the OAuth 2.0 / OpenID Connect endpoints of an Amazon Cognito user pool. For other authentication libraries and services see the `better-auth` skill, the `supabase` skill (Auth) and the `gcp-security` skill (Identity Platform).

## Related

- [README](./README.md)
- [The redirect and authorization endpoint](./authorization-endpoint.md)
- [The user attributes endpoint](./userinfo-endpoint.md)
- [The token revocation endpoint](./revocation-endpoint.md)
- [Using PKCE in authorization code grants](./using-pkce-in-authorization-code.md)

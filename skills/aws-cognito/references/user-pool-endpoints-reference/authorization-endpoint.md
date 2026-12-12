---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html
---

# The redirect and authorization endpoint

## Signature / Usage

The `/oauth2/authorize` endpoint is a redirection endpoint that supports two redirect destinations. If you include an `identity_provider` or `idp_identifier` parameter in the URL, it silently redirects your user to the sign-in page for that identity provider (IdP). Otherwise, it redirects to the [Login endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html) with the same URL parameters that you included in your request. 

The authorize endpoint redirects either to managed login or to an IdP sign-in page. The destination of a user session at this endpoint is a webpage that your user must interact with directly in their browser.

To use the authorize endpoint, invoke your user's browser at `/oauth2/authorize` with parameters that provide your user pool with information about the following user pool details.
- The app client that you want to sign in to.
- The callback URL that you want to be redirected to.
- The OAuth 2.0 scopes that you want to request in your user's access token.
- Optionally, the third-party IdP that you want to use to sign in.

You can also supply `state` and `nonce` parameters that Amazon Cognito uses to validate incoming claims.

### GET `/oauth2/authorize`

The `/oauth2/authorize` endpoint only supports `HTTPS GET`. Your app typically initiates this request in your user's browser. You can only make requests to the `/oauth2/authorize` endpoint over HTTPS.

You can learn more about the definition of the authorization endpoint in the OpenID Connect (OIDC) standard at [Authorization Endpoint](http://openid.net/specs/openid-connect-core-1_0.html#ImplicitAuthorizationEndpoint).

### Example: authorization code grant

This is an example request for an authorization code grant.

The following request initiates a session to retrieve an authorization code that your user passes to your app at the `redirect_uri` destination. This session requests scopes for user attributes and for access to Amazon Cognito self-service API operations.

```
GET https://mydomain.auth.us-east-1.amazoncognito.com/oauth2/authorize?
response_type=code&
client_id={{1example23456789}}&
redirect_uri=https://{{www.example.com}}&
state={{abcdefg}}&
scope=openid+profile+aws.cognito.signin.user.admin
```

The Amazon Cognito authentication server redirects back to your app with the authorization code and state. The authorization code is valid for five minutes.

```
HTTP/1.1 302 Found
Location: https://{{www.example.com}}?code=a1b2c3d4-5678-90ab-cdef-EXAMPLE11111&state={{abcdefg}}
```

### Example: authorization code grant with PKCE

This example flow performs an authorization code grant with [PKCE](https://docs.aws.amazon.com/cognito/latest/developerguide/using-pkce-in-authorization-code.html#using-pkce-in-authorization-code.title).

This request adds a `code_challenge` parameter. To complete the exchange of a code for a token, you must include the `code_verifier` parameter in your request to the `/oauth2/token` endpoint.

```
GET https://mydomain.auth.us-east-1.amazoncognito.com/oauth2/authorize?
response_type=code&
client_id={{1example23456789}}&
redirect_uri={{https://www.example.com}}&
state={{abcdefg}}&
scope=aws.cognito.signin.user.admin&
code_challenge_method=S256&
code_challenge={{a1b2c3d4...}}
```

The authorization server redirects back to your application with the authorization code and state. Your application processes the authorization code and exchanges it for tokens.

```
HTTP/1.1 302 Found
Location: {{https://www.example.com}}?code=a1b2c3d4-5678-90ab-cdef-EXAMPLE11111&state={{abcdefg}}
```

### Example: require re-authentication with `prompt=login`

The following request adds a `prompt=login` parameter that requires the user to authenticate again, even if they have an existing session.

```HTTP
GET https://{{mydomain.auth.us-east-1.amazoncognito.com}}/oauth2/authorize?
response_type=code&
client_id={{1example23456789}}&
redirect_uri={{https://www.example.com}}&
state={{abcdefg}}&
scope={{openid+profile+aws.cognito.signin.user.admin}}&
prompt=login
```

The authorization server redirects to the [login endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html), requiring re-authentication.

```HTTP
HTTP/1.1 302 Found Location: https://{{mydomain.auth.us-east-1.amazoncognito.com}}/login?response_type=code&client_id={{1example23456789}}&redirect_uri={{https://www.example.com}}&state={{abcdefg}}&scope={{openid+profile+aws.cognito.signin.user.admin}}&prompt=login
```

### Example: silent authentication with `prompt=none`

The following request adds a `prompt=none` parameter that silently checks if the user has a valid session.

```HTTP
GET https://{{mydomain.auth.us-east-1.amazoncognito.com}}/oauth2/authorize?
response_type=code&
client_id={{1example23456789}}&
redirect_uri={{https://www.example.com}}&
state={{abcdefg}}&
scope={{openid+profile+aws.cognito.signin.user.admin}}&
prompt=none
```

When no valid session exists, the authorization server returns an error to the redirect URI

```HTTP
HTTP/1.1 302 Found Location: https://{{www.example.com}}?error=login_required&state={{abcdefg}}
```

When a valid session exists, the authorization server returns an authorization code.

```HTTP
HTTP/1.1 302 Found Location: https://{{www.example.com}}?code={{AUTHORIZATION_CODE}}&state={{abcdefg}}
```

### Example: authorization code grant with resource binding

The following request adds a `resource` parameter to bind the access token to a specific resource server. The resulting access token creates the conditions for the target API to validate that it is the intended audience of the authenticated user's request.

```HTTP
GET https://{{mydomain.auth.us-east-1.amazoncognito.com}}/oauth2/authorize?
response_type={{code}}&
client_id={{1example23456789}}&
redirect_uri={{https://www.example.com}}&
state={{abcdefg}}&
scope={{solar-system-data-api.example.com/asteroids.add}}&
resource={{https://solar-system-data-api.example.com}}
```

The authorization server returns an authorization code that results in an access token with an `aud` claim of `https://solar-system-data-api.example.com`.

```HTTP
HTTP/1.1 302 Found Location: https://{{www.example.com}}?code={{AUTHORIZATION_CODE}}&state={{abcdefg}}
```

### Example: Token (implicit) grant without `openid` scope

This example flow generates an implicit grant and returns JWTs directly to the user's session.

The request is for an implicit grant from your authorization server. It requests scopes in the access token that authorize user profile self-service operations.

```
GET https://mydomain.auth.us-east-1.amazoncognito.com/oauth2/authorize?
response_type=token&
client_id={{1example23456789}}&
redirect_uri={{https://www.example.com}}&
state={{abcdefg}}&
scope=aws.cognito.signin.user.admin
```
The authorization server redirects back to your application with an access token only. Because `openid` scope was not requested, Amazon Cognito doesn't return an ID token. Also, Amazon Cognito doesn't return a refresh token in this flow.

### Example: Token (implicit) grant with `openid` scope

This example flow generates an implicit grant and returns tokens to the user's browser.

The request is for an implicit grant from your authorization server. It requests scopes in the access token that authorize access to user attributes and self-service operations.

```
GET
https://mydomain.auth.us-east-1.amazoncognito.com/oauth2/authorize? 
response_type=token& 
client_id={{1example23456789}}& 
redirect_uri={{https://www.example.com}}& 
state={{abcdefg}}&
scope=aws.cognito.signin.user.admin+openid+profile
```

The authorization server redirects back to your application with access token and ID token (because `openid` scope was included):

```
HTTP/1.1 302 Found
Location: {{https://www.example.com}}#id_token={{eyJra67890EXAMPLE}}&access_token={{eyJra12345EXAMPLE}}&token_type=bearer&expires_in={{3600}}&state={{abcdefg}}
```

### Examples of negative responses

Amazon Cognito might deny your request. Negative requests come with an HTTP error code and a description that you can use to correct your request parameters. The following are examples of negative responses.
- If `client_id` and `redirect_uri` are valid, but the request parameters aren't formatted correctly, the authentication server redirects the error to the client's `redirect_uri` and appends an error message in a URL parameter. The following are examples of incorrect formatting.
  - The request doesn't include a `response_type` parameter.
  - The authorization request provided a `code_challenge` parameter, but not a `code_challenge_method` parameter.
  - The value of the `code_challenge_method` parameter isn't `S256`.

  The following is the response to an example request with incorrect formatting.

  ```http
  HTTP 1.1 302 Found Location: https://client_redirect_uri?error=invalid_request
  ```
- If the client requests `code` or `token` in `response_type`, but doesn't have permission for these requests, the Amazon Cognito authorization server returns `unauthorized_client` to client's `redirect_uri`, as follows:

  ```http
  HTTP 1.1 302 Found Location: https://client_redirect_uri?error=unauthorized_client
  ```
- If the client requests scope that is unknown, malformed, or not valid, the Amazon Cognito authorization server returns `invalid_scope` to the client's `redirect_uri`, as follows: 

  ```http
  HTTP 1.1 302 Found Location: https://client_redirect_uri?error=invalid_scope
  ```
- If there is any unexpected error in the server, the authentication server returns `server_error` to the client's `redirect_uri`. Because the HTTP 500 error doesn't get sent to the client, the error doesn't display in the user's browser. The authorization server returns the following error.

  ```http
  HTTP 1.1 302 Found Location: https://client_redirect_uri?error=server_error
  ```
- When Amazon Cognito authenticates through federation to third-party IdPs, Amazon Cognito might experience connection issues, such as the following:
  - If a connection timeout occurs while requesting token from the IdP, the authentication server redirects the error to the client’s `redirect_uri` as follows:

    ```http
    HTTP 1.1 302 Found Location: https://client_redirect_uri?error=invalid_request&error_description=Timeout+occurred+in+calling+IdP+token+endpoint
    ```
- When authenticating by federating to third-party IdPs, the providers may return error responses. This can be due to configuration errors or other reasons, such as the following:
  - If an error response is received from other providers, the authentication server redirects the error to the client’s `redirect_uri` as follows:

    ```http
    HTTP 1.1 302 Found Location: https://client_redirect_uri?error=invalid_request&error_description=[IdP name]+Error+-+[status code]+error getting token
    ```
  - If an error response is received from Google, the authentication server redirects the error to the client’s `redirect_uri` as follows: 

    ```http
    HTTP 1.1 302 Found Location: https://client_redirect_uri?error=invalid_request&error_description=Google+Error+-+[status code]+[Google-provided error code]
    ```
- When Amazon Cognito encounters a communication exception when it connects to an external IdP, the authentication server redirects with an error to the client's `redirect_uri` with either of the following messages:

    ```http
    HTTP 1.1 302 Found Location: https://client_redirect_uri?error=invalid_request&error_description=Connection+reset
    ```

    ```http
    HTTP 1.1 302 Found Location: https://client_redirect_uri?error=invalid_request&error_description=Read+timed+out
    ```

## Options / Props

### Request parameters

| Request parameters | Details |
| --- | --- |
| **`response_type`** | Required.<br>The response type. Must be `code` or `token`.<br>A successful request with a `response_type` of `code` returns an authorization code grant. An authorization code grant is a `code` parameter that Amazon Cognito appends to your redirect URL. Your app can exchange the code with the [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html) for access, ID, and refresh tokens. As a security best practice, and to receive refresh tokens for your users, use an authorization code grant in your app.<br>A successful request with a `response_type` of `token` returns an implicit grant. An implicit grant is an ID and access token that Amazon Cognito appends to your redirect URL. An implicit grant is less secure because it exposes tokens and potential identifying information to users. You can deactivate support for implicit grants in the configuration of your app client. |
| **`client_id`** | Required.<br>The app client ID.<br>The value of `client_id` must be the ID of an app client in the user pool where you make the request. Your app client must support sign-in by Amazon Cognito local users or at least one third-party IdP. |
| **`redirect_uri`** | Required.<br>The URL where the authentication server redirects the browser after Amazon Cognito authorizes the user.<br>A redirect uniform resource identifier (URI) must have the following attributes:<br>- It must be an absolute URI.<br>- You must have pre-registered the URI with a client.<br>- It can't include a fragment component.<br>See [OAuth 2.0 - Redirection Endpoint](https://tools.ietf.org/html/rfc6749#section-3.1.2).<br>Amazon Cognito requires that your redirect URI use HTTPS, except for `http://localhost`, `http://127.0.0.1`, and `http://[::1]`, which you can set as a callback URL for testing purposes.<br>For loopback hosts, Amazon Cognito accepts any port at runtime. This exception applies only to `localhost`, `127.0.0.1`, and `[::1]`. When a registered callback URL points to one of these hosts, Amazon Cognito accepts a runtime `redirect_uri` on that host with any port. A port in the registered URL doesn't restrict the runtime port: if you register `http://localhost:3000/redirect`, Amazon Cognito also accepts `http://localhost:124/redirect` at runtime. This behavior applies to app clients, CIMD clients, and dynamic client registration clients. For more information, see [app client callback URLs](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html#cognito-user-pools-app-idp-settings-about).<br>Amazon Cognito also supports app callback URLs such as `myapp://example`. |
| **`state`** | Optional, recommended.<br>When your app adds a *state* parameter to a request, Amazon Cognito returns its value to your app when the `/oauth2/authorize` endpoint redirects your user.<br>Add this value to your requests to guard against [CSRF](https://en.wikipedia.org/wiki/Cross-site_request_forgery) attacks.<br>You can't set the value of a `state` parameter to a URL-encoded JSON string. To pass a string that matches this format in a `state` parameter, encode the string to base64, then decode it in your app. |
| **`identity_provider`** | Optional.<br>Add this parameter to bypass managed login and redirect your user to a provider sign-in page. The value of the *identity\_provider* parameter is the name of the identity provider (IdP) as it appears in your user pool.<br>- For social providers, you can use the *identity\_provider* values `Facebook`, `Google`, `LoginWithAmazon`, and `SignInWithApple`.<br>- For Amazon Cognito user pools, use the value `COGNITO`.<br>- For SAML 2.0 and OpenID Connect (OIDC) identity providers (IdPs), use the name that you assigned to the IdP in your user pool. |
| **`idp_identifier`** | Optional.<br>Add this parameter to redirect to a provider with an alternative name for the *identity\_provider* name. You can enter identifiers for your SAML 2.0 and OIDC IdPs from the **Social and external providers** menu of the Amazon Cognito console. |
| **`scope`** | Optional.<br>Can be a combination of any system-reserved scopes or custom scopes that are associated with a client. Scopes must be separated by spaces. System reserved scopes are `openid`, `email`, `phone`, `profile`, and `aws.cognito.signin.user.admin`. Any scope used must be associated with the client, or it will be ignored at runtime.<br>If the client doesn't request any scopes, the authentication server uses all scopes that are associated with the client.<br>An ID token is only returned if `openid` scope is requested. The access token can be only used against Amazon Cognito user pools if `aws.cognito.signin.user.admin` scope is requested. The `phone`, `email`, and `profile` scopes can only be requested if `openid` scope is also requested. These scopes dictate the claims that go inside the ID token. |
| **`code_challenge_method`** | Optional.<br>The hashing protocol that you used to generate the challenge. The [PKCE RFC](https://tools.ietf.org/html/rfc7636) defines two methods, S256 and plain; however, Amazon Cognito authentication server supports only S256. |
| **`code_challenge`** | Optional.<br>The proof of key code exchange (PKCE) challenge that you generated from the `code_verifier`. For more information, see [Using PKCE in authorization code grants](https://docs.aws.amazon.com/cognito/latest/developerguide/using-pkce-in-authorization-code.html).<br>Required only when you specify a `code_challenge_method` parameter. |
| **`nonce`** | Optional.<br>A random value that you can add to the request. The nonce value that you provide is included in the ID token that Amazon Cognito issues. To guard against replay attacks, your app can inspect the `nonce` claim in the ID token and compare it to the one you generated. For more information about the `nonce` claim, see [ID token validation](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation) in the *OpenID Connect standard*. |
| **`lang`** | Optional.<br>The language that you want to display user-interactive pages in. Managed login pages can be localized, but hosted UI (classic) pages can't. For more information, see [Managed login localization](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-localization). |
| **`login_hint`** | Optional.<br>A username prompt that you want to pass to the authorization server. You can collect a username, email address or phone number from your user and allow the destination provider to pre-populate the user's sign-in name. When you submit a `login_hint` parameter and no `idp_identifier` or `identity_provider` parameters to the `oauth2/authorize` endpoint, managed login fills the username field with your hint value. You can also pass this parameter to the [Login endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html) and automatically fill the username value.<br>When your authorization request invokes a redirect to OIDC IdPs, Amazon Cognito adds a `login_hint` parameter to the request to that third-party authorizer. You can't forward login hints to SAML, Apple, Login With Amazon, Google, or Facebook (Meta) IdPs. |
| **`prompt`** | Optional.<br>An OIDC parameter that controls authentication behavior for existing sessions. Available in the managed login branding version only, not in the classic hosted UI. For more information from the OIDC specification, see [Authentication request](https://openid.net/specs/openid-connect-core-1_0.html#AuthRequest). The values `none` and `login` have an effect on user pool authentication behavior.<br>Amazon Cognito forwards all values of `prompt` except `none` to your IdPs when users select authentication with third-party providers. This is true when the URL that users access includes an `identity_provider` or `idp_identifier` parameter, or when the authorization server redirects them to the [Login endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html) and they select an IdP from the available buttons.<br>**Prompt parameter values**<br>`prompt=none`<br>Amazon Cognito silently continues authentication for users who have a valid authenticated session. With this prompt, users can silently authenticate between different app clients in your user pool. If the user is not already authenticated, the authorization server returns a `login_required` error.<br>`prompt=login`<br>Amazon Cognito requires users to re-authenticate even if they have an existing session. Send this value when you want to verify the user's identity again. Authenticated users who have an existing session can return to sign-in without invalidating that session. When a user who has an existing session signs in again, Amazon Cognito assigns them a new session cookie. This parameter can also be forwarded to your IdPs. IdPs that accept this parameter also request a new authentication attempt from the user.<br>`prompt=select_account`<br>This value has no effect on local sign-in and must be submitted in requests that redirect to IdPs. When included in your authorization request, this parameter adds `prompt=select_account` to the URL path for the IdP redirect destination. When IdPs support this parameter, they request that users select the account that they want to log in with.<br>`prompt=consent`<br>This value has no effect on local sign-in and must be submitted in requests that redirect to IdPs. When included in your authorization request, this parameter adds `prompt=consent` to the URL path for the IdP redirect destination. When IdPs support this parameter, they request user consent before they redirect back to your user pool.<br>When you omit the `prompt` parameter from your request, managed login follows the default behavior: users must sign in unless their browser has a valid managed login session cookie. You can combine multiple values for `prompt` with a space-character delimiter, for example `prompt=login consent`. |
| **`resource`** | Optional.<br>The identifier of a resource that you want to bind to the access token in the `aud` claim. When you include this parameter, Amazon Cognito validates that the value is a URL and sets the audience of the resulting access token to the requested resource. You can request a user pool [resource server](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html) with an identifier in a URL format, or a URL of your choosing. Values for this parameter must begin with `https://`, `http://localhost`, or a custom URL scheme like `myapp://`.<br>Resource binding is defined in [RFC 8707](https://www.rfc-editor.org/rfc/rfc8707.html). For more information about resource servers and resource binding, see [Resource binding](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html#cognito-user-pools-resource-binding). |

### Example: Step-up authentication request

> [!NOTE]
> Authentication levels with ACR and AMR claims is rolling out gradually. This feature might not yet be available to your user pool. If the behavior described here isn't available, check back later as the rollout continues.

Amazon Cognito supports step-up authentication with managed login. It isn't supported in the hosted UI (classic). With the hosted UI (classic), Amazon Cognito silently ignores `acr_values` and `max_age`, and tokens contain default `acr` and `amr` values. For example, local users receive level 1 even if they completed MFA. If your application relies on ACR and AMR, use managed login. For more information, see [Hosted UI (classic) behavior](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-step-up-authentication.html#cognito-user-pools-step-up-hosted-ui-classic).

For more information about ACR levels and AMR values, see [Authentication levels with ACR and AMR claims](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-step-up-authentication.html).

| Example: Step-up authentication request | Details |
| --- | --- |
| `acr_values` | A space-separated, URL-encoded list of target ACR authentication level URIs, from highest to lowest. Amazon Cognito evaluates the list from left to right, enforces the first valid level that the user can satisfy, and ignores values that it doesn't recognize. This parameter behaves the same as the `TARGET_ACR_VALUES` API parameter. Requires the Essentials or Plus feature plan. |
| `max_age` | A non-negative integer that specifies the maximum number of seconds since the user last authenticated. If the current time minus `auth_time` is greater than `max_age`, the user must authenticate again from scratch instead of only stepping up. This behavior is identical to the `MAX_AGE` API parameter. |

Combine `acr_values` with `max_age` to require a specific authentication level with recent authentication for a sensitive operation.

The following example `/oauth2/authorize` request asks Amazon Cognito to try level 4 first. If the user can't satisfy level 4, for example because they have no TOTP configured, Amazon Cognito falls back to level 3, assuming the user has an SMS or email one-time password configured. The request also requires that the user authenticated within the last 3,600 seconds. The example client ID {{1example23456789}} and the other italicized values are placeholders. Replace them with your own values.

```
GET https://{{mydomain}}.auth.us-east-1.amazoncognito.com/oauth2/authorize?response_type=code&client_id={{1example23456789}}&redirect_uri=https://{{YOUR_APP}}/redirect_uri&state={{STATE}}&scope=openid+profile+aws.cognito.signin.user.admin&acr_values=urn%3Acognito%3Aloa%3A4+urn%3Acognito%3Aloa%3A3&max_age=3600
```

The behavior on an insufficient feature plan differs from the API. The managed login authorize endpoint silently ignores `acr_values` and proceeds with normal authentication, without an error. The API returns a `FeatureUnavailableInTierException`. For more information, see [Feature plan requirements](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-step-up-authentication.html#cognito-user-pools-step-up-authentication-tiers).

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Availability: the page states "Authentication levels with ACR and AMR claims is rolling out gradually. This feature might not yet be available to your user pool."
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; the callout is written as a GitHub alert; list markers `+` are written as `-` and the two empty list markers of the last negative-response item are omitted; definition lists are written as tables; the step-up example is written under **Options / Props** after the request parameters; the wording is unchanged.
- Omitted: the response example of "Example: Token (implicit) grant without `openid` scope" (the `HTTP/1.1 302 Found` block), because its `Location` uses `https://example.com/callback` and `state=STATE` while the request of the same example uses `redirect_uri={{https://www.example.com}}` and `state={{abcdefg}}`; the sentence that explains the response is kept.
- Omitted: the list item "If a connection timeout occurs while calling the `jwks_uri` endpoint for ID token validation..." of "Examples of negative responses" (the sentence and its response example), because the `error_description` value in the example repeats `error_description=`, so the example is not a valid response.
- Deprecated: https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints-oauth-grants.html (retrieved 2026-12-11) states "The implicit grant is a legacy authorization grant."
- Distinction: this page describes the OAuth 2.0 / OpenID Connect endpoints of an Amazon Cognito user pool. For other authentication libraries and services see the `better-auth` skill, the `supabase` skill (Auth) and the `gcp-security` skill (Identity Platform).

## Related

- [README](./README.md)
- [The token endpoint](./token-endpoint.md)
- [The managed login sign-in endpoint: `/login`](./login-endpoint.md)
- [OAuth 2.0 grants](./federation-endpoints-oauth-grants.md)
- [Using PKCE in authorization code grants](./using-pkce-in-authorization-code.md)

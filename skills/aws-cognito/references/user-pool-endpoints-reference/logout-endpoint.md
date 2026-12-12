---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/logout-endpoint.html
---

# The managed login sign-out endpoint: `/logout`

## Signature / Usage

The `/logout` endpoint is a redirection endpoint. It signs out the user and redirects either to an authorized sign-out URL for your app client, or to the `/login` endpoint. The available parameters in a GET request to the `/logout` endpoint are tailored to Amazon Cognito managed login use cases.

When session tracking is turned on for the user pool, the `/logout` endpoint also removes the user's single sign-on (SSO) session from the server, in addition to clearing the browser cookie. After sign-out, that SSO session no longer appears in `ListUserSessions` or `AdminListUserSessions`. This doesn't revoke any tokens that were created from the SSO session; those remain valid until they expire or are revoked. For more information, see [Managing user sessions](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-user-sessions.html).

The logout endpoint is a front-end web application for interactive user sessions with your customers. Your app must invoke this and other managed login endpoints in your users' browsers.

To redirect your user to managed login to sign in again, add a `redirect_uri` parameter to your request. A `logout` request with a `redirect_uri` parameter must also include parameters for your subsequent request to the [Login endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html), like `client_id`, `response_type`, and `scope`.

To redirect your user to a page that you choose, add **Allowed sign-out URLs** to your app client. In your users' requests to the `logout` endpoint, add `logout_uri` and `client_id` parameters. If the value of `logout_uri` is one of the **Allowed sign-out URLs** for your app client, Amazon Cognito redirects users to that URL.

With single logout (SLO) for SAML 2.0 IdPs, Amazon Cognito first redirects your user to the SLO endpoint you defined in your IdP configuration. After your IdP redirects your user back to `saml2/logout`, Amazon Cognito responds with one more redirect to the `redirect_uri` or `logout_uri` from your request. For more information, see [Signing out SAML users with single sign-out](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-saml-idp-sign-out.html).

The logout endpoint doesn't sign users out of OIDC or social identity providers (IdPs). To sign users out from their session with an external IdP, direct them to the sign-out page for that provider.

### GET /logout

The `/logout` endpoint only supports `HTTPS GET`. The user pool client typically makes this request through the system browser. The browser is typically Custom Chrome Tab in Android or Safari View Control in iOS.

#### Example requests

**Example – log out and redirect user to client**

Amazon Cognito redirects user sessions to the URL in the value of `logout_uri`, ignoring all other request parameters, when requests include `logout_uri` and `client_id`. This URL must be an authorized sign-out URL for the app client.

The following is an example request for sign-out and redirect to `https://www.example.com/welcome`.

```
GET https://mydomain.auth.us-east-1.amazoncognito.com/logout?
  client_id=1example23456789&
  logout_uri=https%3A%2F%2Fwww.example.com%2Fwelcome
```

**Example – log out and prompt the user to sign in as another user**

When requests omit `logout_uri` but otherwise provide the parameters that make up a well-formed request to the authorize endpoint, Amazon Cognito redirects users to managed login sign-in. The logout endpoint appends the parameters in your original request to the redirect destination.

The additional parameters that you add to the logout request must be in the list at [Request parameters](https://docs.aws.amazon.com/cognito/latest/developerguide/logout-endpoint.html#get-logout-request-parameters). For example, the logout endpoint doesn't support automatic IdP redirect with `identity_provider` or `idp_identifier` parameters. The parameter `redirect_uri` in a request to the logout endpoint is not a sign-out URL, but a post-sign-in URL that you want to pass through to the authorize endpoint.

The following is an example request that signs a user out, redirects to the sign-in page, and provides an authorization code to `https://www.example.com` after sign-in.

```
GET https://mydomain.auth.us-east-1.amazoncognito.com/logout?
  response_type=code&
  client_id=1example23456789&
  redirect_uri=https%3A%2F%2Fwww.example.com&
  state=example-state-value&
  nonce=example-nonce-value&
  scope=openid+profile+aws.cognito.signin.user.admin
```

## Options / Props

### Request parameters

| Request parameters | Details |
| --- | --- |
| *client\_id* | The app client ID for your app. To get an app client ID, you must register the app in the user pool. For more information, see [Application-specific settings with app clients](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html).<br>Required. |
| *logout\_uri* | Redirect your user to a custom sign-out page with a *logout\_uri* parameter. Set its value to the app client **sign-out URL** where you want to redirect your user after they sign out. Use *logout\_uri* only with a *client\_id* parameter. For more information, see [Application-specific settings with app clients](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html).<br>You can also use the *logout\_uri* parameter to redirect your user to the sign-in page for another app client. Set the sign-in page for the other app client as an **Allowed sign-out URL** in your app client. In your request to the `/logout` endpoint, set the value of the *logout\_uri* parameter to the URL-encoded sign-in page.<br>Amazon Cognito requires either a *logout\_uri* or a *redirect\_uri* parameter in your request to the `/logout` endpoint. A *logout\_uri* parameter redirects your user to another website. If both *logout\_uri* and *redirect\_uri* parameters are included in your request to the `/logout` endpoint, Amazon Cognito utilizes the *logout\_uri* parameter exclusively, overriding the *redirect\_uri* parameter. |
| *`nonce`* | (Optional) A random value that you can add to the request. The nonce value that you provide is included in the ID token that Amazon Cognito issues. To guard against replay attacks, your app can inspect the `nonce` claim in the ID token and compare it to the one you generated. For more information about the `nonce` claim, see [ID token validation](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation) in the *OpenID Connect standard*. |
| **redirect\_uri** | Redirect your user to your sign-in page to authenticate with a *redirect\_uri* parameter. Set its value to the app client **Allowed callback URL** where you want to redirect your user after they sign in again. Add *client\_id*, *scope*, *state*, and *response\_type* parameters that you want to pass to your `/login` endpoint.<br>Amazon Cognito requires either a *logout\_uri* or a *redirect\_uri* parameter in your request to the `/logout` endpoint. To redirect your user to your `/login` endpoint to reauthenticate and pass tokens to your app, add a *redirect\_uri* parameter. If both *logout\_uri* and *redirect\_uri* parameters are included in your request to the `/logout` endpoint, Amazon Cognito overrides the *redirect\_uri* parameter and processes the *logout\_uri* parameter exclusively. |
| *response\_type* | The OAuth 2.0 response that you want to receive from Amazon Cognito after your user signs in. `code` and `token` are the valid values for the *response\_type* parameter.<br>Required if you use a *redirect\_uri* parameter. |
| *state* | When your application adds a *state* parameter to a request, Amazon Cognito returns its value to your app when the `/logout` endpoint redirects your user.<br>Add this value to your requests to guard against [CSRF](https://en.wikipedia.org/wiki/Cross-site_request_forgery) attacks.<br>You can't set the value of a `state` parameter to a URL-encoded JSON string. To pass a string that matches this format in a `state` parameter, encode the string to base64, then decode it in your application.<br>Strongly recommended if you use a *redirect\_uri* parameter. |
| *scope* | The OAuth 2.0 scopes that you want to request from Amazon Cognito after you sign them out with a *redirect\_uri* parameter. Amazon Cognito redirects your user to the `/login` endpoint with the *scope* parameter in your request to the `/logout` endpoint.<br>Optional if you use a *redirect\_uri* parameter. If you don't include a *scope* parameter, Amazon Cognito redirects your user to the `/login` endpoint with a *scope* parameter. When Amazon Cognito redirects your user and automatically populates `scope`, the parameter includes all authorized scopes for your app client. |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/logout-endpoint.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/logout-endpoint.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Mechanical change: heading levels are shifted under the template sections; definition lists are written as tables; the wording is unchanged.
- Corrected from the official docs: the source says "Allowed callback URL"; https://docs.aws.amazon.com/cognito/latest/developerguide/logout-endpoint.html (retrieved 2026-12-11) shows, on the same page, "If the value of `logout_uri` is one of the **Allowed sign-out URLs** for your app client, Amazon Cognito redirects users to that URL." and "This URL must be an authorized sign-out URL for the app client.", so the other app client's sign-in page is registered as an **Allowed sign-out URL**.
- Corrected from the official docs: the source says "`/oauth2/logout` endpoint"; https://docs.aws.amazon.com/cognito/latest/developerguide/logout-endpoint.html (retrieved 2026-12-11) shows, on the same page, "The `/logout` endpoint is a redirection endpoint.", so the `state` row names the `/logout` endpoint.
- Distinction: this page describes the OAuth 2.0 / OpenID Connect endpoints of an Amazon Cognito user pool. For other authentication libraries and services see the `better-auth` skill, the `supabase` skill (Auth) and the `gcp-security` skill (Identity Platform).

## Related

- [README](./README.md)
- [The managed login sign-in endpoint: `/login`](./login-endpoint.md)
- [The redirect and authorization endpoint](./authorization-endpoint.md)
- [User-interactive managed login and classic hosted UI endpoints](./managed-login-endpoints.md)

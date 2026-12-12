---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints-oauth-grants.html
---

# OAuth 2.0 grants

## Signature / Usage

The Amazon Cognito user pool OAuth 2.0 authorization server issues tokens in response to three types of OAuth 2.0 [authorization grants](https://datatracker.ietf.org/doc/html/rfc6749#section-1.3). You can set the supported grant types for each app client in your user pool. You can't enable *client credentials* grants in the same app client as either *implicit* or *authorization code* grants. Requests for implicit and authorization code grants begin at your [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) and requests for client credentials grants start at your [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html).

For more perspective on these grants and their implementation, see How to use [OAuth 2.0 in Amazon Cognito: Learn about the different OAuth 2.0 grants](https://aws.amazon.com/blogs/security/how-to-use-oauth-2-0-in-amazon-cognito-learn-about-the-different-oauth-2-0-grants/) in the *AWS Security Blog*.

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html

```
GET https://mydomain.auth.us-east-1.amazoncognito.com/oauth2/authorize?
response_type=code&
client_id={{1example23456789}}&
redirect_uri=https://{{www.example.com}}&
state={{abcdefg}}&
scope=openid+profile+aws.cognito.signin.user.admin
```

## Options / Props

### OAuth 2.0 grants

| OAuth 2.0 grants | Details |
| --- | --- |
| **Authorization code grant** | In response to your successful authentication request, the authorization server appends an authorization code in a `code` parameter to your callback URL. You must then exchange the code for ID, access, and refresh tokens with the [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html). To request an authorization code grant, set `response_type` to `code` in your request. For an example request, see [Example: authorization code grant](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html#sample-authorization-code-grant). Amazon Cognito supports [Proof Key for Code Exchange (PKCE)](https://docs.aws.amazon.com/cognito/latest/developerguide/using-pkce-in-authorization-code.html) in authorization code grants.<br>The authorization code grant is the most secure form of authorization grant. It doesn't show token contents directly to your users. Instead, your app is responsible for retrieving and securely storing your user's tokens. In Amazon Cognito, an authorization code grant is the only way to get all three token types—ID, access, and refresh—from the authorization server. You can also get all three token types from authentication through the Amazon Cognito user pools API, but the API only assigns the scope `aws.cognito.signin.user.admin` to access tokens, and a pre token generation Lambda trigger can add or suppress scopes. |
| **Implicit grant** | In response to your successful authentication request, the authorization server appends an access token in an `access_token` parameter, and an ID token in an `id_token` parameter, to your callback URL. An implicit grant requires no additional interaction with the [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html). To request an implicit grant, set `response_type` to `token` in your request. The implicit grant only generates an ID and access token. For an example request, see [Example: Token (implicit) grant without `openid` scope](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html#sample-token-grant-without-openid-scope).<br>The implicit grant is a legacy authorization grant. Unlike with the authorization code grant, users can intercept and inspect your tokens. To prevent token delivery through implicit grant, configure your app client to support authorization code grant only. |
| **Client credentials** | Client credentials is an authorization-only grant for machine-to-machine access. To receive a client credentials grant, bypass the [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) and generate a request directly to the [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html). Your app client must have a client secret and support client credentials grants only. In response to your successful request, the authorization server returns an access token.<br>The access token from a client credentials grant is an authorization mechanism that contains OAuth 2.0 scopes. Typically, the token contains custom scope claims that authorize HTTP operations to access-protected APIs. For more information, see [Scopes, M2M, and resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html).<br>Client credentials grants add costs to your AWS bill. For more information, see [Amazon Cognito Pricing](https://aws.amazon.com/cognito/pricing). |
| **Refresh token** | You can request a refresh token grant directly from the [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html). This grant returns new ID and access tokens in exchange for a valid refresh token. |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints-oauth-grants.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints-oauth-grants.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html (retrieved 2026-12-11): the source page has no code, so the request for an authorization code grant (`response_type=code`), the grant that the page describes first, is borrowed.
- Mechanical change: heading levels are shifted under the template sections; definition lists are written as tables; the wording is unchanged.
- Deprecated: https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints-oauth-grants.html (retrieved 2026-12-11) states "The implicit grant is a legacy authorization grant."
- Corrected from the official docs: the source says "doesn't issue access tokens with scopes other than `aws.cognito.signin.user.admin`."; https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-token-generation.html (retrieved 2026-12-11) shows "Add or suppress scopes in the `scope` claim. For example, you can add scopes to an access token that resulted from Amazon Cognito user pools API authentication, which only assigns the scope `aws.cognito.signin.user.admin`."
- Distinction: this page describes the OAuth 2.0 / OpenID Connect endpoints of an Amazon Cognito user pool. For other authentication libraries and services see the `better-auth` skill, the `supabase` skill (Auth) and the `gcp-security` skill (Identity Platform).

## Related

- [README](./README.md)
- [The redirect and authorization endpoint](./authorization-endpoint.md)
- [The token endpoint](./token-endpoint.md)
- [Using PKCE in authorization code grants](./using-pkce-in-authorization-code.md)

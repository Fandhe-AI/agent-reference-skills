---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/revocation-endpoint.html
---

# The token revocation endpoint

## Signature / Usage

Users who hold a refresh token in their session have something similar to a browser cookie. They can renew their existing session as long as the refresh token is valid. Instead of prompting a user to sign in after their ID or access token expires, your application can use the refresh token to get new, valid tokens. However, you might externally determine that a user's session should be ended, or the user might elect to forget their current session. At that point, you can revoke that refresh token so that they can no longer persist their session.

The `/oauth2/revoke` endpoint revokes a user's access token that Amazon Cognito initially issued with the refresh token that you provide. This endpoint also revokes the refresh token itself and all subsequent access and identity tokens from the same refresh token. After the endpoint revokes the tokens, you can't use the revoked access tokens to access APIs that Amazon Cognito tokens authenticate.

### POST /oauth2/revoke

The `/oauth2/revoke` endpoint only supports `HTTPS POST`. The user pool client makes requests to this endpoint directly and not through the system browser.

### Revocation request examples

The following example revokes a refresh token and also revokes the SSO session that the token was created through:

```
POST /oauth2/revoke HTTP/1.1
Host: mydomain.auth.us-east-1.amazoncognito.com
Accept: application/json
Content-Type: application/x-www-form-urlencoded

token=2YotnFZFEjr1zCsicMWpAA&
client_id=1example23456789&
revoke_associated_sessions=LINKED
```

### Revocation error response

A successful response contains an empty body. The error response is a JSON object with an `error` field and, in some cases, an `error_description` field.

**Endpoint errors**
- If the token isn't present in the request or if the feature is disabled for the app client, you receive an HTTP 400 and error `invalid_request`.
- If the token that Amazon Cognito sent in the revocation request isn't a refresh token, you receive an HTTP 400 and error `unsupported_token_type`.
- If the client credentials aren't valid, you receive an HTTP 401 and error `invalid_client`.
- If the token has been revoked or if the client submitted a token that isn't valid, you receive an HTTP 200 OK. 

## Options / Props

### Request parameters in header

| Request parameters in header | Details |
| --- | --- |
| **`Authorization`** | If your app client has a client secret, the application must pass its `client_id` and `client_secret` in the authorization header through Basic HTTP authorization. The secret is [Basic](https://en.wikipedia.org/wiki/Basic_access_authentication#Client_side) `Base64Encode(client_id:client_secret)`. |
| **`Content-Type`** | Must always be `'application/x-www-form-urlencoded'`. |

### Request parameters in body

| Request parameters in body | Details |
| --- | --- |
| **`token`** | (Required) The refresh token that the client wants to revoke. The request also revokes all access tokens that Amazon Cognito issued with this refresh token.<br>Required. |
| **`client_id`** | (Optional) The app client ID for the token that you want to revoke.<br>Required if the client is public and doesn't have a secret. |
| **`revoke_associated_sessions`** | (Optional) Whether to also revoke the single sign-on (SSO) session that the refresh token was created through. Valid values are `LINKED` and `NONE`. The default is `NONE`. `LINKED` also revokes the SSO session that the token came from. For more information, see [Managing user sessions](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-user-sessions.html). |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/revocation-endpoint.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/revocation-endpoint.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-`; definition lists are written as tables; the wording is unchanged.
- Omitted: the first two request examples of "Revocation request examples" (the sentences "This revocation request revokes a refresh token for an app client that has no client secret..." and "This revocation request revokes a refresh token for an app client that *has* a client secret..." with their requests), because in both requests the body (`token=...`) follows the header lines without an empty line, so the requests are not valid HTTP as written.
- Scope of the revocation guarantee: the statement "you can't use the revoked access tokens to access APIs that Amazon Cognito tokens authenticate" applies to Amazon Cognito APIs that require a token (for example the `/oauth2/userInfo` endpoint). Per [Token revocation](../user-pool-tokens/token-revocation.md) (source: https://docs.aws.amazon.com/cognito/latest/developerguide/token-revocation.html), revoked tokens are still valid when verified by a JWT library that checks only the signature and expiration, so an external API must implement its own revocation check.
- Distinction: this page describes the OAuth 2.0 / OpenID Connect endpoints of an Amazon Cognito user pool. For other authentication libraries and services see the `better-auth` skill, the `supabase` skill (Auth) and the `gcp-security` skill (Identity Platform).

## Related

- [README](./README.md)
- [The token endpoint](./token-endpoint.md)
- [The user attributes endpoint](./userinfo-endpoint.md)
- [The redirect and authorization endpoint](./authorization-endpoint.md)

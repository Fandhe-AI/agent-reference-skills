---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/userinfo-endpoint.html
---

# The user attributes endpoint

## Signature / Usage

Where OIDC issues ID tokens that contain user attributes, OAuth 2.0 implements the `/oauth2/userInfo` endpoint. An authenticated user or client receives an access token with a `scope` claim. This claim determines the attributes that the authorization server should return. When an application presents an access token to the `userInfo` endpoint, the authorization server returns a response body that contains the user attributes that are within the boundaries set by the access token scopes. Your application can retrieve information about a user from the `userInfo` endpoint as long as it holds a valid access token with at least an `openid` scope claim.

The `userInfo` endpoint is an OpenID Connect (OIDC) [userInfo endpoint](https://openid.net/specs/openid-connect-core-1_0.html#UserInfo). It responds with user attributes when service providers present access tokens that your [token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html) issued. The scopes in your user's access token define the user attributes that the userInfo endpoint returns in its response. The `openid` scope must be one of the access token claims.

Amazon Cognito issues access tokens in response to user pools API requests like [InitiateAuth](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_InitiateAuth.html). Because they don't contain any scopes other than `aws.cognito.signin.user.admin` by default (a pre token generation Lambda trigger can add scopes to them), the userInfo endpoint doesn't accept these access tokens. Instead, you must present access tokens from your token endpoint.

Your OAuth 2.0 third-party identity provider (IdP) also hosts a userInfo endpoint. When your user authenticates with that IdP, Amazon Cognito silently exchanges an authorization code with the IdP `token` endpoint. Your user pool passes the IdP access token to authorize retrieval of user information from the IdP `userInfo` endpoint.

The scopes in a user's access token are determined by the `scope` request parameter in authentication requests, or the scopes that the [pre token generation Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-token-generation.html) adds. You can decode access tokens and examine `scope` claims to see the access-control scopes that they contain. The following are some scope combinations that influence the data returned from the `userInfo` endpoint. The reserved Amazon Cognito scope `aws.cognito.signin.user.admin` has no effect on the data returned from this endpoint.Example scopes in access token and their effect on the `userInfo` response

### GET /oauth2/userInfo

Your application generates requests to this endpoint directly, not through a browser.

For more information, see [UserInfo Endpoint](http://openid.net/specs/openid-connect-core-1_0.html#UserInfo) in the OpenID Connect (OIDC) specification.

### Example – request

```
GET /oauth2/userInfo HTTP/1.1
Content-Type: application/x-amz-json-1.1
Authorization: Bearer eyJra12345EXAMPLE
User-Agent: {{[User agent]}}
Accept: */*
Host: auth.example.com
Accept-Encoding: gzip, deflate, br
Connection: keep-alive
```

### Example – positive response

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=UTF-8
Content-Length: {{[Integer]}}
Date: {{[Timestamp]}}
x-amz-cognito-request-id: {{[UUID]}}
X-Content-Type-Options: nosniff
X-XSS-Protection: 1; mode=block
Cache-Control: no-cache, no-store, max-age=0, must-revalidate
Pragma: no-cache
Expires: 0
Strict-Transport-Security: max-age=31536000 ; includeSubDomains
X-Frame-Options: DENY
Server: Server
Connection: keep-alive
{
    "sub": "{{[UUID]}}",
    "email_verified": "true",
    "custom:mycustom1": "CustomValue",
    "phone_number_verified": "true",
    "phone_number": "+12065551212",
    "email": "bob@example.com",
    "username": "bob"
}
```

For a list of OIDC claims, see [Standard Claims](http://openid.net/specs/openid-connect-core-1_0.html#StandardClaims). Currently, Amazon Cognito returns the values for `email_verified` and `phone_number_verified` as strings.

### Example negative responses

#### Example – bad request

```
HTTP/1.1 400 Bad Request
WWW-Authenticate: error="invalid_request",
error_description="Bad OAuth2 request at UserInfo Endpoint"
```

#### Example – bad token

```
HTTP/1.1 401 Unauthorized
WWW-Authenticate: error="invalid_token",
error_description="Access token is expired, disabled, or deleted, or the user has globally signed out."
```

## Options / Props

### Example scopes in access token and their effect on the `userInfo` response

| Example scopes in access token and their effect on the `userInfo` response | Details |
| --- | --- |
| **`openid`** | Returns a response with all user attributes that the app client can read. |
| **`openid profile`** | Returns the user attributes `name`, `family_name`, `given_name`, `middle_name`, `nickname`, `preferred_username`, `profile`, `picture`, `website`, `gender`, `birthdate`, `zoneinfo`, `locale`, and `updated_at`. Also returns [custom attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#user-pool-settings-custom-attributes). In app clients that don't have read access to each attribute, the response to this scope is all of the attributes within the specification that your app client does have read access to. |
| **`openid email`** | Returns basic profile information and the `email` and `email_verified` attributes. |
| **`openid phone`** | Returns basic profile information and the `phone_number` and `phone_number_verified` attributes. |

### Request parameters in header

| Request parameters in header | Details |
| --- | --- |
| **`Authorization: Bearer {{<access_token>}}`** | Pass the access token in the authorization header field.<br>Required. |

### Example negative responses

| Example negative responses | Details |
| --- | --- |
| **`invalid_request`** | The request is missing a required parameter, it includes an unsupported parameter value, or it is otherwise malformed. |
| **`invalid_token`** | The access token is expired, revoked, malformed, or it's invalid. |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/userinfo-endpoint.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/userinfo-endpoint.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link list is omitted; definition lists are written as tables; the sentence "Example scopes in access token and their effect on the `userInfo` response", which the source appends to the end of a paragraph, is the heading of the scopes table; the wording is unchanged.
- Corrected from the official docs: the source says "a `scopes` claim"; https://docs.aws.amazon.com/cognito/latest/developerguide/userinfo-endpoint.html (retrieved 2026-12-11) shows, on the same page, "You can decode access tokens and examine `scope` claims", and https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-token-generation.html (retrieved 2026-12-11) shows "Add or suppress scopes in the `scope` claim."
- Corrected from the official docs: the source says "the `scopes` request parameter"; https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html (retrieved 2026-12-11) shows that the request parameter of the authorize endpoint is **`scope`** ("Can be a combination of any system-reserved scopes or custom scopes that are associated with a client.").
- Corrected from the official docs: the source says "they don't contain any scopes"; https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-token-generation.html (retrieved 2026-12-11) shows "Add or suppress scopes in the `scope` claim. For example, you can add scopes to an access token that resulted from Amazon Cognito user pools API authentication, which only assigns the scope `aws.cognito.signin.user.admin`.", so the sentence names `aws.cognito.signin.user.admin` as the only scope by default and keeps the scopes that the trigger adds apart.
- Distinction: this page describes the OAuth 2.0 / OpenID Connect endpoints of an Amazon Cognito user pool. For other authentication libraries and services see the `better-auth` skill, the `supabase` skill (Auth) and the `gcp-security` skill (Identity Platform).

## Related

- [README](./README.md)
- [The token endpoint](./token-endpoint.md)
- [The redirect and authorization endpoint](./authorization-endpoint.md)
- [The token revocation endpoint](./revocation-endpoint.md)

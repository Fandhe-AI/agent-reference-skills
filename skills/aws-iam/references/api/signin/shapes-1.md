---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signin/service/2023-01-01/signin-2023-01-01.json
---

# AWS Sign-In Service data types (signin)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `signin`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signin/service/2023-01-01/signin-2023-01-01.json#L2677-L2691 (shape `RevokedSession`, lines 2677-2691 of the model file, verbatim):

```json
    "com.amazonaws.signin#RevokedSession": {
      "type": "structure",
      "members": {
        "sessionArn": {
          "target": "com.amazonaws.signin#SessionArn",
          "traits": {
            "smithy.api#documentation": "The revoked session ARN",
            "smithy.api#required": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "A session that was revoked"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [OAuth2ErrorCode](shapes-1.md#oauth2errorcode) | yes |  | One of TOKEN_EXPIRED, AUTHCODE_EXPIRED, USER_CREDENTIALS_CHANGED, or INSUFFICIENT_PERMISSIONS. |
| `message` | string | yes |  | The reason access was denied. |

### AccessToken

- Kind: structure
- Contains the scoped, temporary AWS credentials used to sign requests with SigV4. Valid for 15 minutes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessKeyId` | string | yes |  | The AWS access key ID for the temporary credentials. |
| `secretAccessKey` | string | yes |  | The AWS secret access key used to sign requests. |
| `sessionToken` | string | yes |  | The session token that validates the temporary security credentials. |

### BatchRevokeSessionError

- Kind: structure
- A session that could not be revoked

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionArn` | string | yes | length 1..256 | The session ARN |
| `code` | string | yes |  | The error code |
| `message` | string | yes |  | The error message |

### ClientType

- Kind: enum
- Type of OAuth client that created a session

| Value | Description |
|---|---|
| `CLI` | The AWS CLI |
| `MCP` | An MCP server |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Error thrown when request conflicts with current state HTTP Status Code: 409 Conflict Used when the request conflicts with the current state of the resource

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [OAuth2ErrorCode](shapes-1.md#oauth2errorcode) | yes |  | OAuth 2.0 error code indicating conflict Will be CONFLICT |
| `message` | string | yes |  | Detailed message explaining the conflict Provides specific information about what caused the conflict |

### CreateOAuth2TokenRequestBody

- Kind: structure
- The request body for creating an OAuth 2.0 token. Supports both the authorization code and refresh token flows, selected by the "grant_type" parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | pattern `^arn:aws:signin:::devtools/(cross-device\|same-device)$` | The OAuth 2.0 client identifier. Expected values: "arn:aws:signin:::devtools/same-device" or "arn:aws:signin:::devtools/cross-device". |
| `grantType` | string | yes | pattern `^(authorization_code\|refresh_token)$` | The OAuth 2.0 grant type. Supported values: - "authorization_code" - Exchange an authorization code for tokens. - "refresh_token" - Use a refresh token to obtain a new access token. |
| `code` | string | no | length 1..512 | The authorization code received from the "/v1/authorize" endpoint. Required when "grant_type=authorization_code". |
| `redirectUri` | string | no | length 1..2048 | The redirect URI that was used in the original authorization request. Must match exactly. Required when "grant_type=authorization_code". |
| `codeVerifier` | string | no | length 43..128; pattern `^[A-Za-z0-9\-._~]+$` | The PKCE code verifier that proves possession of the original code challenge. Required when "grant_type=authorization_code". |
| `refreshToken` | string | no | length 1..12288; sensitive | The refresh token issued by a previous token response. Required when "grant_type=refresh_token". |

### CreateOAuth2TokenResponseBody

- Kind: structure
- The response body for an OAuth 2.0 token request. The fields returned depend on the "grant_type". The authorization code flow returns "refresh_token" and "id_token". The refresh token flow omits "id_token".

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessToken` | [AccessToken](shapes-1.md#accesstoken) | yes | sensitive | The access token issued by the authorization server. The token contains temporary AWS security credentials that you use to sign requests with SigV4. |
| `tokenType` | string | yes | pattern `^aws_sigv4$` | The type of token issued. Value is "aws_sigv4". |
| `expiresIn` | integer | yes | range 1..900 | The number of seconds until the access token expires. Maximum value is 900 seconds (15 minutes). |
| `refreshToken` | string | yes | length 1..12288; sensitive | A refresh token that can be used to obtain new access tokens without re-authenticating. |
| `idToken` | string | no | length 1..4096 | A JSON Web Token (JWT) containing user identity claims. Present only when "grant_type=authorization_code". Not included in refresh token responses. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request failed because of an internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [OAuth2ErrorCode](shapes-1.md#oauth2errorcode) | yes |  | Will be server_error. |
| `message` | string | yes |  | The server error detail. |

### InvalidGrantException

- Kind: structure (error, client, HTTP 400)
- The request failed because the provided grant is invalid or expired.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [OAuth2ErrorCode](shapes-1.md#oauth2errorcode) | yes |  | Will be invalid_grant. |
| `message` | string | yes |  |  |

### InvalidScopeException

- Kind: structure (error, client, HTTP 400)
- The request failed because the requested scope is invalid or exceeds the scope that can be granted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [OAuth2ErrorCode](shapes-1.md#oauth2errorcode) | yes |  | Will be invalid_scope. |
| `message` | string | yes |  |  |

### OAuth2ErrorCode

- Kind: enum
- OAuth 2.0 error codes returned by the server Standard OAuth 2.0 error codes used in error responses to indicate the specific type of error that occurred during token operations.

| Value | Description |
|---|---|
| `TOKEN_EXPIRED` | Token has expired. |
| `USER_CREDENTIALS_CHANGED` | User credentials have been changed. |
| `INSUFFICIENT_PERMISSIONS` | Insufficient permissions to perform this operation. |
| `AUTHCODE_EXPIRED` | Authorization code has expired. |
| `server_error` | Internal server error occurred. |
| `INVALID_REQUEST` | The request is missing a required parameter, includes an invalid parameter value, or is otherwise malformed. |
| `RESOURCE_NOT_FOUND` | Requested resource was not found. |
| `CONFLICT` | Request conflicts with the current state of the resource. |
| `SERVICE_QUOTA_EXCEEDED` | Request would cause a service quota to be exceeded. |
| `unsupported_grant_type` |  |
| `invalid_request` |  |
| `invalid_grant` |  |
| `invalid_scope` |  |
| `invalid_target` |  |
| `invalid_client` |  |
| `rate_exceeded` |  |
| `service_unavailable` |  |

### PermissionStatementSummary

- Kind: structure
- Summary of a permission statement

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sid` | string | yes | pattern `^[A-Za-z0-9+/]{64}=?$` | Unique identifier for the permission statement |
| `condition` | map<string, map<string, list<string>>> | no |  | Condition block for the permission statement |

### PolicyStatement

- Kind: structure
- Individual policy statement within a resource-based policy

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `effect` | string | no |  | Effect of the policy statement (Allow/Deny) |
| `principal` | map<string, string> | no |  | Principal the statement applies to |
| `action` | list<string> | no |  | Actions the statement controls |
| `resource` | string | no |  | Resource the statement applies to |
| `condition` | map<string, map<string, list<string>>> | no |  | Condition block for the statement |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Error thrown when requested resource is not found HTTP Status Code: 404 Not Found Used when the specified resource does not exist

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [OAuth2ErrorCode](shapes-1.md#oauth2errorcode) | yes |  | OAuth 2.0 error code indicating resource not found Will be RESOURCE_NOT_FOUND |
| `message` | string | yes |  | Detailed message explaining which resource was not found Provides specific information about the missing resource |

### RevokedSession

- Kind: structure
- A session that was revoked

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionArn` | string | yes | length 1..256 | The revoked session ARN |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Error thrown when service quota is exceeded HTTP Status Code: 402 Payment Required (used as quota exceeded indicator) Used when the request would cause a service quota to be exceeded

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [OAuth2ErrorCode](shapes-1.md#oauth2errorcode) | yes |  | OAuth 2.0 error code indicating service quota exceeded Will be SERVICE_QUOTA_EXCEEDED |
| `message` | string | yes |  | Detailed message explaining which quota was exceeded Provides specific information about the limit and current usage |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The request failed because a dependency is temporarily unavailable. You can retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [OAuth2ErrorCode](shapes-1.md#oauth2errorcode) | yes |  | Will be service_unavailable. |
| `message` | string | yes |  |  |

### Session

- Kind: structure
- Summary of a sign-in session

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionArn` | string | yes | length 1..256 | The session ARN |
| `principalArn` | string | yes | length 20..2048; pattern `^arn:aws:((iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@-]{1,64})\|(iam::[0-9]{12}:user/[a-zA-Z0-9_+=,.@-]{1,64})\|(sts::[0-9]{12}:federated-user/[a-zA-Z0-9_+=,.@-]{2,193})\|(iam::[0-9]{12}:root))$` | The IAM identity that owns the session |
| `role` | string | no | length 20..2048; pattern `^arn:aws:((iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@-]{1,64})\|(iam::[0-9]{12}:user/[a-zA-Z0-9_+=,.@-]{1,64})\|(sts::[0-9]{12}:federated-user/[a-zA-Z0-9_+=,.@-]{2,193})\|(iam::[0-9]{12}:root))$` | The IAM role for the session, when the owner is a role |
| `status` | [SessionStatus](shapes-1.md#sessionstatus) | no |  | The session status |
| `issuedAt` | long | yes |  | The time the session was created, in Unix epoch seconds |
| `expiresAt` | long | yes |  | The time the session expires, in Unix epoch seconds |
| `clientId` | string | no |  | The OAuth client that created the session |
| `clientType` | [ClientType](shapes-1.md#clienttype) | no |  | The type of OAuth client that created the session |
| `resource` | string | no |  | The resource that the session's tokens are bound to |

### SessionStatus

- Kind: enum
- Status of a sign-in session

| Value | Description |
|---|---|
| `ACTIVE` | The session is active |
| `REVOKED` | The session has been revoked |

### SigninResourceBasedPolicy

- Kind: structure
- SignIn resource-based policy document

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | no |  | Policy version |
| `statement` | list<[PolicyStatement](shapes-1.md#policystatement)> | no |  | Policy statements |

### TooManyRequestsError

- Kind: structure (error, client, HTTP 429)
- The request failed because you exceeded the request rate limit for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [OAuth2ErrorCode](shapes-1.md#oauth2errorcode) | yes |  | Will be rate_exceeded. |
| `message` | string | yes |  | Details about the rate limit. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request failed because it contains a malformed, missing, or invalid parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [OAuth2ErrorCode](shapes-1.md#oauth2errorcode) | yes |  | The specific code depends on which validation failed. |
| `message` | string | yes |  | The validation constraint that failed. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signin/service/2023-01-01/signin-2023-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

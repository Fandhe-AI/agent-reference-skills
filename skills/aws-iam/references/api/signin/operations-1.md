---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signin/service/2023-01-01/signin-2023-01-01.json
---

# AWS Sign-In Service operations (signin)

## Signature / Usage

Operations of `signin` (sdkId `Signin`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `BatchRevokeSessions`

- Revokes up to five sign-in sessions. A revoked session can no longer be refreshed. Revoking a session that is already revoked succeeds. Each session must belong to the identity specified by principalArn, or to the caller if principalArn is omitted. Failures for individual sessions are returned in the errors list and do not fail the whole request.
- HTTP: `POST /batch-revoke-sessions`
- CLI: `aws signin batch-revoke-sessions`
- boto3: `batch_revoke_sessions` (client `signin`)
- IAM actions: `signin:BatchRevokeSessions`
- Idempotent

Request (`BatchRevokeSessionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `principalArn` | string | body | no | length 20..2048; pattern `^arn:aws:((iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@-]{1,64})\|(iam::[0-9]{12}:user/[a-zA-Z0-9_+=,.@-]{1,64})\|(sts::[0-9]{12}:federated-user/[a-zA-Z0-9_+=,.@-]{2,193})\|(iam::[0-9]{12}:root)\|(iam::[0-9]{12}:[*]))$` | The identity that owns the sessions. Omit to use the caller. Specify arn:aws:iam::{account-id}:\* to revoke any session in the account. |
| `sessionArns` | list<string> | body | yes | length 1..5 | The ARNs of the sessions to revoke |
| `reason` | string | body | no | length 1..256 | The reason for revoking the sessions |

Response (`BatchRevokeSessionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `revokedSessions` | list<[RevokedSession](shapes-1.md#revokedsession)> | body |  | Sessions that were revoked |
| `errors` | list<[BatchRevokeSessionError](shapes-1.md#batchrevokesessionerror)> | body |  | Sessions that could not be revoked |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `BatchRevokeSessions`, lines 157-174 of the model file, verbatim): Revoke one of your own sessions

```json
          {
            "title": "Revoke one of your own sessions",
            "documentation": "Revokes a session owned by the caller and records the reason.",
            "input": {
              "sessionArns": [
                "arn:aws:signin:us-east-1:123456789012:session/3b0a6152-ba23-447d-83cf-b3b3cc7b95f7"
              ],
              "reason": "Signed out of a lost device"
            },
            "output": {
              "revokedSessions": [
                {
                  "sessionArn": "arn:aws:signin:us-east-1:123456789012:session/3b0a6152-ba23-447d-83cf-b3b3cc7b95f7"
                }
              ],
              "errors": []
            }
          },
```

Example from the model (`smithy.api#examples` of `BatchRevokeSessions`, lines 175-193 of the model file, verbatim): Revoke another identity's session as an account administrator

```json
          {
            "title": "Revoke another identity's session as an account administrator",
            "documentation": "Uses the account wildcard principal ARN to revoke another IAM identity's session.",
            "input": {
              "principalArn": "arn:aws:iam::123456789012:*",
              "sessionArns": [
                "arn:aws:signin:us-east-1:123456789012:session/5dbdd43b-4135-4c59-ad06-5ddbcc2c1d77"
              ],
              "reason": "Revoked by account administrator"
            },
            "output": {
              "revokedSessions": [
                {
                  "sessionArn": "arn:aws:signin:us-east-1:123456789012:session/5dbdd43b-4135-4c59-ad06-5ddbcc2c1d77"
                }
              ],
              "errors": []
            }
          },
```

Example from the model (`smithy.api#examples` of `BatchRevokeSessions`, lines 194-217 of the model file, verbatim): Revoke a batch of sessions with a partial failure

```json
          {
            "title": "Revoke a batch of sessions with a partial failure",
            "documentation": "Revokes the caller's session and reports a session that was not found in the errors list.",
            "input": {
              "sessionArns": [
                "arn:aws:signin:us-east-1:123456789012:session/ac148df8-7f37-48eb-b0cf-8987fc4a55a4",
                "arn:aws:signin:us-east-1:123456789012:session/36b6ae9d-4fa9-40d9-8eff-eeeb4d15f79d"
              ]
            },
            "output": {
              "revokedSessions": [
                {
                  "sessionArn": "arn:aws:signin:us-east-1:123456789012:session/ac148df8-7f37-48eb-b0cf-8987fc4a55a4"
                }
              ],
              "errors": [
                {
                  "sessionArn": "arn:aws:signin:us-east-1:123456789012:session/36b6ae9d-4fa9-40d9-8eff-eeeb4d15f79d",
                  "code": "ResourceNotFoundException",
                  "message": "No session found for the given sessionArn"
                }
              ]
            }
          }
```

### `CreateBearerToken`

- Creates a bearer token that represents your IAM credentials and can be used to access a supported AWS service. By default, the token is valid for 12 hours.
- HTTP: `POST /v1/token?x-amz-token-request-type=bearer`
- CLI: `aws signin create-bearer-token`
- boto3: `create_bearer_token` (client `signin`)
- IAM actions: `signin:CreateBearerToken`

Request (`CreateBearerTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `grantType` | string | body | yes | pattern `^client_credentials$` | The grant type. Must be "client_credentials". |
| `resource` | string | body | yes | length 1..2048 | The AWS service the bearer token is for. Example: "ecr.amazonaws.com". |
| `durationSeconds` | integer | body | no | range 300.. | The requested token lifetime in seconds, from 300 (5 minutes) up to the maximum allowed for the service, currently 43200 (12 hours). If omitted, the token is valid for 12 hours. |

Response (`CreateBearerTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessToken` | string | body | length 1..4096; sensitive | The bearer token. Present it to the AWS service named in the request. |
| `tokenType` | string | body | pattern `^Bearer$` | The token type. Always "Bearer". |
| `expiresIn` | integer | body | range 1.. | Token lifetime in seconds. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

### `CreateOAuth2Token`

- Exchanges an authorization code or refresh token for an OAuth 2.0 access token and refresh token.
- HTTP: `POST /v1/token`
- CLI: `aws signin create-oauth2-token`
- boto3: `create_oauth2_token` (client `signin`)
- IAM actions: `signin:CreateOAuth2Token`

Request (`CreateOAuth2TokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tokenInput` | [CreateOAuth2TokenRequestBody](shapes-1.md#createoauth2tokenrequestbody) | payload | yes |  | Flattened token operation inputs. The "grant_type" in the request body determines the specific operation. |

Response (`CreateOAuth2TokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tokenOutput` | [CreateOAuth2TokenResponseBody](shapes-1.md#createoauth2tokenresponsebody) | payload |  | Flattened token operation outputs. The specific response fields depend on the grant_type used in the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

### `CreateOAuth2TokenWithIAM`

- Exchanges client credentials for an OAuth 2.0 access token scoped to a resource, which you can use to access AWS services from applications.
- HTTP: `POST /v1/token?x-amz-client-auth-method=iam`
- CLI: `aws signin create-oauth2-token-with-iam`
- boto3: `create_oauth2_token_with_iam` (client `signin`)
- IAM actions: `signin:CreateOAuth2Token`

Request (`CreateOAuth2TokenWithIAMRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `grantType` | string | body | yes | pattern `^client_credentials$` | The OAuth 2.0 grant type. Must be "client_credentials". |
| `resource` | string | body | yes | length 1..2048 | The OAuth resource for which the access token is requested. Example: "aws-mcp.amazonaws.com". |

Response (`CreateOAuth2TokenWithIAMResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessToken` | string | body | length 1..4096; sensitive | The access token containing principal identity, resource scope, and session metadata. |
| `tokenType` | string | body | pattern `^Bearer$` | The token type. Always "Bearer" as defined in RFC 6749. |
| `expiresIn` | integer | body | range 1..3600 | The token lifetime in seconds. Value is the minimum of the caller's session validity and 1 hour (3600 seconds). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

### `CreateOAuth2TokenWithTokenExchange`

- Exchanges a supported token for an OAuth 2.0 access token scoped to a resource, which you can use to access AWS services from applications.
- HTTP: `POST /v1/token?x-amz-oauth-token-method=token-exchange`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_o_auth2_token_with_token_exchange` (client `signin`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateOAuth2TokenWithTokenExchangeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `grantType` | string | body | yes | pattern `^urn:ietf:params:oauth:grant-type:(token-exchange\|jwt-bearer)$` | The OAuth 2.0 grant type. Currently supports "urn:ietf:params:oauth:grant-type:token-exchange" and "urn:ietf:params:oauth:grant-type:jwt-bearer". |
| `subjectToken` | string | body | no | length 4..20000; sensitive | The subject token that represents the identity of the party on whose behalf the request is made. Required when "grant_type=urn:ietf:params:oauth:grant-type:token-exchange". |
| `subjectTokenType` | string | body | no | pattern `^urn:ietf:params:oauth:token-type:.+$` | The token type of the subject token. Currently only supports "urn:ietf:params:oauth:token-type:jwt". Required when "grant_type=urn:ietf:params:oauth:grant-type:token-exchange". |
| `assertion` | string | body | no | length 4..20000; sensitive | The JWT authorization grant, as defined in RFC 7523. Required when "grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer". |
| `clientId` | string | body | no | length 1..212 | The OAuth 2.0 client identifier. If provided with "grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer", must match the assertion's "client_id" claim. |
| `resource` | string | body | no | length 1..2048 | The OAuth resource for which the access token is requested: - "grant_type=urn:ietf:params:oauth:grant-type:token-exchange": Required. Must be a service principal. Example: "glue.amazonaws.com". - "grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer": Required when the assertion has no "resource" claim, otherwise must match it. Must be a URI. Example: "https://aws-mcp.us-east-1.api.aws/mcp". |
| `scope` | string | body | no | length 1..4096 | The IAM managed policy Amazon Resource Names (ARNs) to apply as session policies that further scope down the permissions of the issued access token, provided as a space-delimited list. Example: "arn:aws:iam::444455556666:policy/MyPolicy". If provided with "grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer", must match the assertion's "scope" claim. |

Response (`CreateOAuth2TokenWithTokenExchangeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessToken` | string | body | length 1..4096; sensitive | The access token containing principal identity, resource scope, and session metadata. |
| `issuedTokenType` | string | body | pattern `^urn:ietf:params:oauth:token-type:access_token$` | The token type of the issued token. Returned when "grant_type=urn:ietf:params:oauth:grant-type:token-exchange". Value is "urn:ietf:params:oauth:token-type:access_token" as defined in RFC 8693 §2.2.1. |
| `tokenType` | string | body | pattern `^Bearer$` | The token type. Currently only supports "Bearer" as defined in RFC 6749. |
| `expiresIn` | integer | body | range 1..3600 | The token lifetime in seconds. Value is the minimum of the provided token's validity and 1 hour (3600 seconds). |
| `resource` | string | body | length 1..2048 | The resource the access token is scoped to. Returned when "grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer". |
| `scope` | string | body | length 1..4096 | The IAM managed policy ARNs applied as session policies, as a space-delimited list. Returned when "grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer" and the assertion has a scope. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidGrantException`](shapes-1.md#invalidgrantexception), [`InvalidScopeException`](shapes-1.md#invalidscopeexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteConsoleAuthorizationConfiguration`

- Delete console authorization configuration with automatic scope detection
- HTTP: `POST /delete-console-authorization-configuration`
- CLI: `aws signin delete-console-authorization-configuration`
- boto3: `delete_console_authorization_configuration` (client `signin`)
- IAM actions: `signin:DeleteConsoleAuthorizationConfiguration`
- Idempotent

Request (`DeleteConsoleAuthorizationConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetId` | string | body | no | length 12..32; pattern `^(\d{12}\|o-[a-z0-9]{10}\|r-[0-9a-z]{4,32})$` | Target account identifier |

Response (`DeleteConsoleAuthorizationConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetId` | string | body | length 12..32; pattern `^(\d{12}\|o-[a-z0-9]{10}\|r-[0-9a-z]{4,32})$` | Target account identifier |
| `scope` | string | body |  | Authorization scope |
| `consoleAuthorizationEnabled` | boolean | body |  | Whether console authorization is enabled |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourcePermissionStatement`

- Remove a permission statement from the account's SignIn resource-based policy
- HTTP: `POST /delete-resource-permission-statement`
- CLI: `aws signin delete-resource-permission-statement`
- boto3: `delete_resource_permission_statement` (client `signin`)
- IAM actions: `signin:DeleteResourcePermissionStatement`

Request (`DeleteResourcePermissionStatementInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `statementId` | string | body | yes | pattern `^[A-Za-z0-9+/]{64}=?$` | Unique identifier of the permission statement to delete |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for the request |

Response (`DeleteResourcePermissionStatementOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

### `GetConsoleAuthorizationConfiguration`

- Get console authorization configuration with automatic scope detection
- HTTP: `POST /get-console-authorization-configuration`
- CLI: `aws signin get-console-authorization-configuration`
- boto3: `get_console_authorization_configuration` (client `signin`)
- IAM actions: `signin:GetConsoleAuthorizationConfiguration`
- Read-only

Request (`GetConsoleAuthorizationConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetId` | string | body | no | length 12..32; pattern `^(\d{12}\|o-[a-z0-9]{10}\|r-[0-9a-z]{4,32})$` | Target account identifier |

Response (`GetConsoleAuthorizationConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetId` | string | body | length 12..32; pattern `^(\d{12}\|o-[a-z0-9]{10}\|r-[0-9a-z]{4,32})$` | Target account identifier |
| `scope` | string | body |  | Authorization scope |
| `consoleAuthorizationEnabled` | boolean | body |  | Whether console authorization is enabled |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourcePolicy`

- Retrieve the account's consolidated SignIn resource-based policy
- HTTP: `POST /get-resource-policy`
- CLI: `aws signin get-resource-policy`
- boto3: `get_resource_policy` (client `signin`)
- IAM actions: `signin:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyInput`):

(no members)

Response (`GetResourcePolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `signinResourceBasedPolicy` | [SigninResourceBasedPolicy](shapes-1.md#signinresourcebasedpolicy) | body |  | The account's SignIn resource-based policy |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror)

### `GetSession`

- Returns the details of a single sign-in session. The session must belong to the identity specified by principalArn, or to the caller if principalArn is omitted. A session that belongs to a different identity or account is reported as not found.
- HTTP: `POST /get-session`
- CLI: `aws signin get-session`
- boto3: `get_session` (client `signin`)
- IAM actions: `signin:GetSession`
- Read-only

Request (`GetSessionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sessionArn` | string | body | yes | length 1..256 | The ARN of the session to retrieve |
| `principalArn` | string | body | no | length 20..2048; pattern `^arn:aws:((iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@-]{1,64})\|(iam::[0-9]{12}:user/[a-zA-Z0-9_+=,.@-]{1,64})\|(sts::[0-9]{12}:federated-user/[a-zA-Z0-9_+=,.@-]{2,193})\|(iam::[0-9]{12}:root)\|(iam::[0-9]{12}:[*]))$` | The identity that owns the session. Omit to use the caller. Specify arn:aws:iam::{account-id}:\* to retrieve any session in the account. |

Response (`GetSessionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionArn` | string | body | length 1..256 | The session ARN |
| `principalArn` | string | body | length 20..2048; pattern `^arn:aws:((iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@-]{1,64})\|(iam::[0-9]{12}:user/[a-zA-Z0-9_+=,.@-]{1,64})\|(sts::[0-9]{12}:federated-user/[a-zA-Z0-9_+=,.@-]{2,193})\|(iam::[0-9]{12}:root))$` | The IAM identity that owns the session |
| `role` | string | body | length 20..2048; pattern `^arn:aws:((iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@-]{1,64})\|(iam::[0-9]{12}:user/[a-zA-Z0-9_+=,.@-]{1,64})\|(sts::[0-9]{12}:federated-user/[a-zA-Z0-9_+=,.@-]{2,193})\|(iam::[0-9]{12}:root))$` | The IAM role for the session, when the owner is a role |
| `status` | [SessionStatus](shapes-1.md#sessionstatus) | body |  | The session status |
| `clientId` | string | body |  | The OAuth client that created the session |
| `clientType` | [ClientType](shapes-1.md#clienttype) | body |  | The type of OAuth client that created the session |
| `resource` | string | body |  | The resource that the session's tokens are bound to |
| `issuedAt` | long | body |  | The time the session was created, in Unix epoch seconds |
| `expiresAt` | long | body |  | The time the session expires, in Unix epoch seconds |
| `lastUsedAt` | long | body |  | The time the session was last refreshed, in Unix epoch seconds |
| `issuedInRegion` | string | body |  | The AWS Region where the session was created |
| `originSessionArn` | string | body | length 1..256 | The ARN of the session this session originated from |
| `userAgent` | string | body |  | The user agent captured when the session was created or last refreshed |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetSession`, lines 1336-1353 of the model file, verbatim): Get one of your own sessions

```json
          {
            "title": "Get one of your own sessions",
            "documentation": "Returns a session owned by the caller when principalArn is omitted.",
            "input": {
              "sessionArn": "arn:aws:signin:us-east-1:123456789012:session/3b0a6152-ba23-447d-83cf-b3b3cc7b95f7"
            },
            "output": {
              "sessionArn": "arn:aws:signin:us-east-1:123456789012:session/3b0a6152-ba23-447d-83cf-b3b3cc7b95f7",
              "principalArn": "arn:aws:iam::123456789012:role/Developer",
              "role": "arn:aws:iam::123456789012:role/Developer",
              "status": "ACTIVE",
              "clientId": "arn:aws:signin:::devtools/same-device",
              "clientType": "CLI",
              "issuedAt": 1793825807,
              "expiresAt": 1794431207,
              "issuedInRegion": "us-east-1"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetSession`, lines 1354-1372 of the model file, verbatim): Get another identity's session as an account administrator

```json
          {
            "title": "Get another identity's session as an account administrator",
            "documentation": "Uses the account wildcard principal ARN to get a session owned by another IAM identity.",
            "input": {
              "principalArn": "arn:aws:iam::123456789012:*",
              "sessionArn": "arn:aws:signin:us-east-1:123456789012:session/5dbdd43b-4135-4c59-ad06-5ddbcc2c1d77"
            },
            "output": {
              "sessionArn": "arn:aws:signin:us-east-1:123456789012:session/5dbdd43b-4135-4c59-ad06-5ddbcc2c1d77",
              "principalArn": "arn:aws:iam::123456789012:role/ReadOnly",
              "role": "arn:aws:iam::123456789012:role/ReadOnly",
              "status": "ACTIVE",
              "clientId": "arn:aws:signin:::devtools/same-device",
              "clientType": "CLI",
              "issuedAt": 1793826107,
              "expiresAt": 1794431214,
              "issuedInRegion": "us-east-1"
            }
          }
```

### `IntrospectOAuth2TokenWithIAM`

- Inspects the metadata and active state of an OAuth 2.0 access token or refresh token. Implements RFC 7662 OAuth 2.0 Token Introspection over a SigV4-authenticated endpoint. Returns the claims associated with a token issued by AWS Sign-In.
- HTTP: `POST /v1/introspect?x-amz-client-auth-method=iam`
- CLI: `aws signin introspect-oauth2-token-with-iam`
- boto3: `introspect_oauth2_token_with_iam` (client `signin`)
- IAM actions: `signin:IntrospectOAuth2Token`
- Read-only

Request (`IntrospectOAuth2TokenWithIAMRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `token` | string | body | yes | length 1..12288; pattern `^ASO[AR][A-Za-z0-9+/=_\-]+$`; sensitive | The access token or refresh token issued by AWS Sign-In. |
| `tokenTypeHint` | string | body | no | pattern `^(access_token\|refresh_token)$` | An optional hint about the type of the token submitted for introspection, as defined in RFC 7662 §2.1. The server checks both token types regardless of the hint. Allowed values: "access_token", "refresh_token". |

Response (`IntrospectOAuth2TokenWithIAMResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `active` | boolean | body |  | Indicates whether the token is currently active. Returns "true" only when the token is valid, has not expired, has not been revoked, and belongs to the caller's account. |
| `clientId` | string | body |  | Client identifier for the OAuth 2.0 client that requested the token. |
| `userId` | string | body |  | User identifier matching the "UserId" field from "sts:GetCallerIdentity" for the token's subject principal. |
| `tokenType` | string | body | pattern `^(access_token\|refresh_token)$` | Indicates which kind of token was introspected. One of "access_token" or "refresh_token". |
| `exp` | long | body |  | Token expiration time as a NumericDate (Unix epoch seconds). |
| `iat` | long | body |  | Token issuance time as a NumericDate (Unix epoch seconds). |
| `nbf` | long | body |  | Token "not before" time as a NumericDate (Unix epoch seconds). |
| `sub` | string | body |  | The IAM principal Amazon Resource Name (ARN). For assumed-role sessions, this is the session ARN. |
| `aud` | string | body |  | The OAuth resource the token is scoped to. Omitted for refresh tokens. Example: "aws-mcp.amazonaws.com". |
| `iss` | string | body |  | Issuer of the token. Always "signin.amazonaws.com" for AWS Sign-In. |
| `jti` | string | body |  | Unique identifier for the token. |
| `accountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | 12-digit AWS account ID of the token's subject principal. |
| `signinSession` | string | body |  | AWS Sign-In session ARN bound to the token, of the form arn:aws:signin:{region}:{account}:session/{uuid}. |
| `resource` | string | body | length 1..2048 | The OAuth resource the token is scoped to. Only present for refresh token introspection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourcePermissionStatements`

- Retrieve all permission statements in the account's SignIn resource-based policy
- HTTP: `POST /list-resource-permission-statements`
- CLI: `aws signin list-resource-permission-statements`
- boto3: `list_resource_permission_statements` (client `signin`)
- IAM actions: `signin:ListResourcePermissionStatements`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `permissionStatements`
- Read-only

Request (`ListResourcePermissionStatementsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to return |
| `nextToken` | string | body | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Token for pagination |

Response (`ListResourcePermissionStatementsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `permissionStatements` | list<[PermissionStatementSummary](shapes-1.md#permissionstatementsummary)> | body |  | List of permission statement summaries |
| `nextToken` | string | body | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Token for next page of results |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

### `ListSessions`

- Lists sign-in sessions for an IAM identity in your account. If you omit principalArn, the operation lists the caller's own sessions. Specify a user or role ARN to list that identity's sessions, or specify arn:aws:iam::{account-id}:\* to list all sessions in the account. Filters are combined with a logical AND.
- HTTP: `POST /list-sessions`
- CLI: `aws signin list-sessions`
- boto3: `list_sessions` (client `signin`)
- IAM actions: `signin:ListSessions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListSessionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `principalArn` | string | body | no | length 20..2048; pattern `^arn:aws:((iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@-]{1,64})\|(iam::[0-9]{12}:user/[a-zA-Z0-9_+=,.@-]{1,64})\|(sts::[0-9]{12}:federated-user/[a-zA-Z0-9_+=,.@-]{2,193})\|(iam::[0-9]{12}:root)\|(iam::[0-9]{12}:[*]))$` | The identity whose sessions to list. Omit to list the caller's own sessions. Specify arn:aws:iam::{account-id}:\* to list all sessions in the account. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to return |
| `nextToken` | string | body | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Token for pagination |
| `status` | [SessionStatus](shapes-1.md#sessionstatus) | body | no |  | Returns only sessions with this status |
| `clientId` | string | body | no |  | Returns only sessions created by this OAuth client |
| `issuedAfter` | long | body | no |  | Returns only sessions created at or after this time, in Unix epoch seconds |
| `issuedBefore` | long | body | no |  | Returns only sessions created before this time, in Unix epoch seconds |

Response (`ListSessionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[Session](shapes-1.md#session)> | body |  | List of session summaries |
| `nextToken` | string | body | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Token for next page of results |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListSessions`, lines 1913-1941 of the model file, verbatim): List your own sessions

```json
          {
            "title": "List your own sessions",
            "documentation": "Lists the caller's sessions when principalArn is omitted.",
            "input": {},
            "output": {
              "items": [
                {
                  "sessionArn": "arn:aws:signin:us-east-1:123456789012:session/3b0a6152-ba23-447d-83cf-b3b3cc7b95f7",
                  "principalArn": "arn:aws:iam::123456789012:role/Developer",
                  "role": "arn:aws:iam::123456789012:role/Developer",
                  "status": "ACTIVE",
                  "issuedAt": 1793825807,
                  "expiresAt": 1794431207,
                  "clientId": "arn:aws:signin:::devtools/same-device",
                  "clientType": "CLI"
                },
                {
                  "sessionArn": "arn:aws:signin:us-east-1:123456789012:session/4c63f231-2128-42cf-aa83-83589f9a0df2",
                  "principalArn": "arn:aws:iam::123456789012:role/Developer",
                  "role": "arn:aws:iam::123456789012:role/Developer",
                  "status": "ACTIVE",
                  "issuedAt": 1793824607,
                  "expiresAt": 1794431212,
                  "clientId": "arn:aws:signin:::devtools/same-device",
                  "clientType": "CLI"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListSessions`, lines 1942-1964 of the model file, verbatim): List active sessions one page at a time

```json
          {
            "title": "List active sessions one page at a time",
            "documentation": "Returns one active session and a token to request the next page.",
            "input": {
              "maxResults": 1,
              "status": "ACTIVE"
            },
            "output": {
              "items": [
                {
                  "sessionArn": "arn:aws:signin:us-east-1:123456789012:session/3b0a6152-ba23-447d-83cf-b3b3cc7b95f7",
                  "principalArn": "arn:aws:iam::123456789012:role/Developer",
                  "role": "arn:aws:iam::123456789012:role/Developer",
                  "status": "ACTIVE",
                  "issuedAt": 1793825807,
                  "expiresAt": 1794431207,
                  "clientId": "arn:aws:signin:::devtools/same-device",
                  "clientType": "CLI"
                }
              ],
              "nextToken": "AAMA-EXAMPLE-NEXT-TOKEN"
            }
          }
```

### `PutConsoleAuthorizationConfiguration`

- Enable console authorization configuration with automatic scope detection
- HTTP: `POST /put-console-authorization-configuration`
- CLI: `aws signin put-console-authorization-configuration`
- boto3: `put_console_authorization_configuration` (client `signin`)
- IAM actions: `signin:PutConsoleAuthorizationConfiguration`
- Idempotent

Request (`PutConsoleAuthorizationConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetId` | string | body | no | length 12..32; pattern `^(\d{12}\|o-[a-z0-9]{10}\|r-[0-9a-z]{4,32})$` | Target account identifier |

Response (`PutConsoleAuthorizationConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetId` | string | body | length 12..32; pattern `^(\d{12}\|o-[a-z0-9]{10}\|r-[0-9a-z]{4,32})$` | Target account identifier |
| `scope` | string | body |  | Authorization scope |
| `consoleAuthorizationEnabled` | boolean | body |  | Whether console authorization is enabled |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

### `PutResourcePermissionStatement`

- Create a permission statement in the account's SignIn resource-based policy
- HTTP: `POST /put-resource-permission-statement`
- CLI: `aws signin put-resource-permission-statement`
- boto3: `put_resource_permission_statement` (client `signin`)
- IAM actions: `signin:PutResourcePermissionStatement`
- Idempotent

Request (`PutResourcePermissionStatementInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceVpc` | string | body | no | pattern `^vpc-([0-9a-f]{8}\|[0-9a-f]{17})$` | VPC identifier to restrict console access |
| `signinSourceVpce` | string | body | no | pattern `^vpce-[a-z0-9]{8,20}$` | SignIn VPC endpoint identifier |
| `consoleSourceVpce` | string | body | no | pattern `^vpce-[a-z0-9]{8,20}$` | Console VPC endpoint identifier |
| `vpcSourceIp` | string | body | no |  | Source IP address within VPC |
| `sourceIp` | string | body | no |  | Source IP address |
| `requestedRegion` | string | body | no | pattern `^[a-z]{2}(-[a-z]+)+-\d+$` | AWS region where the VPC and VPC endpoint reside Required when sourceVpc or signinSourceVpce/consoleSourceVpce is provided |
| `excludedPrincipal` | string | body | no | length 20..2048; pattern `^arn:aws(-[a-z]+)*:((iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@-]{1,64})\|(iam::[0-9]{12}:user/[a-zA-Z0-9_+=,.@-]{1,64})\|(sts::[0-9]{12}:federated-user/[a-zA-Z0-9_+=,.@-]{2,193})\|(iam::[0-9]{12}:root))$` | Principal to exclude from the permission statement |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for the request |

Response (`PutResourcePermissionStatementOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `statementId` | string | body | pattern `^[A-Za-z0-9+/]{64}=?$` | Unique identifier for the created permission statement |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

### `RevokeOAuth2TokenWithIAM`

- Revokes an OAuth 2.0 refresh token and its associated token chain.
- HTTP: `POST /v1/revoke?x-amz-client-auth-method=iam`
- CLI: `aws signin revoke-oauth2-token-with-iam`
- boto3: `revoke_oauth2_token_with_iam` (client `signin`)
- IAM actions: `signin:RevokeOAuth2Token`
- Idempotent

Request (`RevokeOAuth2TokenWithIAMRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `token` | string | body | yes | length 1..12288; pattern `^ASOR[A-Za-z0-9+/=_\-]+$`; sensitive | The refresh token to revoke. Must be a refresh token issued by AWS Sign-In. Access tokens are not accepted for revocation. |

Response (`RevokeOAuth2TokenWithIAMResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsError`](shapes-1.md#toomanyrequestserror), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signin/service/2023-01-01/signin-2023-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_signin.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateBearerToken`: `signin:CreateBearerToken` (linked to https://docs.aws.amazon.com/signin/latest/APIReference/API_dataplane-signin_CreateBearerToken.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/signin/2023-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/signin/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

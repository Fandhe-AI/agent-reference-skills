---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/credentialbroker/service/2026-07-01/credentialbroker-2026-07-01.json
---

# AWS IAM CredentialBroker operations (credentialbroker)

## Signature / Usage

Operations of `credentialbroker` (sdkId `CredentialBroker`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CompleteOAuthSessionBinding`, built from the `smithy.api#http` trait; no values or body.

```http
POST /CompleteOAuthSessionBinding HTTP/1.1
```

## Options / Props

### `CompleteOAuthSessionBinding`

- Completes a consent session. Call this from the handler at your session-binding URL, over a session carrying the same end-user identity that started the flow. On a match the broker obtains the token and holds it for later retrieval. On a mismatch it fails with AccessDeniedException and reason SESSION_BINDING_IDENTITY_MISMATCH, and no token is kept.
- HTTP: `POST /CompleteOAuthSessionBinding` (success 200)
- CLI: `aws credentialbroker complete-o-auth-session-binding`
- boto3: `complete_o_auth_session_binding` (client `credentialbroker`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CompleteOAuthSessionBindingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sessionUri` | string | body | yes | length 1..1024; pattern `^urn:ietf:params:oauth:request_uri:[a-zA-Z0-9-._~]+$` | The session handle from StartOAuthSession. |

Response (`CompleteOAuthSessionBindingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionUri` | string | body | length 1..1024; pattern `^urn:ietf:params:oauth:request_uri:[a-zA-Z0-9-._~]+$` | Echoes the bound session handle. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetApiKey`

- Retrieves the API key held by an API key credential provider. The broker reads the key from the AWS Secrets Manager secret the provider was configured with and returns it, so your workload does not need its own access to that secret.
- HTTP: `POST /GetApiKey` (success 200)
- CLI: `aws credentialbroker get-api-key`
- boto3: `get_api_key` (client `credentialbroker`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetApiKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `credentialProviderArn` | string | body | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}$` | Amazon Resource Name of the credential provider to obtain the key from. The provider must be an API key provider and must be READY. |

Response (`GetApiKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `apiKey` | string | body | length 1..65536; sensitive | The API key. Present it to the third-party API however that API expects, commonly a header or query parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetOAuthToken`

- Retrieves an OAuth access token from a credential provider. The broker authenticates to the provider's authorization server with the client credentials configured on the provider, obtains a token, and returns it — so your workload never handles the provider's client secret.<br>The broker caches the access token it obtains until that token expires, or for up to one hour when the token's own lifetime is longer than an hour. A call made while a cached token is still valid returns that token instead of requesting a new one; set `forceAuthentication` to bypass the cache and force a fresh request to the authorization server.<br>The grant type you name must be one the provider allows. CLIENT_CREDENTIALS returns a token representing the workload itself; TOKEN_EXCHANGE returns a token that preserves the identity of the caller the workload is acting for; AUTHORIZATION_CODE returns a token representing an end user who granted consent, and requires a consent session that user has already completed, named in `sessionUri`; JWT_AUTHORIZATION_GRANT presents a signed JWT as the grant, so no client secret is sent on the token request. Of the supported vendors, only Microsoft Entra ID accepts this grant today: Entra implements on-behalf-of delegation with the RFC 7523 JWT bearer grant (`urn:ietf:params:oauth:grant-type:jwt-bearer`), where other authorization servers use RFC 8693 token exchange.
- HTTP: `POST /oauth2/token` (success 200)
- CLI: `aws credentialbroker get-o-auth-token`
- boto3: `get_o_auth_token` (client `credentialbroker`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetOAuthTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `credentialProviderArn` | string | body | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}$` | Amazon Resource Name of the credential provider to obtain the token from. The provider must be an OAuth provider and must be READY. |
| `grantType` | [GrantType](shapes-1.md#granttype) | body | yes |  | How the token is obtained. Must be one of the grant types the provider allows; a grant the provider does not allow is rejected. |
| `scopes` | list<string> | body | no | length 1..20 | The OAuth scopes to request from the authorization server. |
| `resources` | list<string> | body | no | length ..10 | Resource indicators (RFC 8707) naming the APIs this token is for. Omit unless the authorization server requires them. |
| `audiences` | list<string> | body | no | length ..10 | Audience values (RFC 8693) naming the intended recipients of this token. Omit unless the authorization server requires them. |
| `customParameters` | map<string, string> | body | no | length ..20 | Extra parameters to include in the request to the authorization server, for vendor extensions. Added to the standard OAuth parameters; they never override them. |
| `forceAuthentication` | boolean | body | no |  | Request a new token from the authorization server even when the broker already holds a valid one for this provider. Defaults to false, which returns the held token when one is available. |
| `sessionUri` | string | body | no | length 1..1024; pattern `^urn:ietf:params:oauth:request_uri:[a-zA-Z0-9-._~]+$` | Return the token obtained for a consent session that a user has already completed. Supply the handle returned when the session was started. |

Response (`GetOAuthTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessToken` | string | body | length 1..131072; sensitive | The access token. Present it to the third-party API as a bearer credential. |
| `expiresAt` | timestamp | body |  | When the access token expires. Absent when the authorization server does not report an expiry, in which case the token's lifetime is whatever that server applies. |
| `sessionStatus` | [SessionStatus](shapes-1.md#sessionstatus) | body |  | Status of the consent session named in the request, so a repeated call can tell whether the user has finished granting consent. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartOAuthSession`

- Starts a consent session so an end user can authorize the broker to obtain tokens on their behalf. Returns a URL to send the user's browser to, and a handle identifying the session.<br>Call this when GetOAuthToken returns no token for a provider that requires user consent. When a valid token is already available, this returns it directly and no consent is needed.<br>The operation is not idempotent and takes no idempotency token: it is an OAuth consent-flow step rather than durable resource creation. A replayed session is rejected by `CompleteOAuthSessionBinding` with `SESSION_STATE_CONFLICT`.
- HTTP: `POST /StartOAuthSession` (success 200)
- CLI: `aws credentialbroker start-o-auth-session`
- boto3: `start_o_auth_session` (client `credentialbroker`)
- IAM actions: not listed in the Service Authorization Reference

Request (`StartOAuthSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `credentialProviderArn` | string | body | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b\|aws-iso-e\|aws-iso-f\|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}$` | Amazon Resource Name of the credential provider the user is granting consent for. |
| `scopes` | list<string> | body | no | length 1..20 | The OAuth scopes to request from the authorization server. |
| `sessionBindingUrl` | string | body | yes | length 1..2048; pattern `^https?://(\[[0-9A-Fa-f:]+\]\|[^\s:/?#\[\]]+)(:[0-9]+)?(/[^\s]*)?$` | The URL the end user's browser is returned to once they have responded to the consent prompt. Must match one of the session-binding URLs allowed on the provider. |
| `resources` | list<string> | body | no | length ..10 | Resource indicators (RFC 8707) naming the APIs this token is for. Omit unless the authorization server requires them. |
| `audiences` | list<string> | body | no | length ..10 | Audience values (RFC 8693) naming the intended recipients of this token. Omit unless the authorization server requires them. |
| `customParameters` | map<string, string> | body | no | length ..20 | Extra parameters to include in the request to the authorization server, for vendor extensions. Added to the standard OAuth parameters; they never override them. |
| `customState` | string | body | no | length 1..2048; sensitive | An opaque string of your own that is sent back to your session-binding URL unchanged. Use it to tie the response to the request you issued, so your handler can reject a response it did not initiate. |

Response (`StartOAuthSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `authorizationUrl` | string | body | length 1..8192; pattern `^https://[^\s]+$` | The URL to send the end user's browser to so they can grant consent. Present only when consent is required; absent when a token was available and is returned instead. |
| `sessionUri` | string | body | length 1..1024; pattern `^urn:ietf:params:oauth:request_uri:[a-zA-Z0-9-._~]+$` | Opaque handle to the pending consent session. Present only when interactive consent is required (absent when accessToken is returned). |
| `sessionStatus` | [SessionStatus](shapes-1.md#sessionstatus) | body |  | Status of the session (IN_PROGRESS when consent is required). |
| `accessToken` | string | body | length 1..131072; sensitive | Present only when a valid token already existed (no consent needed). |
| `expiresAt` | timestamp | body |  | Expiry of accessToken when returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/credentialbroker/service/2026-07-01/credentialbroker-2026-07-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (no section maps operations of this service) (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/credentialbroker/2026-07-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 4 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"); lists 19 action(s) for the IAM prefix `credentialbroker`, which the documentation does not list yet. The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/credentialbroker/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

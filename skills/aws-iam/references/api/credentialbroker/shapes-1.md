---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/credentialbroker/service/2026-07-01/credentialbroker-2026-07-01.json
---

# AWS IAM CredentialBroker data types (credentialbroker)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `credentialbroker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/credentialbroker/service/2026-07-01/credentialbroker-2026-07-01.json#L405-L423 (shape `AccessDeniedException`, lines 405-423 of the model file, verbatim):

```json
    "com.amazonaws.credentialbroker#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String",
          "traits": {
            "smithy.api#required": {}
          }
        },
        "reason": {
          "target": "com.amazonaws.credentialbroker#AccessDeniedReason"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The caller is not authorized to perform the request, or a resource the request depends on refused access. `reason` distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [AccessDeniedReason](shapes-1.md#accessdeniedreason) | no |  |  |

### AccessDeniedReason

- Kind: enum
- Identifies what denied the request. New values may be added over time, so treat an unrecognized value as a generic authorization failure and rely on `message` for detail.

| Value | Description |
|---|---|
| `SECRET_ACCESS_DENIED` | The service was denied access to a Secrets Manager secret you own. Check the secret's resource policy and, if it is encrypted with a customer-managed key, that key's policy. |
| `IDENTITY_CENTER_ACCESS_DENIED` | The service was denied access to the IAM Identity Center instance or application the request needed. |
| `KMS_KEY_ACCESS_DENIED` | Caller does not have permission to use the customer-managed KMS key (key policy missing required grants such as kms:Encrypt, kms:Decrypt, kms:ReEncrypt\*). |
| `IDENTITY_CENTER_GRANT_MISSING` | The required IAM Identity Center application grant is not configured. |
| `IDENTITY_CENTER_SESSION_EXPIRED` | The IAM Identity Center session has expired. Re-authenticate. |
| `EXTERNAL_IDP_INVALID_REQUEST` | The external IdP rejected the request as malformed or invalid (RFC 6749 §5.2 `invalid_request`). |
| `EXTERNAL_IDP_INVALID_CLIENT` | The external IdP failed client authentication — unknown client, bad secret, or unsupported auth method (RFC 6749 §5.2 `invalid_client`). |
| `EXTERNAL_IDP_UNAUTHORIZED_CLIENT` | The external IdP determined the authenticated client is not authorized to use this grant type (RFC 6749 §5.2 `unauthorized_client`). |
| `EXTERNAL_IDP_INVALID_GRANT` | The external IdP rejected the provided grant as invalid, expired, or revoked (RFC 6749 §5.2 `invalid_grant`). |
| `EXTERNAL_IDP_UNSUPPORTED_GRANT_TYPE` | The external IdP does not support the requested grant type (RFC 6749 §5.2 `unsupported_grant_type`). |
| `EXTERNAL_IDP_INVALID_SCOPE` | The external IdP rejected the requested scope as invalid, unknown, or exceeding what was granted (RFC 6749 §5.2 `invalid_scope`). |
| `EXTERNAL_IDP_INVALID_TARGET` | The external IdP rejected the requested resource or audience (RFC 8707 `invalid_target`). |
| `EXTERNAL_IDP_REQUEST_DENIED` | The external IdP rejected the token request for another configuration-related reason not covered by a more specific code. See logs for the upstream error detail. |
| `IDENTITY_CENTER_SESSION_ACCESS_DENIED` | The IAM Identity Center token associated with the request's session is not authorized to perform this operation. |
| `SESSION_BINDING_IDENTITY_MISMATCH` | The identity that completed the session-binding call is not the identity that started the consent flow. The same identity must do both. |
| `SUBJECT_TOKEN_MISSING` | No stored user token is available to exchange for the requested target. The end user must complete the consent flow for this provider before a token can be issued on their behalf. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. Nothing was changed. Depending on `reason`, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The identifier of the resource the request conflicted with, when the service attributes the conflict to a single resource. |
| `resourceType` | string | no |  | The type of the resource named by `resourceId`, when present. |
| `reason` | [ConflictExceptionReason](shapes-1.md#conflictexceptionreason) | yes |  |  |

### ConflictExceptionReason

- Kind: enum
- Identifies the kind of state conflict that caused the request to be rejected. New values may be added over time, so treat an unrecognized value as a generic conflict and rely on `message`.

| Value | Description |
|---|---|
| `RESOURCE_ALREADY_EXISTS` | A resource with the requested name already exists in the same scope. Choose a different name. |
| `CONCURRENT_MODIFICATION` | Another request modified the resource at the same time. Read the resource again and retry. |
| `RESOURCE_STATE_CONFLICT` | The resource's current status does not permit this operation. Wait until it reaches a settled state and retry. |
| `KEY_TRANSITION_IN_PROGRESS` | The resource's stored credentials are being re-encrypted under a different key. The operation conflicts with that transition and can be retried once it completes. |
| `SESSION_STATE_CONFLICT` | The user consent session is already bound, has expired, or is not waiting to be bound, so it cannot be bound again. Start a new consent session. |

### GrantType

- Kind: enum
- An OAuth 2.0 grant type. A credential provider declares the grant types it is allowed to use when it is created, and a token request names the grant to use for that call. Requesting a grant the provider does not allow is rejected.

| Value | Description |
|---|---|
| `CLIENT_CREDENTIALS` | The client authenticates as itself and receives a token representing the application rather than a user (RFC 6749 section 4.4). No user is involved. |
| `TOKEN_EXCHANGE` | An existing token is exchanged for a token scoped to a different audience, preserving the identity it represents (RFC 8693). Used to act on behalf of a caller downstream. |
| `JWT_AUTHORIZATION_GRANT` | A signed JWT is presented as the authorization grant (RFC 7523), so no client secret is sent on the token request. |
| `AUTHORIZATION_CODE` | The end user grants consent in a browser and the resulting authorization code is redeemed for a token (RFC 6749 section 4.1). The token represents that user. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying. If this field is absent, retry with exponential backoff. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The identifier of the resource that could not be found, echoed from the request. |
| `resourceType` | string | no |  | The type of the resource named by `resourceId`, when present. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota, so it was rejected and nothing was created or changed. Delete resources that are no longer needed, or request a quota increase in Service Quotas using `serviceCode` and `quotaCode`, then retry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The identifier of the resource whose quota was exceeded, when the quota applies to a specific resource rather than the account. |
| `resourceType` | string | no |  | The type of the resource named by `resourceId`, when present. |
| `serviceCode` | string | no |  | The Service Quotas requirement that identifies the originating service. |
| `quotaCode` | string | no |  | The Service Quotas requirement that identifies the originating quota. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- A downstream dependency the broker relies on is temporarily unavailable, notably the customer's external IdP token/discovery endpoint (upstream 5xx, `server_error`, or `temporarily_unavailable`). Retryable: the same request may succeed later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying. If this field is absent, retry with exponential backoff. |

### SessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring `retryAfterSeconds` when it is present.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying. If this field is absent, retry with exponential backoff. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use `reason` to branch in code and `message` for the human-readable detail of which field or combination of fields was at fault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  |  |

### ValidationExceptionReason

- Kind: enum
- Identifies which validation check a request failed. New values may be added over time, so treat an unrecognized value as a generic validation failure and rely on `message` for detail.

| Value | Description |
|---|---|
| `MISSING_REQUIRED_FIELD` | A required or conditionally-required field is absent. |
| `INVALID_FIELD_VALUE` | A single field's value violates a format/length/pattern rule. |
| `INVALID_SECRET_REFERENCE` | The referenced AWS Secrets Manager secret could not be found or read, the JSON key named in the reference is absent from the secret, or the secret's value is not valid JSON. |
| `FIELD_COMBINATION_INVALID` | Two fields were supplied that are mutually exclusive, or a field that requires exactly one of several alternatives received none or more than one — for example how the secret is supplied, how endpoints are discovered, or how the requester is identified for an on-behalf-of exchange. |
| `UNSUPPORTED_CONFIGURATION` | Every field is individually valid, but the service does not support this combination — for example a capability the chosen vendor does not offer, or a feature not yet available in this Region. |
| `IMMUTABLE_FIELD_CHANGE` | The update tried to change a field that is fixed once the resource is created, such as its vendor or its provider type. |
| `IDEMPOTENT_PARAMETER_MISMATCH` | The same idempotency token was reused with different request parameters. Use a new token, or resend the original request unchanged. |
| `INVALID_IDENTITY_CENTER_INSTANCE_REFERENCE` | The referenced IAM Identity Center instance does not exist or is not accessible. |
| `KMS_KEY_NOT_FOUND` | The customer-managed KMS key ARN is malformed or does not exist. |
| `KMS_KEY_DISABLED` | The customer-managed KMS key is disabled. |
| `KMS_KEY_INVALID_STATE` | The customer-managed KMS key is in an invalid state (e.g. pending deletion or pending import). |
| `KMS_KEY_INVALID_USAGE` | The customer-managed KMS key usage is not compatible (must support ENCRYPT_DECRYPT). |
| `INVALID_DISCOVERY_METADATA` | The OAuth discovery document is missing, unparseable, or lacks required fields (e.g. token_endpoint). Fix the discovery URL or the IdP's .well-known document. |
| `INVALID_IDP_RESPONSE` | The external IdP returned an HTTP 200 token response that violates RFC 6749 §5.1 — the body is unparseable or is missing the required access_token. |
| `SESSION_BINDING_URL_NOT_ALLOWED` | The supplied `sessionBindingUrl` is not one of the provider's `allowedSessionBindingUrls`. Add the URL to the provider, or use one that is already allowed. |
| `GRANT_TYPE_NOT_ALLOWED` | The provider's `allowedGrantTypes` does not include `AUTHORIZATION_CODE`, so it cannot start a user consent flow. Update the provider to allow that grant type. |
| `EXTERNAL_IDP_UNAVAILABLE` | The external identity provider that the caller configured did not return a usable response to the token or discovery request — for example its endpoint could not be reached, or it answered with something other than the expected token or metadata. This is a problem with the caller's IdP configuration or that external dependency, surfaced as a client-side validation error — it is not a failure or unavailability of this service. Verify the configured IdP endpoint is correct and responding as expected. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/credentialbroker/service/2026-07-01/credentialbroker-2026-07-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

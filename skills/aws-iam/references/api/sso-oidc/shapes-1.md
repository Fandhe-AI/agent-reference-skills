---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso-oidc/service/2019-06-10/sso-oidc-2019-06-10.json
---

# AWS SSO OIDC data types (sso-oidc)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sso-oidc`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso-oidc/service/2019-06-10/sso-oidc-2019-06-10.json#L1161-L1171 (shape `AccessDeniedExceptionReason`, lines 1161-1171 of the model file, verbatim):

```json
    "com.amazonaws.ssooidc#AccessDeniedExceptionReason": {
      "type": "enum",
      "members": {
        "KMS_ACCESS_DENIED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "KMS_AccessDeniedException"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 400)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `access_denied`. |
| `reason` | [AccessDeniedExceptionReason](shapes-1.md#accessdeniedexceptionreason) | no |  | A string that uniquely identifies a reason for the error. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

### AccessDeniedExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `KMS_AccessDeniedException` |  |

### AuthorizationPendingException

- Kind: structure (error, client, HTTP 400)
- Indicates that a request to authorize a client with an access user session token is pending.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `authorization_pending`. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

### AwsAdditionalDetails

- Kind: structure
- This structure contains Amazon Web Services-specific parameter extensions and the [identity context](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overview.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityContext` | string | no |  | The trusted context assertion is signed and encrypted by STS. It provides access to `sts:identity_context` claim in the `idToken` without JWT parsing<br>Identity context comprises information that Amazon Web Services services use to make authorization decisions when they receive requests. |

### ExpiredTokenException

- Kind: structure (error, client, HTTP 400)
- Indicates that the token issued by the service is expired and is no longer valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `expired_token`. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Indicates that an error from the service occurred while trying to process a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `server_error`. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

### InvalidClientException

- Kind: structure (error, client, HTTP 401)
- Indicates that the `clientId` or `clientSecret` in the request is invalid. For example, this can occur when a client sends an incorrect `clientId` or an expired `clientSecret`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `invalid_client`. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

### InvalidClientMetadataException

- Kind: structure (error, client, HTTP 400)
- Indicates that the client information sent in the request during registration is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `invalid_client_metadata`. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

### InvalidGrantException

- Kind: structure (error, client, HTTP 400)
- Indicates that a request contains an invalid grant. This can occur if a client makes a CreateToken request with an invalid grant type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `invalid_grant`. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

### InvalidRedirectUriException

- Kind: structure (error, client, HTTP 400)
- Indicates that one or more redirect URI in the request is not supported for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `invalid_redirect_uri`. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- Indicates that something is wrong with the input to the request. For example, a required parameter might be missing or out of range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `invalid_request`. |
| `reason` | [InvalidRequestExceptionReason](shapes-1.md#invalidrequestexceptionreason) | no |  | A string that uniquely identifies a reason for the error. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

### InvalidRequestExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `KMS_NotFoundException` |  |
| `KMS_InvalidKeyUsageException` |  |
| `KMS_InvalidStateException` |  |
| `KMS_DisabledException` |  |

### InvalidRequestRegionException

- Kind: structure (error, client, HTTP 400)
- Indicates that a token provided as input to the request was issued by and is only usable by calling IAM Identity Center endpoints in another region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `invalid_request`. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |
| `endpoint` | string | no |  | Indicates the IAM Identity Center endpoint which the requester may call with this token. |
| `region` | string | no |  | Indicates the region which the requester may call with this token. |

### InvalidScopeException

- Kind: structure (error, client, HTTP 400)
- Indicates that the scope provided in the request is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `invalid_scope`. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

### SlowDownException

- Kind: structure (error, client, HTTP 400)
- Indicates that the client is making the request too frequently and is more than the service can handle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `slow_down`. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

### UnauthorizedClientException

- Kind: structure (error, client, HTTP 400)
- Indicates that the client is not currently authorized to make the request. This can happen when a `clientId` is not issued for a public client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `unauthorized_client`. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

### UnsupportedGrantTypeException

- Kind: structure (error, client, HTTP 400)
- Indicates that the grant type in the request is not supported by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Single error code. For this exception the value will be `unsupported_grant_type`. |
| `error_description` | string | no |  | Human-readable text providing additional information, used to assist the client developer in understanding the error that occurred. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso-oidc/service/2019-06-10/sso-oidc-2019-06-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

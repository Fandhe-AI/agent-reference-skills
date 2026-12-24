---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector-scan/service/2023-08-08/inspector-scan-2023-08-08.json
---

# Inspector Scan data types (inspector-scan)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `inspector-scan`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector-scan/service/2023-08-08/inspector-scan-2023-08-08.json#L4-L19 (shape `AccessDeniedException`, lines 4-19 of the model file, verbatim):

```json
    "com.amazonaws.inspectorscan#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String",
          "traits": {
            "smithy.api#required": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You do not have sufficient access to perform this action. </p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [InternalServerExceptionReason](shapes-1.md#internalserverexceptionreason) | yes |  | The reason for the validation failure. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### InternalServerExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `FAILED_TO_GENERATE_SBOM` |  |
| `OTHER` |  |

### OutputFormat

- Kind: enum

| Value | Description |
|---|---|
| `CYCLONE_DX_1_5` |  |
| `INSPECTOR` |  |
| `INSPECTOR_ALT` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request has failed validation due to missing required fields or having invalid inputs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The reason for the validation failure. |
| `fields` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The fields that failed validation. |

### ValidationExceptionField

- Kind: structure
- The request has failed validation due to missing required fields or having invalid inputs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the validation exception. |
| `message` | string | yes |  | The validation exception message. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN_OPERATION` |  |
| `CANNOT_PARSE` |  |
| `FIELD_VALIDATION_FAILED` |  |
| `UNSUPPORTED_SBOM_TYPE` |  |
| `OTHER` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector-scan/service/2023-08-08/inspector-scan-2023-08-08.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)

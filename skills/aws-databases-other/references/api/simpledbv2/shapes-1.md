---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/simpledbv2/service/2025-09-26/simpledbv2-2025-09-26.json
---

# Amazon SimpleDB v2 data types (simpledbv2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `simpledbv2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/simpledbv2/service/2025-09-26/simpledbv2-2025-09-26.json#L10-L25 (shape `ConflictException`, lines 10-25 of the model file, verbatim):

```json
    "com.amazonaws.simpledbv2#ConflictException": {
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
        "smithy.api#documentation": "Indicates a conflict with one or more parameters of the request.",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### ConflictException

- Kind: structure (error, client, HTTP 400)
- Indicates a conflict with one or more parameters of the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ExportStatus

- Kind: enum
- The current state of the export. Current possible values include : PENDING - export request received, IN_PROGRESS - export is being processed, SUCCEEDED - export completed successfully, and FAILED - export encountered an error.

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### ExportSummary

- Kind: structure
- Summary information about an export, including its unique identifier, current status, creation time, and the domain being exported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exportArn` | string | yes | length 20..2048 | Unique ARN identifier of the export. |
| `exportStatus` | [ExportStatus](shapes-1.md#exportstatus) | yes |  | The current state of the export. Current possible values include : PENDING - export request received, IN_PROGRESS - export is being processed, SUCCEEDED - export completed successfully, and FAILED - export encountered an error. |
| `requestedAt` | timestamp | yes |  | Timestamp when the export request was received by the service |
| `domainName` | string | yes | length 1.. | The name of the domain for which the export was created. |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The specified next token is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidParameterCombinationException

- Kind: structure (error, client, HTTP 400)
- Parameters that must not be used together were used together in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- The specified parameter value is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### NoSuchDomainException

- Kind: structure (error, client, HTTP 400)
- The specified domain does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### NoSuchExportException

- Kind: structure (error, client, HTTP 400)
- Export with specified ARN does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### NumberExportsLimitExceeded

- Kind: structure (error, client, HTTP 409)
- Cannot start export as export quota limit was exceeded

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### S3SseAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `AES256` |  |
| `KMS` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/simpledbv2/service/2025-09-26/simpledbv2-2025-09-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

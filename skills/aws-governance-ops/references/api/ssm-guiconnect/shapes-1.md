---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-guiconnect/service/2021-05-01/ssm-guiconnect-2021-05-01.json
---

# AWS SSM-GUIConnect data types (ssm-guiconnect)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ssm-guiconnect`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-guiconnect/service/2021-05-01/ssm-guiconnect-2021-05-01.json#L338-L352 (shape `RecordingDestinations`, lines 338-352 of the model file, verbatim):

```json
    "com.amazonaws.ssmguiconnect#RecordingDestinations": {
      "type": "structure",
      "members": {
        "S3Buckets": {
          "target": "com.amazonaws.ssmguiconnect#S3Buckets",
          "traits": {
            "smithy.api#documentation": "<p>The S3 bucket where RDP connection recordings are stored.</p>",
            "smithy.api#required": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Determines where recordings of RDP connections are stored.</p>"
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

### ConflictException

- Kind: structure (error, client, HTTP 409)
- An error occurred due to a conflict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ConnectionRecordingPreferences

- Kind: structure
- The set of preferences used for recording RDP connections in the requesting Amazon Web Services account and Amazon Web Services Region. This includes details such as which S3 bucket recordings are stored in.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordingDestinations` | [RecordingDestinations](shapes-1.md#recordingdestinations) | yes |  | Determines where recordings of RDP connections are stored. |
| `KMSKeyArn` | string | yes | length 1..2048 | The ARN of a KMS key that is used to encrypt data while it is being processed by the service. This key must exist in the same Amazon Web Services Region as the node you start an RDP connection to. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### RecordingDestinations

- Kind: structure
- Determines where recordings of RDP connections are stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Buckets` | list<[S3Bucket](shapes-1.md#s3bucket)> | yes | length 1..1 | The S3 bucket where RDP connection recordings are stored. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### S3Bucket

- Kind: structure
- The S3 bucket where RDP connection recordings are stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketOwner` | string | yes | pattern `^[0-9]{12}$` | The Amazon Web Services account number that owns the S3 bucket. |
| `BucketName` | string | yes | pattern `(?=^.{3,63}$)(?!^(\d+\.)+\d+$)(^(([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])\.)*([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])$)` | The name of the S3 bucket where RDP connection recordings are stored. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Your request exceeds a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an AWS service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-guiconnect/service/2021-05-01/ssm-guiconnect-2021-05-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ebs/service/2019-11-02/ebs-2019-11-02.json
---

# Amazon Elastic Block Store data types (ebs)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ebs`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ebs/service/2019-11-02/ebs-2019-11-02.json#L2199-L2209 (shape `ServiceQuotaExceededExceptionReason`, lines 2199-2209 of the model file, verbatim):

```json
    "com.amazonaws.ebs#ServiceQuotaExceededExceptionReason": {
      "type": "enum",
      "members": {
        "DEPENDENCY_SERVICE_QUOTA_EXCEEDED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "DEPENDENCY_SERVICE_QUOTA_EXCEEDED"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..256 |  |
| `Reason` | [AccessDeniedExceptionReason](shapes-1.md#accessdeniedexceptionreason) | yes |  | The reason for the exception. |

### AccessDeniedExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `UNAUTHORIZED_ACCOUNT` |  |
| `DEPENDENCY_ACCESS_DENIED` |  |

### Block

- Kind: structure
- A block of data in an Amazon Elastic Block Store snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockIndex` | integer | no | range 0.. | The block index. |
| `BlockToken` | string | no | length 0..256; pattern `^[A-Za-z0-9+/=]+$` | The block token for the block index. |

### ChangedBlock

- Kind: structure
- A block of data in an Amazon Elastic Block Store snapshot that is different from another snapshot of the same volume/snapshot lineage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockIndex` | integer | no | range 0.. | The block index. |
| `FirstBlockToken` | string | no | length 0..256; pattern `^[A-Za-z0-9+/=]+$` | The block token for the block index of the `FirstSnapshotId` specified in the `ListChangedBlocks` operation. This value is absent if the first snapshot does not have the changed block that is on the second snapshot. |
| `SecondBlockToken` | string | no | length 0..256; pattern `^[A-Za-z0-9+/=]+$` | The block token for the block index of the `SecondSnapshotId` specified in the `ListChangedBlocks` operation. |

### ChecksumAggregationMethod

- Kind: enum

| Value | Description |
|---|---|
| `LINEAR` |  |

### ChecksumAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `SHA256` |  |

### ConcurrentLimitExceededException

- Kind: structure (error, client, HTTP 400)
- You have reached the limit for concurrent API requests. For more information, see [Optimizing performance of the EBS direct APIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-accessing-snapshot.html#ebsapi-performance) in the Amazon Elastic Compute Cloud User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..256 |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request uses the same client token as a previous, but non-identical request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..256 |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal error has occurred. For more information see [Error retries](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/error-retries.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..256 |  |

### RequestThrottledException

- Kind: structure (error, client, HTTP 400)
- The number of API requests has exceeded the maximum allowed API request throttling limit for the snapshot. For more information see [Error retries](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/error-retries.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..256 |  |
| `Reason` | [RequestThrottledExceptionReason](shapes-1.md#requestthrottledexceptionreason) | no |  | The reason for the exception. |

### RequestThrottledExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_THROTTLED` |  |
| `DEPENDENCY_REQUEST_THROTTLED` |  |
| `RESOURCE_LEVEL_THROTTLE` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..256 |  |
| `Reason` | [ResourceNotFoundExceptionReason](shapes-1.md#resourcenotfoundexceptionreason) | no |  | The reason for the exception. |

### ResourceNotFoundExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `SNAPSHOT_NOT_FOUND` |  |
| `GRANT_NOT_FOUND` |  |
| `DEPENDENCY_RESOURCE_NOT_FOUND` |  |
| `IMAGE_NOT_FOUND` |  |

### SSEType

- Kind: enum

| Value | Description |
|---|---|
| `sse-ebs` |  |
| `sse-kms` |  |
| `none` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Your current service quotas do not allow you to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..256 |  |
| `Reason` | [ServiceQuotaExceededExceptionReason](shapes-1.md#servicequotaexceededexceptionreason) | no |  | The reason for the exception. |

### ServiceQuotaExceededExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `DEPENDENCY_SERVICE_QUOTA_EXCEEDED` |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `completed` |  |
| `pending` |  |
| `error` |  |

### Tag

- Kind: structure
- Describes a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 0..127; pattern `^[\S\s]+$` | The key of the tag. |
| `Value` | string | no | length 0..255; pattern `^[\S\s]*$` | The value of the tag. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints of the EBS direct APIs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..256 |  |
| `Reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason for the validation exception. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_CUSTOMER_KEY` |  |
| `INVALID_PAGE_TOKEN` |  |
| `INVALID_BLOCK_TOKEN` |  |
| `INVALID_GRANT_TOKEN` |  |
| `INVALID_SNAPSHOT_ID` |  |
| `UNRELATED_SNAPSHOTS` |  |
| `INVALID_BLOCK` |  |
| `INVALID_CONTENT_ENCODING` |  |
| `INVALID_TAG` |  |
| `INVALID_DEPENDENCY_REQUEST` |  |
| `INVALID_PARAMETER_VALUE` |  |
| `INVALID_VOLUME_SIZE` |  |
| `CONFLICTING_BLOCK_UPDATE` |  |
| `INVALID_IMAGE_ID` |  |
| `WRITE_REQUEST_TIMEOUT` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ebs/service/2019-11-02/ebs-2019-11-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

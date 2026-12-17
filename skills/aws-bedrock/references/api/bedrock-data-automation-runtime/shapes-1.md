---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-data-automation-runtime/service/2024-06-13/bedrock-data-automation-runtime-2024-06-13.json
---

# Runtime for Amazon Bedrock Data Automation data types (bedrock-data-automation-runtime)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-data-automation-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-data-automation-runtime/service/2024-06-13/bedrock-data-automation-runtime-2024-06-13.json#L4-L16 (shape `AccessDeniedException`, lines 4-16 of the model file, verbatim):

```json
    "com.amazonaws.bedrockdataautomationruntime#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.bedrockdataautomationruntime#NonBlankString"
        }
      },
      "traits": {
        "smithy.api#documentation": "This exception will be thrown when customer does not have access to API.",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- This exception will be thrown when customer does not have access to API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### AssetProcessingConfiguration

- Kind: structure
- Config containing asset processing related knobs for all modalities

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `video` | [VideoAssetProcessingConfiguration](shapes-1.md#videoassetprocessingconfiguration) | no |  | Video asset processing configuration |

### AutomationJobStatus

- Kind: enum
- List of status supported by automation jobs

| Value | Description |
|---|---|
| `Created` |  |
| `InProgress` |  |
| `Success` |  |
| `ServiceError` |  |
| `ClientError` |  |

### Blueprint

- Kind: structure
- Structure for single blueprint entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blueprintArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(bedrock-data-insights-public-[a-zA-Z0-9-_]{1,30}\|bedrock-data-automation-public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | Arn of blueprint. |
| `version` | string | no | length 1..128; pattern `^[0-9]*$` | Version of blueprint. |
| `stage` | [BlueprintStage](shapes-1.md#blueprintstage) | no |  | Stage of blueprint. |

### BlueprintStage

- Kind: enum
- Blueprint stage enum.

| Value | Description |
|---|---|
| `DEVELOPMENT` |  |
| `LIVE` |  |

### CustomOutputStatus

- Kind: enum
- Custom output status enum

| Value | Description |
|---|---|
| `MATCH` |  |
| `NO_MATCH` |  |

### DataAutomationConfiguration

- Kind: structure
- Data automation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataAutomationProjectArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-project/[a-zA-Z0-9-_]+$` | Data automation project arn. |
| `stage` | [DataAutomationStage](shapes-1.md#dataautomationstage) | no |  | Data automation stage. |

### DataAutomationStage

- Kind: enum
- Data automation stage.

| Value | Description |
|---|---|
| `LIVE` |  |
| `DEVELOPMENT` |  |

### EncryptionConfiguration

- Kind: structure
- Encryption configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyId` | string | yes | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]+$` | Customer KMS key used for encryption |
| `kmsEncryptionContext` | map<string, string> | no | length 1..10 | KMS encryption context. |

### EventBridgeConfiguration

- Kind: structure
- Event bridge configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventBridgeEnabled` | boolean | yes |  | Event bridge flag. |

### InputConfiguration

- Kind: structure
- Input configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1024; pattern `` ^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/[^\x00-\x1F\x7F\{^}%`\]">\[~<#\|]*)?$ `` | S3 uri. |
| `assetProcessingConfiguration` | [AssetProcessingConfiguration](shapes-1.md#assetprocessingconfiguration) | no |  | Asset processing configuration |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- This exception is for any internal un-expected service errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### NotificationConfiguration

- Kind: structure
- Notification configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventBridgeConfiguration` | [EventBridgeConfiguration](shapes-1.md#eventbridgeconfiguration) | yes |  | Event bridge configuration. |

### OutputConfiguration

- Kind: structure
- Output configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1024; pattern `` ^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/[^\x00-\x1F\x7F\{^}%`\]">\[~<#\|]*)?$ `` | S3 uri. |

### OutputSegment

- Kind: structure
- Results for an output segment

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customOutputStatus` | [CustomOutputStatus](shapes-1.md#customoutputstatus) | no |  | Status of blueprint match |
| `customOutput` | string | no |  | Custom output response |
| `standardOutput` | string | no |  | Standard output response |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- This exception will be thrown when resource provided from customer not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### SemanticModality

- Kind: enum
- Semantic modality enum

| Value | Description |
|---|---|
| `DOCUMENT` |  |
| `IMAGE` |  |
| `AUDIO` |  |
| `VIDEO` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- This exception will be thrown when service quota is exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- This exception will be thrown when service is temporarily unavailable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### SyncInputConfiguration

- Kind: structure
- Input configuration for synchronous API

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no |  | Input data as bytes |
| `s3Uri` | string | no | length 1..1024; pattern `` ^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/[^\x00-\x1F\x7F\{^}%`\]">\[~<#\|]*)?$ `` | S3 URI of the input data |

### Tag

- Kind: structure
- Key value pair of a tag

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^(?!aws:)[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` |  |
| `value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- This exception will be thrown when customer reached API TPS limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### TimestampSegment

- Kind: structure
- Timestamp segment

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTimeMillis` | long | yes | range 0.. | Start timestamp in milliseconds |
| `endTimeMillis` | long | yes | range 300000.. | End timestamp in milliseconds |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- This exception will be thrown when customer provided invalid parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### VideoAssetProcessingConfiguration

- Kind: structure
- Video asset processing configuration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `segmentConfiguration` | [VideoSegmentConfiguration](shapes-1.md#videosegmentconfiguration) | no |  | Delimits the segment of the input that will be processed |

### VideoSegmentConfiguration

- Kind: union
- Delimits the segment of the input that will be processed

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timestampSegment` | [TimestampSegment](shapes-1.md#timestampsegment) | no |  | Timestamp segment |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-data-automation-runtime/service/2024-06-13/bedrock-data-automation-runtime-2024-06-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

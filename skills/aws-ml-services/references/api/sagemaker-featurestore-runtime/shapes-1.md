---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-featurestore-runtime/service/2020-07-01/sagemaker-featurestore-runtime-2020-07-01.json
---

# Amazon SageMaker Feature Store Runtime data types (sagemaker-featurestore-runtime)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker-featurestore-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-featurestore-runtime/service/2020-07-01/sagemaker-featurestore-runtime-2020-07-01.json#L32-L44 (shape `AccessForbidden`, lines 32-44 of the model file, verbatim):

```json
    "com.amazonaws.sagemakerfeaturestoreruntime#AccessForbidden": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.sagemakerfeaturestoreruntime#Message"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You do not have permission to perform an action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessForbidden

- Kind: structure (error, client, HTTP 403)
- You do not have permission to perform an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### BatchGetRecordError

- Kind: structure
- The error that has occurred when attempting to retrieve a batch of Records.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupName` | string | yes | length 0..358400; pattern `.*` | The name of the feature group that the record belongs to. |
| `RecordIdentifierValueAsString` | string | yes | length 0..358400; pattern `.*` | The value for the `RecordIdentifier` in string format of a Record from a `FeatureGroup` that is causing an error when attempting to be retrieved. |
| `ErrorCode` | string | yes | length 0..358400; pattern `.*` | The error code of an error that has occurred when attempting to retrieve a batch of Records. For more information on errors, see [Errors](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_feature_store_GetRecord.html#API_feature_store_GetRecord_Errors). |
| `ErrorMessage` | string | yes | length 0..2048 | The error message of an error that has occurred when attempting to retrieve a record in the batch. |

### BatchGetRecordIdentifier

- Kind: structure
- The identifier that identifies the batch of Records you are retrieving in a batch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupName` | string | yes | length 1..150; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/)?([a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63})$` | The name or Amazon Resource Name (ARN) of the `FeatureGroup` containing the records you are retrieving in a batch. |
| `RecordIdentifiersValueAsString` | list<string> | yes | length 1..100 | The value for a list of record identifiers in string format. |
| `FeatureNames` | list<string> | no | length 1.. | List of names of Features to be retrieved. If not specified, the latest value for all the Features are returned. |

### BatchGetRecordResultDetail

- Kind: structure
- The output of records that have been retrieved in a batch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupName` | string | yes | length 0..358400; pattern `.*` | The `FeatureGroupName` containing Records you retrieved in a batch. |
| `RecordIdentifierValueAsString` | string | yes | length 0..358400; pattern `.*` | The value of the record identifier in string format. |
| `Record` | list<[FeatureValue](shapes-1.md#featurevalue)> | yes | length 1.. | The `Record` retrieved. |
| `ExpiresAt` | string | no |  | The `ExpiresAt` ISO string of the requested record. |

### BatchWriteRecordEntry

- Kind: structure
- An entry to write as part of a `BatchWriteRecord` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupName` | string | yes | length 1..150; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/)?([a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63})$` | The name or Amazon Resource Name (ARN) of the `FeatureGroup` to write the record to. |
| `Record` | list<[FeatureValue](shapes-1.md#featurevalue)> | yes | length 1.. | List of FeatureValues to be inserted. This will be a full over-write. |
| `TargetStores` | list<[TargetStore](shapes-1.md#targetstore)> | no | length 1..2 | A list of stores to which you're adding the record. By default, Feature Store adds the record to all of the stores that you're using for the `FeatureGroup`. |
| `TtlDuration` | [TtlDuration](shapes-1.md#ttlduration) | no |  | Time to live duration for this entry, where the record is hard deleted after the expiration time is reached; `ExpiresAt` = `EventTime` + `TtlDuration`. This overrides the request level `TtlDuration`. |

### BatchWriteRecordError

- Kind: structure
- The error that has occurred when attempting to write a record in a batch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Entry` | [BatchWriteRecordEntry](shapes-1.md#batchwriterecordentry) | yes |  | The entry that failed to be written. |
| `ErrorCode` | string | yes | length 0..358400; pattern `.*` | The error code for the failed record write. |
| `ErrorMessage` | string | yes | length 0..2048 | The error message for the failed record write. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The service rejected the update because the provided `EventTime` is older than the record's current `EventTime`. To persist the update, retrieve the record's latest `EventTime` and resubmit the request with an `EventTime` that is equal to or newer than the current value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### DeletionMode

- Kind: enum

| Value | Description |
|---|---|
| `SoftDelete` |  |
| `HardDelete` |  |

### ExpirationTimeResponse

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### FeatureValue

- Kind: structure
- The value associated with a feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63}$` | The name of a feature that a feature value corresponds to. |
| `ValueAsString` | string | no | length 0..358400; pattern `.*` | The value in string format associated with a feature. Used when your `CollectionType` is `None`. Note that features types can be `String`, `Integral`, or `Fractional`. This value represents all three types as a string. |
| `ValueAsStringList` | list<string> | no | length 0..358400 | The list of values in string format associated with a feature. Used when your `CollectionType` is a `List`, `Set`, or `Vector`. Note that features types can be `String`, `Integral`, or `Fractional`. These values represents all three types as a string. |

### InternalFailure

- Kind: structure (error, server, HTTP 500)
- An internal failure occurred. Try your request again. If the problem persists, contact Amazon Web Services customer support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### ResourceNotFound

- Kind: structure (error, client, HTTP 404)
- A resource that is required to perform an action was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### ServiceUnavailable

- Kind: structure (error, server, HTTP 503)
- The service is currently unavailable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### TargetStore

- Kind: enum

| Value | Description |
|---|---|
| `OnlineStore` |  |
| `OfflineStore` |  |

### TtlDuration

- Kind: structure
- Time to live duration, where the record is hard deleted after the expiration time is reached; `ExpiresAt` = `EventTime` + `TtlDuration`. For information on HardDelete, see the [DeleteRecord](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_feature_store_DeleteRecord.html) API in the Amazon SageMaker API Reference guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Unit` | [TtlDurationUnit](shapes-1.md#ttldurationunit) | yes |  | `TtlDuration` time unit. |
| `Value` | integer | yes | range 1.. | `TtlDuration` time value. |

### TtlDurationUnit

- Kind: enum

| Value | Description |
|---|---|
| `Seconds` |  |
| `Minutes` |  |
| `Hours` |  |
| `Days` |  |
| `Weeks` |  |

### ValidationError

- Kind: structure (error, client, HTTP 400)
- There was an error validating your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-featurestore-runtime/service/2020-07-01/sagemaker-featurestore-runtime-2020-07-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

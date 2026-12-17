---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-sync/service/2014-06-30/cognito-sync-2014-06-30.json
---

# Amazon Cognito Sync data types (cognito-sync)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cognito-sync`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-sync/service/2014-06-30/cognito-sync-2014-06-30.json#L2473-L2489 (shape `Operation`, lines 2473-2489 of the model file, verbatim):

```json
    "com.amazonaws.cognitosync#Operation": {
      "type": "enum",
      "members": {
        "replace": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "replace"
          }
        },
        "remove": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "remove"
          }
        }
      }
    },
```

## Options / Props

### AlreadyStreamedException

- Kind: structure (error, client, HTTP 400)
- An exception thrown when a bulk publish operation is requested less than 24 hours after a previous bulk publish operation completed successfully.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The message associated with the AlreadyStreamedException exception. |

### BulkPublishStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_STARTED` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `SUCCEEDED` |  |

### CognitoStreams

- Kind: structure
- Configuration options for configure Cognito streams.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamName` | string | no | length 1..128 | The name of the Cognito stream to receive updates. This stream must be in the developers account and in the same region as the identity pool. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws:iam::\d+:role/` | The ARN of the role Amazon Cognito can assume in order to publish to the stream. This role must grant access to Amazon Cognito (cognito-sync) to invoke PutRecord on your Cognito stream. |
| `StreamingStatus` | [StreamingStatus](shapes-1.md#streamingstatus) | no |  | Status of the Cognito streams. Valid values are:<br>ENABLED - Streaming of updates to identity pool is enabled.<br>DISABLED - Streaming of updates to identity pool is disabled. Bulk publish will also fail if StreamingStatus is DISABLED. |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 400)
- Thrown if there are parallel requests to modify a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The message returned by a ConcurrentModicationException. |

### Dataset

- Kind: structure
- A collection of data for an identity pool. An identity pool can have multiple datasets. A dataset is per identity and can be general or associated with a particular entity in an application (like a saved game). Datasets are automatically created if they don't exist. Data is synced by dataset, and a dataset can hold up to 1MB of key-value pairs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityId` | string | no | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `DatasetName` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.:-]+$` | A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '\_' (underscore), '-' (dash), and '.' (dot). |
| `CreationDate` | timestamp | no |  | Date on which the dataset was created. |
| `LastModifiedDate` | timestamp | no |  | Date when the dataset was last modified. |
| `LastModifiedBy` | string | no |  | The device that made the last change to this dataset. |
| `DataStorage` | long | no |  | Total size in bytes of the records in this dataset. |
| `NumRecords` | long | no |  | Number of records in this dataset. |

### DuplicateRequestException

- Kind: structure (error, client, HTTP 400)
- An exception thrown when there is an IN_PROGRESS bulk publish operation for the given identity pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The message associated with the DuplicateRequestException exception. |

### IdentityPoolUsage

- Kind: structure
- Usage information for the identity pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | no | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `SyncSessionsCount` | long | no |  | Number of sync sessions for the identity pool. |
| `DataStorage` | long | no |  | Data storage information for the identity pool. |
| `LastModifiedDate` | timestamp | no |  | Date on which the identity pool was last modified. |

### IdentityUsage

- Kind: structure
- Usage information for the identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityId` | string | no | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `IdentityPoolId` | string | no | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `LastModifiedDate` | timestamp | no |  | Date on which the identity was last modified. |
| `DatasetCount` | integer | no | model default `0` | Number of datasets for the identity. |
| `DataStorage` | long | no |  | Total data storage for this identity. |

### InternalErrorException

- Kind: structure (error, server, HTTP 500)
- Indicates an internal service error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Message returned by InternalErrorException. |

### InvalidConfigurationException

- Kind: structure (error, client, HTTP 400)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Message returned by InvalidConfigurationException. |

### InvalidLambdaFunctionOutputException

- Kind: structure (error, client, HTTP 400)
- The AWS Lambda function returned invalid output or an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message returned when an InvalidLambdaFunctionOutputException occurs |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- Thrown when a request parameter does not comply with the associated constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Message returned by InvalidParameterException. |

### LambdaThrottledException

- Kind: structure (error, client, HTTP 429)
- AWS Lambda throttled your account, please contact AWS Support

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message returned when an LambdaThrottledException is thrown |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- Thrown when the limit on the number of objects or operations has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Message returned by LimitExceededException. |

### NotAuthorizedException

- Kind: structure (error, client, HTTP 403)
- Thrown when a user is not authorized to access the requested resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The message returned by a NotAuthorizedException. |

### Operation

- Kind: enum

| Value | Description |
|---|---|
| `replace` |  |
| `remove` |  |

### Platform

- Kind: enum

| Value | Description |
|---|---|
| `APNS` |  |
| `APNS_SANDBOX` |  |
| `GCM` |  |
| `ADM` |  |

### PushSync

- Kind: structure
- Configuration options to be applied to the identity pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArns` | list<string> | no |  | List of SNS platform application ARNs that could be used by clients. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws:iam::\d+:role/` | A role configured to allow Cognito to call SNS on behalf of the developer. |

### Record

- Kind: structure
- The basic data structure of a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..1024 | The key for the record. |
| `Value` | string | no | length 0..1048575 | The value for the record. |
| `SyncCount` | long | no |  | The server sync count for this record. |
| `LastModifiedDate` | timestamp | no |  | The date on which the record was last modified. |
| `LastModifiedBy` | string | no |  | The user/device that made the last change to this record. |
| `DeviceLastModifiedDate` | timestamp | no |  | The last modified date of the client device. |

### RecordPatch

- Kind: structure
- An update operation for a record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Op` | [Operation](shapes-1.md#operation) | yes |  | An operation, either replace or remove. |
| `Key` | string | yes | length 1..1024 | The key associated with the record patch. |
| `Value` | string | no | length 0..1048575 | The value associated with the record patch. |
| `SyncCount` | long | yes |  | Last known server sync count for this record. Set to 0 if unknown. |
| `DeviceLastModifiedDate` | timestamp | no |  | The last modified date of the client device. |

### ResourceConflictException

- Kind: structure (error, client, HTTP 409)
- Thrown if an update can't be applied because the resource was changed by another call and this would result in a conflict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The message returned by a ResourceConflictException. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Thrown if the resource doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Message returned by a ResourceNotFoundException. |

### StreamingStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- Thrown if the request is throttled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Message returned by a TooManyRequestsException. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-sync/service/2014-06-30/cognito-sync-2014-06-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

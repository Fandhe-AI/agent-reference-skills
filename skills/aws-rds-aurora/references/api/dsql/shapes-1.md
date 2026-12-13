---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dsql/service/2018-05-10/dsql-2018-05-10.json
---

# Amazon Aurora DSQL data types (dsql)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `dsql`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dsql/service/2018-05-10/dsql-2018-05-10.json#L2626-L2639 (shape `StreamFormat`, lines 2626-2639 of the model file, verbatim):

```json
    "com.amazonaws.dsql#StreamFormat": {
      "type": "enum",
      "members": {
        "JSON": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "JSON"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Stream record format.</p> <dl> <dt>JSON</dt> <dd> <p>Stream records are formatted as JSON.</p> </dd> </dl>"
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

### ClusterStatus

- Kind: enum
- The current status of a cluster.

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `IDLE` |  |
| `INACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `DELETED` |  |
| `FAILED` |  |
| `PENDING_SETUP` |  |
| `PENDING_DELETE` |  |

### ClusterSummary

- Kind: structure
- A summary of the properties of a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | pattern `^[a-z0-9]{26}$` | The ID of the cluster. |
| `arn` | string | yes | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}$` | The ARN of the cluster. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The submitted action has conflicts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | Resource Id |
| `resourceType` | string | no |  | Resource Type |

### EncryptionDetails

- Kind: structure
- Configuration details about encryption for the cluster including the KMS key ARN, encryption type, and encryption status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | yes |  | The type of encryption that protects the data on your cluster. |
| `kmsKeyArn` | string | no |  | The ARN of the KMS key that encrypts data in the cluster. |
| `encryptionStatus` | [EncryptionStatus](shapes-1.md#encryptionstatus) | yes |  | The status of encryption for the cluster. |

### EncryptionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `UPDATING` |  |
| `KMS_KEY_INACCESSIBLE` |  |
| `ENABLING` |  |

### EncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_OWNED_KMS_KEY` |  |
| `CUSTOMER_MANAGED_KMS_KEY` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | Retry after seconds. |

### KinesisTargetDefinition

- Kind: structure
- Kinesis stream target configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `streamArn` | string | yes | length 1..2048; pattern `^arn:aws[a-zA-Z-]*:kinesis:[a-z0-9-]*:[0-9]{12}:stream/[a-zA-Z0-9+=,.@_/\-]+$` | The ARN of the Kinesis stream. |
| `roleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role(/[a-zA-Z0-9+=,.@_-]+)+$` | The ARN of the IAM role that grants permission to write to the Kinesis stream. This can be a standard role (`arn:aws:iam::account-id:role/role-name`) or a role with a path prefix (`arn:aws:iam::account-id:role/service-role/role-name`), such as roles auto-created by the console. |

### MetricGroup

- Kind: enum
- The name of an advanced monitoring metric group. Advanced monitoring collects detailed, query-level database metrics to help you analyze and resolve performance issues. You choose which metric groups to collect for each cluster.<br>The following metric groups are available:<br>STATEMENT_STATISTICS<br>Shows which SQL statements run most often or take the most time. Collects execution count, execution time, and rows for each statement.

| Value | Description |
|---|---|
| `STATEMENT_STATISTICS` | Shows which SQL statements run most often or take the most time. Collects execution count, execution time, and rows for each statement. |

### MetricGroupRequest

- Kind: structure
- A metric group to enable for advanced monitoring.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricGroup` | [MetricGroup](shapes-1.md#metricgroup) | yes |  | The name of the metric group to enable. |

### MetricGroupResponse

- Kind: structure
- A metric group that you enabled for advanced monitoring on a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricGroup` | [MetricGroup](shapes-1.md#metricgroup) | yes |  | The name of the metric group that you enabled. |

### MultiRegionProperties

- Kind: structure
- Defines the structure for multi-Region cluster configurations, containing the witness region and linked cluster settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `witnessRegion` | string | no | length ..50 | The Region that serves as the witness region for a multi-Region cluster. The witness Region helps maintain cluster consistency and quorum. |
| `clusters` | list<string> | no |  | The set of peered clusters that form the multi-Region cluster configuration. Each peered cluster represents a database instance in a different Region. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The resource ID could not be found. |
| `resourceType` | string | yes |  | The resource type could not be found. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The service limit was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The service exception for exceeding a quota. |
| `resourceId` | string | yes |  | The resource ID exceeds a quota. |
| `resourceType` | string | yes |  | The resource type exceeds a quota. |
| `serviceCode` | string | yes |  | The request exceeds a service quota. |
| `quotaCode` | string | yes |  | The service exceeds a quota. |

### StatusReason

- Kind: structure
- Stream status reason with error and timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [StreamFailureErrorCode](shapes-1.md#streamfailureerrorcode) | yes |  | The error code for the stream failure. |
| `updatedAt` | timestamp | yes |  | The timestamp when the status was updated. |

### StreamFailureErrorCode

- Kind: enum
- Error codes for stream failures.<br>KINESIS_THROUGHPUT_EXCEEDED<br>The Kinesis stream throughput limit was exceeded.<br>KINESIS_STREAM_NOT_FOUND<br>The specified Kinesis stream was not found.<br>ROLE_ACCESS_DENIED<br>Access was denied for the specified IAM role.<br>KINESIS_ACCESS_DENIED<br>Access to the Kinesis stream was denied.<br>KINESIS_KMS_ACCESS_DENIED<br>Access to the KMS key for the Kinesis stream was denied.<br>KINESIS_OVERSIZE_RECORD<br>A record exceeded the Kinesis stream size limit.<br>CLUSTER_CMK_INACCESSIBLE<br>The cluster's customer-managed key is inaccessible.<br>INTERNAL_ERROR<br>An internal error occurred.

| Value | Description |
|---|---|
| `KINESIS_THROUGHPUT_EXCEEDED` |  |
| `KINESIS_STREAM_NOT_FOUND` |  |
| `ROLE_ACCESS_DENIED` |  |
| `KINESIS_ACCESS_DENIED` |  |
| `KINESIS_KMS_ACCESS_DENIED` |  |
| `KINESIS_OVERSIZE_RECORD` |  |
| `CLUSTER_CMK_INACCESSIBLE` |  |
| `INTERNAL_ERROR` |  |

### StreamFormat

- Kind: enum
- Stream record format.<br>JSON<br>Stream records are formatted as JSON.

| Value | Description |
|---|---|
| `JSON` |  |

### StreamOrdering

- Kind: enum
- Stream ordering mode.<br>UNORDERED<br>Changes are streamed without ordering guarantees.

| Value | Description |
|---|---|
| `UNORDERED` |  |

### StreamStatus

- Kind: enum
- The current status of a stream.<br>CREATING<br>The stream is being created.<br>ACTIVE<br>The stream is active and processing changes.<br>DELETING<br>The stream is being deleted.<br>DELETED<br>The stream has been deleted.<br>FAILED<br>The stream has failed.<br>IMPAIRED<br>The stream is impaired and may not be processing changes correctly.

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `DELETED` |  |
| `FAILED` |  |
| `IMPAIRED` |  |

### StreamSummary

- Kind: structure
- Summary information about a stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^[a-z0-9]{26}$` | The ID of the cluster. |
| `streamIdentifier` | string | yes | pattern `^[a-z0-9]{26}$` | The ID of the stream. |
| `arn` | string | yes | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}/stream/[a-z0-9]{26}$` | The ARN of the stream. |
| `creationTime` | timestamp | yes |  | The timestamp when the stream was created. |
| `status` | [StreamStatus](shapes-1.md#streamstatus) | yes |  | The current status of the stream. |

### TargetDefinition

- Kind: union
- Target definition for stream destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kinesis` | [KinesisTargetDefinition](shapes-1.md#kinesistargetdefinition) | no |  | Kinesis stream target configuration. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The message that the request was denied due to request throttling. |
| `serviceCode` | string | no |  | The request exceeds a service quota. |
| `quotaCode` | string | no |  | The request exceeds a request rate quota. |
| `retryAfterSeconds` | integer | no |  | The request exceeds a request rate quota. Retry after seconds. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input failed to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The reason for the validation exception. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | A list of fields that didn't validate. |

### ValidationExceptionField

- Kind: structure
- Stores information about a field passed inside a request that resulted in an validation error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the field. |
| `message` | string | yes |  | A message describing why this field failed validation. |

### ValidationExceptionReason

- Kind: enum
- The reason for the validation exception.

| Value | Description |
|---|---|
| `unknownOperation` |  |
| `cannotParse` |  |
| `fieldValidationFailed` |  |
| `deletionProtectionEnabled` |  |
| `other` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dsql/service/2018-05-10/dsql-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

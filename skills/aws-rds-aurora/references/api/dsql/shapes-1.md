---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/dsql/service/2018-05-10/dsql-2018-05-10.json
---

# Amazon Aurora DSQL data types (dsql)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `dsql`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/dsql/service/2018-05-10/dsql-2018-05-10.json#L164-L177 (shape `ClusterSource`, lines 164-177 of the model file, verbatim):

```json
    "com.amazonaws.dsql#ClusterSource": {
      "type": "union",
      "members": {
        "pointInTime": {
          "target": "com.amazonaws.dsql#PointInTimeSource",
          "traits": {
            "smithy.api#documentation": "<p>Creates the cluster from a source cluster's data at a point in time.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Specifies where a new cluster's data comes from. To create a cluster from a source cluster's data at a point in time, specify <code>pointInTime</code>. If you don't specify a source, the cluster is created empty.</p>"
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

### ClusterSource

- Kind: union
- Specifies where a new cluster's data comes from. To create a cluster from a source cluster's data at a point in time, specify `pointInTime`. If you don't specify a source, the cluster is created empty.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pointInTime` | [PointInTimeSource](shapes-1.md#pointintimesource) | no |  | Creates the cluster from a source cluster's data at a point in time. |

### ClusterSourceDetails

- Kind: union
- Contains information about the source that you created a cluster from, including the source cluster's ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pointInTime` | [PointInTimeSourceDetails](shapes-1.md#pointintimesourcedetails) | no |  | The source cluster that the cluster was created from. |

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

### ClusterStatusReason

- Kind: structure
- Contains the reason that a cluster is in its current status. GetCluster returns it when the status is `FAILED`, for example when a cluster that you create from a source can't be restored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | [ClusterStatusReasonCode](shapes-1.md#clusterstatusreasoncode) | yes |  | The reason code. For what each code means, see [Troubleshooting point-in-time restore failures](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/point-in-time-recovery.html#pitr-restore-failures) in the Aurora DSQL User Guide. |

### ClusterStatusReasonCode

- Kind: enum
- The reason that a cluster is in its current status. New codes might be added. The following codes are available:<br>SOURCE_CMK_INACCESSIBLE<br>Aurora DSQL can't access the AWS Key Management Service (AWS KMS) key that encrypts the source cluster.<br>CLUSTER_CMK_INACCESSIBLE<br>Aurora DSQL can't access the AWS KMS key that you specified for the new cluster.<br>REMOTE_CLUSTER_SOURCE_CMK_INACCESSIBLE<br>In a multi-Region cluster, Aurora DSQL can't access the AWS KMS key that encrypts a peer cluster's source cluster.<br>REMOTE_CLUSTER_CMK_INACCESSIBLE<br>In a multi-Region cluster, Aurora DSQL can't access the AWS KMS key that encrypts a peer cluster.<br>SOURCE_TIME_OUT_OF_RANGE<br>The point in time is outside the source cluster's recovery window.<br>REMOTE_CLUSTER_SOURCE_TIME_OUT_OF_RANGE<br>In a multi-Region cluster, the point in time is outside the recovery window of a peer cluster's source cluster.<br>REMOTE_SOURCE_CLUSTER_ID_MISMATCH<br>In a multi-Region cluster, the peer clusters were created from source clusters that aren't peers of each other.<br>REMOTE_SOURCE_TIME_MISMATCH<br>In a multi-Region cluster, the peer clusters were created from different points in time.<br>REMOTE_SOURCE_PRESENCE_MISMATCH<br>In a multi-Region cluster, some peer clusters were created from a source and others weren't.<br>INTERNAL_ERROR<br>An internal error occurred.

| Value | Description |
|---|---|
| `SOURCE_CMK_INACCESSIBLE` | Aurora DSQL can't access the AWS KMS key that encrypts the source cluster. |
| `CLUSTER_CMK_INACCESSIBLE` | Aurora DSQL can't access the AWS KMS key that you specified for the new cluster. |
| `REMOTE_CLUSTER_SOURCE_CMK_INACCESSIBLE` | In a multi-Region cluster, Aurora DSQL can't access the AWS KMS key that encrypts a peer cluster's source cluster. |
| `REMOTE_CLUSTER_CMK_INACCESSIBLE` | In a multi-Region cluster, Aurora DSQL can't access the AWS KMS key that encrypts a peer cluster. |
| `SOURCE_TIME_OUT_OF_RANGE` | The point in time is outside the source cluster's recovery window. |
| `REMOTE_CLUSTER_SOURCE_TIME_OUT_OF_RANGE` | In a multi-Region cluster, the point in time is outside the recovery window of a peer cluster's source cluster. |
| `REMOTE_SOURCE_CLUSTER_ID_MISMATCH` | In a multi-Region cluster, the peer clusters were created from source clusters that aren't peers of each other. |
| `REMOTE_SOURCE_TIME_MISMATCH` | In a multi-Region cluster, the peer clusters were created from different points in time. |
| `REMOTE_SOURCE_PRESENCE_MISMATCH` | In a multi-Region cluster, some peer clusters were created from a source and others weren't. |
| `INTERNAL_ERROR` | An internal error occurred. |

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

### CreateClusterVersionEntry

- Kind: structure
- A major version to create a cluster on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes | length 10..11; pattern `^MVR\.[0-9]{4}\.[1-9][0-9]?$` | The major version, such as `MVR.2026.1`. |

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

### EphemeralDetails

- Kind: structure
- Contains the details of an ephemeral cluster. An ephemeral cluster is a cluster that Aurora DSQL deletes automatically after a set time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterWillBeDeletedAt` | timestamp | yes |  | The time when Aurora DSQL deletes the cluster automatically. |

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
- The name of an advanced monitoring metric group. Advanced monitoring collects detailed database metrics and logs to help you analyze and resolve performance issues. You choose which metric groups to collect for each cluster.<br>The following metric groups are available:<br>STATEMENT_STATISTICS<br>Shows which SQL statements run most often or take the most time. Collects execution count, execution time, and rows for each statement.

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
- Defines the structure for multi-Region cluster configurations, including the peer clusters and, for a cluster that has a witness Region, the witness Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `witnessRegion` | string | no | length ..50 | The Amazon Web Services Region that serves as the witness region for a multi-Region cluster. The witness Region helps maintain cluster consistency and quorum.<br>This property applies only to a multi-Region cluster that has two peer Regions and a witness Region. A multi-Region cluster that has three peer Regions has no witness Region and doesn't include this property. |
| `clusters` | list<string> | no |  | The Amazon Resource Names (ARNs) of the clusters in the multi-Region cluster, one cluster per Amazon Web Services Region. In a request, specify the ARNs of the peer clusters. GetCluster returns the ARNs of all the clusters in the multi-Region cluster, including the cluster that you requested. |
| `multiRegionEnabled` | boolean | no |  | Specifies whether to create the cluster as part of a multi-Region cluster. To create a multi-Region cluster that has three peer Regions and no witness Region, set this property to `true` and omit `witnessRegion`. The cluster stays in the `PENDING_SETUP` state until you peer it with the other clusters by using UpdateCluster. For the steps, see [Create a three-Region cluster](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/multi-region-aws-cli.html#creating-three-region-clusters) in the Aurora DSQL User Guide.<br>Specify this property only in requests. GetCluster doesn't return `multiRegionEnabled`.<br>Aurora DSQL rejects the request in the following cases:<br>- You provide `multiRegionProperties` without `multiRegionEnabled`, a `witnessRegion`, or `clusters`. To create a single-Region cluster, omit `multiRegionProperties`.<br>- In CreateCluster, you set `multiRegionEnabled` to `false` and also provide a `witnessRegion` or a non-empty `clusters` list.<br>- In UpdateCluster, you set `multiRegionEnabled` to `false`.<br>Removing `multiRegionProperties` doesn't change a multi-Region cluster into a single-Region cluster. |

### PointInTimeSource

- Kind: structure
- Specifies the source cluster and the point in its history to create a new cluster from. The point in time must be within the source cluster's recovery window. Creating a cluster from a source doesn't change the source cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceClusterIdentifier` | string | yes | length 1..2048 | The source cluster's ID or ARN. You can specify the source cluster as either of the following:<br>- The source cluster ID.<br>- The source cluster ARN.<br>The source cluster must be in the same partition, Amazon Web Services Region, and account as the new cluster. You can specify a deleted cluster until its `recoverableUntil` time. |
| `target` | [PointInTimeTarget](shapes-1.md#pointintimetarget) | yes |  | The point in the source cluster's history to create the cluster from. |

### PointInTimeSourceDetails

- Kind: structure
- Contains information about the source cluster that you created a cluster from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceClusterArn` | string | yes | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}$` | The ARN of the source cluster. |

### PointInTimeTarget

- Kind: union
- Specifies a point in a source cluster's history, either as a timestamp to millisecond precision or as a `Timespec` to nanosecond precision. Specify exactly one.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timestamp` | timestamp | no |  | The point in time, to millisecond precision. |
| `timespec` | [Timespec](shapes-1.md#timespec) | no |  | The point in time, to nanosecond precision. |

### RecoveryDetails

- Kind: structure
- Contains a cluster's point-in-time recovery settings and recovery window. You can recover a cluster to any point from `earliestRecoverableTime` to the current time. For a `DELETING` or `DELETED` cluster, that range ends at `deletionTime`. After you delete a cluster, you can recover it until `recoverableUntil`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `earliestRecoverableTime` | timestamp | no |  | The earliest point in time that you can recover the cluster to. Absent when `recoveryPeriodInDays` is 0, and absent until the cluster first becomes `ACTIVE`. |
| `recoveryPeriodInDays` | integer | yes | range 0..35 | The number of days that you can recover the cluster to an earlier point in time. A value of 0 means that the cluster is opted out of point-in-time recovery. |
| `recoverableUntil` | timestamp | no |  | The time until which you can restore a deleted cluster: its deletion time plus its recovery period. After this time, Aurora DSQL permanently deletes the cluster. Present only when the status is `DELETING` or `DELETED` and the cluster can still be recovered. |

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

### Timespec

- Kind: structure
- Specifies a point in time to nanosecond precision, as a number of whole seconds since the Unix epoch (1970-01-01T00:00:00Z) plus a number of nanoseconds within that second. Use it when you need finer precision than a timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `seconds` | long | yes | range 0..253402300799 | The number of whole seconds since the Unix epoch (1970-01-01T00:00:00Z). The maximum value is 9999-12-31T23:59:59Z. |
| `nanoseconds` | integer | no | range 0..999999999; model default `0` | The number of nanoseconds after `seconds`. The default is 0. |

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

### VersionAction

- Kind: enum
- The action for a major version of a cluster. The following actions are available:<br>DEFAULT<br>The version accepts connections and is the default for new connections.<br>ALLOW<br>The version accepts connections that request it, but isn't the default.<br>DRAIN<br>The version stops accepting new connections and ends existing connections.<br>CANCEL<br>Aurora DSQL removes the version because the upgrade to it was canceled.<br>DECOMMISSION<br>Aurora DSQL retires the version permanently.

| Value | Description |
|---|---|
| `DEFAULT` | The version accepts connections and is the default for new connections. |
| `ALLOW` | The version accepts connections that request it, but isn't the default. |
| `DRAIN` | The version stops accepting new connections and ends existing connections. |
| `CANCEL` | Aurora DSQL removes the version because the upgrade to it was canceled. |
| `DECOMMISSION` | Aurora DSQL retires the version permanently. |

### VersionEntryResponse

- Kind: structure
- A major version of a cluster, with the most recent action for that version and the status of the action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes | length 10..11; pattern `^MVR\.[0-9]{4}\.[1-9][0-9]?$` | The major version, such as `MVR.2026.1`. |
| `action` | [VersionAction](shapes-1.md#versionaction) | yes |  | The most recent action for the version. The following actions are available:<br>DEFAULT<br>The version accepts connections and is the default for new connections.<br>ALLOW<br>The version accepts connections that request it, but isn't the default.<br>DRAIN<br>The version stops accepting new connections and ends existing connections.<br>CANCEL<br>Aurora DSQL removes the version because the upgrade to it was canceled.<br>DECOMMISSION<br>Aurora DSQL retires the version permanently. |
| `status` | [VersionStatus](shapes-1.md#versionstatus) | yes |  | The status of the action. The following statuses are available:<br>IN_PROGRESS<br>The action is in progress.<br>PENDING_MULTI_REGION_SYNC<br>In a multi-Region cluster, the action is waiting for the peer clusters.<br>COMPLETE<br>The action is complete.<br>FAILED<br>The action failed. |
| `statusReason` | string | no | length ..1024 | More information about the status, such as why the action failed. |

### VersionStatus

- Kind: enum
- The status of the most recent action for a major version of a cluster. The following statuses are available:<br>IN_PROGRESS<br>The action is in progress.<br>PENDING_MULTI_REGION_SYNC<br>In a multi-Region cluster, the action is waiting for the peer clusters.<br>COMPLETE<br>The action is complete.<br>FAILED<br>The action failed.

| Value | Description |
|---|---|
| `IN_PROGRESS` | The action is in progress. |
| `PENDING_MULTI_REGION_SYNC` | In a multi-Region cluster, the action is waiting for the peer clusters. |
| `COMPLETE` | The action is complete. |
| `FAILED` | The action failed. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/dsql/service/2018-05-10/dsql-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)

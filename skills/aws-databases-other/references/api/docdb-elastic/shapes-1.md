---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/docdb-elastic/service/2022-11-28/docdb-elastic-2022-11-28.json
---

# Amazon DocumentDB Elastic Clusters data types (docdb-elastic)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `docdb-elastic`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/docdb-elastic/service/2022-11-28/docdb-elastic-2022-11-28.json#L2632-L2647 (shape `ServiceQuotaExceededException`, lines 2632-2647 of the model file, verbatim):

```json
    "com.amazonaws.docdbelastic#ServiceQuotaExceededException": {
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
        "smithy.api#documentation": "<p>The service quota for the action was exceeded.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 402
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- An exception that occurs when there are not sufficient permissions to perform an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | An error message explaining why access was denied. |

### Cluster

- Kind: structure
- Returns information about a specific elastic cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | yes |  | The name of the elastic cluster. |
| `clusterArn` | string | yes |  | The ARN identifier of the elastic cluster. |
| `status` | string | yes |  | The status of the elastic cluster. |
| `clusterEndpoint` | string | yes |  | The URL used to connect to the elastic cluster. |
| `createTime` | string | yes |  | The time when the elastic cluster was created in Universal Coordinated Time (UTC). |
| `adminUserName` | string | yes |  | The name of the elastic cluster administrator. |
| `authType` | string | yes |  | The authentication type for the elastic cluster. |
| `shardCapacity` | integer | yes |  | The number of vCPUs assigned to each elastic cluster shard. Maximum is 64. Allowed values are 2, 4, 8, 16, 32, 64. |
| `shardCount` | integer | yes |  | The number of shards assigned to the elastic cluster. Maximum is 32. |
| `vpcSecurityGroupIds` | list<string> | yes |  | A list of EC2 VPC security groups associated with thie elastic cluster. |
| `subnetIds` | list<string> | yes |  | The Amazon EC2 subnet IDs for the elastic cluster. |
| `preferredMaintenanceWindow` | string | yes |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi` |
| `kmsKeyId` | string | yes |  | The KMS key identifier to use to encrypt the elastic cluster. |
| `shards` | list<[Shard](shapes-1.md#shard)> | no |  | The total number of shards in the cluster. |
| `backupRetentionPeriod` | integer | no |  | The number of days for which automatic snapshots are retained. |
| `preferredBackupWindow` | string | no |  | The daily time range during which automated backups are created if automated backups are enabled, as determined by `backupRetentionPeriod`. |
| `shardInstanceCount` | integer | no |  | The number of replica instances applying to all shards in the cluster. A `shardInstanceCount` value of 1 means there is one writer instance, and any additional instances are replicas that can be used for reads and to improve availability. |

### ClusterInList

- Kind: structure
- A list of Amazon DocumentDB elastic clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | yes |  | The name of the elastic cluster. |
| `clusterArn` | string | yes |  | The ARN identifier of the elastic cluster. |
| `status` | string | yes |  | The status of the elastic cluster. |

### ClusterSnapshot

- Kind: structure
- Returns information about a specific elastic cluster snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetIds` | list<string> | yes |  | The Amazon EC2 subnet IDs for the elastic cluster. |
| `snapshotName` | string | yes |  | The name of the elastic cluster snapshot. |
| `snapshotArn` | string | yes |  | The ARN identifier of the elastic cluster snapshot. |
| `snapshotCreationTime` | string | yes |  | The time when the elastic cluster snapshot was created in Universal Coordinated Time (UTC). |
| `clusterArn` | string | yes |  | The ARN identifier of the elastic cluster. |
| `clusterCreationTime` | string | yes |  | The time when the elastic cluster was created in Universal Coordinated Time (UTC). |
| `status` | string | yes |  | The status of the elastic cluster snapshot. |
| `vpcSecurityGroupIds` | list<string> | yes |  | A list of EC2 VPC security groups to associate with the elastic cluster. |
| `adminUserName` | string | yes |  | The name of the elastic cluster administrator. |
| `kmsKeyId` | string | yes |  | The KMS key identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are creating a cluster using the same Amazon account that owns this KMS encryption key, you can use the KMS key alias instead of the ARN as the KMS encryption key. If an encryption key is not specified here, Amazon DocumentDB uses the default encryption key that KMS creates for your account. Your account has a different default encryption key for each Amazon Region. |
| `snapshotType` | string | no |  | The type of cluster snapshots to be returned. You can specify one of the following values:<br>- `automated` - Return all cluster snapshots that Amazon DocumentDB has automatically created for your Amazon Web Services account.<br>- `manual` - Return all cluster snapshots that you have manually created for your Amazon Web Services account. |

### ClusterSnapshotInList

- Kind: structure
- A list of elastic cluster snapshots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snapshotName` | string | yes |  | The name of the elastic cluster snapshot. |
| `snapshotArn` | string | yes |  | The ARN identifier of the elastic cluster snapshot. |
| `clusterArn` | string | yes |  | The ARN identifier of the elastic cluster. |
| `status` | string | yes |  | The status of the elastic cluster snapshot. |
| `snapshotCreationTime` | string | yes |  | The time when the elastic cluster snapshot was created in Universal Coordinated Time (UTC). |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- There was an access conflict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The ID of the resource where there was an access conflict. |
| `resourceType` | string | yes |  | The type of the resource where there was an access conflict. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- There was an internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### PendingMaintenanceActionDetails

- Kind: structure
- Retrieves the details of maintenance actions that are pending.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | string | yes |  | Displays the specific action of a pending maintenance action. |
| `autoAppliedAfterDate` | string | no |  | Displays the date of the maintenance window when the action is applied. The maintenance action is applied to the resource during its first maintenance window after this date. If this date is specified, any `NEXT_MAINTENANCE` `optInType` requests are ignored. |
| `forcedApplyDate` | string | no |  | Displays the date when the maintenance action is automatically applied. The maintenance action is applied to the resource on this date regardless of the maintenance window for the resource. If this date is specified, any `IMMEDIATE` `optInType` requests are ignored. |
| `optInStatus` | string | no |  | Displays the type of `optInType` request that has been received for the resource. |
| `currentApplyDate` | string | no |  | Displays the effective date when the pending maintenance action is applied to the resource. |
| `description` | string | no |  | Displays a description providing more detail about the maintenance action. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource could not be located.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | An error message describing the failure. |
| `resourceId` | string | yes |  | The ID of the resource that could not be located. |
| `resourceType` | string | yes |  | The type of the resource that could not be found. |

### ResourcePendingMaintenanceAction

- Kind: structure
- Provides information about a pending maintenance action for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | no |  | The Amazon DocumentDB Amazon Resource Name (ARN) of the resource to which the pending maintenance action applies. |
| `pendingMaintenanceActionDetails` | list<[PendingMaintenanceActionDetails](shapes-1.md#pendingmaintenanceactiondetails)> | no |  | Provides information about a pending maintenance action for a resource. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The service quota for the action was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Shard

- Kind: structure
- The name of the shard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `shardId` | string | yes |  | The ID of the shard. |
| `createTime` | string | yes |  | The time when the shard was created in Universal Coordinated Time (UTC). |
| `status` | string | yes |  | The current status of the shard. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- ThrottlingException will be thrown when request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the operation. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- A structure defining a validation exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | An error message describing the validation exception. |
| `reason` | string | yes |  | The reason why the validation exception occurred (one of `unknownOperation`, `cannotParse`, `fieldValidationFailed`, or `other`). |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | A list of the fields in which the validation exception occurred. |

### ValidationExceptionField

- Kind: structure
- A specific field in which a given validation exception occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the field where the validation exception occurred. |
| `message` | string | yes |  | An error message describing the validation exception in this field. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/docdb-elastic/service/2022-11-28/docdb-elastic-2022-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

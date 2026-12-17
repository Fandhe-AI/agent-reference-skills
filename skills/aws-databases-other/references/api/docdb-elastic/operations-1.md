---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/docdb-elastic/service/2022-11-28/docdb-elastic-2022-11-28.json
---

# Amazon DocumentDB Elastic Clusters operations (docdb-elastic)

## Signature / Usage

Operations of `docdb-elastic` (sdkId `DocDB Elastic`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ApplyPendingMaintenanceAction`

- The type of pending maintenance action to be applied to the resource.
- HTTP: `POST /pending-action` (success 200)
- CLI: `aws docdb-elastic apply-pending-maintenance-action`
- boto3: `apply_pending_maintenance_action` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:ApplyPendingMaintenanceAction`
- Idempotent

Request (`ApplyPendingMaintenanceActionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 1..256 | The Amazon DocumentDB Amazon Resource Name (ARN) of the resource to which the pending maintenance action applies. |
| `applyAction` | string | body | yes | length 1..256 | The pending maintenance action to apply to the resource.<br>Valid actions are:<br>- `ENGINE_UPDATE`<br>- `ENGINE_UPGRADE`<br>- `SECURITY_UPDATE`<br>- `OS_UPDATE`<br>- `MASTER_USER_PASSWORD_UPDATE` |
| `optInType` | string | body | yes |  | A value that specifies the type of opt-in request, or undoes an opt-in request. An opt-in request of type `IMMEDIATE` can't be undone. |
| `applyOn` | string | body | no | length 1..256 | A specific date to apply the pending maintenance action. Required if opt-in-type is `APPLY_ON`. Format: `yyyy/MM/dd HH:mm-yyyy/MM/dd HH:mm` |

Response (`ApplyPendingMaintenanceActionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourcePendingMaintenanceAction` | [ResourcePendingMaintenanceAction](shapes-1.md#resourcependingmaintenanceaction) | body |  | The output of the pending maintenance action being applied. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CopyClusterSnapshot`

- Copies a snapshot of an elastic cluster.
- HTTP: `POST /cluster-snapshot/{snapshotArn}/copy` (success 200)
- CLI: `aws docdb-elastic copy-cluster-snapshot`
- boto3: `copy_cluster_snapshot` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:CopyClusterSnapshot`, `docdb-elastic:CreateClusterSnapshot`, `docdb-elastic:TagResource`
- Idempotent

Request (`CopyClusterSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `snapshotArn` | string | uri | yes |  | The Amazon Resource Name (ARN) identifier of the elastic cluster snapshot. |
| `targetSnapshotName` | string | body | yes | length 1..63 | The identifier of the new elastic cluster snapshot to create from the source cluster snapshot. This parameter is not case sensitive.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `elastic-cluster-snapshot-5` |
| `kmsKeyId` | string | body | no |  | The Amazon Web Services KMS key ID for an encrypted elastic cluster snapshot. The Amazon Web Services KMS key ID is the Amazon Resource Name (ARN), Amazon Web Services KMS key identifier, or the Amazon Web Services KMS key alias for the Amazon Web Services KMS encryption key.<br>If you copy an encrypted elastic cluster snapshot from your Amazon Web Services account, you can specify a value for `KmsKeyId` to encrypt the copy with a new Amazon Web ServicesS KMS encryption key. If you don't specify a value for `KmsKeyId`, then the copy of the elastic cluster snapshot is encrypted with the same `AWS` KMS key as the source elastic cluster snapshot.<br>To copy an encrypted elastic cluster snapshot to another Amazon Web Services region, set `KmsKeyId` to the Amazon Web Services KMS key ID that you want to use to encrypt the copy of the elastic cluster snapshot in the destination region. Amazon Web Services KMS encryption keys are specific to the Amazon Web Services region that they are created in, and you can't use encryption keys from one Amazon Web Services region in another Amazon Web Services region.<br>If you copy an unencrypted elastic cluster snapshot and specify a value for the `KmsKeyId` parameter, an error is returned. |
| `copyTags` | boolean | body | no |  | Set to `true` to copy all tags from the source cluster snapshot to the target elastic cluster snapshot. The default is `false`. |
| `tags` | map<string, string> | body | no |  | The tags to be assigned to the elastic cluster snapshot. |

Response (`CopyClusterSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `snapshot` | [ClusterSnapshot](shapes-1.md#clustersnapshot) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CopyClusterSnapshot`, lines 1388-1415 of the model file, verbatim): Basic Copy Cluster Snapshot Example

```json
          {
            "title": "Basic Copy Cluster Snapshot Example",
            "documentation": "update applied",
            "input": {
              "snapshotArn": "arn:aws:docdb-elastic:us-east-1:$AWS_ACCOUNT_ID:cluster-snapshot/$SOURCE_SNAPSHOT_ID",
              "targetSnapshotName": "sampleSnapshotName"
            },
            "output": {
              "snapshot": {
                "subnetIds": [
                  "subnetId1",
                  "subnetId2"
                ],
                "snapshotName": "sampleSnapshotName",
                "snapshotArn": "arn:aws:docdb-elastic:us-east-1:$AWS_ACCOUNT_ID:cluster-snapshot/$TARGET_SNAPSHOT_ID",
                "snapshotCreationTime": "2000-01-01T00:00:00.000Z",
                "clusterArn": "arn:aws:docdb-elastic:us-east-1:$AWS_ACCOUNT_ID:cluster/$CLUSTER_ID",
                "clusterCreationTime": "2000-01-01T00:00:00.000Z",
                "status": "ACTIVE",
                "vpcSecurityGroupIds": [
                  "vpcSgId1, vpcSgId2"
                ],
                "adminUserName": "sampleAdminUser",
                "kmsKeyId": "AWS_OWNED_KMS_KEY",
                "snapshotType": "MANUAL"
              }
            }
          }
```

### `CreateCluster`

- Creates a new Amazon DocumentDB elastic cluster and returns its cluster structure.
- HTTP: `POST /cluster` (success 200)
- CLI: `aws docdb-elastic create-cluster`
- boto3: `create_cluster` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:CreateCluster`, `docdb-elastic:TagResource`
- Idempotent

Request (`CreateClusterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | body | yes |  | The name of the new elastic cluster. This parameter is stored as a lowercase string.<br>Constraints:<br>- Must contain from 1 to 63 letters, numbers, or hyphens.<br>- The first character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>Example: `my-cluster` |
| `authType` | string | body | yes |  | The authentication type used to determine where to fetch the password used for accessing the elastic cluster. Valid types are `PLAIN_TEXT` or `SECRET_ARN`. |
| `adminUserName` | string | body | yes |  | The name of the Amazon DocumentDB elastic clusters administrator.<br>Constraints:<br>- Must be from 1 to 63 letters or numbers.<br>- The first character must be a letter.<br>- Cannot be a reserved word. |
| `adminUserPassword` | string | body | yes | sensitive | The password for the Amazon DocumentDB elastic clusters administrator. The password can contain any printable ASCII characters.<br>Constraints:<br>- Must contain from 8 to 100 characters.<br>- Cannot contain a forward slash (/), double quote ("), or the "at" symbol (@). |
| `shardCapacity` | integer | body | yes |  | The number of vCPUs assigned to each elastic cluster shard. Maximum is 64. Allowed values are 2, 4, 8, 16, 32, 64. |
| `shardCount` | integer | body | yes |  | The number of shards assigned to the elastic cluster. Maximum is 32. |
| `vpcSecurityGroupIds` | list<string> | body | no |  | A list of EC2 VPC security groups to associate with the new elastic cluster. |
| `subnetIds` | list<string> | body | no |  | The Amazon EC2 subnet IDs for the new elastic cluster. |
| `kmsKeyId` | string | body | no |  | The KMS key identifier to use to encrypt the new elastic cluster.<br>The KMS key identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are creating a cluster using the same Amazon account that owns this KMS encryption key, you can use the KMS key alias instead of the ARN as the KMS encryption key.<br>If an encryption key is not specified, Amazon DocumentDB uses the default encryption key that KMS creates for your account. Your account has a different default encryption key for each Amazon Region. |
| `clientToken` | string | body | no |  | The client token for the elastic cluster. |
| `preferredMaintenanceWindow` | string | body | no |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>Default: a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, occurring on a random day of the week.<br>Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun<br>Constraints: Minimum 30-minute window. |
| `tags` | map<string, string> | body | no |  | The tags to be assigned to the new elastic cluster. |
| `backupRetentionPeriod` | integer | body | no |  | The number of days for which automatic snapshots are retained. |
| `preferredBackupWindow` | string | body | no |  | The daily time range during which automated backups are created if automated backups are enabled, as determined by the `backupRetentionPeriod`. |
| `shardInstanceCount` | integer | body | no |  | The number of replica instances applying to all shards in the elastic cluster. A `shardInstanceCount` value of 1 means there is one writer instance, and any additional instances are replicas that can be used for reads and to improve availability. |

Response (`CreateClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | [Cluster](shapes-1.md#cluster) | body |  | The new elastic cluster that has been created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateClusterSnapshot`

- Creates a snapshot of an elastic cluster.
- HTTP: `POST /cluster-snapshot` (success 200)
- CLI: `aws docdb-elastic create-cluster-snapshot`
- boto3: `create_cluster_snapshot` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:CreateClusterSnapshot`, `docdb-elastic:TagResource`
- Idempotent

Request (`CreateClusterSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterArn` | string | body | yes |  | The ARN identifier of the elastic cluster of which you want to create a snapshot. |
| `snapshotName` | string | body | yes | length 1..63 | The name of the new elastic cluster snapshot. |
| `tags` | map<string, string> | body | no |  | The tags to be assigned to the new elastic cluster snapshot. |

Response (`CreateClusterSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `snapshot` | [ClusterSnapshot](shapes-1.md#clustersnapshot) | body |  | Returns information about the new elastic cluster snapshot. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCluster`

- Delete an elastic cluster.
- HTTP: `DELETE /cluster/{clusterArn}` (success 200)
- CLI: `aws docdb-elastic delete-cluster`
- boto3: `delete_cluster` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:DeleteCluster`
- Idempotent

Request (`DeleteClusterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterArn` | string | uri | yes |  | The ARN identifier of the elastic cluster that is to be deleted. |

Response (`DeleteClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | [Cluster](shapes-1.md#cluster) | body |  | Returns information about the newly deleted elastic cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteClusterSnapshot`

- Delete an elastic cluster snapshot.
- HTTP: `DELETE /cluster-snapshot/{snapshotArn}` (success 200)
- CLI: `aws docdb-elastic delete-cluster-snapshot`
- boto3: `delete_cluster_snapshot` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:DeleteClusterSnapshot`
- Idempotent

Request (`DeleteClusterSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `snapshotArn` | string | uri | yes |  | The ARN identifier of the elastic cluster snapshot that is to be deleted. |

Response (`DeleteClusterSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `snapshot` | [ClusterSnapshot](shapes-1.md#clustersnapshot) | body |  | Returns information about the newly deleted elastic cluster snapshot. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCluster`

- Returns information about a specific elastic cluster.
- HTTP: `GET /cluster/{clusterArn}` (success 200)
- CLI: `aws docdb-elastic get-cluster`
- boto3: `get_cluster` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:GetCluster`
- Read-only

Request (`GetClusterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterArn` | string | uri | yes |  | The ARN identifier of the elastic cluster. |

Response (`GetClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | [Cluster](shapes-1.md#cluster) | body |  | Returns information about a specific elastic cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetClusterSnapshot`

- Returns information about a specific elastic cluster snapshot
- HTTP: `GET /cluster-snapshot/{snapshotArn}` (success 200)
- CLI: `aws docdb-elastic get-cluster-snapshot`
- boto3: `get_cluster_snapshot` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:GetClusterSnapshot`
- Read-only

Request (`GetClusterSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `snapshotArn` | string | uri | yes |  | The ARN identifier of the elastic cluster snapshot. |

Response (`GetClusterSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `snapshot` | [ClusterSnapshot](shapes-1.md#clustersnapshot) | body |  | Returns information about a specific elastic cluster snapshot. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPendingMaintenanceAction`

- Retrieves all maintenance actions that are pending.
- HTTP: `GET /pending-action/{resourceArn}` (success 200)
- CLI: `aws docdb-elastic get-pending-maintenance-action`
- boto3: `get_pending_maintenance_action` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:GetPendingMaintenanceAction`
- Read-only

Request (`GetPendingMaintenanceActionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..256 | Retrieves pending maintenance actions for a specific Amazon Resource Name (ARN). |

Response (`GetPendingMaintenanceActionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourcePendingMaintenanceAction` | [ResourcePendingMaintenanceAction](shapes-1.md#resourcependingmaintenanceaction) | body |  | Provides information about a pending maintenance action for a resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListClusterSnapshots`

- Returns information about snapshots for a specified elastic cluster.
- HTTP: `GET /cluster-snapshots` (success 200)
- CLI: `aws docdb-elastic list-cluster-snapshots`
- boto3: `list_cluster_snapshots` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:ListClusterSnapshots`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `snapshots`
- Read-only

Request (`ListClusterSnapshotsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterArn` | string | query `clusterArn` | no |  | The ARN identifier of the elastic cluster. |
| `nextToken` | string | query `nextToken` | no |  | A pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond this token, up to the value specified by `max-results`.<br>If there is no more data in the responce, the `nextToken` will not be returned. |
| `maxResults` | integer | query `maxResults` | no | range 20..100 | The maximum number of elastic cluster snapshot results to receive in the response. |
| `snapshotType` | string | query `snapshotType` | no |  | The type of cluster snapshots to be returned. You can specify one of the following values:<br>- `automated` - Return all cluster snapshots that Amazon DocumentDB has automatically created for your Amazon Web Services account.<br>- `manual` - Return all cluster snapshots that you have manually created for your Amazon Web Services account. |

Response (`ListClusterSnapshotsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `snapshots` | list<[ClusterSnapshotInList](shapes-1.md#clustersnapshotinlist)> | body |  | A list of snapshots for a specified elastic cluster. |
| `nextToken` | string | body |  | A pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond this token, up to the value specified by `max-results`.<br>If there is no more data in the responce, the `nextToken` will not be returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListClusters`

- Returns information about provisioned Amazon DocumentDB elastic clusters.
- HTTP: `GET /clusters` (success 200)
- CLI: `aws docdb-elastic list-clusters`
- boto3: `list_clusters` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:ListClusters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `clusters`
- Read-only

Request (`ListClustersInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | A pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond this token, up to the value specified by `max-results`.<br>If there is no more data in the responce, the `nextToken` will not be returned. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of elastic cluster snapshot results to receive in the response. |

Response (`ListClustersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clusters` | list<[ClusterInList](shapes-1.md#clusterinlist)> | body |  | A list of Amazon DocumentDB elastic clusters. |
| `nextToken` | string | body |  | A pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond this token, up to the value specified by `max-results`.<br>If there is no more data in the responce, the `nextToken` will not be returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPendingMaintenanceActions`

- Retrieves a list of all maintenance actions that are pending.
- HTTP: `GET /pending-actions` (success 200)
- CLI: `aws docdb-elastic list-pending-maintenance-actions`
- boto3: `list_pending_maintenance_actions` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:ListPendingMaintenanceActions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `resourcePendingMaintenanceActions`
- Read-only

Request (`ListPendingMaintenanceActionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `maxResults`. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to include in the response. If more records exist than the specified `maxResults` value, a pagination token (marker) is included in the response so that the remaining results can be retrieved. |

Response (`ListPendingMaintenanceActionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourcePendingMaintenanceActions` | list<[ResourcePendingMaintenanceAction](shapes-1.md#resourcependingmaintenanceaction)> | body |  | Provides information about a pending maintenance action for a resource. |
| `nextToken` | string | body |  | An optional pagination token provided by a previous request. If this parameter is displayed, the responses will include only records beyond the marker, up to the value specified by `maxResults`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists all tags on a elastic cluster resource
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws docdb-elastic list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The ARN identifier of the elastic cluster resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The list of tags for the specified elastic cluster resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RestoreClusterFromSnapshot`

- Restores an elastic cluster from a snapshot.
- HTTP: `POST /cluster-snapshot/{snapshotArn}/restore` (success 200)
- CLI: `aws docdb-elastic restore-cluster-from-snapshot`
- boto3: `restore_cluster_from_snapshot` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:CreateCluster`, `docdb-elastic:RestoreClusterFromSnapshot`, `docdb-elastic:TagResource`
- Idempotent

Request (`RestoreClusterFromSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | body | yes |  | The name of the elastic cluster. |
| `snapshotArn` | string | uri | yes |  | The ARN identifier of the elastic cluster snapshot. |
| `vpcSecurityGroupIds` | list<string> | body | no |  | A list of EC2 VPC security groups to associate with the elastic cluster. |
| `subnetIds` | list<string> | body | no |  | The Amazon EC2 subnet IDs for the elastic cluster. |
| `kmsKeyId` | string | body | no |  | The KMS key identifier to use to encrypt the new Amazon DocumentDB elastic clusters cluster.<br>The KMS key identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are creating a cluster using the same Amazon account that owns this KMS encryption key, you can use the KMS key alias instead of the ARN as the KMS encryption key.<br>If an encryption key is not specified here, Amazon DocumentDB uses the default encryption key that KMS creates for your account. Your account has a different default encryption key for each Amazon Region. |
| `tags` | map<string, string> | body | no |  | A list of the tag names to be assigned to the restored elastic cluster, in the form of an array of key-value pairs in which the key is the tag name and the value is the key value. |
| `shardCapacity` | integer | body | no |  | The capacity of each shard in the new restored elastic cluster. |
| `shardInstanceCount` | integer | body | no |  | The number of replica instances applying to all shards in the elastic cluster. A `shardInstanceCount` value of 1 means there is one writer instance, and any additional instances are replicas that can be used for reads and to improve availability. |

Response (`RestoreClusterFromSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | [Cluster](shapes-1.md#cluster) | body |  | Returns information about a the restored elastic cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartCluster`

- Restarts the stopped elastic cluster that is specified by `clusterARN`.
- HTTP: `POST /cluster/{clusterArn}/start` (success 200)
- CLI: `aws docdb-elastic start-cluster`
- boto3: `start_cluster` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:StartCluster`
- Idempotent

Request (`StartClusterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterArn` | string | uri | yes |  | The ARN identifier of the elastic cluster. |

Response (`StartClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | [Cluster](shapes-1.md#cluster) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `StartCluster`, lines 2726-2758 of the model file, verbatim): Basic Start Cluster Example

```json
          {
            "title": "Basic Start Cluster Example",
            "documentation": "update applied",
            "input": {
              "clusterArn": "arn:aws:docdb-elastic:us-east-1:$AWS_ACCOUNT_ID:cluster/$CLUSTER_ID"
            },
            "output": {
              "cluster": {
                "clusterName": "sampleClusterName",
                "clusterArn": "arn:aws:docdb-elastic:us-east-1:$AWS_ACCOUNT_ID:cluster/$CLUSTER_ID",
                "status": "STARTING",
                "clusterEndpoint": "sampleClusterName.us-east-1.docdb-elastic.amazonaws.com",
                "createTime": "2000-01-01T00:00:00.000Z",
                "adminUserName": "sampleAdminUser",
                "authType": "PLAIN_TEXT",
                "shardCapacity": 2,
                "shardCount": 2,
                "vpcSecurityGroupIds": [
                  "vpcSgId1, vpcSgId2"
                ],
                "subnetIds": [
                  "subnetId1",
                  "subnetId2"
                ],
                "preferredMaintenanceWindow": "mon:00:00-mon:00:30",
                "kmsKeyId": "AWS_OWNED_KMS_KEY",
                "shards": [],
                "backupRetentionPeriod": 1,
                "preferredBackupWindow": "01:00-01:30",
                "shardInstanceCount": 1
              }
            }
          }
```

### `StopCluster`

- Stops the running elastic cluster that is specified by `clusterArn`. The elastic cluster must be in the available state.
- HTTP: `POST /cluster/{clusterArn}/stop` (success 200)
- CLI: `aws docdb-elastic stop-cluster`
- boto3: `stop_cluster` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:StopCluster`
- Idempotent

Request (`StopClusterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterArn` | string | uri | yes |  | The ARN identifier of the elastic cluster. |

Response (`StopClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | [Cluster](shapes-1.md#cluster) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `StopCluster`, lines 2918-2950 of the model file, verbatim): Basic Stop Cluster Example

```json
          {
            "title": "Basic Stop Cluster Example",
            "documentation": "update applied",
            "input": {
              "clusterArn": "arn:aws:docdb-elastic:us-east-1:$AWS_ACCOUNT_ID:cluster/$CLUSTER_ID"
            },
            "output": {
              "cluster": {
                "clusterName": "sampleClusterName",
                "clusterArn": "arn:aws:docdb-elastic:us-east-1:$AWS_ACCOUNT_ID:cluster/$CLUSTER_ID",
                "status": "STOPPING",
                "clusterEndpoint": "sampleClusterName.us-east-1.docdb-elastic.amazonaws.com",
                "createTime": "2000-01-01T00:00:00.000Z",
                "adminUserName": "sampleAdminUser",
                "authType": "PLAIN_TEXT",
                "shardCapacity": 2,
                "shardCount": 2,
                "vpcSecurityGroupIds": [
                  "vpcSgId1, vpcSgId2"
                ],
                "subnetIds": [
                  "subnetId1",
                  "subnetId2"
                ],
                "preferredMaintenanceWindow": "mon:00:00-mon:00:30",
                "kmsKeyId": "AWS_OWNED_KMS_KEY",
                "shards": [],
                "backupRetentionPeriod": 1,
                "preferredBackupWindow": "01:00-01:30",
                "shardInstanceCount": 1
              }
            }
          }
```

### `TagResource`

- Adds metadata tags to an elastic cluster resource
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws docdb-elastic tag-resource`
- boto3: `tag_resource` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The ARN identifier of the elastic cluster resource. |
| `tags` | map<string, string> | body | yes |  | The tags that are assigned to the elastic cluster resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes metadata tags from an elastic cluster resource
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws docdb-elastic untag-resource`
- boto3: `untag_resource` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The ARN identifier of the elastic cluster resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..50 | The tag keys to be removed from the elastic cluster resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateCluster`

- Modifies an elastic cluster. This includes updating admin-username/password, upgrading the API version, and setting up a backup window and maintenance window
- HTTP: `PUT /cluster/{clusterArn}` (success 200)
- CLI: `aws docdb-elastic update-cluster`
- boto3: `update_cluster` (client `docdb-elastic`)
- IAM actions: `docdb-elastic:UpdateCluster`
- Idempotent

Request (`UpdateClusterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterArn` | string | uri | yes |  | The ARN identifier of the elastic cluster. |
| `authType` | string | body | no |  | The authentication type used to determine where to fetch the password used for accessing the elastic cluster. Valid types are `PLAIN_TEXT` or `SECRET_ARN`. |
| `shardCapacity` | integer | body | no |  | The number of vCPUs assigned to each elastic cluster shard. Maximum is 64. Allowed values are 2, 4, 8, 16, 32, 64. |
| `shardCount` | integer | body | no |  | The number of shards assigned to the elastic cluster. Maximum is 32. |
| `vpcSecurityGroupIds` | list<string> | body | no |  | A list of EC2 VPC security groups to associate with the elastic cluster. |
| `subnetIds` | list<string> | body | no |  | The Amazon EC2 subnet IDs for the elastic cluster. |
| `adminUserPassword` | string | body | no | sensitive | The password associated with the elastic cluster administrator. This password can contain any printable ASCII character except forward slash (/), double quote ("), or the "at" symbol (@).<br>Constraints: Must contain from 8 to 100 characters. |
| `clientToken` | string | body | no |  | The client token for the elastic cluster. |
| `preferredMaintenanceWindow` | string | body | no |  | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>Default: a 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, occurring on a random day of the week.<br>Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun<br>Constraints: Minimum 30-minute window. |
| `backupRetentionPeriod` | integer | body | no |  | The number of days for which automatic snapshots are retained. |
| `preferredBackupWindow` | string | body | no |  | The daily time range during which automated backups are created if automated backups are enabled, as determined by the `backupRetentionPeriod`. |
| `shardInstanceCount` | integer | body | no |  | The number of replica instances applying to all shards in the elastic cluster. A `shardInstanceCount` value of 1 means there is one writer instance, and any additional instances are replicas that can be used for reads and to improve availability. |

Response (`UpdateClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | [Cluster](shapes-1.md#cluster) | body |  | Returns information about the updated elastic cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/docdb-elastic/service/2022-11-28/docdb-elastic-2022-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_docdb-elastic.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/docdb-elastic/2022-11-28/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/docdb-elastic/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/memorydb/service/2021-01-01/memorydb-2021-01-01.json
---

# Amazon MemoryDB operations (memorydb)

## Signature / Usage

Operations of `memorydb` (sdkId `MemoryDB`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchUpdateCluster`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonMemoryDB.BatchUpdateCluster
```

## Options / Props

### `BatchUpdateCluster`

- Apply the service update to a list of clusters supplied. For more information on service updates and applying them, see [Applying the service updates](https://docs.aws.amazon.com/MemoryDB/latest/devguide/managing-updates.html#applying-updates).
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.BatchUpdateCluster`
- CLI: `aws memorydb batch-update-cluster`
- boto3: `batch_update_cluster` (client `memorydb`)
- IAM actions: `memorydb:BatchUpdateCluster`

Request (`BatchUpdateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterNames` | list<string> | yes | length 0..20 | The cluster names to apply the updates. |
| `ServiceUpdate` | [ServiceUpdateRequest](shapes-1.md#serviceupdaterequest) | no |  | The unique ID of the service update |

Response (`BatchUpdateClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcessedClusters` | list<[Cluster](shapes-1.md#cluster)> |  | The list of clusters that have been updated. |
| `UnprocessedClusters` | list<[UnprocessedCluster](shapes-1.md#unprocessedcluster)> |  | The list of clusters where updates have not been applied. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUpdateNotFoundFault`](shapes-1.md#serviceupdatenotfoundfault)

### `CopySnapshot`

- Makes a copy of an existing snapshot.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.CopySnapshot`
- CLI: `aws memorydb copy-snapshot`
- boto3: `copy_snapshot` (client `memorydb`)
- IAM actions: `memorydb:CopySnapshot`, `memorydb:TagResource`

Request (`CopySnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceSnapshotName` | string | yes |  | The name of an existing snapshot from which to make a copy. |
| `TargetSnapshotName` | string | yes |  | A name for the snapshot copy. MemoryDB does not permit overwriting a snapshot, therefore this name must be unique within its context - MemoryDB or an Amazon S3 bucket if exporting. |
| `TargetBucket` | string | no | length 0..255; pattern `^[A-Za-z0-9._-]+$` | The Amazon S3 bucket to which the snapshot is exported. This parameter is used only when exporting a snapshot for external access. When using this parameter to export a snapshot, be sure MemoryDB has the needed permissions to this S3 bucket. For more information, see [Step 2: Grant MemoryDB Access to Your Amazon S3 Bucket](https://docs.aws.amazon.com/MemoryDB/latest/devguide/snapshots-exporting.html). |
| `KmsKeyId` | string | no | length 0..2048 | The ID of the KMS key used to encrypt the target snapshot. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`CopySnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-1.md#snapshot) |  | Represents a copy of an entire cluster as of the time when the snapshot was taken. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidSnapshotStateFault`](shapes-1.md#invalidsnapshotstatefault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SnapshotAlreadyExistsFault`](shapes-1.md#snapshotalreadyexistsfault), [`SnapshotNotFoundFault`](shapes-1.md#snapshotnotfoundfault), [`SnapshotQuotaExceededFault`](shapes-1.md#snapshotquotaexceededfault), [`TagQuotaPerResourceExceeded`](shapes-1.md#tagquotaperresourceexceeded)

### `CreateACL`

- Creates an Access Control List. For more information, see [Authenticating users with Access Contol Lists (ACLs)](https://docs.aws.amazon.com/MemoryDB/latest/devguide/clusters.acls.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.CreateACL`
- CLI: `aws memorydb create-acl`
- boto3: `create_acl` (client `memorydb`)
- IAM actions: `memorydb:CreateAcl`, `memorydb:TagResource`

Request (`CreateACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ACLName` | string | yes |  | The name of the Access Control List. |
| `UserNames` | list<string> | no | length 1.. | The list of users that belong to the Access Control List. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`CreateACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ACL` | [ACL](shapes-1.md#acl) |  | The newly-created Access Control List. |

Errors: [`ACLAlreadyExistsFault`](shapes-1.md#aclalreadyexistsfault), [`ACLQuotaExceededFault`](shapes-1.md#aclquotaexceededfault), [`DefaultUserRequired`](shapes-1.md#defaultuserrequired), [`DuplicateUserNameFault`](shapes-1.md#duplicateusernamefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`TagQuotaPerResourceExceeded`](shapes-1.md#tagquotaperresourceexceeded), [`UserNotFoundFault`](shapes-1.md#usernotfoundfault)

### `CreateCluster`

- Creates a cluster. All nodes in the cluster run the same protocol-compliant engine software.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.CreateCluster`
- CLI: `aws memorydb create-cluster`
- boto3: `create_cluster` (client `memorydb`)
- IAM actions: `memorydb:CreateCluster`, `memorydb:TagResource`

Request (`CreateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes |  | The name of the cluster. This value must be unique as it also serves as the cluster identifier. |
| `NodeType` | string | yes |  | The compute and memory capacity of the nodes in the cluster. |
| `MultiRegionClusterName` | string | no |  | The name of the multi-Region cluster to be created. |
| `ParameterGroupName` | string | no |  | The name of the parameter group associated with the cluster. |
| `Description` | string | no |  | An optional description of the cluster. |
| `NumShards` | integer | no |  | The number of shards the cluster will contain. The default value is 1. |
| `NumReplicasPerShard` | integer | no |  | The number of replicas to apply to each shard. The default value is 1. The maximum is 5. |
| `SubnetGroupName` | string | no |  | The name of the subnet group to be used for the cluster. |
| `SecurityGroupIds` | list<string> | no |  | A list of security group names to associate with this cluster. |
| `MaintenanceWindow` | string | no |  | Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period.<br>Valid values for `ddd` are:<br>- `sun`<br>- `mon`<br>- `tue`<br>- `wed`<br>- `thu`<br>- `fri`<br>- `sat`<br>Example: `sun:23:00-mon:01:30` |
| `Port` | integer | no |  | The port number on which each of the nodes accepts connections. |
| `SnsTopicArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Simple Notification Service (SNS) topic to which notifications are sent. |
| `TLSEnabled` | boolean | no |  | A flag to enable in-transit encryption on the cluster. |
| `KmsKeyId` | string | no |  | The ID of the KMS key used to encrypt the cluster. |
| `SnapshotArns` | list<string> | no |  | A list of Amazon Resource Names (ARN) that uniquely identify the RDB snapshot files stored in Amazon S3. The snapshot files are used to populate the new cluster. The Amazon S3 object name in the ARN cannot contain any commas. |
| `SnapshotName` | string | no |  | The name of a snapshot from which to restore data into the new cluster. The snapshot status changes to restoring while the new cluster is being created. |
| `SnapshotRetentionLimit` | integer | no |  | The number of days for which MemoryDB retains automatic snapshots before deleting them. For example, if you set SnapshotRetentionLimit to 5, a snapshot that was taken today is retained for 5 days before being deleted. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of tags to be added to this resource. Tags are comma-separated key,value pairs (e.g. Key=myKey, Value=myKeyValue. You can include multiple tags as shown following: Key=myKey, Value=myKeyValue Key=mySecondKey, Value=mySecondKeyValue. |
| `SnapshotWindow` | string | no |  | The daily time range (in UTC) during which MemoryDB begins taking a daily snapshot of your shard.<br>Example: 05:00-09:00<br>If you do not specify this parameter, MemoryDB automatically chooses an appropriate time range. |
| `ACLName` | string | yes | length 1..; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The name of the Access Control List to associate with the cluster. |
| `Engine` | string | no |  | The name of the engine to be used for the cluster. |
| `EngineVersion` | string | no |  | The version number of the Redis OSS engine to be used for the cluster. |
| `AutoMinorVersionUpgrade` | boolean | no |  | When set to true, the cluster will automatically receive minor engine version upgrades after launch. |
| `DataTiering` | boolean | no |  | Enables data tiering. Data tiering is only supported for clusters using the r6gd node type. This parameter must be set when using r6gd nodes. For more information, see [Data tiering](https://docs.aws.amazon.com/memorydb/latest/devguide/data-tiering.html). |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | Specifies the IP address type for the cluster. Valid values are 'ipv4', 'ipv6', or 'dual_stack'. When set to 'ipv4', the cluster will only be accessible via IPv4 addresses. When set to 'ipv6', the cluster will only be accessible via IPv6 addresses. When set to 'dual_stack', the cluster will be accessible via both IPv4 and IPv6 addresses. If not specified, the default is 'ipv4'. |
| `IpDiscovery` | [IpDiscovery](shapes-1.md#ipdiscovery) | no |  | The mechanism for discovering IP addresses for the cluster discovery protocol. Valid values are 'ipv4' or 'ipv6'. When set to 'ipv4', cluster discovery functions such as cluster slots, cluster shards, and cluster nodes return IPv4 addresses for cluster nodes. When set to 'ipv6', the cluster discovery functions return IPv6 addresses for cluster nodes. The value must be compatible with the NetworkType parameter. If not specified, the default is 'ipv4'. |

Response (`CreateClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  | The newly-created cluster. |

Errors: [`ACLNotFoundFault`](shapes-1.md#aclnotfoundfault), [`ClusterAlreadyExistsFault`](shapes-1.md#clusteralreadyexistsfault), [`ClusterQuotaForCustomerExceededFault`](shapes-1.md#clusterquotaforcustomerexceededfault), [`InsufficientClusterCapacityFault`](shapes-1.md#insufficientclustercapacityfault), [`InvalidACLStateFault`](shapes-1.md#invalidaclstatefault), [`InvalidCredentialsException`](shapes-1.md#invalidcredentialsexception), [`InvalidMultiRegionClusterStateFault`](shapes-1.md#invalidmultiregionclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`MultiRegionClusterNotFoundFault`](shapes-1.md#multiregionclusternotfoundfault), [`NodeQuotaForClusterExceededFault`](shapes-1.md#nodequotaforclusterexceededfault), [`NodeQuotaForCustomerExceededFault`](shapes-1.md#nodequotaforcustomerexceededfault), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`ShardsPerClusterQuotaExceededFault`](shapes-1.md#shardsperclusterquotaexceededfault), [`SubnetGroupNotFoundFault`](shapes-1.md#subnetgroupnotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-1.md#tagquotaperresourceexceeded)

### `CreateMultiRegionCluster`

- Creates a new multi-Region cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.CreateMultiRegionCluster`
- CLI: `aws memorydb create-multi-region-cluster`
- boto3: `create_multi_region_cluster` (client `memorydb`)
- IAM actions: `memorydb:CreateMultiRegionCluster`, `memorydb:TagResource`

Request (`CreateMultiRegionClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiRegionClusterNameSuffix` | string | yes |  | A suffix to be added to the Multi-Region cluster name. Amazon MemoryDB automatically applies a prefix to the Multi-Region cluster Name when it is created. Each Amazon Region has its own prefix. For instance, a Multi-Region cluster Name created in the US-West-1 region will begin with "virxk", along with the suffix name you provide. The suffix guarantees uniqueness of the Multi-Region cluster name across multiple regions. |
| `Description` | string | no |  | A description for the multi-Region cluster. |
| `Engine` | string | no |  | The name of the engine to be used for the multi-Region cluster. |
| `EngineVersion` | string | no |  | The version of the engine to be used for the multi-Region cluster. |
| `NodeType` | string | yes |  | The node type to be used for the multi-Region cluster. |
| `MultiRegionParameterGroupName` | string | no |  | The name of the multi-Region parameter group to be associated with the cluster. |
| `NumShards` | integer | no |  | The number of shards for the multi-Region cluster. |
| `TLSEnabled` | boolean | no |  | Whether to enable TLS encryption for the multi-Region cluster. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of tags to be applied to the multi-Region cluster. |

Response (`CreateMultiRegionClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MultiRegionCluster` | [MultiRegionCluster](shapes-1.md#multiregioncluster) |  | Details about the newly created multi-Region cluster. |

Errors: [`ClusterQuotaForCustomerExceededFault`](shapes-1.md#clusterquotaforcustomerexceededfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MultiRegionClusterAlreadyExistsFault`](shapes-1.md#multiregionclusteralreadyexistsfault), [`MultiRegionParameterGroupNotFoundFault`](shapes-1.md#multiregionparametergroupnotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-1.md#tagquotaperresourceexceeded)

### `CreateParameterGroup`

- Creates a new MemoryDB parameter group. A parameter group is a collection of parameters and their values that are applied to all of the nodes in any cluster. For more information, see [Configuring engine parameters using parameter groups](https://docs.aws.amazon.com/MemoryDB/latest/devguide/parametergroups.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.CreateParameterGroup`
- CLI: `aws memorydb create-parameter-group`
- boto3: `create_parameter_group` (client `memorydb`)
- IAM actions: `memorydb:CreateParameterGroup`, `memorydb:TagResource`

Request (`CreateParameterGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes |  | The name of the parameter group. |
| `Family` | string | yes |  | The name of the parameter group family that the parameter group can be used with. |
| `Description` | string | no |  | An optional description of the parameter group. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`CreateParameterGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ParameterGroup` | [ParameterGroup](shapes-1.md#parametergroup) |  | The newly-created parameter group. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterGroupStateFault`](shapes-1.md#invalidparametergroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ParameterGroupAlreadyExistsFault`](shapes-1.md#parametergroupalreadyexistsfault), [`ParameterGroupQuotaExceededFault`](shapes-1.md#parametergroupquotaexceededfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-1.md#tagquotaperresourceexceeded)

### `CreateSnapshot`

- Creates a copy of an entire cluster at a specific moment in time.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.CreateSnapshot`
- CLI: `aws memorydb create-snapshot`
- boto3: `create_snapshot` (client `memorydb`)
- IAM actions: `memorydb:CreateSnapshot`, `memorydb:TagResource`

Request (`CreateSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes |  | The snapshot is created from this cluster. |
| `SnapshotName` | string | yes |  | A name for the snapshot being created. |
| `KmsKeyId` | string | no |  | The ID of the KMS key used to encrypt the snapshot. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`CreateSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-1.md#snapshot) |  | The newly-created snapshot. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SnapshotAlreadyExistsFault`](shapes-1.md#snapshotalreadyexistsfault), [`SnapshotQuotaExceededFault`](shapes-1.md#snapshotquotaexceededfault), [`TagQuotaPerResourceExceeded`](shapes-1.md#tagquotaperresourceexceeded)

### `CreateSubnetGroup`

- Creates a subnet group. A subnet group is a collection of subnets (typically private) that you can designate for your clusters running in an Amazon Virtual Private Cloud (VPC) environment. When you create a cluster in an Amazon VPC, you must specify a subnet group. MemoryDB uses that subnet group to choose a subnet and IP addresses within that subnet to associate with your nodes. For more information, see [Subnets and subnet groups](https://docs.aws.amazon.com/MemoryDB/latest/devguide/subnetgroups.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.CreateSubnetGroup`
- CLI: `aws memorydb create-subnet-group`
- boto3: `create_subnet_group` (client `memorydb`)
- IAM actions: `memorydb:CreateSubnetGroup`, `memorydb:TagResource`

Request (`CreateSubnetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetGroupName` | string | yes |  | The name of the subnet group. |
| `Description` | string | no |  | A description for the subnet group. |
| `SubnetIds` | list<string> | yes |  | A list of VPC subnet IDs for the subnet group. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`CreateSubnetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubnetGroup` | [SubnetGroup](shapes-1.md#subnetgroup) |  | The newly-created subnet group. |

Errors: [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SubnetGroupAlreadyExistsFault`](shapes-1.md#subnetgroupalreadyexistsfault), [`SubnetGroupQuotaExceededFault`](shapes-1.md#subnetgroupquotaexceededfault), [`SubnetNotAllowedFault`](shapes-1.md#subnetnotallowedfault), [`SubnetQuotaExceededFault`](shapes-1.md#subnetquotaexceededfault), [`TagQuotaPerResourceExceeded`](shapes-1.md#tagquotaperresourceexceeded)

### `CreateUser`

- Creates a MemoryDB user. For more information, see [Authenticating users with Access Contol Lists (ACLs)](https://docs.aws.amazon.com/MemoryDB/latest/devguide/clusters.acls.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.CreateUser`
- CLI: `aws memorydb create-user`
- boto3: `create_user` (client `memorydb`)
- IAM actions: `memorydb:CreateUser`, `memorydb:TagResource`

Request (`CreateUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The name of the user. This value must be unique as it also serves as the user identifier. |
| `AuthenticationMode` | [AuthenticationMode](shapes-1.md#authenticationmode) | yes |  | Denotes the user's authentication properties, such as whether it requires a password to authenticate. |
| `AccessString` | string | yes | pattern `\S` | Access permissions string used for this user. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`CreateUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `User` | [User](shapes-1.md#user) |  | The newly-created user. |

Errors: [`DuplicateUserNameFault`](shapes-1.md#duplicateusernamefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`TagQuotaPerResourceExceeded`](shapes-1.md#tagquotaperresourceexceeded), [`UserAlreadyExistsFault`](shapes-1.md#useralreadyexistsfault), [`UserQuotaExceededFault`](shapes-1.md#userquotaexceededfault)

### `DeleteACL`

- Deletes an Access Control List. The ACL must first be disassociated from the cluster before it can be deleted. For more information, see [Authenticating users with Access Contol Lists (ACLs)](https://docs.aws.amazon.com/MemoryDB/latest/devguide/clusters.acls.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DeleteACL`
- CLI: `aws memorydb delete-acl`
- boto3: `delete_acl` (client `memorydb`)
- IAM actions: `memorydb:DeleteAcl`

Request (`DeleteACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ACLName` | string | yes |  | The name of the Access Control List to delete. |

Response (`DeleteACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ACL` | [ACL](shapes-1.md#acl) |  | The Access Control List object that has been deleted. |

Errors: [`ACLNotFoundFault`](shapes-1.md#aclnotfoundfault), [`InvalidACLStateFault`](shapes-1.md#invalidaclstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DeleteCluster`

- Deletes a cluster. It also deletes all associated nodes and node endpoints.<br>Note:<br>`CreateSnapshot` permission is required to create a final snapshot. Without this permission, the API call will fail with an `Access Denied` exception.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DeleteCluster`
- CLI: `aws memorydb delete-cluster`
- boto3: `delete_cluster` (client `memorydb`)
- IAM actions: `memorydb:CreateSnapshot`, `memorydb:DeleteCluster`

Request (`DeleteClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes |  | The name of the cluster to be deleted |
| `MultiRegionClusterName` | string | no |  | The name of the multi-Region cluster to be deleted. |
| `FinalSnapshotName` | string | no |  | The user-supplied name of a final cluster snapshot. This is the unique name that identifies the snapshot. MemoryDB creates the snapshot, and then deletes the cluster immediately afterward. |

Response (`DeleteClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  | The cluster object that has been deleted. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SnapshotAlreadyExistsFault`](shapes-1.md#snapshotalreadyexistsfault)

### `DeleteMultiRegionCluster`

- Deletes an existing multi-Region cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DeleteMultiRegionCluster`
- CLI: `aws memorydb delete-multi-region-cluster`
- boto3: `delete_multi_region_cluster` (client `memorydb`)
- IAM actions: `memorydb:DeleteMultiRegionCluster`

Request (`DeleteMultiRegionClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiRegionClusterName` | string | yes |  | The name of the multi-Region cluster to be deleted. |

Response (`DeleteMultiRegionClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MultiRegionCluster` | [MultiRegionCluster](shapes-1.md#multiregioncluster) |  | Details about the deleted multi-Region cluster. |

Errors: [`InvalidMultiRegionClusterStateFault`](shapes-1.md#invalidmultiregionclusterstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MultiRegionClusterNotFoundFault`](shapes-1.md#multiregionclusternotfoundfault)

### `DeleteParameterGroup`

- Deletes the specified parameter group. You cannot delete a parameter group if it is associated with any clusters. You cannot delete the default parameter groups in your account.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DeleteParameterGroup`
- CLI: `aws memorydb delete-parameter-group`
- boto3: `delete_parameter_group` (client `memorydb`)
- IAM actions: `memorydb:DeleteParameterGroup`

Request (`DeleteParameterGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes |  | The name of the parameter group to delete. |

Response (`DeleteParameterGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ParameterGroup` | [ParameterGroup](shapes-1.md#parametergroup) |  | The parameter group that has been deleted. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterGroupStateFault`](shapes-1.md#invalidparametergroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DeleteSnapshot`

- Deletes an existing snapshot. When you receive a successful response from this operation, MemoryDB immediately begins deleting the snapshot; you cannot cancel or revert this operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DeleteSnapshot`
- CLI: `aws memorydb delete-snapshot`
- boto3: `delete_snapshot` (client `memorydb`)
- IAM actions: `memorydb:DeleteSnapshot`

Request (`DeleteSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotName` | string | yes |  | The name of the snapshot to delete. |

Response (`DeleteSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-1.md#snapshot) |  | The snapshot object that has been deleted. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidSnapshotStateFault`](shapes-1.md#invalidsnapshotstatefault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SnapshotNotFoundFault`](shapes-1.md#snapshotnotfoundfault)

### `DeleteSubnetGroup`

- Deletes a subnet group. You cannot delete a default subnet group or one that is associated with any clusters.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DeleteSubnetGroup`
- CLI: `aws memorydb delete-subnet-group`
- boto3: `delete_subnet_group` (client `memorydb`)
- IAM actions: `memorydb:DeleteSubnetGroup`

Request (`DeleteSubnetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetGroupName` | string | yes |  | The name of the subnet group to delete. |

Response (`DeleteSubnetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubnetGroup` | [SubnetGroup](shapes-1.md#subnetgroup) |  | The subnet group object that has been deleted. |

Errors: [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SubnetGroupInUseFault`](shapes-1.md#subnetgroupinusefault), [`SubnetGroupNotFoundFault`](shapes-1.md#subnetgroupnotfoundfault)

### `DeleteUser`

- Deletes a user. The user will be removed from all ACLs and in turn removed from all clusters.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DeleteUser`
- CLI: `aws memorydb delete-user`
- boto3: `delete_user` (client `memorydb`)
- IAM actions: `memorydb:DeleteUser`

Request (`DeleteUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The name of the user to delete |

Response (`DeleteUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `User` | [User](shapes-1.md#user) |  | The user object that has been deleted. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidUserStateFault`](shapes-1.md#invaliduserstatefault), [`UserNotFoundFault`](shapes-1.md#usernotfoundfault)

### `DescribeACLs`

- Returns a list of ACLs.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeACLs`
- CLI: `aws memorydb describe-acls`
- boto3: `describe_acls` (client `memorydb`)
- IAM actions: `memorydb:DescribeAcls`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ACLs`, pageSize `MaxResults`

Request (`DescribeACLsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ACLName` | string | no |  | The name of the ACL. |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeACLsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ACLs` | list<[ACL](shapes-1.md#acl)> |  | The list of ACLs. |
| `NextToken` | string |  | If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Errors: [`ACLNotFoundFault`](shapes-1.md#aclnotfoundfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception)

### `DescribeClusters`

- Returns information about all provisioned clusters if no cluster identifier is specified, or about a specific cluster if a cluster name is supplied.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeClusters`
- CLI: `aws memorydb describe-clusters`
- boto3: `describe_clusters` (client `memorydb`)
- IAM actions: `memorydb:DescribeClusters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Clusters`, pageSize `MaxResults`

Request (`DescribeClustersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | no |  | The name of the cluster. |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |
| `ShowShardDetails` | boolean | no |  | An optional flag that can be included in the request to retrieve information about the individual shard(s). |

Response (`DescribeClustersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |
| `Clusters` | list<[Cluster](shapes-1.md#cluster)> |  | A list of clusters |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeEngineVersions`

- Returns a list of the available Redis OSS engine versions.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeEngineVersions`
- CLI: `aws memorydb describe-engine-versions`
- boto3: `describe_engine_versions` (client `memorydb`)
- IAM actions: `memorydb:DescribeEngineVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EngineVersions`, pageSize `MaxResults`

Request (`DescribeEngineVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The name of the engine for which to list available versions. |
| `EngineVersion` | string | no |  | The Redis OSS engine version |
| `ParameterGroupFamily` | string | no |  | The name of a specific parameter group family to return details for. |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |
| `DefaultOnly` | boolean | no | model default `false` | If true, specifies that only the default version of the specified engine or engine and major version combination is to be returned. |

Response (`DescribeEngineVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |
| `EngineVersions` | list<[EngineVersionInfo](shapes-1.md#engineversioninfo)> |  | A list of engine version details. Each element in the list contains detailed information about one engine version. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeEvents`

- Returns events related to clusters, security groups, and parameter groups. You can obtain events specific to a particular cluster, security group, or parameter group by providing the name as a parameter. By default, only the events occurring within the last hour are returned; however, you can retrieve up to 14 days' worth of events if necessary.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeEvents`
- CLI: `aws memorydb describe-events`
- boto3: `describe_events` (client `memorydb`)
- IAM actions: `memorydb:DescribeEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Events`, pageSize `MaxResults`

Request (`DescribeEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceName` | string | no |  | The identifier of the event source for which events are returned. If not specified, all sources are included in the response. |
| `SourceType` | [SourceType](shapes-1.md#sourcetype) | no |  | The event source to retrieve events for. If no value is specified, all events are returned. |
| `StartTime` | timestamp | no |  | The beginning of the time interval to retrieve events for, specified in ISO 8601 format. Example: 2017-03-30T07:03:49.555Z |
| `EndTime` | timestamp | no |  | The end of the time interval for which to retrieve events, specified in ISO 8601 format. Example: 2017-03-30T07:03:49.555Z |
| `Duration` | integer | no |  | The number of minutes worth of events to retrieve. |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |
| `Events` | list<[Event](shapes-1.md#event)> |  | A list of events. Each element in the list contains detailed information about one event. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeMultiRegionClusters`

- Returns details about one or more multi-Region clusters.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeMultiRegionClusters`
- CLI: `aws memorydb describe-multi-region-clusters`
- boto3: `describe_multi_region_clusters` (client `memorydb`)
- IAM actions: `memorydb:DescribeMultiRegionClusters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MultiRegionClusters`, pageSize `MaxResults`

Request (`DescribeMultiRegionClustersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiRegionClusterName` | string | no |  | The name of a specific multi-Region cluster to describe. |
| `MaxResults` | integer | no |  | The maximum number of results to return. |
| `NextToken` | string | no |  | A token to specify where to start paginating. |
| `ShowClusterDetails` | boolean | no |  | Details about the multi-Region cluster. |

Response (`DescribeMultiRegionClustersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | A token to use to retrieve the next page of results. |
| `MultiRegionClusters` | list<[MultiRegionCluster](shapes-1.md#multiregioncluster)> |  | A list of multi-Region clusters. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MultiRegionClusterNotFoundFault`](shapes-1.md#multiregionclusternotfoundfault)

### `DescribeMultiRegionParameterGroups`

- Returns a list of multi-region parameter groups.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeMultiRegionParameterGroups`
- CLI: `aws memorydb describe-multi-region-parameter-groups`
- boto3: `describe_multi_region_parameter_groups` (client `memorydb`)
- IAM actions: `memorydb:DescribeMultiRegionParameterGroups`

Request (`DescribeMultiRegionParameterGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiRegionParameterGroupName` | string | no |  | The request for information on a specific multi-region parameter group. |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |

Response (`DescribeMultiRegionParameterGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional token to include in the response. If this token is provided, the response includes only results beyond the token, up to the value specified by MaxResults. |
| `MultiRegionParameterGroups` | list<[MultiRegionParameterGroup](shapes-1.md#multiregionparametergroup)> |  | A list of multi-region parameter groups. Each element in the list contains detailed information about one parameter group. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MultiRegionParameterGroupNotFoundFault`](shapes-1.md#multiregionparametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeMultiRegionParameters`

- Returns the detailed parameter list for a particular multi-region parameter group.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeMultiRegionParameters`
- CLI: `aws memorydb describe-multi-region-parameters`
- boto3: `describe_multi_region_parameters` (client `memorydb`)
- IAM actions: `memorydb:DescribeMultiRegionParameters`

Request (`DescribeMultiRegionParametersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiRegionParameterGroupName` | string | yes |  | The name of the multi-region parameter group to return details for. |
| `Source` | string | no |  | The parameter types to return. Valid values: user \| system \| engine-default |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults. |

Response (`DescribeMultiRegionParametersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional token to include in the response. If this token is provided, the response includes only results beyond the token, up to the value specified by MaxResults. |
| `MultiRegionParameters` | list<[MultiRegionParameter](shapes-1.md#multiregionparameter)> |  | A list of parameters specific to a particular multi-region parameter group. Each element in the list contains detailed information about one parameter. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MultiRegionParameterGroupNotFoundFault`](shapes-1.md#multiregionparametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeParameterGroups`

- Returns a list of parameter group descriptions. If a parameter group name is specified, the list contains only the descriptions for that group.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeParameterGroups`
- CLI: `aws memorydb describe-parameter-groups`
- boto3: `describe_parameter_groups` (client `memorydb`)
- IAM actions: `memorydb:DescribeParameterGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ParameterGroups`, pageSize `MaxResults`

Request (`DescribeParameterGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | no |  | The name of a specific parameter group to return details for. |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeParameterGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |
| `ParameterGroups` | list<[ParameterGroup](shapes-1.md#parametergroup)> |  | A list of parameter groups. Each element in the list contains detailed information about one parameter group. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeParameters`

- Returns the detailed parameter list for a particular parameter group.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeParameters`
- CLI: `aws memorydb describe-parameters`
- boto3: `describe_parameters` (client `memorydb`)
- IAM actions: `memorydb:DescribeParameters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Parameters`, pageSize `MaxResults`

Request (`DescribeParametersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes |  | he name of a specific parameter group to return details for. |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeParametersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> |  | A list of parameters specific to a particular parameter group. Each element in the list contains detailed information about one parameter. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeReservedNodes`

- Returns information about reserved nodes for this account, or about a specified reserved node.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeReservedNodes`
- CLI: `aws memorydb describe-reserved-nodes`
- boto3: `describe_reserved_nodes` (client `memorydb`)
- IAM actions: `memorydb:DescribeReservedNodes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ReservedNodes`, pageSize `MaxResults`

Request (`DescribeReservedNodesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservationId` | string | no |  | The reserved node identifier filter value. Use this parameter to show only the reservation that matches the specified reservation ID. |
| `ReservedNodesOfferingId` | string | no |  | The offering identifier filter value. Use this parameter to show only purchased reservations matching the specified offering identifier. |
| `NodeType` | string | no |  | The node type filter value. Use this parameter to show only those reservations matching the specified node type. For more information, see [Supported node types](https://docs.aws.amazon.com/memorydb/latest/devguide/nodes.reserved.html#reserved-nodes-supported). |
| `Duration` | string | no |  | The duration filter value, specified in years or seconds. Use this parameter to show only reservations for this duration. |
| `OfferingType` | string | no |  | The offering type filter value. Use this parameter to show only the available offerings matching the specified offering type. Valid values: "All Upfront"\|"Partial Upfront"\| "No Upfront" |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxRecords value, a marker is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords. |

Response (`DescribeReservedNodesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords. |
| `ReservedNodes` | list<[ReservedNode](shapes-1.md#reservednode)> |  | Returns information about reserved nodes for this account, or about a specified reserved node. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ReservedNodeNotFoundFault`](shapes-1.md#reservednodenotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeReservedNodesOfferings`

- Lists available reserved node offerings.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeReservedNodesOfferings`
- CLI: `aws memorydb describe-reserved-nodes-offerings`
- boto3: `describe_reserved_nodes_offerings` (client `memorydb`)
- IAM actions: `memorydb:DescribeReservedNodesOfferings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ReservedNodesOfferings`, pageSize `MaxResults`

Request (`DescribeReservedNodesOfferingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedNodesOfferingId` | string | no |  | The offering identifier filter value. Use this parameter to show only the available offering that matches the specified reservation identifier. |
| `NodeType` | string | no |  | The node type for the reserved nodes. For more information, see [Supported node types](https://docs.aws.amazon.com/memorydb/latest/devguide/nodes.reserved.html#reserved-nodes-supported). |
| `Duration` | string | no |  | Duration filter value, specified in years or seconds. Use this parameter to show only reservations for a given duration. |
| `OfferingType` | string | no |  | The offering type filter value. Use this parameter to show only the available offerings matching the specified offering type. Valid values: "All Upfront"\|"Partial Upfront"\| "No Upfront" |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxRecords value, a marker is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords. |

Response (`DescribeReservedNodesOfferingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords. |
| `ReservedNodesOfferings` | list<[ReservedNodesOffering](shapes-1.md#reservednodesoffering)> |  | Lists available reserved node offerings. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ReservedNodesOfferingNotFoundFault`](shapes-1.md#reservednodesofferingnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeServiceUpdates`

- Returns details of the service updates.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeServiceUpdates`
- CLI: `aws memorydb describe-service-updates`
- boto3: `describe_service_updates` (client `memorydb`)
- IAM actions: `memorydb:DescribeServiceUpdates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ServiceUpdates`, pageSize `MaxResults`

Request (`DescribeServiceUpdatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceUpdateName` | string | no |  | The unique ID of the service update to describe. |
| `ClusterNames` | list<string> | no | length 0..20 | The list of cluster names to identify service updates to apply. |
| `Status` | list<[ServiceUpdateStatus](shapes-1.md#serviceupdatestatus)> | no | length 0..4 | The status(es) of the service updates to filter on. |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeServiceUpdatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |
| `ServiceUpdates` | list<[ServiceUpdate](shapes-1.md#serviceupdate)> |  | A list of service updates |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DescribeSnapshots`

- Returns information about cluster snapshots. By default, DescribeSnapshots lists all of your snapshots; it can optionally describe a single snapshot, or just the snapshots associated with a particular cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeSnapshots`
- CLI: `aws memorydb describe-snapshots`
- boto3: `describe_snapshots` (client `memorydb`)
- IAM actions: `memorydb:DescribeSnapshots`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Snapshots`, pageSize `MaxResults`

Request (`DescribeSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | no |  | A user-supplied cluster identifier. If this parameter is specified, only snapshots associated with that specific cluster are described. |
| `SnapshotName` | string | no |  | A user-supplied name of the snapshot. If this parameter is specified, only this named snapshot is described. |
| `Source` | string | no |  | If set to system, the output shows snapshots that were automatically created by MemoryDB. If set to user the output shows snapshots that were manually created. If omitted, the output shows both automatically and manually created snapshots. |
| `NextToken` | string | no |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `ShowDetail` | boolean | no |  | A Boolean value which if true, the shard configuration is included in the snapshot description. |

Response (`DescribeSnapshotsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |
| `Snapshots` | list<[Snapshot](shapes-1.md#snapshot)> |  | A list of snapshots. Each item in the list contains detailed information about one snapshot. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SnapshotNotFoundFault`](shapes-1.md#snapshotnotfoundfault)

### `DescribeSubnetGroups`

- Returns a list of subnet group descriptions. If a subnet group name is specified, the list contains only the description of that group.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeSubnetGroups`
- CLI: `aws memorydb describe-subnet-groups`
- boto3: `describe_subnet_groups` (client `memorydb`)
- IAM actions: `memorydb:DescribeSubnetGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SubnetGroups`, pageSize `MaxResults`

Request (`DescribeSubnetGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetGroupName` | string | no |  | The name of the subnet group to return details for. |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeSubnetGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |
| `SubnetGroups` | list<[SubnetGroup](shapes-1.md#subnetgroup)> |  | A list of subnet groups. Each element in the list contains detailed information about one group. |

Errors: [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SubnetGroupNotFoundFault`](shapes-1.md#subnetgroupnotfoundfault)

### `DescribeUsers`

- Returns a list of users.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.DescribeUsers`
- CLI: `aws memorydb describe-users`
- boto3: `describe_users` (client `memorydb`)
- IAM actions: `memorydb:DescribeUsers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Users`, pageSize `MaxResults`

Request (`DescribeUsersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The name of the user. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filter to determine the list of users to return. |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved. |
| `NextToken` | string | no |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeUsersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Users` | list<[User](shapes-1.md#user)> |  | A list of users. |
| `NextToken` | string |  | An optional argument to pass in case the total number of records exceeds the value of MaxResults. If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`UserNotFoundFault`](shapes-1.md#usernotfoundfault)

### `FailoverShard`

- Used to failover a shard. This API is designed for testing the behavior of your application in case of MemoryDB failover. It is not designed to be used as a production-level tool for initiating a failover to overcome a problem you may have with the cluster. Moreover, in certain conditions such as large scale operational events, Amazon may block this API.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.FailoverShard`
- CLI: `aws memorydb failover-shard`
- boto3: `failover_shard` (client `memorydb`)
- IAM actions: `memorydb:FailoverShard`

Request (`FailoverShardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes |  | The cluster being failed over. |
| `ShardName` | string | yes |  | The name of the shard. |

Response (`FailoverShardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  | The cluster being failed over. |

Errors: [`APICallRateForCustomerExceededFault`](shapes-1.md#apicallrateforcustomerexceededfault), [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidKMSKeyFault`](shapes-1.md#invalidkmskeyfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ShardNotFoundFault`](shapes-1.md#shardnotfoundfault), [`TestFailoverNotAvailableFault`](shapes-1.md#testfailovernotavailablefault)

### `ListAllowedMultiRegionClusterUpdates`

- Lists the allowed updates for a multi-Region cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.ListAllowedMultiRegionClusterUpdates`
- CLI: `aws memorydb list-allowed-multi-region-cluster-updates`
- boto3: `list_allowed_multi_region_cluster_updates` (client `memorydb`)
- IAM actions: `memorydb:ListAllowedMultiRegionClusterUpdates`

Request (`ListAllowedMultiRegionClusterUpdatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiRegionClusterName` | string | yes |  | The name of the multi-Region cluster. |

Response (`ListAllowedMultiRegionClusterUpdatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScaleUpNodeTypes` | list<string> |  | The node types that the cluster can be scaled up to. |
| `ScaleDownNodeTypes` | list<string> |  | The node types that the cluster can be scaled down to. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MultiRegionClusterNotFoundFault`](shapes-1.md#multiregionclusternotfoundfault)

### `ListAllowedNodeTypeUpdates`

- Lists all available node types that you can scale to from your cluster's current node type. When you use the UpdateCluster operation to scale your cluster, the value of the NodeType parameter must be one of the node types returned by this operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.ListAllowedNodeTypeUpdates`
- CLI: `aws memorydb list-allowed-node-type-updates`
- boto3: `list_allowed_node_type_updates` (client `memorydb`)
- IAM actions: `memorydb:ListAllowedNodeTypeUpdates`

Request (`ListAllowedNodeTypeUpdatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes |  | The name of the cluster you want to scale. MemoryDB uses the cluster name to identify the current node type being used by this cluster, and from that to create a list of node types you can scale up to. |

Response (`ListAllowedNodeTypeUpdatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScaleUpNodeTypes` | list<string> |  | A list node types which you can use to scale up your cluster. |
| `ScaleDownNodeTypes` | list<string> |  | A list node types which you can use to scale down your cluster. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `ListTags`

- Lists all tags currently on a named resource. A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and track your MemoryDB resources. For more information, see [Tagging your MemoryDB resources](https://docs.aws.amazon.com/MemoryDB/latest/devguide/Tagging-Resources.html).<br>When you add or remove tags from multi region clusters, you might not immediately see the latest effective tags in the ListTags API response due to it being eventually consistent specifically for multi region clusters. For more information, see [Tagging your MemoryDB resources](https://docs.aws.amazon.com/MemoryDB/latest/devguide/Tagging-Resources.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.ListTags`
- CLI: `aws memorydb list-tags`
- boto3: `list_tags` (client `memorydb`)
- IAM actions: `memorydb:ListTags`

Request (`ListTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource for which you want the list of tags. |

Response (`ListTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-1.md#tag)> | length 0..200 | A list of tags as key-value pairs. |

Errors: [`ACLNotFoundFault`](shapes-1.md#aclnotfoundfault), [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidARNFault`](shapes-1.md#invalidarnfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`MultiRegionClusterNotFoundFault`](shapes-1.md#multiregionclusternotfoundfault), [`MultiRegionParameterGroupNotFoundFault`](shapes-1.md#multiregionparametergroupnotfoundfault), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SnapshotNotFoundFault`](shapes-1.md#snapshotnotfoundfault), [`SubnetGroupNotFoundFault`](shapes-1.md#subnetgroupnotfoundfault), [`UserNotFoundFault`](shapes-1.md#usernotfoundfault)

### `PurchaseReservedNodesOffering`

- Allows you to purchase a reserved node offering. Reserved nodes are not eligible for cancellation and are non-refundable.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.PurchaseReservedNodesOffering`
- CLI: `aws memorydb purchase-reserved-nodes-offering`
- boto3: `purchase_reserved_nodes_offering` (client `memorydb`)
- IAM actions: `memorydb:PurchaseReservedNodesOffering`, `memorydb:TagResource`

Request (`PurchaseReservedNodesOfferingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedNodesOfferingId` | string | yes |  | The ID of the reserved node offering to purchase. |
| `ReservationId` | string | no |  | A customer-specified identifier to track this reservation. |
| `NodeCount` | integer | no |  | The number of node instances to reserve. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`PurchaseReservedNodesOfferingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservedNode` | [ReservedNode](shapes-1.md#reservednode) |  | Represents the output of a `PurchaseReservedNodesOffering` operation. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ReservedNodeAlreadyExistsFault`](shapes-1.md#reservednodealreadyexistsfault), [`ReservedNodeQuotaExceededFault`](shapes-1.md#reservednodequotaexceededfault), [`ReservedNodesOfferingNotFoundFault`](shapes-1.md#reservednodesofferingnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-1.md#tagquotaperresourceexceeded)

### `ResetParameterGroup`

- Modifies the parameters of a parameter group to the engine or system default value. You can reset specific parameters by submitting a list of parameter names. To reset the entire parameter group, specify the AllParameters and ParameterGroupName parameters.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.ResetParameterGroup`
- CLI: `aws memorydb reset-parameter-group`
- boto3: `reset_parameter_group` (client `memorydb`)
- IAM actions: `memorydb:ResetParameterGroup`

Request (`ResetParameterGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes |  | The name of the parameter group to reset. |
| `AllParameters` | boolean | no | model default `false` | If true, all parameters in the parameter group are reset to their default values. If false, only the parameters listed by ParameterNames are reset to their default values. |
| `ParameterNames` | list<string> | no |  | An array of parameter names to reset to their default values. If AllParameters is true, do not use ParameterNames. If AllParameters is false, you must specify the name of at least one parameter to reset. |

Response (`ResetParameterGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ParameterGroup` | [ParameterGroup](shapes-1.md#parametergroup) |  | The parameter group being reset. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterGroupStateFault`](shapes-1.md#invalidparametergroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `TagResource`

- Use this operation to add tags to a resource. A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and track all your MemoryDB resources. For more information, see [Tagging your MemoryDB resources](https://docs.aws.amazon.com/MemoryDB/latest/devguide/Tagging-Resources.html).<br>When you add tags to multi region clusters, you might not immediately see the latest effective tags in the ListTags API response due to it being eventually consistent specifically for multi region clusters. For more information, see [Tagging your MemoryDB resources](https://docs.aws.amazon.com/MemoryDB/latest/devguide/Tagging-Resources.html).<br>You can specify cost-allocation tags for your MemoryDB resources, Amazon generates a cost allocation report as a comma-separated value (CSV) file with your usage and costs aggregated by your tags. You can apply tags that represent business categories (such as cost centers, application names, or owners) to organize your costs across multiple services. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/MemoryDB/latest/devguide/tagging.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.TagResource`
- CLI: `aws memorydb tag-resource`
- boto3: `tag_resource` (client `memorydb`)
- IAM actions: `memorydb:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource to which the tags are to be added. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`TagResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-1.md#tag)> | length 0..200 | A list of tags as key-value pairs. |

Errors: [`ACLNotFoundFault`](shapes-1.md#aclnotfoundfault), [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidARNFault`](shapes-1.md#invalidarnfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MultiRegionClusterNotFoundFault`](shapes-1.md#multiregionclusternotfoundfault), [`MultiRegionParameterGroupNotFoundFault`](shapes-1.md#multiregionparametergroupnotfoundfault), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SnapshotNotFoundFault`](shapes-1.md#snapshotnotfoundfault), [`SubnetGroupNotFoundFault`](shapes-1.md#subnetgroupnotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-1.md#tagquotaperresourceexceeded), [`UserNotFoundFault`](shapes-1.md#usernotfoundfault)

### `UntagResource`

- Use this operation to remove tags on a resource. A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and track all your MemoryDB resources. For more information, see [Tagging your MemoryDB resources](https://docs.aws.amazon.com/MemoryDB/latest/devguide/Tagging-Resources.html).<br>When you remove tags from multi region clusters, you might not immediately see the latest effective tags in the ListTags API response due to it being eventually consistent specifically for multi region clusters. For more information, see [Tagging your MemoryDB resources](https://docs.aws.amazon.com/MemoryDB/latest/devguide/Tagging-Resources.html).<br>You can specify cost-allocation tags for your MemoryDB resources, Amazon generates a cost allocation report as a comma-separated value (CSV) file with your usage and costs aggregated by your tags. You can apply tags that represent business categories (such as cost centers, application names, or owners) to organize your costs across multiple services. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/MemoryDB/latest/devguide/tagging.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.UntagResource`
- CLI: `aws memorydb untag-resource`
- boto3: `untag_resource` (client `memorydb`)
- IAM actions: `memorydb:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource to which the tags are to be removed. |
| `TagKeys` | list<string> | yes |  | The list of keys of the tags that are to be removed. |

Response (`UntagResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The list of tags removed. |

Errors: [`ACLNotFoundFault`](shapes-1.md#aclnotfoundfault), [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidARNFault`](shapes-1.md#invalidarnfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MultiRegionClusterNotFoundFault`](shapes-1.md#multiregionclusternotfoundfault), [`MultiRegionParameterGroupNotFoundFault`](shapes-1.md#multiregionparametergroupnotfoundfault), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SnapshotNotFoundFault`](shapes-1.md#snapshotnotfoundfault), [`SubnetGroupNotFoundFault`](shapes-1.md#subnetgroupnotfoundfault), [`TagNotFoundFault`](shapes-1.md#tagnotfoundfault), [`UserNotFoundFault`](shapes-1.md#usernotfoundfault)

### `UpdateACL`

- Changes the list of users that belong to the Access Control List.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.UpdateACL`
- CLI: `aws memorydb update-acl`
- boto3: `update_acl` (client `memorydb`)
- IAM actions: `memorydb:UpdateAcl`

Request (`UpdateACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ACLName` | string | yes |  | The name of the Access Control List. |
| `UserNamesToAdd` | list<string> | no | length 1.. | The list of users to add to the Access Control List. |
| `UserNamesToRemove` | list<string> | no | length 1.. | The list of users to remove from the Access Control List. |

Response (`UpdateACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ACL` | [ACL](shapes-1.md#acl) |  | The updated Access Control List. |

Errors: [`ACLNotFoundFault`](shapes-1.md#aclnotfoundfault), [`DefaultUserRequired`](shapes-1.md#defaultuserrequired), [`DuplicateUserNameFault`](shapes-1.md#duplicateusernamefault), [`InvalidACLStateFault`](shapes-1.md#invalidaclstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`UserNotFoundFault`](shapes-1.md#usernotfoundfault)

### `UpdateCluster`

- Modifies the settings for a cluster. You can use this operation to change one or more cluster configuration settings by specifying the settings and the new values.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.UpdateCluster`
- CLI: `aws memorydb update-cluster`
- boto3: `update_cluster` (client `memorydb`)
- IAM actions: `memorydb:UpdateCluster`

Request (`UpdateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes |  | The name of the cluster to update. |
| `Description` | string | no |  | The description of the cluster to update. |
| `SecurityGroupIds` | list<string> | no |  | The SecurityGroupIds to update. |
| `MaintenanceWindow` | string | no |  | Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period.<br>Valid values for `ddd` are:<br>- `sun`<br>- `mon`<br>- `tue`<br>- `wed`<br>- `thu`<br>- `fri`<br>- `sat`<br>Example: `sun:23:00-mon:01:30` |
| `SnsTopicArn` | string | no |  | The SNS topic ARN to update. |
| `SnsTopicStatus` | string | no |  | The status of the Amazon SNS notification topic. Notifications are sent only if the status is active. |
| `ParameterGroupName` | string | no |  | The name of the parameter group to update. |
| `SnapshotWindow` | string | no |  | The daily time range (in UTC) during which MemoryDB begins taking a daily snapshot of your cluster. |
| `SnapshotRetentionLimit` | integer | no |  | The number of days for which MemoryDB retains automatic cluster snapshots before deleting them. For example, if you set SnapshotRetentionLimit to 5, a snapshot that was taken today is retained for 5 days before being deleted. |
| `NodeType` | string | no |  | A valid node type that you want to scale this cluster up or down to. |
| `Engine` | string | no |  | The name of the engine to be used for the cluster. |
| `EngineVersion` | string | no |  | The upgraded version of the engine to be run on the nodes. You can upgrade to a newer engine version, but you cannot downgrade to an earlier engine version. If you want to use an earlier engine version, you must delete the existing cluster and create it anew with the earlier engine version. |
| `ReplicaConfiguration` | [ReplicaConfigurationRequest](shapes-1.md#replicaconfigurationrequest) | no |  | The number of replicas that will reside in each shard. |
| `ShardConfiguration` | [ShardConfigurationRequest](shapes-1.md#shardconfigurationrequest) | no |  | The number of shards in the cluster. |
| `ACLName` | string | no | length 1..; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The Access Control List that is associated with the cluster. |
| `IpDiscovery` | [IpDiscovery](shapes-1.md#ipdiscovery) | no |  | The mechanism for discovering IP addresses for the cluster discovery protocol. Valid values are 'ipv4' or 'ipv6'. When set to 'ipv4', cluster discovery functions such as cluster slots, cluster shards, and cluster nodes will return IPv4 addresses for cluster nodes. When set to 'ipv6', the cluster discovery functions return IPv6 addresses for cluster nodes. The value must be compatible with the NetworkType parameter. If not specified, the default is 'ipv4'. |

Response (`UpdateClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  | The updated cluster. |

Errors: [`ACLNotFoundFault`](shapes-1.md#aclnotfoundfault), [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`ClusterQuotaForCustomerExceededFault`](shapes-1.md#clusterquotaforcustomerexceededfault), [`InvalidACLStateFault`](shapes-1.md#invalidaclstatefault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidKMSKeyFault`](shapes-1.md#invalidkmskeyfault), [`InvalidNodeStateFault`](shapes-1.md#invalidnodestatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`NodeQuotaForClusterExceededFault`](shapes-1.md#nodequotaforclusterexceededfault), [`NodeQuotaForCustomerExceededFault`](shapes-1.md#nodequotaforcustomerexceededfault), [`NoOperationFault`](shapes-1.md#nooperationfault), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`ShardsPerClusterQuotaExceededFault`](shapes-1.md#shardsperclusterquotaexceededfault)

### `UpdateMultiRegionCluster`

- Updates the configuration of an existing multi-Region cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.UpdateMultiRegionCluster`
- CLI: `aws memorydb update-multi-region-cluster`
- boto3: `update_multi_region_cluster` (client `memorydb`)
- IAM actions: `memorydb:UpdateMultiRegionCluster`

Request (`UpdateMultiRegionClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiRegionClusterName` | string | yes |  | The name of the multi-Region cluster to be updated. |
| `NodeType` | string | no |  | The new node type to be used for the multi-Region cluster. |
| `Description` | string | no |  | A new description for the multi-Region cluster. |
| `EngineVersion` | string | no |  | The new engine version to be used for the multi-Region cluster. |
| `ShardConfiguration` | [ShardConfigurationRequest](shapes-1.md#shardconfigurationrequest) | no |  |  |
| `MultiRegionParameterGroupName` | string | no |  | The new multi-Region parameter group to be associated with the cluster. |
| `UpdateStrategy` | [UpdateStrategy](shapes-1.md#updatestrategy) | no |  | The strategy to use for the update operation. Supported values are "coordinated" or "uncoordinated". |

Response (`UpdateMultiRegionClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MultiRegionCluster` | [MultiRegionCluster](shapes-1.md#multiregioncluster) |  | The status of updating the multi-Region cluster. |

Errors: [`InvalidMultiRegionClusterStateFault`](shapes-1.md#invalidmultiregionclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MultiRegionClusterNotFoundFault`](shapes-1.md#multiregionclusternotfoundfault), [`MultiRegionParameterGroupNotFoundFault`](shapes-1.md#multiregionparametergroupnotfoundfault)

### `UpdateParameterGroup`

- Updates the parameters of a parameter group. You can modify up to 20 parameters in a single request by submitting a list parameter name and value pairs.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.UpdateParameterGroup`
- CLI: `aws memorydb update-parameter-group`
- boto3: `update_parameter_group` (client `memorydb`)
- IAM actions: `memorydb:UpdateParameterGroup`

Request (`UpdateParameterGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes |  | The name of the parameter group to update. |
| `ParameterNameValues` | list<[ParameterNameValue](shapes-1.md#parameternamevalue)> | yes |  | An array of parameter names and values for the parameter update. You must supply at least one parameter name and value; subsequent arguments are optional. A maximum of 20 parameters may be updated per request. |

Response (`UpdateParameterGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ParameterGroup` | [ParameterGroup](shapes-1.md#parametergroup) |  | The updated parameter group |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterGroupStateFault`](shapes-1.md#invalidparametergroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `UpdateSubnetGroup`

- Updates a subnet group. For more information, see [Updating a subnet group](https://docs.aws.amazon.com/MemoryDB/latest/devguide/ubnetGroups.Modifying.html)
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.UpdateSubnetGroup`
- CLI: `aws memorydb update-subnet-group`
- boto3: `update_subnet_group` (client `memorydb`)
- IAM actions: `memorydb:UpdateSubnetGroup`

Request (`UpdateSubnetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetGroupName` | string | yes |  | The name of the subnet group |
| `Description` | string | no |  | A description of the subnet group |
| `SubnetIds` | list<string> | no |  | The EC2 subnet IDs for the subnet group. |

Response (`UpdateSubnetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubnetGroup` | [SubnetGroup](shapes-1.md#subnetgroup) |  | The updated subnet group |

Errors: [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SubnetGroupNotFoundFault`](shapes-1.md#subnetgroupnotfoundfault), [`SubnetInUse`](shapes-1.md#subnetinuse), [`SubnetNotAllowedFault`](shapes-1.md#subnetnotallowedfault), [`SubnetQuotaExceededFault`](shapes-1.md#subnetquotaexceededfault)

### `UpdateUser`

- Changes user password(s) and/or access string.
- HTTP: `POST /` with `X-Amz-Target: AmazonMemoryDB.UpdateUser`
- CLI: `aws memorydb update-user`
- boto3: `update_user` (client `memorydb`)
- IAM actions: `memorydb:UpdateUser`

Request (`UpdateUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The name of the user |
| `AuthenticationMode` | [AuthenticationMode](shapes-1.md#authenticationmode) | no |  | Denotes the user's authentication properties, such as whether it requires a password to authenticate. |
| `AccessString` | string | no | pattern `\S` | Access permissions string used for this user. |

Response (`UpdateUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `User` | [User](shapes-1.md#user) |  | The updated user |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidUserStateFault`](shapes-1.md#invaliduserstatefault), [`UserNotFoundFault`](shapes-1.md#usernotfoundfault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/memorydb/service/2021-01-01/memorydb-2021-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_memorydb.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/memorydb/2021-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/memorydb/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json
---

# Amazon ElastiCache operations (elasticache) (part 1/4)

## Signature / Usage

Operations of `elasticache` (sdkId `ElastiCache`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AddTagsToResource`

- A tag is a key-value pair where the key and value are case-sensitive. You can use tags to categorize and track all your ElastiCache resources. When you add or remove tags on replication groups, those actions will be replicated to all nodes in the replication group. For more information, see [Resource-level permissions](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/IAM.ResourceLevelPermissions.html).<br>For example, you can use cost-allocation tags to your ElastiCache resources, Amazon generates a cost allocation report as a comma-separated value (CSV) file with your usage and costs aggregated by your tags. You can apply tags that represent business categories (such as cost centers, application names, or owners) to organize your costs across multiple services.<br>For more information, see [Using Cost Allocation Tags in Amazon ElastiCache](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Tagging.html) in the ElastiCache User Guide.
- HTTP: `POST /` with `Action=AddTagsToResource`
- CLI: `aws elasticache add-tags-to-resource`
- boto3: `add_tags_to_resource` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`

Request (`AddTagsToResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The Amazon Resource Name (ARN) of the resource to which the tags are to be added, for example `arn:aws:elasticache:us-west-2:0123456789:cluster:myCluster` or `arn:aws:elasticache:us-west-2:0123456789:snapshot:mySnapshot`. ElastiCache resources are cluster and snapshot.<br>For more information about ARNs, see [Amazon Resource Names (ARNs) and Amazon Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes |  | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`TagListMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-2.md#tag)> |  | A list of tags as key-value pairs. |

Errors: [`CacheClusterNotFoundFault`](shapes-1.md#cacheclusternotfoundfault), [`CacheParameterGroupNotFoundFault`](shapes-1.md#cacheparametergroupnotfoundfault), [`CacheSecurityGroupNotFoundFault`](shapes-1.md#cachesecuritygroupnotfoundfault), [`CacheSubnetGroupNotFoundFault`](shapes-1.md#cachesubnetgroupnotfoundfault), [`GlobalReplicationGroupNotFoundFault`](shapes-1.md#globalreplicationgroupnotfoundfault), [`InvalidARNFault`](shapes-1.md#invalidarnfault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`InvalidServerlessCacheSnapshotStateFault`](shapes-1.md#invalidserverlesscachesnapshotstatefault), [`InvalidServerlessCacheStateFault`](shapes-1.md#invalidserverlesscachestatefault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault), [`ReservedCacheNodeNotFoundFault`](shapes-1.md#reservedcachenodenotfoundfault), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault), [`ServerlessCacheSnapshotNotFoundFault`](shapes-2.md#serverlesscachesnapshotnotfoundfault), [`SnapshotNotFoundFault`](shapes-2.md#snapshotnotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded), [`UserGroupNotFoundFault`](shapes-2.md#usergroupnotfoundfault), [`UserNotFoundFault`](shapes-2.md#usernotfoundfault)

Example from the model (`smithy.api#examples` of `AddTagsToResource`, lines 139-167 of the model file, verbatim): AddTagsToResource

```json
          {
            "title": "AddTagsToResource",
            "documentation": "Adds up to 10 tags, key/value pairs, to a cluster or snapshot resource.",
            "input": {
              "ResourceName": "arn:aws:elasticache:us-east-1:1234567890:cluster:my-mem-cluster",
              "Tags": [
                {
                  "Value": "20150202",
                  "Key": "APIVersion"
                },
                {
                  "Value": "ElastiCache",
                  "Key": "Service"
                }
              ]
            },
            "output": {
              "TagList": [
                {
                  "Value": "20150202",
                  "Key": "APIVersion"
                },
                {
                  "Value": "ElastiCache",
                  "Key": "Service"
                }
              ]
            }
          }
```

### `AuthorizeCacheSecurityGroupIngress`

- Allows network ingress to a cache security group. Applications using ElastiCache must be running on Amazon EC2, and Amazon EC2 security groups are used as the authorization mechanism.<br>Note:<br>You cannot authorize ingress from an Amazon EC2 security group in one region to an ElastiCache cluster in another region.
- HTTP: `POST /` with `Action=AuthorizeCacheSecurityGroupIngress`
- CLI: `aws elasticache authorize-cache-security-group-ingress`
- boto3: `authorize_cache_security_group_ingress` (client `elasticache`)
- IAM actions: `elasticache:AuthorizeCacheSecurityGroupIngress`

Request (`AuthorizeCacheSecurityGroupIngressMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheSecurityGroupName` | string | yes |  | The cache security group that allows network ingress. |
| `EC2SecurityGroupName` | string | yes |  | The Amazon EC2 security group to be authorized for ingress to the cache security group. |
| `EC2SecurityGroupOwnerId` | string | yes |  | The Amazon account number of the Amazon EC2 security group owner. Note that this is not the same thing as an Amazon access key ID - you must provide a valid Amazon account number for this parameter. |

Response (`AuthorizeCacheSecurityGroupIngressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheSecurityGroup` | [CacheSecurityGroup](shapes-1.md#cachesecuritygroup) |  |  |

Errors: [`AuthorizationAlreadyExistsFault`](shapes-1.md#authorizationalreadyexistsfault), [`CacheSecurityGroupNotFoundFault`](shapes-1.md#cachesecuritygroupnotfoundfault), [`InvalidCacheSecurityGroupStateFault`](shapes-1.md#invalidcachesecuritygroupstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

Example from the model (`smithy.api#examples` of `AuthorizeCacheSecurityGroupIngress`, lines 1832-1840 of the model file, verbatim): AuthorizeCacheCacheSecurityGroupIngress

```json
          {
            "title": "AuthorizeCacheCacheSecurityGroupIngress",
            "documentation": "Allows network ingress to a cache security group. Applications using ElastiCache must be running on Amazon EC2. Amazon EC2 security groups are used as the authorization mechanism.",
            "input": {
              "CacheSecurityGroupName": "my-sec-grp",
              "EC2SecurityGroupName": "my-ec2-sec-grp",
              "EC2SecurityGroupOwnerId": "1234567890"
            }
          }
```

### `BatchApplyUpdateAction`

- Apply the service update. For more information on service updates and applying them, see [Applying Service Updates](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/applying-updates.html).
- HTTP: `POST /` with `Action=BatchApplyUpdateAction`
- CLI: `aws elasticache batch-apply-update-action`
- boto3: `batch_apply_update_action` (client `elasticache`)
- IAM actions: `elasticache:BatchApplyUpdateAction`

Request (`BatchApplyUpdateActionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupIds` | list<string> | no | length 0..20 | The replication group IDs |
| `CacheClusterIds` | list<string> | no | length 0..20 | The cache cluster IDs |
| `ServiceUpdateName` | string | yes |  | The unique ID of the service update |

Response (`UpdateActionResultsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcessedUpdateActions` | list<[ProcessedUpdateAction](shapes-2.md#processedupdateaction)> |  | Update actions that have been processed successfully |
| `UnprocessedUpdateActions` | list<[UnprocessedUpdateAction](shapes-2.md#unprocessedupdateaction)> |  | Update actions that haven't been processed successfully |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUpdateNotFoundFault`](shapes-2.md#serviceupdatenotfoundfault)

### `BatchStopUpdateAction`

- Stop the service update. For more information on service updates and stopping them, see [Stopping Service Updates](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/stopping-self-service-updates.html).
- HTTP: `POST /` with `Action=BatchStopUpdateAction`
- CLI: `aws elasticache batch-stop-update-action`
- boto3: `batch_stop_update_action` (client `elasticache`)
- IAM actions: `elasticache:BatchStopUpdateAction`

Request (`BatchStopUpdateActionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupIds` | list<string> | no | length 0..20 | The replication group IDs |
| `CacheClusterIds` | list<string> | no | length 0..20 | The cache cluster IDs |
| `ServiceUpdateName` | string | yes |  | The unique ID of the service update |

Response (`UpdateActionResultsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcessedUpdateActions` | list<[ProcessedUpdateAction](shapes-2.md#processedupdateaction)> |  | Update actions that have been processed successfully |
| `UnprocessedUpdateActions` | list<[UnprocessedUpdateAction](shapes-2.md#unprocessedupdateaction)> |  | Update actions that haven't been processed successfully |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUpdateNotFoundFault`](shapes-2.md#serviceupdatenotfoundfault)

### `CompleteMigration`

- Completes the migration of data.
- HTTP: `POST /` with `Action=CompleteMigration`
- CLI: `aws elasticache complete-migration`
- boto3: `complete_migration` (client `elasticache`)
- IAM actions: `elasticache:CompleteMigration`

Request (`CompleteMigrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | no |  | The ID of the replication group to which data is being migrated. |
| `ServerlessCacheName` | string | no |  | The name of the serverless cache to which data is being migrated. |
| `Force` | boolean | no |  | Forces the migration to stop without ensuring that data is in sync. It is recommended to use this option only to abort the migration and not recommended when application wants to continue migration to ElastiCache. |

Response (`CompleteMigrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationGroup` | [ReplicationGroup](shapes-2.md#replicationgroup) |  |  |
| `ServerlessCache` | [ServerlessCache](shapes-2.md#serverlesscache) |  | Provides the details of the serverless cache for which the migration completed. |

Errors: [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`InvalidServerlessCacheStateFault`](shapes-1.md#invalidserverlesscachestatefault), [`MigrationHealthFault`](shapes-1.md#migrationhealthfault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault), [`ReplicationGroupNotUnderMigrationFault`](shapes-1.md#replicationgroupnotundermigrationfault), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault), [`ServerlessCacheNotUnderMigrationFault`](shapes-1.md#serverlesscachenotundermigrationfault)

### `CopyServerlessCacheSnapshot`

- Creates a copy of an existing serverless cache’s snapshot. Available for Valkey, Redis OSS and Serverless Memcached only.
- HTTP: `POST /` with `Action=CopyServerlessCacheSnapshot`
- CLI: `aws elasticache copy-serverless-cache-snapshot`
- boto3: `copy_serverless_cache_snapshot` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CopyServerlessCacheSnapshot`

Request (`CopyServerlessCacheSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceServerlessCacheSnapshotName` | string | yes |  | The identifier of the existing serverless cache’s snapshot to be copied. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `TargetServerlessCacheSnapshotName` | string | yes |  | The identifier for the snapshot to be created. Available for Valkey, Redis OSS and Serverless Memcached only. This value is stored as a lowercase string. |
| `KmsKeyId` | string | no |  | The identifier of the KMS key used to encrypt the target snapshot. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to the target snapshot resource. A tag is a key-value pair. Available for Valkey, Redis OSS and Serverless Memcached only. Default: NULL |

Response (`CopyServerlessCacheSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerlessCacheSnapshot` | [ServerlessCacheSnapshot](shapes-1.md#serverlesscachesnapshot) |  | The response for the attempt to copy the serverless cache snapshot. Available for Valkey, Redis OSS and Serverless Memcached only. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidServerlessCacheSnapshotStateFault`](shapes-1.md#invalidserverlesscachesnapshotstatefault), [`ServerlessCacheSnapshotAlreadyExistsFault`](shapes-1.md#serverlesscachesnapshotalreadyexistsfault), [`ServerlessCacheSnapshotNotFoundFault`](shapes-2.md#serverlesscachesnapshotnotfoundfault), [`ServerlessCacheSnapshotQuotaExceededFault`](shapes-2.md#serverlesscachesnapshotquotaexceededfault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded)

### `CopySnapshot`

- Makes a copy of an existing snapshot.<br>Note:<br>This operation is valid for Valkey or Redis OSS only.<br>Important:<br>Users or groups that have permissions to use the `CopySnapshot` operation can create their own Amazon S3 buckets and copy snapshots to it. To control access to your snapshots, use an IAM policy to control who has the ability to use the `CopySnapshot` operation. For more information about using IAM to control the use of ElastiCache operations, see [Exporting Snapshots](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups-exporting.html) and [Authentication & Access Control](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/IAM.html).<br>You could receive the following error messages.<br>Error Messages<br>- Error Message: The S3 bucket %s is outside of the region.<br>Solution: Create an Amazon S3 bucket in the same region as your snapshot. For more information, see [Step 1: Create an Amazon S3 Bucket](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups-exporting.html#backups-exporting-create-s3-bucket) in the ElastiCache User Guide.<br>- Error Message: The S3 bucket %s does not exist.<br>Solution: Create an Amazon S3 bucket in the same region as your snapshot. For more information, see [Step 1: Create an Amazon S3 Bucket](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups-exporting.html#backups-exporting-create-s3-bucket) in the ElastiCache User Guide.<br>- Error Message: The S3 bucket %s is not owned by the authenticated user.<br>Solution: Create an Amazon S3 bucket in the same region as your snapshot. For more information, see [Step 1: Create an Amazon S3 Bucket](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups-exporting.html#backups-exporting-create-s3-bucket) in the ElastiCache User Guide.<br>- Error Message: The authenticated user does not have sufficient permissions to perform the desired activity.<br>Solution: Contact your system administrator to get the needed permissions.<br>- Error Message: The S3 bucket %s already contains an object with key %s.<br>Solution: Give the `TargetSnapshotName` a new and unique value. If exporting a snapshot, you could alternatively create a new Amazon S3 bucket and use this same value for `TargetSnapshotName`.<br>- Error Message: ElastiCache has not been granted READ permissions %s on the S3 Bucket.<br>Solution: Add List and Read permissions on the bucket. For more information, see [Step 2: Grant ElastiCache Access to Your Amazon S3 Bucket](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups-exporting.html#backups-exporting-grant-access) in the ElastiCache User Guide.<br>- Error Message: ElastiCache has not been granted WRITE permissions %s on the S3 Bucket.<br>Solution: Add Upload/Delete permissions on the bucket. For more information, see [Step 2: Grant ElastiCache Access to Your Amazon S3 Bucket](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups-exporting.html#backups-exporting-grant-access) in the ElastiCache User Guide.<br>- Error Message: ElastiCache has not been granted READ_ACP permissions %s on the S3 Bucket.<br>Solution: Add View Permissions on the bucket. For more information, see [Step 2: Grant ElastiCache Access to Your Amazon S3 Bucket](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups-exporting.html#backups-exporting-grant-access) in the ElastiCache User Guide.
- HTTP: `POST /` with `Action=CopySnapshot`
- CLI: `aws elasticache copy-snapshot`
- boto3: `copy_snapshot` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CopySnapshot`

Request (`CopySnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceSnapshotName` | string | yes |  | The name of an existing snapshot from which to make a copy. |
| `TargetSnapshotName` | string | yes |  | A name for the snapshot copy. ElastiCache does not permit overwriting a snapshot, therefore this name must be unique within its context - ElastiCache or an Amazon S3 bucket if exporting. This value is stored as a lowercase string. |
| `TargetBucket` | string | no |  | The Amazon S3 bucket to which the snapshot is exported. This parameter is used only when exporting a snapshot for external access.<br>When using this parameter to export a snapshot, be sure Amazon ElastiCache has the needed permissions to this S3 bucket. For more information, see [Step 2: Grant ElastiCache Access to Your Amazon S3 Bucket](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups-exporting.html#backups-exporting-grant-access) in the Amazon ElastiCache User Guide.<br>For more information, see [Exporting a Snapshot](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups-exporting.html) in the Amazon ElastiCache User Guide. |
| `KmsKeyId` | string | no |  | The ID of the KMS key used to encrypt the target snapshot. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`CopySnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-2.md#snapshot) |  |  |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidSnapshotStateFault`](shapes-1.md#invalidsnapshotstatefault), [`SnapshotAlreadyExistsFault`](shapes-2.md#snapshotalreadyexistsfault), [`SnapshotNotFoundFault`](shapes-2.md#snapshotnotfoundfault), [`SnapshotQuotaExceededFault`](shapes-2.md#snapshotquotaexceededfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded)

Example from the model (`smithy.api#examples` of `CopySnapshot`, lines 3491-3529 of the model file, verbatim): CopySnapshot

```json
          {
            "title": "CopySnapshot",
            "documentation": "Copies a snapshot to a specified name.",
            "input": {
              "SourceSnapshotName": "my-snapshot",
              "TargetSnapshotName": "my-snapshot-copy",
              "TargetBucket": ""
            },
            "output": {
              "Snapshot": {
                "Engine": "redis",
                "CacheParameterGroupName": "default.redis3.2",
                "VpcId": "vpc-3820329f3",
                "CacheClusterId": "my-redis4",
                "SnapshotRetentionLimit": 7,
                "NumCacheNodes": 1,
                "SnapshotName": "my-snapshot-copy",
                "CacheClusterCreateTime": "2016-12-21T22:24:04.955Z",
                "AutoMinorVersionUpgrade": true,
                "PreferredAvailabilityZone": "us-east-1c",
                "SnapshotStatus": "creating",
                "SnapshotSource": "manual",
                "SnapshotWindow": "07:00-08:00",
                "EngineVersion": "3.2.4",
                "NodeSnapshots": [
                  {
                    "CacheSize": "3 MB",
                    "SnapshotCreateTime": "2016-12-28T07:00:52Z",
                    "CacheNodeId": "0001",
                    "CacheNodeCreateTime": "2016-12-21T22:24:04.955Z"
                  }
                ],
                "CacheSubnetGroupName": "default",
                "Port": 6379,
                "PreferredMaintenanceWindow": "tue:09:30-tue:10:30",
                "CacheNodeType": "cache.m3.large"
              }
            }
          }
```

### `CreateCacheCluster`

- Creates a cluster. All nodes in the cluster run the same protocol-compliant cache engine software, either Memcached, Valkey or Redis OSS.<br>This operation is not supported for Valkey or Redis OSS (cluster mode enabled) clusters.
- HTTP: `POST /` with `Action=CreateCacheCluster`
- CLI: `aws elasticache create-cache-cluster`
- boto3: `create_cache_cluster` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CreateCacheCluster`

Request (`CreateCacheClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheClusterId` | string | yes |  | The node group (shard) identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- A name must contain from 1 to 50 alphanumeric characters or hyphens.<br>- The first character must be a letter.<br>- A name cannot end with a hyphen or contain two consecutive hyphens. |
| `ReplicationGroupId` | string | no |  | The ID of the replication group to which this cluster should belong. If this parameter is specified, the cluster is added to the specified replication group as a read replica; otherwise, the cluster is a standalone primary that is not part of any replication group.<br>If the specified replication group is Multi-AZ enabled and the Availability Zone is not specified, the cluster is created in Availability Zones that provide the best spread of read replicas across Availability Zones.<br>Note:<br>This parameter is only valid if the `Engine` parameter is `redis`. |
| `AZMode` | [AZMode](shapes-1.md#azmode) | no |  | Specifies whether the nodes in this Memcached cluster are created in a single Availability Zone or created across multiple Availability Zones in the cluster's region.<br>This parameter is only supported for Memcached clusters.<br>If the `AZMode` and `PreferredAvailabilityZones` are not specified, ElastiCache assumes `single-az` mode. |
| `PreferredAvailabilityZone` | string | no |  | The EC2 Availability Zone in which the cluster is created.<br>All nodes belonging to this cluster are placed in the preferred Availability Zone. If you want to create your nodes across multiple Availability Zones, use `PreferredAvailabilityZones`.<br>Default: System chosen Availability Zone. |
| `PreferredAvailabilityZones` | list<string> | no |  | A list of the Availability Zones in which cache nodes are created. The order of the zones in the list is not important.<br>This option is only supported on Memcached.<br>Note:<br>If you are creating your cluster in an Amazon VPC (recommended) you can only locate nodes in Availability Zones that are associated with the subnets in the selected subnet group.<br>The number of Availability Zones listed must equal the value of `NumCacheNodes`.<br>If you want all the nodes in the same Availability Zone, use `PreferredAvailabilityZone` instead, or repeat the Availability Zone multiple times in the list.<br>Default: System chosen Availability Zones. |
| `NumCacheNodes` | integer | no |  | The initial number of cache nodes that the cluster has.<br>For clusters running Valkey or Redis OSS, this value must be 1. For clusters running Memcached, this value must be between 1 and 40.<br>If you need more than 40 nodes for your Memcached cluster, please fill out the ElastiCache Limit Increase Request form at [http://aws.amazon.com/contact-us/elasticache-node-limit-request/](http://aws.amazon.com/contact-us/elasticache-node-limit-request/). |
| `CacheNodeType` | string | no |  | The compute and memory capacity of the nodes in the node group (shard).<br>The following node types are supported by ElastiCache. Generally speaking, the current generation types provide more memory and computational power at lower cost when compared to their equivalent previous generation counterparts.<br>- General purpose:<br>- Current generation:<br>M7g node types: `cache.m7g.large`, `cache.m7g.xlarge`, `cache.m7g.2xlarge`, `cache.m7g.4xlarge`, `cache.m7g.8xlarge`, `cache.m7g.12xlarge`, `cache.m7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>M6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.m6g.large`, `cache.m6g.xlarge`, `cache.m6g.2xlarge`, `cache.m6g.4xlarge`, `cache.m6g.8xlarge`, `cache.m6g.12xlarge`, `cache.m6g.16xlarge`<br>M5 node types: `cache.m5.large`, `cache.m5.xlarge`, `cache.m5.2xlarge`, `cache.m5.4xlarge`, `cache.m5.12xlarge`, `cache.m5.24xlarge`<br>M4 node types: `cache.m4.large`, `cache.m4.xlarge`, `cache.m4.2xlarge`, `cache.m4.4xlarge`, `cache.m4.10xlarge`<br>T4g node types (available only for Redis OSS engine version 5.0.6 onward and Memcached engine version 1.5.16 onward): `cache.t4g.micro`, `cache.t4g.small`, `cache.t4g.medium`<br>T3 node types: `cache.t3.micro`, `cache.t3.small`, `cache.t3.medium`<br>T2 node types: `cache.t2.micro`, `cache.t2.small`, `cache.t2.medium`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>T1 node types: `cache.t1.micro`<br>M1 node types: `cache.m1.small`, `cache.m1.medium`, `cache.m1.large`, `cache.m1.xlarge`<br>M3 node types: `cache.m3.medium`, `cache.m3.large`, `cache.m3.xlarge`, `cache.m3.2xlarge`<br>- Compute optimized:<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>C1 node types: `cache.c1.xlarge`<br>- Memory optimized:<br>- Current generation:<br>R7g node types: `cache.r7g.large`, `cache.r7g.xlarge`, `cache.r7g.2xlarge`, `cache.r7g.4xlarge`, `cache.r7g.8xlarge`, `cache.r7g.12xlarge`, `cache.r7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>R6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.r6g.large`, `cache.r6g.xlarge`, `cache.r6g.2xlarge`, `cache.r6g.4xlarge`, `cache.r6g.8xlarge`, `cache.r6g.12xlarge`, `cache.r6g.16xlarge`<br>R5 node types: `cache.r5.large`, `cache.r5.xlarge`, `cache.r5.2xlarge`, `cache.r5.4xlarge`, `cache.r5.12xlarge`, `cache.r5.24xlarge`<br>R4 node types: `cache.r4.large`, `cache.r4.xlarge`, `cache.r4.2xlarge`, `cache.r4.4xlarge`, `cache.r4.8xlarge`, `cache.r4.16xlarge`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>M2 node types: `cache.m2.xlarge`, `cache.m2.2xlarge`, `cache.m2.4xlarge`<br>R3 node types: `cache.r3.large`, `cache.r3.xlarge`, `cache.r3.2xlarge`, `cache.r3.4xlarge`, `cache.r3.8xlarge`<br>Additional node type info<br>- All current generation instance types are created in Amazon VPC by default.<br>- Valkey or Redis OSS append-only files (AOF) are not supported for T1 or T2 instances.<br>- Valkey or Redis OSS Multi-AZ with automatic failover is not supported on T1 instances.<br>- The configuration variables `appendonly` and `appendfsync` are not supported on Valkey, or on Redis OSS version 2.8.22 and later. |
| `Engine` | string | no |  | The name of the cache engine to be used for this cluster.<br>Valid values for this parameter are: `memcached` \| `redis` |
| `EngineVersion` | string | no |  | The version number of the cache engine to be used for this cluster. To view the supported cache engine versions, use the DescribeCacheEngineVersions operation.<br>Important: You can upgrade to a newer engine version (see [Selecting a Cache Engine and Version](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SelectEngine.html#VersionManagement)), but you cannot downgrade to an earlier engine version. If you want to use an earlier engine version, you must delete the existing cluster or replication group and create it anew with the earlier engine version. |
| `CacheParameterGroupName` | string | no |  | The name of the parameter group to associate with this cluster. If this argument is omitted, the default parameter group for the specified engine is used. You cannot use any parameter group which has `cluster-enabled='yes'` when creating a cluster. |
| `CacheSubnetGroupName` | string | no |  | The name of the subnet group to be used for the cluster.<br>Use this parameter only when you are creating a cluster in an Amazon Virtual Private Cloud (Amazon VPC).<br>Important:<br>If you're going to launch your cluster in an Amazon VPC, you need to create a subnet group before you start creating a cluster. For more information, see [Subnets and Subnet Groups](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SubnetGroups.html). |
| `CacheSecurityGroupNames` | list<string> | no |  | A list of security group names to associate with this cluster.<br>Use this parameter only when you are creating a cluster outside of an Amazon Virtual Private Cloud (Amazon VPC). |
| `SecurityGroupIds` | list<string> | no |  | One or more VPC security groups associated with the cluster.<br>Use this parameter only when you are creating a cluster in an Amazon Virtual Private Cloud (Amazon VPC). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to this resource. |
| `SnapshotArns` | list<string> | no |  | A single-element string list containing an Amazon Resource Name (ARN) that uniquely identifies a Valkey or Redis OSS RDB snapshot file stored in Amazon S3. The snapshot file is used to populate the node group (shard). The Amazon S3 object name in the ARN cannot contain any commas.<br>Note:<br>This parameter is only valid if the `Engine` parameter is `redis`.<br>Example of an Amazon S3 ARN: `arn:aws:s3:::my_bucket/snapshot1.rdb` |
| `SnapshotName` | string | no |  | The name of a Valkey or Redis OSS snapshot from which to restore data into the new node group (shard). The snapshot status changes to `restoring` while the new node group (shard) is being created.<br>Note:<br>This parameter is only valid if the `Engine` parameter is `redis`. |
| `PreferredMaintenanceWindow` | string | no |  | Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period. |
| `Port` | integer | no |  | The port number on which each of the cache nodes accepts connections. |
| `NotificationTopicArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Simple Notification Service (SNS) topic to which notifications are sent.<br>Note:<br>The Amazon SNS topic owner must be the same as the cluster owner. |
| `AutoMinorVersionUpgrade` | boolean | no |  | If you are running Valkey 7.2 and above or Redis OSS engine version 6.0 and above, set this parameter to yes to opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous versions. |
| `SnapshotRetentionLimit` | integer | no |  | The number of days for which ElastiCache retains automatic snapshots before deleting them. For example, if you set `SnapshotRetentionLimit` to 5, a snapshot taken today is retained for 5 days before being deleted.<br>Note:<br>This parameter is only valid if the `Engine` parameter is `redis`.<br>Default: 0 (i.e., automatic backups are disabled for this cache cluster). |
| `SnapshotWindow` | string | no |  | The daily time range (in UTC) during which ElastiCache begins taking a daily snapshot of your node group (shard).<br>Example: `05:00-09:00`<br>If you do not specify this parameter, ElastiCache automatically chooses an appropriate time range.<br>Note:<br>This parameter is only valid if the `Engine` parameter is `redis`. |
| `AuthToken` | string | no |  | Reserved parameter. The password used to access a password protected server.<br>Password constraints:<br>- Must be only printable ASCII characters.<br>- Must be at least 16 characters and no more than 128 characters in length.<br>- The only permitted printable special characters are !, &, #, $, ^, \<, >, and -. Other printable special characters cannot be used in the AUTH token.<br>For more information, see [AUTH password](http://redis.io/commands/AUTH) at http://redis.io/commands/AUTH. |
| `OutpostMode` | [OutpostMode](shapes-1.md#outpostmode) | no |  | Specifies whether the nodes in the cluster are created in a single outpost or across multiple outposts. |
| `PreferredOutpostArn` | string | no |  | The outpost ARN in which the cache cluster is created. |
| `PreferredOutpostArns` | list<string> | no |  | The outpost ARNs in which the cache cluster is created. |
| `LogDeliveryConfigurations` | list<[LogDeliveryConfigurationRequest](shapes-1.md#logdeliveryconfigurationrequest)> | no |  | Specifies the destination, format and type of the logs. |
| `TransitEncryptionEnabled` | boolean | no |  | A flag that enables in-transit encryption when set to true. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | Must be either `ipv4` \| `ipv6` \| `dual_stack`. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 and Memcached engine version 1.6.6 and above on all instances built on the [Nitro system](http://aws.amazon.com/ec2/nitro/). |
| `IpDiscovery` | [IpDiscovery](shapes-1.md#ipdiscovery) | no |  | The network type you choose when modifying a cluster, either `ipv4` \| `ipv6`. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 and Memcached engine version 1.6.6 and above on all instances built on the [Nitro system](http://aws.amazon.com/ec2/nitro/). |

Response (`CreateCacheClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheCluster` | [CacheCluster](shapes-2.md#cachecluster) |  |  |

Errors: [`CacheClusterAlreadyExistsFault`](shapes-1.md#cacheclusteralreadyexistsfault), [`CacheParameterGroupNotFoundFault`](shapes-1.md#cacheparametergroupnotfoundfault), [`CacheSecurityGroupNotFoundFault`](shapes-1.md#cachesecuritygroupnotfoundfault), [`CacheSubnetGroupNotFoundFault`](shapes-1.md#cachesubnetgroupnotfoundfault), [`ClusterQuotaForCustomerExceededFault`](shapes-1.md#clusterquotaforcustomerexceededfault), [`InsufficientCacheClusterCapacityFault`](shapes-1.md#insufficientcacheclustercapacityfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`NodeQuotaForClusterExceededFault`](shapes-1.md#nodequotaforclusterexceededfault), [`NodeQuotaForCustomerExceededFault`](shapes-1.md#nodequotaforcustomerexceededfault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded)

Example from the model (`smithy.api#examples` of `CreateCacheCluster`, lines 3642-3677 of the model file, verbatim): CreateCacheCluster

```json
          {
            "title": "CreateCacheCluster",
            "documentation": "Creates a Memcached cluster with 2 nodes. ",
            "input": {
              "CacheClusterId": "my-memcached-cluster",
              "AZMode": "cross-az",
              "NumCacheNodes": 2,
              "CacheNodeType": "cache.r3.large",
              "Engine": "memcached",
              "EngineVersion": "1.4.24",
              "CacheSubnetGroupName": "default",
              "Port": 11211
            },
            "output": {
              "CacheCluster": {
                "Engine": "memcached",
                "CacheParameterGroup": {
                  "CacheNodeIdsToReboot": [],
                  "CacheParameterGroupName": "default.memcached1.4",
                  "ParameterApplyStatus": "in-sync"
                },
                "CacheClusterId": "my-memcached-cluster",
                "CacheSecurityGroups": [],
                "NumCacheNodes": 2,
                "AutoMinorVersionUpgrade": true,
                "CacheClusterStatus": "creating",
                "PreferredAvailabilityZone": "Multiple",
                "ClientDownloadLandingPage": "https://console.aws.amazon.com/elasticache/home#client-download:",
                "CacheSubnetGroupName": "default",
                "EngineVersion": "1.4.24",
                "PendingModifiedValues": {},
                "PreferredMaintenanceWindow": "wed:09:00-wed:10:00",
                "CacheNodeType": "cache.r3.large"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateCacheCluster`, lines 3678-3717 of the model file, verbatim): CreateCacheCluster

```json
          {
            "title": "CreateCacheCluster",
            "documentation": "Creates a Redis cluster with 1 node. ",
            "input": {
              "CacheClusterId": "my-redis",
              "PreferredAvailabilityZone": "us-east-1c",
              "NumCacheNodes": 1,
              "CacheNodeType": "cache.r3.larage",
              "Engine": "redis",
              "EngineVersion": "3.2.4",
              "CacheSubnetGroupName": "default",
              "Port": 6379,
              "SnapshotRetentionLimit": 7,
              "AutoMinorVersionUpgrade": true
            },
            "output": {
              "CacheCluster": {
                "Engine": "redis",
                "CacheParameterGroup": {
                  "CacheNodeIdsToReboot": [],
                  "CacheParameterGroupName": "default.redis3.2",
                  "ParameterApplyStatus": "in-sync"
                },
                "SnapshotRetentionLimit": 7,
                "CacheClusterId": "my-redis",
                "CacheSecurityGroups": [],
                "NumCacheNodes": 1,
                "SnapshotWindow": "10: 00-11: 00",
                "AutoMinorVersionUpgrade": true,
                "CacheClusterStatus": "creating",
                "PreferredAvailabilityZone": "us-east-1c",
                "ClientDownloadLandingPage": "https: //console.aws.amazon.com/elasticache/home#client-download: ",
                "CacheSubnetGroupName": "default",
                "EngineVersion": "3.2.4",
                "PendingModifiedValues": {},
                "PreferredMaintenanceWindow": "fri: 05: 30-fri: 06: 30",
                "CacheNodeType": "cache.m3.large"
              }
            }
          }
```

### `CreateCacheParameterGroup`

- Creates a new Amazon ElastiCache cache parameter group. An ElastiCache cache parameter group is a collection of parameters and their values that are applied to all of the nodes in any cluster or replication group using the CacheParameterGroup.<br>A newly created CacheParameterGroup is an exact duplicate of the default parameter group for the CacheParameterGroupFamily. To customize the newly created CacheParameterGroup you can change the values of specific parameters. For more information, see:<br>- [ModifyCacheParameterGroup](https://docs.aws.amazon.com/AmazonElastiCache/latest/APIReference/API_ModifyCacheParameterGroup.html) in the ElastiCache API Reference.<br>- [Parameters and Parameter Groups](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/ParameterGroups.html) in the ElastiCache User Guide.
- HTTP: `POST /` with `Action=CreateCacheParameterGroup`
- CLI: `aws elasticache create-cache-parameter-group`
- boto3: `create_cache_parameter_group` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CreateCacheParameterGroup`

Request (`CreateCacheParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheParameterGroupName` | string | yes |  | A user-specified name for the cache parameter group. This value is stored as a lowercase string. |
| `CacheParameterGroupFamily` | string | yes |  | The name of the cache parameter group family that the cache parameter group can be used with.<br>Valid values are: `valkey8` \| `valkey7` \| `memcached1.4` \| `memcached1.5` \| `memcached1.6` \| `redis2.6` \| `redis2.8` \| `redis3.2` \| `redis4.0` \| `redis5.0` \| `redis6.x` \| `redis7` |
| `Description` | string | yes |  | A user-specified description for the cache parameter group. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`CreateCacheParameterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheParameterGroup` | [CacheParameterGroup](shapes-1.md#cacheparametergroup) |  |  |

Errors: [`CacheParameterGroupAlreadyExistsFault`](shapes-1.md#cacheparametergroupalreadyexistsfault), [`CacheParameterGroupQuotaExceededFault`](shapes-1.md#cacheparametergroupquotaexceededfault), [`InvalidCacheParameterGroupStateFault`](shapes-1.md#invalidcacheparametergroupstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded)

Example from the model (`smithy.api#examples` of `CreateCacheParameterGroup`, lines 3954-3969 of the model file, verbatim): CreateCacheParameterGroup

```json
          {
            "title": "CreateCacheParameterGroup",
            "documentation": "Creates the Amazon ElastiCache parameter group custom-redis2-8.",
            "input": {
              "CacheParameterGroupName": "custom-redis2-8",
              "CacheParameterGroupFamily": "redis2.8",
              "Description": "Custom Redis 2.8 parameter group."
            },
            "output": {
              "CacheParameterGroup": {
                "CacheParameterGroupName": "custom-redis2-8",
                "CacheParameterGroupFamily": "redis2.8",
                "Description": "Custom Redis 2.8 parameter group."
              }
            }
          }
```

### `CreateCacheSecurityGroup`

- Creates a new cache security group. Use a cache security group to control access to one or more clusters.<br>Cache security groups are only used when you are creating a cluster outside of an Amazon Virtual Private Cloud (Amazon VPC). If you are creating a cluster inside of a VPC, use a cache subnet group instead. For more information, see [CreateCacheSubnetGroup](https://docs.aws.amazon.com/AmazonElastiCache/latest/APIReference/API_CreateCacheSubnetGroup.html).
- HTTP: `POST /` with `Action=CreateCacheSecurityGroup`
- CLI: `aws elasticache create-cache-security-group`
- boto3: `create_cache_security_group` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CreateCacheSecurityGroup`

Request (`CreateCacheSecurityGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheSecurityGroupName` | string | yes |  | A name for the cache security group. This value is stored as a lowercase string.<br>Constraints: Must contain no more than 255 alphanumeric characters. Cannot be the word "Default".<br>Example: `mysecuritygroup` |
| `Description` | string | yes |  | A description for the cache security group. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`CreateCacheSecurityGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheSecurityGroup` | [CacheSecurityGroup](shapes-1.md#cachesecuritygroup) |  |  |

Errors: [`CacheSecurityGroupAlreadyExistsFault`](shapes-1.md#cachesecuritygroupalreadyexistsfault), [`CacheSecurityGroupQuotaExceededFault`](shapes-1.md#cachesecuritygroupquotaexceededfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded)

Example from the model (`smithy.api#examples` of `CreateCacheSecurityGroup`, lines 4051-4058 of the model file, verbatim): CreateCacheSecurityGroup

```json
          {
            "title": "CreateCacheSecurityGroup",
            "documentation": "Creates an ElastiCache security group. ElastiCache security groups are only for clusters not running in an AWS VPC.",
            "input": {
              "CacheSecurityGroupName": "my-cache-sec-grp",
              "Description": "Example ElastiCache security group."
            }
          }
```

### `CreateCacheSubnetGroup`

- Creates a new cache subnet group.<br>Use this parameter only when you are creating a cluster in an Amazon Virtual Private Cloud (Amazon VPC).
- HTTP: `POST /` with `Action=CreateCacheSubnetGroup`
- CLI: `aws elasticache create-cache-subnet-group`
- boto3: `create_cache_subnet_group` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CreateCacheSubnetGroup`

Request (`CreateCacheSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheSubnetGroupName` | string | yes |  | A name for the cache subnet group. This value is stored as a lowercase string.<br>Constraints: Must contain no more than 255 alphanumeric characters or hyphens.<br>Example: `mysubnetgroup` |
| `CacheSubnetGroupDescription` | string | yes |  | A description for the cache subnet group. |
| `SubnetIds` | list<string> | yes |  | A list of VPC subnet IDs for the cache subnet group. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`CreateCacheSubnetGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheSubnetGroup` | [CacheSubnetGroup](shapes-2.md#cachesubnetgroup) |  |  |

Errors: [`CacheSubnetGroupAlreadyExistsFault`](shapes-1.md#cachesubnetgroupalreadyexistsfault), [`CacheSubnetGroupQuotaExceededFault`](shapes-1.md#cachesubnetgroupquotaexceededfault), [`CacheSubnetQuotaExceededFault`](shapes-1.md#cachesubnetquotaexceededfault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`SubnetNotAllowedFault`](shapes-2.md#subnetnotallowedfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded)

Example from the model (`smithy.api#examples` of `CreateCacheSubnetGroup`, lines 4135-4174 of the model file, verbatim): CreateCacheSubnet

```json
          {
            "title": "CreateCacheSubnet",
            "documentation": "Creates a new cache subnet group.",
            "input": {
              "CacheSubnetGroupName": "my-sn-grp2",
              "CacheSubnetGroupDescription": "Sample subnet group",
              "SubnetIds": [
                "subnet-6f28c982",
                "subnet-bcd382f3",
                "subnet-845b3e7c0"
              ]
            },
            "output": {
              "CacheSubnetGroup": {
                "VpcId": "vpc-91280df6",
                "CacheSubnetGroupDescription": "My subnet group.",
                "Subnets": [
                  {
                    "SubnetIdentifier": "subnet-6f28c982",
                    "SubnetAvailabilityZone": {
                      "Name": "us-east-1a"
                    }
                  },
                  {
                    "SubnetIdentifier": "subnet-bcd382f3",
                    "SubnetAvailabilityZone": {
                      "Name": "us-east-1c"
                    }
                  },
                  {
                    "SubnetIdentifier": "subnet-845b3e7c0",
                    "SubnetAvailabilityZone": {
                      "Name": "us-east-1b"
                    }
                  }
                ],
                "CacheSubnetGroupName": "my-sn-grp"
              }
            }
          }
```

### `CreateGlobalReplicationGroup`

- Global Datastore offers fully managed, fast, reliable and secure cross-region replication. Using Global Datastore with Valkey or Redis OSS, you can create cross-region read replica clusters for ElastiCache to enable low-latency reads and disaster recovery across regions. For more information, see [Replication Across Regions Using Global Datastore](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Redis-Global-Datastore.html).<br>- The GlobalReplicationGroupIdSuffix is the name of the Global datastore.<br>- The PrimaryReplicationGroupId represents the name of the primary cluster that accepts writes and will replicate updates to the secondary cluster.
- HTTP: `POST /` with `Action=CreateGlobalReplicationGroup`
- CLI: `aws elasticache create-global-replication-group`
- boto3: `create_global_replication_group` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CreateGlobalReplicationGroup`

Request (`CreateGlobalReplicationGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalReplicationGroupIdSuffix` | string | yes |  | The suffix name of a Global datastore. Amazon ElastiCache automatically applies a prefix to the Global datastore ID when it is created. Each Amazon Region has its own prefix. For instance, a Global datastore ID created in the US-West-1 region will begin with "dsdfu" along with the suffix name you provide. The suffix, combined with the auto-generated prefix, guarantees uniqueness of the Global datastore name across multiple regions.<br>For a full list of Amazon Regions and their respective Global datastore iD prefixes, see [Using the Amazon CLI with Global datastores](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Redis-Global-Datastores-CLI.html). |
| `GlobalReplicationGroupDescription` | string | no |  | Provides details of the Global datastore |
| `PrimaryReplicationGroupId` | string | yes |  | The name of the primary cluster that accepts writes and will replicate updates to the secondary cluster. This value is stored as a lowercase string. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`CreateGlobalReplicationGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalReplicationGroup` | [GlobalReplicationGroup](shapes-1.md#globalreplicationgroup) |  |  |

Errors: [`GlobalReplicationGroupAlreadyExistsFault`](shapes-1.md#globalreplicationgroupalreadyexistsfault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded)

### `CreateReplicationGroup`

- Creates a Valkey or Redis OSS (cluster mode disabled) or a Valkey or Redis OSS (cluster mode enabled) replication group.<br>This API can be used to create a standalone regional replication group or a secondary replication group associated with a Global datastore.<br>A Valkey or Redis OSS (cluster mode disabled) replication group is a collection of nodes, where one of the nodes is a read/write primary and the others are read-only replicas. Writes to the primary are asynchronously propagated to the replicas.<br>A Valkey or Redis OSS cluster-mode enabled cluster is comprised of from 1 to 90 shards (API/CLI: node groups). Each shard has a primary node and up to 5 read-only replica nodes. The configuration can range from 90 shards and 0 replicas to 15 shards and 5 replicas, which is the maximum number or replicas allowed.<br>The node or shard limit can be increased to a maximum of 500 per cluster if the Valkey or Redis OSS engine version is 5.0.6 or higher. For example, you can choose to configure a 500 node cluster that ranges between 83 shards (one primary and 5 replicas per shard) and 500 shards (single primary and no replicas). Make sure there are enough available IP addresses to accommodate the increase. Common pitfalls include the subnets in the subnet group have too small a CIDR range or the subnets are shared and heavily used by other clusters. For more information, see [Creating a Subnet Group](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SubnetGroups.Creating.html). For versions below 5.0.6, the limit is 250 per cluster.<br>To request a limit increase, see [Amazon Service Limits](https://docs.aws.amazon.com/general/latest/gr/aws_service_limits.html) and choose the limit type Nodes per cluster per instance type.<br>When a Valkey or Redis OSS (cluster mode disabled) replication group has been successfully created, you can add one or more read replicas to it, up to a total of 5 read replicas. If you need to increase or decrease the number of node groups (console: shards), you can use scaling. For more information, see [Scaling self-designed clusters](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Scaling.html) in the ElastiCache User Guide.<br>Note:<br>This operation is valid for Valkey and Redis OSS only.
- HTTP: `POST /` with `Action=CreateReplicationGroup`
- CLI: `aws elasticache create-replication-group`
- boto3: `create_replication_group` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CreateReplicationGroup`

Request (`CreateReplicationGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | yes |  | The replication group identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- A name must contain from 1 to 40 alphanumeric characters or hyphens.<br>- The first character must be a letter.<br>- A name cannot end with a hyphen or contain two consecutive hyphens. |
| `ReplicationGroupDescription` | string | yes |  | A user-created description for the replication group. |
| `GlobalReplicationGroupId` | string | no |  | The name of the Global datastore |
| `PrimaryClusterId` | string | no |  | The identifier of the cluster that serves as the primary for this replication group. This cluster must already exist and have a status of `available`.<br>This parameter is not required if `NumCacheClusters`, `NumNodeGroups`, or `ReplicasPerNodeGroup` is specified. |
| `AutomaticFailoverEnabled` | boolean | no |  | Specifies whether a read-only replica is automatically promoted to read/write primary if the existing primary fails.<br>`AutomaticFailoverEnabled` must be enabled for Valkey or Redis OSS (cluster mode enabled) replication groups.<br>Default: false |
| `MultiAZEnabled` | boolean | no |  | A flag indicating if you have Multi-AZ enabled to enhance fault tolerance. For more information, see [Minimizing Downtime: Multi-AZ](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/AutoFailover.html). |
| `NumCacheClusters` | integer | no |  | The number of clusters this replication group initially has.<br>This parameter is not used if there is more than one node group (shard). You should use `ReplicasPerNodeGroup` instead.<br>If `AutomaticFailoverEnabled` is `true`, the value of this parameter must be at least 2. If `AutomaticFailoverEnabled` is `false` you can omit this parameter (it will default to 1), or you can explicitly set it to a value between 2 and 6.<br>The maximum permitted value for `NumCacheClusters` is 6 (1 primary plus 5 replicas). |
| `PreferredCacheClusterAZs` | list<string> | no |  | A list of EC2 Availability Zones in which the replication group's clusters are created. The order of the Availability Zones in the list is the order in which clusters are allocated. The primary cluster is created in the first AZ in the list.<br>This parameter is not used if there is more than one node group (shard). You should use `NodeGroupConfiguration` instead.<br>Note:<br>If you are creating your replication group in an Amazon VPC (recommended), you can only locate clusters in Availability Zones associated with the subnets in the selected subnet group.<br>The number of Availability Zones listed must equal the value of `NumCacheClusters`.<br>Default: system chosen Availability Zones. |
| `NumNodeGroups` | integer | no |  | An optional parameter that specifies the number of node groups (shards) for this Valkey or Redis OSS (cluster mode enabled) replication group. For Valkey or Redis OSS (cluster mode disabled) either omit this parameter or set it to 1.<br>Default: 1 |
| `ReplicasPerNodeGroup` | integer | no |  | An optional parameter that specifies the number of replica nodes in each node group (shard). Valid values are 0 to 5. |
| `NodeGroupConfiguration` | list<[NodeGroupConfiguration](shapes-1.md#nodegroupconfiguration)> | no |  | A list of node group (shard) configuration options. Each node group (shard) configuration has the following members: `PrimaryAvailabilityZone`, `ReplicaAvailabilityZones`, `ReplicaCount`, and `Slots`.<br>If you're creating a Valkey or Redis OSS (cluster mode disabled) or a Valkey or Redis OSS (cluster mode enabled) replication group, you can use this parameter to individually configure each node group (shard), or you can omit this parameter. However, it is required when seeding a Valkey or Redis OSS (cluster mode enabled) cluster from a S3 rdb file. You must configure each node group (shard) using this parameter because you must specify the slots for each node group. |
| `CacheNodeType` | string | no |  | The compute and memory capacity of the nodes in the node group (shard).<br>The following node types are supported by ElastiCache. Generally speaking, the current generation types provide more memory and computational power at lower cost when compared to their equivalent previous generation counterparts.<br>- General purpose:<br>- Current generation:<br>M7g node types: `cache.m7g.large`, `cache.m7g.xlarge`, `cache.m7g.2xlarge`, `cache.m7g.4xlarge`, `cache.m7g.8xlarge`, `cache.m7g.12xlarge`, `cache.m7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>M6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.m6g.large`, `cache.m6g.xlarge`, `cache.m6g.2xlarge`, `cache.m6g.4xlarge`, `cache.m6g.8xlarge`, `cache.m6g.12xlarge`, `cache.m6g.16xlarge`<br>M5 node types: `cache.m5.large`, `cache.m5.xlarge`, `cache.m5.2xlarge`, `cache.m5.4xlarge`, `cache.m5.12xlarge`, `cache.m5.24xlarge`<br>M4 node types: `cache.m4.large`, `cache.m4.xlarge`, `cache.m4.2xlarge`, `cache.m4.4xlarge`, `cache.m4.10xlarge`<br>T4g node types (available only for Redis OSS engine version 5.0.6 onward and Memcached engine version 1.5.16 onward): `cache.t4g.micro`, `cache.t4g.small`, `cache.t4g.medium`<br>T3 node types: `cache.t3.micro`, `cache.t3.small`, `cache.t3.medium`<br>T2 node types: `cache.t2.micro`, `cache.t2.small`, `cache.t2.medium`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>T1 node types: `cache.t1.micro`<br>M1 node types: `cache.m1.small`, `cache.m1.medium`, `cache.m1.large`, `cache.m1.xlarge`<br>M3 node types: `cache.m3.medium`, `cache.m3.large`, `cache.m3.xlarge`, `cache.m3.2xlarge`<br>- Compute optimized:<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>C1 node types: `cache.c1.xlarge`<br>- Memory optimized:<br>- Current generation:<br>R7g node types: `cache.r7g.large`, `cache.r7g.xlarge`, `cache.r7g.2xlarge`, `cache.r7g.4xlarge`, `cache.r7g.8xlarge`, `cache.r7g.12xlarge`, `cache.r7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>R6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.r6g.large`, `cache.r6g.xlarge`, `cache.r6g.2xlarge`, `cache.r6g.4xlarge`, `cache.r6g.8xlarge`, `cache.r6g.12xlarge`, `cache.r6g.16xlarge`<br>R5 node types: `cache.r5.large`, `cache.r5.xlarge`, `cache.r5.2xlarge`, `cache.r5.4xlarge`, `cache.r5.12xlarge`, `cache.r5.24xlarge`<br>R4 node types: `cache.r4.large`, `cache.r4.xlarge`, `cache.r4.2xlarge`, `cache.r4.4xlarge`, `cache.r4.8xlarge`, `cache.r4.16xlarge`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>M2 node types: `cache.m2.xlarge`, `cache.m2.2xlarge`, `cache.m2.4xlarge`<br>R3 node types: `cache.r3.large`, `cache.r3.xlarge`, `cache.r3.2xlarge`, `cache.r3.4xlarge`, `cache.r3.8xlarge`<br>Additional node type info<br>- All current generation instance types are created in Amazon VPC by default.<br>- Valkey or Redis OSS append-only files (AOF) are not supported for T1 or T2 instances.<br>- Valkey or Redis OSS Multi-AZ with automatic failover is not supported on T1 instances.<br>- The configuration variables `appendonly` and `appendfsync` are not supported on Valkey, or on Redis OSS version 2.8.22 and later. |
| `Engine` | string | no |  | The name of the cache engine to be used for the clusters in this replication group. The value must be set to `valkey` or `redis`. |
| `EngineVersion` | string | no |  | The version number of the cache engine to be used for the clusters in this replication group. To view the supported cache engine versions, use the `DescribeCacheEngineVersions` operation.<br>Important: You can upgrade to a newer engine version (see [Selecting a Cache Engine and Version](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SelectEngine.html#VersionManagement)) in the ElastiCache User Guide, but you cannot downgrade to an earlier engine version. If you want to use an earlier engine version, you must delete the existing cluster or replication group and create it anew with the earlier engine version. |
| `CacheParameterGroupName` | string | no |  | The name of the parameter group to associate with this replication group. If this argument is omitted, the default cache parameter group for the specified engine is used.<br>If you are running Valkey or Redis OSS version 3.2.4 or later, only one node group (shard), and want to use a default parameter group, we recommend that you specify the parameter group by name.<br>- To create a Valkey or Redis OSS (cluster mode disabled) replication group, use `CacheParameterGroupName=default.redis3.2`.<br>- To create a Valkey or Redis OSS (cluster mode enabled) replication group, use `CacheParameterGroupName=default.redis3.2.cluster.on`. |
| `CacheSubnetGroupName` | string | no |  | The name of the cache subnet group to be used for the replication group.<br>Important:<br>If you're going to launch your cluster in an Amazon VPC, you need to create a subnet group before you start creating a cluster. For more information, see [Subnets and Subnet Groups](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SubnetGroups.html). |
| `CacheSecurityGroupNames` | list<string> | no |  | A list of cache security group names to associate with this replication group. |
| `SecurityGroupIds` | list<string> | no |  | One or more Amazon VPC security groups associated with this replication group.<br>Use this parameter only when you are creating a replication group in an Amazon Virtual Private Cloud (Amazon VPC). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to this resource. Tags are comma-separated key,value pairs (e.g. Key=`myKey`, Value=`myKeyValue`. You can include multiple tags as shown following: Key=`myKey`, Value=`myKeyValue` Key=`mySecondKey`, Value=`mySecondKeyValue`. Tags on replication groups will be replicated to all nodes. |
| `SnapshotArns` | list<string> | no |  | A list of Amazon Resource Names (ARN) that uniquely identify the Valkey or Redis OSS RDB snapshot files stored in Amazon S3. The snapshot files are used to populate the new replication group. The Amazon S3 object name in the ARN cannot contain any commas. The new replication group will have the number of node groups (console: shards) specified by the parameter NumNodeGroups or the number of node groups configured by NodeGroupConfiguration regardless of the number of ARNs specified here.<br>Example of an Amazon S3 ARN: `arn:aws:s3:::my_bucket/snapshot1.rdb` |
| `SnapshotName` | string | no |  | The name of a snapshot from which to restore data into the new replication group. The snapshot status changes to `restoring` while the new replication group is being created. |
| `PreferredMaintenanceWindow` | string | no |  | Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period.<br>Valid values for `ddd` are:<br>- `sun`<br>- `mon`<br>- `tue`<br>- `wed`<br>- `thu`<br>- `fri`<br>- `sat`<br>Example: `sun:23:00-mon:01:30` |
| `Port` | integer | no |  | The port number on which each member of the replication group accepts connections. |
| `NotificationTopicArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Simple Notification Service (SNS) topic to which notifications are sent.<br>Note:<br>The Amazon SNS topic owner must be the same as the cluster owner. |
| `AutoMinorVersionUpgrade` | boolean | no |  | If you are running Valkey 7.2 and above or Redis OSS engine version 6.0 and above, set this parameter to yes to opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous versions. |
| `SnapshotRetentionLimit` | integer | no |  | The number of days for which ElastiCache retains automatic snapshots before deleting them. For example, if you set `SnapshotRetentionLimit` to 5, a snapshot that was taken today is retained for 5 days before being deleted.<br>Default: 0 (i.e., automatic backups are disabled for this cluster). |
| `SnapshotWindow` | string | no |  | The daily time range (in UTC) during which ElastiCache begins taking a daily snapshot of your node group (shard).<br>Example: `05:00-09:00`<br>If you do not specify this parameter, ElastiCache automatically chooses an appropriate time range. |
| `AuthToken` | string | no |  | Reserved parameter. The password used to access a password protected server.<br>`AuthToken` can be specified only on replication groups where `TransitEncryptionEnabled` is `true`.<br>Important:<br>For HIPAA compliance, you must specify `TransitEncryptionEnabled` as `true`, an `AuthToken`, and a `CacheSubnetGroup`.<br>Password constraints:<br>- Must be only printable ASCII characters.<br>- Must be at least 16 characters and no more than 128 characters in length.<br>- The only permitted printable special characters are !, &, #, $, ^, \<, >, and -. Other printable special characters cannot be used in the AUTH token.<br>For more information, see [AUTH password](http://redis.io/commands/AUTH) at http://redis.io/commands/AUTH. |
| `TransitEncryptionEnabled` | boolean | no |  | A flag that enables in-transit encryption when set to `true`.<br>This parameter is valid only if the `Engine` parameter is `redis`, the `EngineVersion` parameter is `3.2.6`, `4.x` or later, and the cluster is being created in an Amazon VPC.<br>If you enable in-transit encryption, you must also specify a value for `CacheSubnetGroup`.<br>Required: Only available when creating a replication group in an Amazon VPC using Redis OSS version `3.2.6`, `4.x` or later.<br>Default: `false`<br>Important:<br>For HIPAA compliance, you must specify `TransitEncryptionEnabled` as `true`, an `AuthToken`, and a `CacheSubnetGroup`. |
| `AtRestEncryptionEnabled` | boolean | no |  | A flag that enables encryption at-rest on the replication group when set to `true`. In some cases, encryption at-rest may be enabled even when this value is false. Use `StorageEncryptionType` to view the effective encryption state of a cluster.<br>You cannot modify the value of `AtRestEncryptionEnabled` after the replication group is created.<br>Default: `true` when using Valkey, `false` when using Redis OSS |
| `KmsKeyId` | string | no |  | The ID of the KMS key used to encrypt the disk in the cluster. |
| `UserGroupIds` | list<string> | no | length 1.. | The user group to associate with the replication group. |
| `LogDeliveryConfigurations` | list<[LogDeliveryConfigurationRequest](shapes-1.md#logdeliveryconfigurationrequest)> | no |  | Specifies the destination, format and type of the logs. |
| `DataTieringEnabled` | boolean | no |  | Enables data tiering. Data tiering is only supported for replication groups using the r6gd node type. This parameter must be set to true when using r6gd nodes. For more information, see [Data tiering](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/data-tiering.html). |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | Must be either `ipv4` \| `ipv6` \| `dual_stack`. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 and Memcached engine version 1.6.6 and above on all instances built on the [Nitro system](http://aws.amazon.com/ec2/nitro/). |
| `IpDiscovery` | [IpDiscovery](shapes-1.md#ipdiscovery) | no |  | The network type you choose when creating a replication group, either `ipv4` \| `ipv6`. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all instances built on the [Nitro system](http://aws.amazon.com/ec2/nitro/). |
| `TransitEncryptionMode` | [TransitEncryptionMode](shapes-2.md#transitencryptionmode) | no |  | A setting that allows you to migrate your clients to use in-transit encryption, with no downtime.<br>When setting `TransitEncryptionEnabled` to `true`, you can set your `TransitEncryptionMode` to `preferred` in the same request, to allow both encrypted and unencrypted connections at the same time. Once you migrate all your Valkey or Redis OSS clients to use encrypted connections you can modify the value to `required` to allow encrypted connections only.<br>Setting `TransitEncryptionMode` to `required` is a two-step process that requires you to first set the `TransitEncryptionMode` to `preferred`, after that you can set `TransitEncryptionMode` to `required`.<br>This process will not trigger the replacement of the replication group. |
| `ClusterMode` | [ClusterMode](shapes-1.md#clustermode) | no |  | Enabled or Disabled. To modify cluster mode from Disabled to Enabled, you must first set the cluster mode to Compatible. Compatible mode allows your Valkey or Redis OSS clients to connect using both cluster mode enabled and cluster mode disabled. After you migrate all Valkey or Redis OSS clients to use cluster mode enabled, you can then complete cluster mode configuration and set the cluster mode to Enabled. |
| `ServerlessCacheSnapshotName` | string | no |  | The name of the snapshot used to create a replication group. Available for Valkey, Redis OSS only. |
| `Durability` | [Durability](shapes-1.md#durability) | no |  | Specifies the durability setting for the replication group. When set to `default`, the service determines the effective durability based on the engine version, cluster mode, and other parameters. The resolved setting is reflected in the `EffectiveDurability` property of the replication group. For more information, see [Durability](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/durability.html). |

Response (`CreateReplicationGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationGroup` | [ReplicationGroup](shapes-2.md#replicationgroup) |  |  |

Errors: [`CacheClusterNotFoundFault`](shapes-1.md#cacheclusternotfoundfault), [`CacheParameterGroupNotFoundFault`](shapes-1.md#cacheparametergroupnotfoundfault), [`CacheSecurityGroupNotFoundFault`](shapes-1.md#cachesecuritygroupnotfoundfault), [`CacheSubnetGroupNotFoundFault`](shapes-1.md#cachesubnetgroupnotfoundfault), [`ClusterQuotaForCustomerExceededFault`](shapes-1.md#clusterquotaforcustomerexceededfault), [`GlobalReplicationGroupNotFoundFault`](shapes-1.md#globalreplicationgroupnotfoundfault), [`InsufficientCacheClusterCapacityFault`](shapes-1.md#insufficientcacheclustercapacityfault), [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault), [`InvalidGlobalReplicationGroupStateFault`](shapes-1.md#invalidglobalreplicationgroupstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidUserGroupStateFault`](shapes-1.md#invalidusergroupstatefault), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`NodeGroupsPerReplicationGroupQuotaExceededFault`](shapes-1.md#nodegroupsperreplicationgroupquotaexceededfault), [`NodeQuotaForClusterExceededFault`](shapes-1.md#nodequotaforclusterexceededfault), [`NodeQuotaForCustomerExceededFault`](shapes-1.md#nodequotaforcustomerexceededfault), [`ReplicationGroupAlreadyExistsFault`](shapes-1.md#replicationgroupalreadyexistsfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded), [`UserGroupNotFoundFault`](shapes-2.md#usergroupnotfoundfault)

Example from the model (`smithy.api#examples` of `CreateReplicationGroup`, lines 4377-4405 of the model file, verbatim): CreateCacheReplicationGroup

```json
          {
            "title": "CreateCacheReplicationGroup",
            "documentation": "Creates a Redis replication group with 3 nodes.",
            "input": {
              "ReplicationGroupId": "my-redis-rg",
              "ReplicationGroupDescription": "A Redis replication group.",
              "AutomaticFailoverEnabled": true,
              "NumCacheClusters": 3,
              "CacheNodeType": "cache.m3.medium",
              "Engine": "redis",
              "EngineVersion": "2.8.24",
              "SnapshotRetentionLimit": 30
            },
            "output": {
              "ReplicationGroup": {
                "Status": "creating",
                "Description": "A Redis replication group.",
                "ReplicationGroupId": "my-redis-rg",
                "AutomaticFailover": "enabling",
                "SnapshottingClusterId": "my-redis-rg-002",
                "MemberClusters": [
                  "my-redis-rg-001",
                  "my-redis-rg-002",
                  "my-redis-rg-003"
                ],
                "PendingModifiedValues": {}
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateReplicationGroup`, lines 4406-4457 of the model file, verbatim): CreateReplicationGroup

```json
          {
            "title": "CreateReplicationGroup",
            "documentation": "Creates a Redis (cluster mode enabled) replication group with two shards. One shard has one read replica node and the other shard has two read replicas.",
            "input": {
              "ReplicationGroupId": "clustered-redis-rg",
              "ReplicationGroupDescription": "A multi-sharded replication group",
              "NumNodeGroups": 2,
              "NodeGroupConfiguration": [
                {
                  "Slots": "0-8999",
                  "PrimaryAvailabilityZone": "us-east-1c",
                  "ReplicaCount": 1,
                  "ReplicaAvailabilityZones": [
                    "us-east-1b"
                  ]
                },
                {
                  "Slots": "9000-16383",
                  "PrimaryAvailabilityZone": "us-east-1a",
                  "ReplicaCount": 2,
                  "ReplicaAvailabilityZones": [
                    "us-east-1a",
                    "us-east-1c"
                  ]
                }
              ],
              "CacheNodeType": "cache.m3.medium",
              "Engine": "redis",
              "EngineVersion": "3.2.4",
              "CacheParameterGroupName": "default.redis3.2.cluster.on",
              "AutoMinorVersionUpgrade": true,
              "SnapshotRetentionLimit": 8
            },
            "output": {
              "ReplicationGroup": {
                "Status": "creating",
                "Description": "Sharded replication group",
                "ReplicationGroupId": "clustered-redis-rg",
                "SnapshotRetentionLimit": 8,
                "AutomaticFailover": "enabled",
                "SnapshotWindow": "05:30-06:30",
                "MemberClusters": [
                  "rc-rg3-0001-001",
                  "rc-rg3-0001-002",
                  "rc-rg3-0002-001",
                  "rc-rg3-0002-002",
                  "rc-rg3-0002-003"
                ],
                "PendingModifiedValues": {}
              }
            }
          }
```

### `CreateServerlessCache`

- Creates a serverless cache.
- HTTP: `POST /` with `Action=CreateServerlessCache`
- CLI: `aws elasticache create-serverless-cache`
- boto3: `create_serverless_cache` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CreateServerlessCache`

Request (`CreateServerlessCacheRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheName` | string | yes |  | User-provided identifier for the serverless cache. This parameter is stored as a lowercase string. |
| `Description` | string | no |  | User-provided description for the serverless cache. The default is NULL, i.e. if no description is provided then an empty string will be returned. The maximum length is 255 characters. |
| `Engine` | string | yes |  | The name of the cache engine to be used for creating the serverless cache. |
| `MajorEngineVersion` | string | no |  | The version of the cache engine that will be used to create the serverless cache. |
| `CacheUsageLimits` | [CacheUsageLimits](shapes-1.md#cacheusagelimits) | no |  | Sets the cache usage limits for storage and ElastiCache Processing Units for the cache. |
| `KmsKeyId` | string | no |  | ARN of the customer managed key for encrypting the data at rest. If no KMS key is provided, a default service key is used. |
| `SecurityGroupIds` | list<string> | no |  | A list of the one or more VPC security groups to be associated with the serverless cache. The security group will authorize traffic access for the VPC end-point (private-link). If no other information is given this will be the VPC’s Default Security Group that is associated with the cluster VPC end-point. |
| `SnapshotArnsToRestore` | list<string> | no |  | The ARN(s) of the snapshot that the new serverless cache will be created from. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags (key, value) pairs to be added to the serverless cache resource. Default is NULL. |
| `UserGroupId` | string | no |  | The identifier of the UserGroup to be associated with the serverless cache. Available for Valkey and Redis OSS only. Default is NULL. |
| `SubnetIds` | list<string> | no |  | A list of the identifiers of the subnets where the VPC endpoint for the serverless cache will be deployed. All the subnetIds must belong to the same VPC. |
| `SnapshotRetentionLimit` | integer | no |  | The number of days for which ElastiCache retains automatic snapshots before deleting them. Available for Valkey, Redis OSS and Serverless Memcached only. The maximum value allowed is 35 days. |
| `DailySnapshotTime` | string | no |  | The daily time that snapshots will be created from the new serverless cache. By default this number is populated with 0, i.e. no snapshots will be created on an automatic daily basis. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The IP protocol version used by the serverless cache. Must be either `ipv4` \| `ipv6` \| `dual_stack`. `ipv6` is only supported with IPv6-only subnets. If not specified, defaults to `ipv4`, unless all provided subnets are IPv6-only, in which case it defaults to `ipv6`. |
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The connection type for the serverless cache. Must be either `vpc` \| `public`. Use `vpc` to access the cache through a VPC endpoint, or `public` to access the cache over the internet. If not specified, defaults to `vpc`. This value cannot be changed after the serverless cache is created. Setting this to `public` requires Valkey 9 or above. |
| `Integrations` | list<[IntegrationRequest](shapes-1.md#integrationrequest)> | no |  | Which serverless cache integrations to enable. Valid values are:<br>- `dynamodb` – DynamoDB integration.<br>DynamoDB integration requires the Valkey engine with a major engine version of 9 or above. If not specified, no integrations are enabled. |

Response (`CreateServerlessCacheResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerlessCache` | [ServerlessCache](shapes-2.md#serverlesscache) |  | The response for the attempt to create the serverless cache. |

Errors: [`InvalidCredentialsException`](shapes-1.md#invalidcredentialsexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidServerlessCacheStateFault`](shapes-1.md#invalidserverlesscachestatefault), [`InvalidUserGroupStateFault`](shapes-1.md#invalidusergroupstatefault), [`ServerlessCacheAlreadyExistsFault`](shapes-1.md#serverlesscachealreadyexistsfault), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault), [`ServerlessCacheQuotaForCustomerExceededFault`](shapes-1.md#serverlesscachequotaforcustomerexceededfault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded), [`UserGroupNotFoundFault`](shapes-2.md#usergroupnotfoundfault)

### `CreateServerlessCacheSnapshot`

- This API creates a copy of an entire ServerlessCache at a specific moment in time. Available for Valkey, Redis OSS and Serverless Memcached only.
- HTTP: `POST /` with `Action=CreateServerlessCacheSnapshot`
- CLI: `aws elasticache create-serverless-cache-snapshot`
- boto3: `create_serverless_cache_snapshot` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CreateServerlessCacheSnapshot`

Request (`CreateServerlessCacheSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheSnapshotName` | string | yes |  | The name for the snapshot being created. Must be unique for the customer account. Available for Valkey, Redis OSS and Serverless Memcached only. Must be between 1 and 255 characters. This value is stored as a lowercase string. |
| `ServerlessCacheName` | string | yes |  | The name of an existing serverless cache. The snapshot is created from this cache. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `KmsKeyId` | string | no |  | The ID of the KMS key used to encrypt the snapshot. Available for Valkey, Redis OSS and Serverless Memcached only. Default: NULL |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to the snapshot resource. A tag is a key-value pair. Available for Valkey, Redis OSS and Serverless Memcached only. |

Response (`CreateServerlessCacheSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerlessCacheSnapshot` | [ServerlessCacheSnapshot](shapes-1.md#serverlesscachesnapshot) |  | The state of a serverless cache snapshot at a specific point in time, to the millisecond. Available for Valkey, Redis OSS and Serverless Memcached only. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidServerlessCacheStateFault`](shapes-1.md#invalidserverlesscachestatefault), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault), [`ServerlessCacheSnapshotAlreadyExistsFault`](shapes-1.md#serverlesscachesnapshotalreadyexistsfault), [`ServerlessCacheSnapshotQuotaExceededFault`](shapes-2.md#serverlesscachesnapshotquotaexceededfault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded)

### `CreateSnapshot`

- Creates a copy of an entire cluster or replication group at a specific moment in time.<br>Note:<br>This operation is valid for Valkey or Redis OSS only.
- HTTP: `POST /` with `Action=CreateSnapshot`
- CLI: `aws elasticache create-snapshot`
- boto3: `create_snapshot` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CreateSnapshot`

Request (`CreateSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | no |  | The identifier of an existing replication group. The snapshot is created from this replication group. |
| `CacheClusterId` | string | no |  | The identifier of an existing cluster. The snapshot is created from this cluster. |
| `SnapshotName` | string | yes |  | A name for the snapshot being created. This value is stored as a lowercase string. |
| `KmsKeyId` | string | no |  | The ID of the KMS key used to encrypt the snapshot. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |

Response (`CreateSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-2.md#snapshot) |  |  |

Errors: [`CacheClusterNotFoundFault`](shapes-1.md#cacheclusternotfoundfault), [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault), [`SnapshotAlreadyExistsFault`](shapes-2.md#snapshotalreadyexistsfault), [`SnapshotFeatureNotSupportedFault`](shapes-2.md#snapshotfeaturenotsupportedfault), [`SnapshotQuotaExceededFault`](shapes-2.md#snapshotquotaexceededfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded)

Example from the model (`smithy.api#examples` of `CreateSnapshot`, lines 5025-5061 of the model file, verbatim): CreateSnapshot - NonClustered Redis, 2 read-replicas

```json
          {
            "title": "CreateSnapshot - NonClustered Redis, 2 read-replicas",
            "documentation": "Creates a snapshot of a non-clustered Redis cluster that has only three nodes, primary and two read-replicas. CacheClusterId must be a specific node in the cluster.",
            "input": {
              "CacheClusterId": "threenoderedis-001",
              "SnapshotName": "snapshot-2"
            },
            "output": {
              "Snapshot": {
                "Engine": "redis",
                "CacheParameterGroupName": "default.redis3.2",
                "VpcId": "vpc-73c3cd17",
                "CacheClusterId": "threenoderedis-001",
                "SnapshotRetentionLimit": 1,
                "NumCacheNodes": 1,
                "SnapshotName": "snapshot-2",
                "CacheClusterCreateTime": "2017-02-03T15:43:36.278Z",
                "AutoMinorVersionUpgrade": true,
                "PreferredAvailabilityZone": "us-west-2c",
                "SnapshotStatus": "creating",
                "SnapshotSource": "manual",
                "SnapshotWindow": "00:00-01:00",
                "EngineVersion": "3.2.4",
                "NodeSnapshots": [
                  {
                    "CacheSize": "",
                    "CacheNodeId": "0001",
                    "CacheNodeCreateTime": "2017-02-03T15:43:36.278Z"
                  }
                ],
                "CacheSubnetGroupName": "default",
                "Port": 6379,
                "PreferredMaintenanceWindow": "sat:08:00-sat:09:00",
                "CacheNodeType": "cache.m3.medium"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateSnapshot`, lines 5062-5098 of the model file, verbatim): CreateSnapshot - NonClustered Redis, no read-replicas

```json
          {
            "title": "CreateSnapshot - NonClustered Redis, no read-replicas",
            "documentation": "Creates a snapshot of a non-clustered Redis cluster that has only one node.",
            "input": {
              "CacheClusterId": "onenoderedis",
              "SnapshotName": "snapshot-1"
            },
            "output": {
              "Snapshot": {
                "Engine": "redis",
                "CacheParameterGroupName": "default.redis3.2",
                "VpcId": "vpc-73c3cd17",
                "CacheClusterId": "onenoderedis",
                "SnapshotRetentionLimit": 1,
                "NumCacheNodes": 1,
                "SnapshotName": "snapshot-1",
                "CacheClusterCreateTime": "2017-02-03T15:43:36.278Z",
                "AutoMinorVersionUpgrade": true,
                "PreferredAvailabilityZone": "us-west-2c",
                "SnapshotStatus": "creating",
                "SnapshotSource": "manual",
                "SnapshotWindow": "00:00-01:00",
                "EngineVersion": "3.2.4",
                "NodeSnapshots": [
                  {
                    "CacheSize": "",
                    "CacheNodeId": "0001",
                    "CacheNodeCreateTime": "2017-02-03T15:43:36.278Z"
                  }
                ],
                "CacheSubnetGroupName": "default",
                "Port": 6379,
                "PreferredMaintenanceWindow": "sat:08:00-sat:09:00",
                "CacheNodeType": "cache.m3.medium"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateSnapshot`, lines 5099-5138 of the model file, verbatim): CreateSnapshot-clustered Redis

```json
          {
            "title": "CreateSnapshot-clustered Redis",
            "documentation": "Creates a snapshot of a clustered Redis cluster that has 2 shards, each with a primary and 4 read-replicas.",
            "input": {
              "ReplicationGroupId": "clusteredredis",
              "SnapshotName": "snapshot-2x5"
            },
            "output": {
              "Snapshot": {
                "Engine": "redis",
                "CacheParameterGroupName": "default.redis3.2.cluster.on",
                "VpcId": "vpc-73c3cd17",
                "NodeSnapshots": [
                  {
                    "CacheSize": "",
                    "NodeGroupId": "0001"
                  },
                  {
                    "CacheSize": "",
                    "NodeGroupId": "0002"
                  }
                ],
                "NumNodeGroups": 2,
                "SnapshotName": "snapshot-2x5",
                "ReplicationGroupId": "clusteredredis",
                "AutoMinorVersionUpgrade": true,
                "SnapshotRetentionLimit": 1,
                "AutomaticFailover": "enabled",
                "SnapshotStatus": "creating",
                "SnapshotSource": "manual",
                "SnapshotWindow": "12:00-13:00",
                "EngineVersion": "3.2.4",
                "CacheSubnetGroupName": "default",
                "ReplicationGroupDescription": "Redis cluster with 2 shards.",
                "Port": 6379,
                "PreferredMaintenanceWindow": "mon:09:30-mon:10:30",
                "CacheNodeType": "cache.m3.medium"
              }
            }
          }
```

### `CreateUser`

- For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user. For more information, see [Using Role Based Access Control (RBAC)](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Clusters.RBAC.html).
- HTTP: `POST /` with `Action=CreateUser`
- CLI: `aws elasticache create-user`
- boto3: `create_user` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CreateUser`

Request (`CreateUserMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserId` | string | yes | length 1..; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The ID of the user. This value is stored as a lowercase string. |
| `UserName` | string | yes | length 1.. | The username of the user. |
| `Engine` | string | yes | pattern `^[a-zA-Z]*$` | The options are valkey or redis. |
| `Passwords` | list<string> | no | length 1.. | Passwords used for this user. You can create up to two passwords for each user. |
| `AccessString` | string | yes | pattern `\S` | Access permissions string used for this user. |
| `NoPasswordRequired` | boolean | no |  | Indicates a password is not required for this user. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. |
| `AuthenticationMode` | [AuthenticationMode](shapes-1.md#authenticationmode) | no |  | Specifies how to authenticate the user. |

Response (`User`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserId` | string |  | The ID of the user. |
| `UserName` | string |  | The username of the user. |
| `Status` | string |  | Indicates the user status. Can be "active", "modifying" or "deleting". |
| `Engine` | string | pattern `^[a-zA-Z]*$` | The options are valkey or redis. |
| `MinimumEngineVersion` | string |  | The minimum engine version required, which is Redis OSS 6.0 |
| `AccessString` | string |  | Access permissions string used for this user. |
| `UserGroupIds` | list<string> |  | Returns a list of the user group IDs the user belongs to. |
| `Authentication` | [Authentication](shapes-1.md#authentication) |  | Denotes whether the user requires a password to authenticate. |
| `ARN` | string |  | The Amazon Resource Name (ARN) of the user. |

Errors: [`DuplicateUserNameFault`](shapes-1.md#duplicateusernamefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded), [`UserAlreadyExistsFault`](shapes-2.md#useralreadyexistsfault), [`UserQuotaExceededFault`](shapes-2.md#userquotaexceededfault)

### `CreateUserGroup`

- For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user group. For more information, see [Using Role Based Access Control (RBAC)](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Clusters.RBAC.html)
- HTTP: `POST /` with `Action=CreateUserGroup`
- CLI: `aws elasticache create-user-group`
- boto3: `create_user_group` (client `elasticache`)
- IAM actions: `elasticache:AddTagsToResource`, `elasticache:CreateUserGroup`

Request (`CreateUserGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserGroupId` | string | yes |  | The ID of the user group. This value is stored as a lowercase string. |
| `Engine` | string | yes | pattern `^[a-zA-Z]*$` | Sets the engine listed in a user group. The options are valkey or redis. |
| `UserIds` | list<string> | no | length 1.. | The list of user IDs that belong to the user group. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. Available for Valkey and Redis OSS only. |

Response (`UserGroup`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserGroupId` | string |  | The ID of the user group. |
| `Status` | string |  | Indicates user group status. Can be "creating", "active", "modifying", "deleting". |
| `Engine` | string | pattern `^[a-zA-Z]*$` | The options are valkey or redis. |
| `UserIds` | list<string> |  | The list of user IDs that belong to the user group. |
| `MinimumEngineVersion` | string |  | The minimum engine version required, which is Redis OSS 6.0 |
| `PendingChanges` | [UserGroupPendingChanges](shapes-2.md#usergrouppendingchanges) |  | A list of updates being applied to the user group. |
| `ReplicationGroups` | list<string> |  | A list of replication groups that the user group can access. |
| `ServerlessCaches` | list<string> |  | Indicates which serverless caches the specified user group is associated with. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `ARN` | string |  | The Amazon Resource Name (ARN) of the user group. |

Errors: [`DefaultUserRequired`](shapes-1.md#defaultuserrequired), [`DuplicateUserNameFault`](shapes-1.md#duplicateusernamefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-2.md#tagquotaperresourceexceeded), [`UserGroupAlreadyExistsFault`](shapes-2.md#usergroupalreadyexistsfault), [`UserGroupQuotaExceededFault`](shapes-2.md#usergroupquotaexceededfault), [`UserNotFoundFault`](shapes-2.md#usernotfoundfault)

### `DecreaseNodeGroupsInGlobalReplicationGroup`

- Decreases the number of node groups in a Global datastore
- HTTP: `POST /` with `Action=DecreaseNodeGroupsInGlobalReplicationGroup`
- CLI: `aws elasticache decrease-node-groups-in-global-replication-group`
- boto3: `decrease_node_groups_in_global_replication_group` (client `elasticache`)
- IAM actions: `elasticache:DecreaseNodeGroupsInGlobalReplicationGroup`

Request (`DecreaseNodeGroupsInGlobalReplicationGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalReplicationGroupId` | string | yes |  | The name of the Global datastore |
| `NodeGroupCount` | integer | yes |  | The number of node groups (shards) that results from the modification of the shard configuration |
| `GlobalNodeGroupsToRemove` | list<string> | no |  | If the value of NodeGroupCount is less than the current number of node groups (shards), then either NodeGroupsToRemove or NodeGroupsToRetain is required. GlobalNodeGroupsToRemove is a list of NodeGroupIds to remove from the cluster. ElastiCache will attempt to remove all node groups listed by GlobalNodeGroupsToRemove from the cluster. |
| `GlobalNodeGroupsToRetain` | list<string> | no |  | If the value of NodeGroupCount is less than the current number of node groups (shards), then either NodeGroupsToRemove or NodeGroupsToRetain is required. GlobalNodeGroupsToRetain is a list of NodeGroupIds to retain from the cluster. ElastiCache will attempt to retain all node groups listed by GlobalNodeGroupsToRetain from the cluster. |
| `ApplyImmediately` | boolean | yes |  | Indicates that the shard reconfiguration process begins immediately. At present, the only permitted value for this parameter is true. |

Response (`DecreaseNodeGroupsInGlobalReplicationGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalReplicationGroup` | [GlobalReplicationGroup](shapes-1.md#globalreplicationgroup) |  |  |

Errors: [`GlobalReplicationGroupNotFoundFault`](shapes-1.md#globalreplicationgroupnotfoundfault), [`InvalidGlobalReplicationGroupStateFault`](shapes-1.md#invalidglobalreplicationgroupstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DecreaseReplicaCount`

- Dynamically decreases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication group or the number of replica nodes in one or more node groups (shards) of a Valkey or Redis OSS (cluster mode enabled) replication group. This operation is performed with no cluster down time.
- HTTP: `POST /` with `Action=DecreaseReplicaCount`
- CLI: `aws elasticache decrease-replica-count`
- boto3: `decrease_replica_count` (client `elasticache`)
- IAM actions: `elasticache:DecreaseReplicaCount`

Request (`DecreaseReplicaCountMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | yes |  | The id of the replication group from which you want to remove replica nodes. |
| `NewReplicaCount` | integer | no |  | The number of read replica nodes you want at the completion of this operation. For Valkey or Redis OSS (cluster mode disabled) replication groups, this is the number of replica nodes in the replication group. For Valkey or Redis OSS (cluster mode enabled) replication groups, this is the number of replica nodes in each of the replication group's node groups.<br>The minimum number of replicas in a shard or replication group is:<br>- Valkey or Redis OSS (cluster mode disabled)<br>- If Multi-AZ is enabled: 1<br>- If Multi-AZ is not enabled: 0<br>- Valkey or Redis OSS (cluster mode enabled): 0 (though you will not be able to failover to a replica if your primary node fails) |
| `ReplicaConfiguration` | list<[ConfigureShard](shapes-1.md#configureshard)> | no |  | A list of `ConfigureShard` objects that can be used to configure each shard in a Valkey or Redis OSS replication group. The `ConfigureShard` has three members: `NewReplicaCount`, `NodeGroupId`, and `PreferredAvailabilityZones`. |
| `ReplicasToRemove` | list<string> | no |  | A list of the node ids to remove from the replication group or node group (shard). |
| `ApplyImmediately` | boolean | yes |  | If `True`, the number of replica nodes is decreased immediately. `ApplyImmediately=False` is not currently supported. |

Response (`DecreaseReplicaCountResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationGroup` | [ReplicationGroup](shapes-2.md#replicationgroup) |  |  |

Errors: [`ClusterQuotaForCustomerExceededFault`](shapes-1.md#clusterquotaforcustomerexceededfault), [`InsufficientCacheClusterCapacityFault`](shapes-1.md#insufficientcacheclustercapacityfault), [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`NodeGroupsPerReplicationGroupQuotaExceededFault`](shapes-1.md#nodegroupsperreplicationgroupquotaexceededfault), [`NodeQuotaForCustomerExceededFault`](shapes-1.md#nodequotaforcustomerexceededfault), [`NoOperationFault`](shapes-1.md#nooperationfault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault)

### `DeleteCacheCluster`

- Deletes a previously provisioned cluster. `DeleteCacheCluster` deletes all associated cache nodes, node endpoints and the cluster itself. When you receive a successful response from this operation, Amazon ElastiCache immediately begins deleting the cluster; you cannot cancel or revert this operation.<br>This operation is not valid for:<br>- Valkey or Redis OSS (cluster mode enabled) clusters<br>- Valkey or Redis OSS (cluster mode disabled) clusters<br>- A cluster that is the last read replica of a replication group<br>- A cluster that is the primary node of a replication group<br>- A node group (shard) that has Multi-AZ mode enabled<br>- A cluster from a Valkey or Redis OSS (cluster mode enabled) replication group<br>- A cluster that is not in the `available` state
- HTTP: `POST /` with `Action=DeleteCacheCluster`
- CLI: `aws elasticache delete-cache-cluster`
- boto3: `delete_cache_cluster` (client `elasticache`)
- IAM actions: `elasticache:CreateSnapshot`, `elasticache:DeleteCacheCluster`

Request (`DeleteCacheClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheClusterId` | string | yes |  | The cluster identifier for the cluster to be deleted. This parameter is not case sensitive. |
| `FinalSnapshotIdentifier` | string | no |  | The user-supplied name of a final cluster snapshot. This is the unique name that identifies the snapshot. ElastiCache creates the snapshot, and then deletes the cluster immediately afterward. |

Response (`DeleteCacheClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheCluster` | [CacheCluster](shapes-2.md#cachecluster) |  |  |

Errors: [`CacheClusterNotFoundFault`](shapes-1.md#cacheclusternotfoundfault), [`InvalidCacheClusterStateFault`](shapes-1.md#invalidcacheclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`SnapshotAlreadyExistsFault`](shapes-2.md#snapshotalreadyexistsfault), [`SnapshotFeatureNotSupportedFault`](shapes-2.md#snapshotfeaturenotsupportedfault), [`SnapshotQuotaExceededFault`](shapes-2.md#snapshotquotaexceededfault)

Example from the model (`smithy.api#examples` of `DeleteCacheCluster`, lines 5701-5734 of the model file, verbatim): DeleteCacheCluster

```json
          {
            "title": "DeleteCacheCluster",
            "documentation": "Deletes an Amazon ElastiCache cluster.",
            "input": {
              "CacheClusterId": "my-memcached"
            },
            "output": {
              "CacheCluster": {
                "Engine": "memcached",
                "CacheParameterGroup": {
                  "CacheNodeIdsToReboot": [],
                  "CacheParameterGroupName": "default.memcached1.4",
                  "ParameterApplyStatus": "in-sync"
                },
                "CacheClusterId": "my-memcached",
                "PreferredAvailabilityZone": "Multiple",
                "ConfigurationEndpoint": {
                  "Port": 11211,
                  "Address": "my-memcached2.ameaqx.cfg.use1.cache.amazonaws.com"
                },
                "CacheSecurityGroups": [],
                "CacheClusterCreateTime": "2016-12-22T16:05:17.314Z",
                "AutoMinorVersionUpgrade": true,
                "CacheClusterStatus": "deleting",
                "NumCacheNodes": 2,
                "ClientDownloadLandingPage": "https://console.aws.amazon.com/elasticache/home#client-download:",
                "CacheSubnetGroupName": "default",
                "EngineVersion": "1.4.24",
                "PendingModifiedValues": {},
                "PreferredMaintenanceWindow": "tue:07:30-tue:08:30",
                "CacheNodeType": "cache.r3.large"
              }
            }
          }
```

### `DeleteCacheParameterGroup`

- Deletes the specified cache parameter group. You cannot delete a cache parameter group if it is associated with any cache clusters. You cannot delete the default cache parameter groups in your account.
- HTTP: `POST /` with `Action=DeleteCacheParameterGroup`
- CLI: `aws elasticache delete-cache-parameter-group`
- boto3: `delete_cache_parameter_group` (client `elasticache`)
- IAM actions: `elasticache:DeleteCacheParameterGroup`

Request (`DeleteCacheParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheParameterGroupName` | string | yes |  | The name of the cache parameter group to delete.<br>Note:<br>The specified cache security group must not be associated with any clusters. |

Response: none

Errors: [`CacheParameterGroupNotFoundFault`](shapes-1.md#cacheparametergroupnotfoundfault), [`InvalidCacheParameterGroupStateFault`](shapes-1.md#invalidcacheparametergroupstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

Example from the model (`smithy.api#examples` of `DeleteCacheParameterGroup`, lines 5797-5803 of the model file, verbatim): DeleteCacheParameterGroup

```json
          {
            "title": "DeleteCacheParameterGroup",
            "documentation": "Deletes the Amazon ElastiCache parameter group custom-mem1-4.",
            "input": {
              "CacheParameterGroupName": "custom-mem1-4"
            }
          }
```

### `DeleteCacheSecurityGroup`

- Deletes a cache security group.<br>Note:<br>You cannot delete a cache security group if it is associated with any clusters.
- HTTP: `POST /` with `Action=DeleteCacheSecurityGroup`
- CLI: `aws elasticache delete-cache-security-group`
- boto3: `delete_cache_security_group` (client `elasticache`)
- IAM actions: `elasticache:DeleteCacheSecurityGroup`

Request (`DeleteCacheSecurityGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheSecurityGroupName` | string | yes |  | The name of the cache security group to delete.<br>Note:<br>You cannot delete the default security group. |

Response: none

Errors: [`CacheSecurityGroupNotFoundFault`](shapes-1.md#cachesecuritygroupnotfoundfault), [`InvalidCacheSecurityGroupStateFault`](shapes-1.md#invalidcachesecuritygroupstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

Example from the model (`smithy.api#examples` of `DeleteCacheSecurityGroup`, lines 5849-5855 of the model file, verbatim): DeleteCacheSecurityGroup

```json
          {
            "title": "DeleteCacheSecurityGroup",
            "documentation": "Deletes a cache security group.",
            "input": {
              "CacheSecurityGroupName": "my-sec-group"
            }
          }
```

### `DeleteCacheSubnetGroup`

- Deletes a cache subnet group.<br>Note:<br>You cannot delete a default cache subnet group or one that is associated with any clusters.
- HTTP: `POST /` with `Action=DeleteCacheSubnetGroup`
- CLI: `aws elasticache delete-cache-subnet-group`
- boto3: `delete_cache_subnet_group` (client `elasticache`)
- IAM actions: `elasticache:DeleteCacheSubnetGroup`

Request (`DeleteCacheSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheSubnetGroupName` | string | yes |  | The name of the cache subnet group to delete.<br>Constraints: Must contain no more than 255 alphanumeric characters or hyphens. |

Response: none

Errors: [`CacheSubnetGroupInUse`](shapes-1.md#cachesubnetgroupinuse), [`CacheSubnetGroupNotFoundFault`](shapes-1.md#cachesubnetgroupnotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteCacheSubnetGroup`, lines 5895-5901 of the model file, verbatim): DeleteCacheSubnetGroup

```json
          {
            "title": "DeleteCacheSubnetGroup",
            "documentation": "Deletes the Amazon ElastiCache subnet group my-subnet-group.",
            "input": {
              "CacheSubnetGroupName": "my-subnet-group"
            }
          }
```

### `DeleteGlobalReplicationGroup`

- Deleting a Global datastore is a two-step process:<br>- First, you must DisassociateGlobalReplicationGroup to remove the secondary clusters in the Global datastore.<br>- Once the Global datastore contains only the primary cluster, you can use the `DeleteGlobalReplicationGroup` API to delete the Global datastore while retainining the primary cluster using `RetainPrimaryReplicationGroup=true`.<br>Since the Global Datastore has only a primary cluster, you can delete the Global Datastore while retaining the primary by setting `RetainPrimaryReplicationGroup=true`. The primary cluster is never deleted when deleting a Global Datastore. It can only be deleted when it no longer is associated with any Global Datastore.<br>When you receive a successful response from this operation, Amazon ElastiCache immediately begins deleting the selected resources; you cannot cancel or revert this operation.
- HTTP: `POST /` with `Action=DeleteGlobalReplicationGroup`
- CLI: `aws elasticache delete-global-replication-group`
- boto3: `delete_global_replication_group` (client `elasticache`)
- IAM actions: `elasticache:DeleteGlobalReplicationGroup`

Request (`DeleteGlobalReplicationGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalReplicationGroupId` | string | yes |  | The name of the Global datastore |
| `RetainPrimaryReplicationGroup` | boolean | yes |  | The primary replication group is retained as a standalone replication group. |

Response (`DeleteGlobalReplicationGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalReplicationGroup` | [GlobalReplicationGroup](shapes-1.md#globalreplicationgroup) |  |  |

Errors: [`GlobalReplicationGroupNotFoundFault`](shapes-1.md#globalreplicationgroupnotfoundfault), [`InvalidGlobalReplicationGroupStateFault`](shapes-1.md#invalidglobalreplicationgroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DeleteReplicationGroup`

- Deletes an existing replication group. By default, this operation deletes the entire replication group, including the primary/primaries and all of the read replicas. If the replication group has only one primary, you can optionally delete only the read replicas, while retaining the primary by setting `RetainPrimaryCluster=true`.<br>When you receive a successful response from this operation, Amazon ElastiCache immediately begins deleting the selected resources; you cannot cancel or revert this operation.<br>Note:<br>- `CreateSnapshot` permission is required to create a final snapshot. Without this permission, the API call will fail with an `Access Denied` exception.<br>- This operation is valid for Redis OSS only.
- HTTP: `POST /` with `Action=DeleteReplicationGroup`
- CLI: `aws elasticache delete-replication-group`
- boto3: `delete_replication_group` (client `elasticache`)
- IAM actions: `elasticache:CreateSnapshot`, `elasticache:DeleteReplicationGroup`

Request (`DeleteReplicationGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | yes |  | The identifier for the cluster to be deleted. This parameter is not case sensitive. |
| `RetainPrimaryCluster` | boolean | no |  | If set to `true`, all of the read replicas are deleted, but the primary node is retained. |
| `FinalSnapshotIdentifier` | string | no |  | The name of a final node group (shard) snapshot. ElastiCache creates the snapshot from the primary node in the cluster, rather than one of the replicas; this is to ensure that it captures the freshest data. After the final snapshot is taken, the replication group is immediately deleted. |

Response (`DeleteReplicationGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationGroup` | [ReplicationGroup](shapes-2.md#replicationgroup) |  |  |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidReplicationGroupStateFault`](shapes-1.md#invalidreplicationgroupstatefault), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault), [`SnapshotAlreadyExistsFault`](shapes-2.md#snapshotalreadyexistsfault), [`SnapshotFeatureNotSupportedFault`](shapes-2.md#snapshotfeaturenotsupportedfault), [`SnapshotQuotaExceededFault`](shapes-2.md#snapshotquotaexceededfault)

Example from the model (`smithy.api#examples` of `DeleteReplicationGroup`, lines 6014-6030 of the model file, verbatim): DeleteReplicationGroup

```json
          {
            "title": "DeleteReplicationGroup",
            "documentation": "Deletes the Amazon ElastiCache replication group my-redis-rg.",
            "input": {
              "ReplicationGroupId": "my-redis-rg",
              "RetainPrimaryCluster": false
            },
            "output": {
              "ReplicationGroup": {
                "Status": "deleting",
                "AutomaticFailover": "disabled",
                "Description": "simple redis cluster",
                "ReplicationGroupId": "my-redis-rg",
                "PendingModifiedValues": {}
              }
            }
          }
```

### `DeleteServerlessCache`

- Deletes a specified existing serverless cache.<br>Note:<br>`CreateServerlessCacheSnapshot` permission is required to create a final snapshot. Without this permission, the API call will fail with an `Access Denied` exception.
- HTTP: `POST /` with `Action=DeleteServerlessCache`
- CLI: `aws elasticache delete-serverless-cache`
- boto3: `delete_serverless_cache` (client `elasticache`)
- IAM actions: `elasticache:CreateServerlessCacheSnapshot`, `elasticache:DeleteServerlessCache`

Request (`DeleteServerlessCacheRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheName` | string | yes |  | The identifier of the serverless cache to be deleted. |
| `FinalSnapshotName` | string | no |  | Name of the final snapshot to be taken before the serverless cache is deleted. Available for Valkey, Redis OSS and Serverless Memcached only. Default: NULL, i.e. a final snapshot is not taken. |

Response (`DeleteServerlessCacheResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerlessCache` | [ServerlessCache](shapes-2.md#serverlesscache) |  | Provides the details of the specified serverless cache that is about to be deleted. |

Errors: [`InvalidCredentialsException`](shapes-1.md#invalidcredentialsexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidServerlessCacheStateFault`](shapes-1.md#invalidserverlesscachestatefault), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault), [`ServerlessCacheSnapshotAlreadyExistsFault`](shapes-1.md#serverlesscachesnapshotalreadyexistsfault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault)

### `DeleteServerlessCacheSnapshot`

- Deletes an existing serverless cache snapshot. Available for Valkey, Redis OSS and Serverless Memcached only.
- HTTP: `POST /` with `Action=DeleteServerlessCacheSnapshot`
- CLI: `aws elasticache delete-serverless-cache-snapshot`
- boto3: `delete_serverless_cache_snapshot` (client `elasticache`)
- IAM actions: `elasticache:DeleteServerlessCacheSnapshot`

Request (`DeleteServerlessCacheSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheSnapshotName` | string | yes |  | Idenfitier of the snapshot to be deleted. Available for Valkey, Redis OSS and Serverless Memcached only. |

Response (`DeleteServerlessCacheSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerlessCacheSnapshot` | [ServerlessCacheSnapshot](shapes-1.md#serverlesscachesnapshot) |  | The snapshot to be deleted. Available for Valkey, Redis OSS and Serverless Memcached only. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidServerlessCacheSnapshotStateFault`](shapes-1.md#invalidserverlesscachesnapshotstatefault), [`ServerlessCacheSnapshotNotFoundFault`](shapes-2.md#serverlesscachesnapshotnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault)

### `DeleteSnapshot`

- Deletes an existing snapshot. When you receive a successful response from this operation, ElastiCache immediately begins deleting the snapshot; you cannot cancel or revert this operation.<br>Note:<br>This operation is valid for Valkey or Redis OSS only.
- HTTP: `POST /` with `Action=DeleteSnapshot`
- CLI: `aws elasticache delete-snapshot`
- boto3: `delete_snapshot` (client `elasticache`)
- IAM actions: `elasticache:DeleteSnapshot`

Request (`DeleteSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotName` | string | yes |  | The name of the snapshot to be deleted. |

Response (`DeleteSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-2.md#snapshot) |  |  |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidSnapshotStateFault`](shapes-1.md#invalidsnapshotstatefault), [`SnapshotNotFoundFault`](shapes-2.md#snapshotnotfoundfault)

Example from the model (`smithy.api#examples` of `DeleteSnapshot`, lines 6226-6262 of the model file, verbatim): DeleteSnapshot

```json
          {
            "title": "DeleteSnapshot",
            "documentation": "Deletes the Redis snapshot snapshot-20160822.",
            "input": {
              "SnapshotName": "snapshot-20161212"
            },
            "output": {
              "Snapshot": {
                "Engine": "redis",
                "CacheParameterGroupName": "default.redis3.2",
                "VpcId": "vpc-91280df6",
                "CacheClusterId": "my-redis5",
                "SnapshotRetentionLimit": 7,
                "NumCacheNodes": 1,
                "SnapshotName": "snapshot-20161212",
                "CacheClusterCreateTime": "2016-12-21T22:27:12.543Z",
                "AutoMinorVersionUpgrade": true,
                "PreferredAvailabilityZone": "us-east-1c",
                "SnapshotStatus": "deleting",
                "SnapshotSource": "manual",
                "SnapshotWindow": "10:00-11:00",
                "EngineVersion": "3.2.4",
                "NodeSnapshots": [
                  {
                    "CacheSize": "3 MB",
                    "SnapshotCreateTime": "2016-12-21T22:30:26Z",
                    "CacheNodeId": "0001",
                    "CacheNodeCreateTime": "2016-12-21T22:27:12.543Z"
                  }
                ],
                "CacheSubnetGroupName": "default",
                "Port": 6379,
                "PreferredMaintenanceWindow": "fri:05:30-fri:06:30",
                "CacheNodeType": "cache.m3.large"
              }
            }
          }
```

### `DeleteUser`

- For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user. The user will be removed from all user groups and in turn removed from all replication groups. For more information, see [Using Role Based Access Control (RBAC)](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Clusters.RBAC.html).
- HTTP: `POST /` with `Action=DeleteUser`
- CLI: `aws elasticache delete-user`
- boto3: `delete_user` (client `elasticache`)
- IAM actions: `elasticache:DeleteUser`

Request (`DeleteUserMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserId` | string | yes | length 1..; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The ID of the user. |

Response (`User`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserId` | string |  | The ID of the user. |
| `UserName` | string |  | The username of the user. |
| `Status` | string |  | Indicates the user status. Can be "active", "modifying" or "deleting". |
| `Engine` | string | pattern `^[a-zA-Z]*$` | The options are valkey or redis. |
| `MinimumEngineVersion` | string |  | The minimum engine version required, which is Redis OSS 6.0 |
| `AccessString` | string |  | Access permissions string used for this user. |
| `UserGroupIds` | list<string> |  | Returns a list of the user group IDs the user belongs to. |
| `Authentication` | [Authentication](shapes-1.md#authentication) |  | Denotes whether the user requires a password to authenticate. |
| `ARN` | string |  | The Amazon Resource Name (ARN) of the user. |

Errors: [`DefaultUserAssociatedToUserGroupFault`](shapes-1.md#defaultuserassociatedtousergroupfault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidUserStateFault`](shapes-1.md#invaliduserstatefault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`UserNotFoundFault`](shapes-2.md#usernotfoundfault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticache.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/elasticache/2015-02-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elasticache/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

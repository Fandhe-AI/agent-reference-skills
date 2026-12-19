---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/redshift/service/2012-12-01/redshift-2012-12-01.json
---

# Amazon Redshift operations (redshift) (part 3/3)

## Signature / Usage

Operations of `redshift` (sdkId `Redshift`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ModifyCluster`, built from the `awsQuery` protocol (`Action` and the service `version`); no values or body.

```http
POST / HTTP/1.1

Action=ModifyCluster&Version=2012-12-01
```

## Options / Props

### `ModifyCluster`

- Modifies the settings for a cluster.<br>You can also change node type and the number of nodes to scale up or down the cluster. When resizing a cluster, you must specify both the number of nodes and the node type even if one of the parameters does not change.<br>You can add another security or parameter group, or change the admin user password. Resetting a cluster password or modifying the security groups associated with a cluster do not need a reboot. However, modifying a parameter group requires a reboot for parameters to take effect. For more information about managing clusters, go to [Amazon Redshift Clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html) in the Amazon Redshift Cluster Management Guide.<br>VPC Block Public Access (BPA) enables you to block resources in VPCs and subnets that you own in a Region from reaching or being reached from the internet through internet gateways and egress-only internet gateways. If a subnet group for a provisioned cluster is in an account with VPC BPA turned on, the following capabilities are blocked:<br>- Creating a public cluster<br>- Restoring a public cluster<br>- Modifying a private cluster to be public<br>- Adding a subnet with VPC BPA turned on to the subnet group when there's at least one public cluster within the group<br>For more information about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=ModifyCluster`
- CLI: `aws redshift modify-cluster`
- boto3: `modify_cluster` (client `redshift`)
- IAM actions: `redshift:ModifyCluster`

Request (`ModifyClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier of the cluster to be modified.<br>Example: `examplecluster` |
| `ClusterType` | string | no | length 0..2147483647 | The new cluster type.<br>When you submit your cluster resize request, your existing cluster goes into a read-only mode. After Amazon Redshift provisions a new cluster based on your resize requirements, there will be outage for a period while the old cluster is deleted and your connection is switched to the new cluster. You can use DescribeResize to track the progress of the resize request.<br>Valid Values: `multi-node \| single-node` |
| `NodeType` | string | no | length 0..2147483647 | The new node type of the cluster. If you specify a new node type, you must also specify the number of nodes parameter.<br>For more information about resizing clusters, go to [Resizing Clusters in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/rs-resize-tutorial.html) in the Amazon Redshift Cluster Management Guide.<br>Valid Values: `dc2.large` \| `dc2.8xlarge` \| `rg.large` \| `rg.xlarge` \| `rg.4xlarge` \| `rg.12xlarge` \| `ra3.large` \| `ra3.xlplus` \| `ra3.4xlarge` \| `ra3.16xlarge` |
| `NumberOfNodes` | integer | no |  | The new number of nodes of the cluster. If you specify a new number of nodes, you must also specify the node type parameter.<br>For more information about resizing clusters, go to [Resizing Clusters in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/rs-resize-tutorial.html) in the Amazon Redshift Cluster Management Guide.<br>Valid Values: Integer greater than `0`. |
| `ClusterSecurityGroups` | list<string> | no |  | A list of cluster security groups to be authorized on this cluster. This change is asynchronously applied as soon as possible.<br>Security groups currently associated with the cluster, and not in the list of groups to apply, will be revoked from the cluster.<br>Constraints:<br>- Must be 1 to 255 alphanumeric characters or hyphens<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of virtual private cloud (VPC) security groups to be associated with the cluster. This change is asynchronously applied as soon as possible. |
| `MasterUserPassword` | string | no | sensitive | The new password for the cluster admin user. This change is asynchronously applied as soon as possible. Between the time of the request and the completion of the request, the `MasterUserPassword` element exists in the `PendingModifiedValues` element of the operation response.<br>You can't use `MasterUserPassword` if `ManageMasterPassword` is `true`.<br>If your admin user account is locked, this operation also unlocks your account and resets the failed-login counter. This option is available only when account lockout security is enabled for the cluster.<br>Note:<br>Operations never return the password, so this operation provides a way to regain access to the admin user account for a cluster if the password is lost.<br>Default: Uses existing setting.<br>Constraints:<br>- Must be between 8 and 64 characters in length.<br>- Must contain at least one uppercase letter.<br>- Must contain at least one lowercase letter.<br>- Must contain one number.<br>- Can be any printable ASCII character (ASCII code 33-126) except `'` (single quote), `"` (double quote), `\`, `/`, or `@`. |
| `ClusterParameterGroupName` | string | no | length 0..2147483647 | The name of the cluster parameter group to apply to this cluster. This change is applied only after the cluster is rebooted. To reboot a cluster use RebootCluster.<br>Default: Uses existing setting.<br>Constraints: The cluster parameter group must be in the same parameter group family that matches the cluster version. |
| `AutomatedSnapshotRetentionPeriod` | integer | no |  | The number of days that automated snapshots are retained. If the value is 0, automated snapshots are disabled. Even if automated snapshots are disabled, you can still create manual snapshots when you want with CreateClusterSnapshot.<br>If you decrease the automated snapshot retention period from its current value, existing automated snapshots that fall outside of the new retention period will be immediately deleted.<br>You can't disable automated snapshots for RG or RA3 node types. Set the automated retention period from 1-35 days.<br>Default: Uses existing setting.<br>Constraints: Must be a value from 0 to 35. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The default for number of days that a newly created manual snapshot is retained. If the value is -1, the manual snapshot is retained indefinitely. This value doesn't retroactively change the retention periods of existing manual snapshots.<br>The value must be either -1 or an integer between 1 and 3,653.<br>The default value is -1. |
| `PreferredMaintenanceWindow` | string | no | length 0..2147483647 | The weekly time range (in UTC) during which system maintenance can occur, if necessary. If system maintenance is necessary during the window, it may result in an outage.<br>This maintenance window change is made immediately. If the new maintenance window indicates the current time, there must be at least 120 minutes between the current time and end of the window in order to ensure that pending changes are applied.<br>Default: Uses existing setting.<br>Format: ddd:hh24:mi-ddd:hh24:mi, for example `wed:07:30-wed:08:00`.<br>Valid Days: Mon \| Tue \| Wed \| Thu \| Fri \| Sat \| Sun<br>Constraints: Must be at least 30 minutes. |
| `ClusterVersion` | string | no | length 0..2147483647 | The new version number of the Amazon Redshift engine to upgrade to.<br>For major version upgrades, if a non-default cluster parameter group is currently in use, a new cluster parameter group in the cluster parameter group family for the new version must be specified. The new cluster parameter group can be the default for that cluster parameter group family. For more information about parameters and parameter groups, go to [Amazon Redshift Parameter Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the Amazon Redshift Cluster Management Guide.<br>Example: `1.0` |
| `AllowVersionUpgrade` | boolean | no |  | If `true`, major version upgrades will be applied automatically to the cluster during the maintenance window.<br>Default: `false` |
| `HsmClientCertificateIdentifier` | string | no | length 0..2147483647 | Specifies the name of the HSM client certificate the Amazon Redshift cluster uses to retrieve the data encryption keys stored in an HSM. |
| `HsmConfigurationIdentifier` | string | no | length 0..2147483647 | Specifies the name of the HSM configuration that contains the information the Amazon Redshift cluster can use to retrieve and store keys in an HSM. |
| `NewClusterIdentifier` | string | no | length 0..2147483647 | The new identifier for the cluster.<br>Constraints:<br>- Must contain from 1 to 63 alphanumeric characters or hyphens.<br>- Alphabetic characters must be lowercase.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>- Must be unique for all clusters within an Amazon Web Services account.<br>Example: `examplecluster` |
| `PubliclyAccessible` | boolean | no |  | If `true`, the cluster can be accessed from a public network. Only clusters in VPCs can be set to be publicly available.<br>Default: false |
| `ElasticIp` | string | no | length 0..2147483647 | The Elastic IP (EIP) address for the cluster.<br>Constraints: The cluster must be provisioned in EC2-VPC and publicly-accessible through an Internet gateway. For more information about provisioning clusters in EC2-VPC, go to [Supported Platforms to Launch Your Cluster](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html#cluster-platforms) in the Amazon Redshift Cluster Management Guide. |
| `EnhancedVpcRouting` | boolean | no |  | An option that specifies whether to create the cluster with enhanced VPC routing enabled. To create a cluster that uses enhanced VPC routing, the cluster must be in a VPC. For more information, see [Enhanced VPC Routing](https://docs.aws.amazon.com/redshift/latest/mgmt/enhanced-vpc-routing.html) in the Amazon Redshift Cluster Management Guide.<br>If this option is `true`, enhanced VPC routing is enabled.<br>Default: false |
| `MaintenanceTrackName` | string | no | length 0..2147483647 | The name for the maintenance track that you want to assign for the cluster. This name change is asynchronous. The new track name stays in the `PendingModifiedValues` for the cluster until the next maintenance window. When the maintenance track changes, the cluster is switched to the latest cluster release available for the maintenance track. At this point, the maintenance track name is applied. |
| `Encrypted` | boolean | no |  | Indicates whether the cluster is encrypted. If the value is encrypted (true) and you provide a value for the `KmsKeyId` parameter, we encrypt the cluster with the provided `KmsKeyId`. If you don't provide a `KmsKeyId`, we encrypt with the default key.<br>If the value is not encrypted (false), then the cluster is decrypted. |
| `KmsKeyId` | string | no | length 0..2147483647 | The Key Management Service (KMS) key ID of the encryption key that you want to use to encrypt data in the cluster. |
| `AvailabilityZoneRelocation` | boolean | no |  | The option to enable relocation for an Amazon Redshift cluster between Availability Zones after the cluster modification is complete. |
| `AvailabilityZone` | string | no | length 0..2147483647 | The option to initiate relocation for an Amazon Redshift cluster to the target Availability Zone. |
| `Port` | integer | no |  | The option to change the port of an Amazon Redshift cluster.<br>Valid Values:<br>- For clusters with RG or RA3 nodes - Select a port within the ranges `5431-5455` or `8191-8215`. (If you have an existing cluster with RG or RA3 nodes, it isn't required that you change the port to these ranges.)<br>- For clusters with dc2 nodes - Select a port within the range `1150-65535`. |
| `ManageMasterPassword` | boolean | no |  | If `true`, Amazon Redshift uses Secrets Manager to manage this cluster's admin credentials. You can't use `MasterUserPassword` if `ManageMasterPassword` is true. If `ManageMasterPassword` is false or not set, Amazon Redshift uses `MasterUserPassword` for the admin user account's password. |
| `MasterPasswordSecretKmsKeyId` | string | no | length 0..2147483647 | The ID of the Key Management Service (KMS) key used to encrypt and store the cluster's admin credentials secret. You can only use this parameter if `ManageMasterPassword` is true. |
| `IpAddressType` | string | no | length 0..2147483647 | The IP address types that the cluster supports. Possible values are `ipv4` and `dualstack`. |
| `MultiAZ` | boolean | no |  | If true and the cluster is currently only deployed in a single Availability Zone, the cluster will be modified to be deployed in two Availability Zones. |
| `ExtraComputeForAutomaticOptimization` | boolean | no |  | If `true`, allocates additional compute resources for running automatic optimization operations.<br>Default: false |
| `IdentityConfiguration` | [IdentityConfiguration](shapes-2.md#identityconfiguration) | no |  | The identity configuration for the cluster. |

Response (`ModifyClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterAlreadyExistsFault`](shapes-1.md#clusteralreadyexistsfault), [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`ClusterParameterGroupNotFoundFault`](shapes-1.md#clusterparametergroupnotfoundfault), [`ClusterSecurityGroupNotFoundFault`](shapes-1.md#clustersecuritygroupnotfoundfault), [`CustomCnameAssociationFault`](shapes-1.md#customcnameassociationfault), [`DependentServiceRequestThrottlingFault`](shapes-1.md#dependentservicerequestthrottlingfault), [`HsmClientCertificateNotFoundFault`](shapes-1.md#hsmclientcertificatenotfoundfault), [`HsmConfigurationNotFoundFault`](shapes-1.md#hsmconfigurationnotfoundfault), [`InsufficientClusterCapacityFault`](shapes-1.md#insufficientclustercapacityfault), [`InvalidClusterSecurityGroupStateFault`](shapes-1.md#invalidclustersecuritygroupstatefault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidClusterTrackFault`](shapes-1.md#invalidclustertrackfault), [`InvalidElasticIpFault`](shapes-1.md#invalidelasticipfault), [`InvalidRetentionPeriodFault`](shapes-1.md#invalidretentionperiodfault), [`Ipv6CidrBlockNotFoundFault`](shapes-1.md#ipv6cidrblocknotfoundfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`NumberOfNodesPerClusterLimitExceededFault`](shapes-1.md#numberofnodesperclusterlimitexceededfault), [`NumberOfNodesQuotaExceededFault`](shapes-1.md#numberofnodesquotaexceededfault), [`TableLimitExceededFault`](shapes-2.md#tablelimitexceededfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault), [`UnsupportedOptionFault`](shapes-2.md#unsupportedoptionfault)

### `ModifyClusterDbRevision`

- Modifies the database revision of a cluster. The database revision is a unique revision of the database running in a cluster.
- HTTP: `POST /` with `Action=ModifyClusterDbRevision`
- CLI: `aws redshift modify-cluster-db-revision`
- boto3: `modify_cluster_db_revision` (client `redshift`)
- IAM actions: `redshift:ModifyClusterDbRevision`

Request (`ModifyClusterDbRevisionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier of a cluster whose database revision you want to modify.<br>Example: `examplecluster` |
| `RevisionTarget` | string | yes | length 0..2147483647 | The identifier of the database revision. You can retrieve this value from the response to the DescribeClusterDbRevisions request. |

Response (`ModifyClusterDbRevisionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`ClusterOnLatestRevisionFault`](shapes-1.md#clusteronlatestrevisionfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `ModifyClusterIamRoles`

- Modifies the list of Identity and Access Management (IAM) roles that can be used by the cluster to access other Amazon Web Services services.<br>The maximum number of IAM roles that you can associate is subject to a quota. For more information, go to [Quotas and limits](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=ModifyClusterIamRoles`
- CLI: `aws redshift modify-cluster-iam-roles`
- boto3: `modify_cluster_iam_roles` (client `redshift`)
- IAM actions: `redshift:ModifyClusterIamRoles`, `iam:PassRole`

Request (`ModifyClusterIamRolesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier of the cluster for which you want to associate or disassociate IAM roles. |
| `AddIamRoles` | list<string> | no |  | Zero or more IAM roles to associate with the cluster. The roles must be in their Amazon Resource Name (ARN) format. |
| `RemoveIamRoles` | list<string> | no |  | Zero or more IAM roles in ARN format to disassociate from the cluster. |
| `DefaultIamRoleArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) for the IAM role that was set as default for the cluster when the cluster was last modified. |

Response (`ModifyClusterIamRolesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault)

### `ModifyClusterMaintenance`

- Modifies the maintenance settings of a cluster.
- HTTP: `POST /` with `Action=ModifyClusterMaintenance`
- CLI: `aws redshift modify-cluster-maintenance`
- boto3: `modify_cluster_maintenance` (client `redshift`)
- IAM actions: `redshift:ModifyClusterMaintenance`

Request (`ModifyClusterMaintenanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | A unique identifier for the cluster. |
| `DeferMaintenance` | boolean | no |  | A boolean indicating whether to enable the deferred maintenance window. |
| `DeferMaintenanceIdentifier` | string | no | length 0..2147483647 | A unique identifier for the deferred maintenance window. |
| `DeferMaintenanceStartTime` | timestamp | no |  | A timestamp indicating the start time for the deferred maintenance window. |
| `DeferMaintenanceEndTime` | timestamp | no |  | A timestamp indicating end time for the deferred maintenance window. If you specify an end time, you can't specify a duration. |
| `DeferMaintenanceDuration` | integer | no |  | An integer indicating the duration of the maintenance window in days. If you specify a duration, you can't specify an end time. The duration must be 60 days or less. |

Response (`ModifyClusterMaintenanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault)

### `ModifyClusterParameterGroup`

- Modifies the parameters of a parameter group. For the parameters parameter, it can't contain ASCII characters.<br>For more information about parameters and parameter groups, go to [Amazon Redshift Parameter Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=ModifyClusterParameterGroup`
- CLI: `aws redshift modify-cluster-parameter-group`
- boto3: `modify_cluster_parameter_group` (client `redshift`)
- IAM actions: `redshift:ModifyClusterParameterGroup`

Request (`ModifyClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes | length 0..2147483647 | The name of the parameter group to be modified. |
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> | yes |  | An array of parameters to be modified. A maximum of 20 parameters can be modified in a single request.<br>For each parameter to be modified, you must supply at least the parameter name and parameter value; other name-value pairs of the parameter are optional.<br>For the workload management (WLM) configuration, you must supply all the name-value pairs in the wlm_json_configuration parameter. |

Response (`ClusterParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ParameterGroupName` | string | length 0..2147483647 | The name of the cluster parameter group. |
| `ParameterGroupStatus` | string | length 0..2147483647 | The status of the parameter group. For example, if you made a change to a parameter group name-value pair, then the change could be pending a reboot of an associated cluster. |

Errors: [`ClusterParameterGroupNotFoundFault`](shapes-1.md#clusterparametergroupnotfoundfault), [`InvalidClusterParameterGroupStateFault`](shapes-1.md#invalidclusterparametergroupstatefault)

### `ModifyClusterSnapshot`

- Modifies the settings for a snapshot.<br>This exanmple modifies the manual retention period setting for a cluster snapshot.
- HTTP: `POST /` with `Action=ModifyClusterSnapshot`
- CLI: `aws redshift modify-cluster-snapshot`
- boto3: `modify_cluster_snapshot` (client `redshift`)
- IAM actions: `redshift:ModifyClusterSnapshot`

Request (`ModifyClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotIdentifier` | string | yes | length 0..2147483647 | The identifier of the snapshot whose setting you want to modify. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The number of days that a manual snapshot is retained. If the value is -1, the manual snapshot is retained indefinitely.<br>If the manual snapshot falls outside of the new retention period, you can specify the force option to immediately delete the snapshot.<br>The value must be either -1 or an integer between 1 and 3,653. |
| `Force` | boolean | no |  | A Boolean option to override an exception if the retention period has already passed. |

Response (`ModifyClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-2.md#snapshot) |  |  |

Errors: [`ClusterSnapshotNotFoundFault`](shapes-1.md#clustersnapshotnotfoundfault), [`InvalidClusterSnapshotStateFault`](shapes-1.md#invalidclustersnapshotstatefault), [`InvalidRetentionPeriodFault`](shapes-1.md#invalidretentionperiodfault)

### `ModifyClusterSnapshotSchedule`

- Modifies a snapshot schedule for a cluster.
- HTTP: `POST /` with `Action=ModifyClusterSnapshotSchedule`
- CLI: `aws redshift modify-cluster-snapshot-schedule`
- boto3: `modify_cluster_snapshot_schedule` (client `redshift`)
- IAM actions: `redshift:ModifyClusterSnapshotSchedule`

Request (`ModifyClusterSnapshotScheduleMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | A unique identifier for the cluster whose snapshot schedule you want to modify. |
| `ScheduleIdentifier` | string | no | length 0..2147483647 | A unique alphanumeric identifier for the schedule that you want to associate with the cluster. |
| `DisassociateSchedule` | boolean | no |  | A boolean to indicate whether to remove the assoiciation between the cluster and the schedule. |

Response: none

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterSnapshotScheduleStateFault`](shapes-1.md#invalidclustersnapshotschedulestatefault), [`SnapshotScheduleNotFoundFault`](shapes-2.md#snapshotschedulenotfoundfault)

### `ModifyClusterSubnetGroup`

- Modifies a cluster subnet group to include the specified list of VPC subnets. The operation replaces the existing list of subnets with the new list of subnets.<br>VPC Block Public Access (BPA) enables you to block resources in VPCs and subnets that you own in a Region from reaching or being reached from the internet through internet gateways and egress-only internet gateways. If a subnet group for a provisioned cluster is in an account with VPC BPA turned on, the following capabilities are blocked:<br>- Creating a public cluster<br>- Restoring a public cluster<br>- Modifying a private cluster to be public<br>- Adding a subnet with VPC BPA turned on to the subnet group when there's at least one public cluster within the group<br>For more information about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=ModifyClusterSubnetGroup`
- CLI: `aws redshift modify-cluster-subnet-group`
- boto3: `modify_cluster_subnet_group` (client `redshift`)
- IAM actions: `redshift:ModifyClusterSubnetGroup`

Request (`ModifyClusterSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSubnetGroupName` | string | yes | length 0..2147483647 | The name of the subnet group to be modified. |
| `Description` | string | no | length 0..2147483647 | A text description of the subnet group to be modified. |
| `SubnetIds` | list<string> | yes |  | An array of VPC subnet IDs. A maximum of 20 subnets can be modified in a single request. |

Response (`ModifyClusterSubnetGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterSubnetGroup` | [ClusterSubnetGroup](shapes-2.md#clustersubnetgroup) |  |  |

Errors: [`ClusterSubnetGroupNotFoundFault`](shapes-1.md#clustersubnetgroupnotfoundfault), [`ClusterSubnetQuotaExceededFault`](shapes-1.md#clustersubnetquotaexceededfault), [`DependentServiceRequestThrottlingFault`](shapes-1.md#dependentservicerequestthrottlingfault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`SubnetAlreadyInUse`](shapes-2.md#subnetalreadyinuse), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation)

### `ModifyCustomDomainAssociation`

- Contains information for changing a custom domain association.
- HTTP: `POST /` with `Action=ModifyCustomDomainAssociation`
- CLI: `aws redshift modify-custom-domain-association`
- boto3: `modify_custom_domain_association` (client `redshift`)
- IAM actions: `redshift:ModifyCustomDomainAssociation`

Request (`ModifyCustomDomainAssociationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomDomainName` | string | yes | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name for a changed custom domain association. |
| `CustomDomainCertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The certificate Amazon Resource Name (ARN) for the changed custom domain association. |
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster to change a custom domain association for. |

Response (`ModifyCustomDomainAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CustomDomainName` | string | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name associated with the result for the changed custom domain association. |
| `CustomDomainCertificateArn` | string | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The certificate Amazon Resource Name (ARN) associated with the result for the changed custom domain association. |
| `ClusterIdentifier` | string | length 0..2147483647 | The identifier of the cluster associated with the result for the changed custom domain association. |
| `CustomDomainCertExpiryTime` | string | length 0..2147483647 | The certificate expiration time associated with the result for the changed custom domain association. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`CustomCnameAssociationFault`](shapes-1.md#customcnameassociationfault), [`CustomDomainAssociationNotFoundFault`](shapes-1.md#customdomainassociationnotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `ModifyEndpointAccess`

- Modifies a Redshift-managed VPC endpoint.
- HTTP: `POST /` with `Action=ModifyEndpointAccess`
- CLI: `aws redshift modify-endpoint-access`
- boto3: `modify_endpoint_access` (client `redshift`)
- IAM actions: `redshift:ModifyEndpointAccess`

Request (`ModifyEndpointAccessMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..2147483647 | The endpoint to be modified. |
| `VpcSecurityGroupIds` | list<string> | no |  | The complete list of VPC security groups associated with the endpoint after the endpoint is modified. |

Response (`EndpointAccess`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterIdentifier` | string | length 0..2147483647 | The cluster identifier of the cluster associated with the endpoint. |
| `ResourceOwner` | string | length 0..2147483647 | The Amazon Web Services account ID of the owner of the cluster. |
| `SubnetGroupName` | string | length 0..2147483647 | The subnet group name where Amazon Redshift chooses to deploy the endpoint. |
| `EndpointStatus` | string | length 0..2147483647 | The status of the endpoint. |
| `EndpointName` | string | length 0..2147483647 | The name of the endpoint. |
| `EndpointCreateTime` | timestamp |  | The time (UTC) that the endpoint was created. |
| `Port` | integer |  | The port number on which the cluster accepts incoming connections. |
| `Address` | string | length 0..2147483647 | The DNS address of the endpoint. |
| `VpcSecurityGroups` | list<[VpcSecurityGroupMembership](shapes-3.md#vpcsecuritygroupmembership)> |  | The security groups associated with the endpoint. |
| `VpcEndpoint` | [VpcEndpoint](shapes-3.md#vpcendpoint) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`EndpointNotFoundFault`](shapes-1.md#endpointnotfoundfault), [`InvalidClusterSecurityGroupStateFault`](shapes-1.md#invalidclustersecuritygroupstatefault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidEndpointStateFault`](shapes-1.md#invalidendpointstatefault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation)

### `ModifyEventSubscription`

- Modifies an existing Amazon Redshift event notification subscription.
- HTTP: `POST /` with `Action=ModifyEventSubscription`
- CLI: `aws redshift modify-event-subscription`
- boto3: `modify_event_subscription` (client `redshift`)
- IAM actions: `redshift:ModifyEventSubscription`

Request (`ModifyEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes | length 0..2147483647 | The name of the modified Amazon Redshift event notification subscription. |
| `SnsTopicArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the SNS topic to be used by the event notification subscription. |
| `SourceType` | string | no | length 0..2147483647 | The type of source that will be generating the events. For example, if you want to be notified of events generated by a cluster, you would set this parameter to cluster. If this value is not specified, events are returned for all Amazon Redshift objects in your Amazon Web Services account. You must specify a source type in order to specify source IDs.<br>Valid values: cluster, cluster-parameter-group, cluster-security-group, cluster-snapshot, and scheduled-action. |
| `SourceIds` | list<string> | no |  | A list of one or more identifiers of Amazon Redshift source objects. All of the objects must be of the same type as was specified in the source type parameter. The event subscription will return only events generated by the specified objects. If not specified, then events are returned for all objects within the source type specified.<br>Example: my-cluster-1, my-cluster-2<br>Example: my-snapshot-20131010 |
| `EventCategories` | list<string> | no |  | Specifies the Amazon Redshift event categories to be published by the event notification subscription.<br>Values: configuration, management, monitoring, security, pending |
| `Severity` | string | no | length 0..2147483647 | Specifies the Amazon Redshift event severity to be published by the event notification subscription.<br>Values: ERROR, INFO |
| `Enabled` | boolean | no |  | A Boolean value indicating if the subscription is enabled. `true` indicates the subscription is enabled |

Response (`ModifyEventSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-2.md#eventsubscription) |  |  |

Errors: [`InvalidSubscriptionStateFault`](shapes-1.md#invalidsubscriptionstatefault), [`SNSInvalidTopicFault`](shapes-2.md#snsinvalidtopicfault), [`SNSNoAuthorizationFault`](shapes-2.md#snsnoauthorizationfault), [`SNSTopicArnNotFoundFault`](shapes-2.md#snstopicarnnotfoundfault), [`SourceNotFoundFault`](shapes-2.md#sourcenotfoundfault), [`SubscriptionCategoryNotFoundFault`](shapes-2.md#subscriptioncategorynotfoundfault), [`SubscriptionEventIdNotFoundFault`](shapes-2.md#subscriptioneventidnotfoundfault), [`SubscriptionNotFoundFault`](shapes-2.md#subscriptionnotfoundfault), [`SubscriptionSeverityNotFoundFault`](shapes-2.md#subscriptionseveritynotfoundfault)

### `ModifyIntegration`

- Modifies a zero-ETL integration or S3 event integration with Amazon Redshift.
- HTTP: `POST /` with `Action=ModifyIntegration`
- CLI: `aws redshift modify-integration`
- boto3: `modify_integration` (client `redshift`)
- IAM actions: `redshift:ModifyIntegration`

Request (`ModifyIntegrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationArn` | string | yes | length 1..255; pattern `^arn:aws[a-z\-]*:redshift:[a-z0-9\-]*:[0-9]*:integration:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the integration to modify. |
| `Description` | string | no | length 0..1000; pattern `^.*$` | A new description for the integration. |
| `IntegrationName` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | A new name for the integration. |

Response (`Integration`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IntegrationArn` | string | length 1..255; pattern `^arn:aws[a-z\-]*:redshift:[a-z0-9\-]*:[0-9]*:integration:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the integration. |
| `IntegrationName` | string | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The name of the integration. |
| `SourceArn` | string | length 1..255; pattern `^arn:aws[a-z\-]*:(s3\|dynamodb):.*:.*:[a-zA-Z0-9._\-\/]+$` | The Amazon Resource Name (ARN) of the database used as the source for replication. |
| `TargetArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:redshift(-serverless)?:[a-z0-9\-]+:[0-9]{12}:(namespace\/\|namespace:)[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the Amazon Redshift data warehouse to use as the target for replication. |
| `Status` | [ZeroETLIntegrationStatus](shapes-3.md#zeroetlintegrationstatus) |  | The current status of the integration. |
| `Errors` | list<[IntegrationError](shapes-1.md#integrationerror)> |  | Any errors associated with the integration. |
| `CreateTime` | timestamp |  | The time (UTC) when the integration was created. |
| `Description` | string | length 1..1000; pattern `^.*$` | The description of the integration. |
| `KMSKeyId` | string | length 0..2147483647 | The Key Management Service (KMS) key identifier for the key used to encrypt the integration. |
| `AdditionalEncryptionContext` | map<string, string> |  | The encryption context for the integration. For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the Amazon Web Services Key Management Service Developer Guide. |
| `Tags` | list<[Tag](shapes-2.md#tag)> |  | The list of tags associated with the integration. |

Errors: [`IntegrationAlreadyExistsFault`](shapes-1.md#integrationalreadyexistsfault), [`IntegrationConflictOperationFault`](shapes-1.md#integrationconflictoperationfault), [`IntegrationConflictStateFault`](shapes-1.md#integrationconflictstatefault), [`IntegrationNotFoundFault`](shapes-1.md#integrationnotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `ModifyLakehouseConfiguration`

- Modifies the lakehouse configuration for a cluster. This operation allows you to manage Amazon Redshift federated permissions and Amazon Web Services IAM Identity Center trusted identity propagation.
- HTTP: `POST /` with `Action=ModifyLakehouseConfiguration`
- CLI: `aws redshift modify-lakehouse-configuration`
- boto3: `modify_lakehouse_configuration` (client `redshift`)
- IAM actions: `redshift:AssociateDataShareConsumer`, `redshift:DeregisterNamespace`, `redshift:ModifyLakehouseConfiguration`, `redshift:RegisterNamespace`, `iam:PassRole`

Request (`ModifyLakehouseConfigurationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier of the cluster whose lakehouse configuration you want to modify. |
| `LakehouseRegistration` | [LakehouseRegistration](shapes-1.md#lakehouseregistration) | no |  | Specifies whether to register or deregister the cluster with Amazon Redshift federated permissions. Valid values are `Register` or `Deregister`. |
| `CatalogName` | string | no | length 1..64; pattern `^[a-z0-9_-]*[a-z]+[a-z0-9_-]*$` | The name of the Glue data catalog that will be associated with the cluster enabled with Amazon Redshift federated permissions.<br>Constraints:<br>- Must contain at least one lowercase letter.<br>- Can only contain lowercase letters (a-z), numbers (0-9), underscores (\_), and hyphens (-).<br>Pattern: `^[a-z0-9_-]*[a-z]+[a-z0-9_-]*$`<br>Example: `my-catalog_01` |
| `LakehouseIdcRegistration` | [LakehouseIdcRegistration](shapes-1.md#lakehouseidcregistration) | no |  | Modifies the Amazon Web Services IAM Identity Center trusted identity propagation on a cluster enabled with Amazon Redshift federated permissions. Valid values are `Associate` or `Disassociate`. |
| `LakehouseIdcApplicationArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the IAM Identity Center application used for enabling Amazon Web Services IAM Identity Center trusted identity propagation on a cluster enabled with Amazon Redshift federated permissions. |
| `DryRun` | boolean | no |  | A boolean value that, if `true`, validates the request without actually modifying the lakehouse configuration. Use this to check for errors before making changes. |

Response (`LakehouseConfiguration`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterIdentifier` | string | length 0..2147483647 | The unique identifier of the cluster associated with this lakehouse configuration. |
| `LakehouseIdcApplicationArn` | string | length 0..2147483647 | The Amazon Resource Name (ARN) of the IAM Identity Center application used for enabling Amazon Web Services IAM Identity Center trusted identity propagation on a cluster enabled with Amazon Redshift federated permissions. |
| `LakehouseRegistrationStatus` | string | length 0..2147483647 | The current status of the lakehouse registration. Indicates whether the cluster is successfully registered with the lakehouse. |
| `CatalogArn` | string | length 0..2147483647 | The Amazon Resource Name (ARN) of the Glue data catalog associated with the lakehouse configuration. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`DependentServiceAccessDeniedFault`](shapes-1.md#dependentserviceaccessdeniedfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`RedshiftIdcApplicationNotExistsFault`](shapes-2.md#redshiftidcapplicationnotexistsfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `ModifyQev2IdcApplication`

- Modifies an Amazon Redshift Query Editor (QEV2) IAM Identity Center application.
- HTTP: `POST /` with `Action=ModifyQev2IdcApplication`
- CLI: `aws redshift modify-qev2-idc-application`
- boto3: `modify_qev2_idc_application` (client `redshift`)
- IAM actions: `redshift:ModifyQev2IdcApplication`

Request (`ModifyQev2IdcApplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Qev2IdcApplicationArn` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) for the Amazon Redshift Query Editor (QEV2) application that integrates with IAM Identity Center. |
| `IdcDisplayName` | string | no | length 1..127; pattern `^[\w+=,.@-]+$` | The display name for the Amazon Redshift Query Editor (QEV2) IAM Identity Center application. It appears in the console. |

Response (`ModifyQev2IdcApplicationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Qev2IdcApplication` | [Qev2IdcApplication](shapes-2.md#qev2idcapplication) |  |  |

Errors: [`DependentServiceAccessDeniedFault`](shapes-1.md#dependentserviceaccessdeniedfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`Qev2IdcApplicationNotExistsFault`](shapes-2.md#qev2idcapplicationnotexistsfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `ModifyRedshiftIdcApplication`

- Changes an existing Amazon Redshift IAM Identity Center application.
- HTTP: `POST /` with `Action=ModifyRedshiftIdcApplication`
- CLI: `aws redshift modify-redshift-idc-application`
- boto3: `modify_redshift_idc_application` (client `redshift`)
- IAM actions: `redshift:ModifyRedshiftIdcApplication`

Request (`ModifyRedshiftIdcApplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RedshiftIdcApplicationArn` | string | yes | length 0..2147483647 | The ARN for the Redshift application that integrates with IAM Identity Center. |
| `IdentityNamespace` | string | no | length 1..127; pattern `^[a-zA-Z0-9_+.#@$-]+$` | The namespace for the Amazon Redshift IAM Identity Center application to change. It determines which managed application verifies the connection token. |
| `IamRoleArn` | string | no | length 0..2147483647 | The IAM role ARN associated with the Amazon Redshift IAM Identity Center application to change. It has the required permissions to be assumed and invoke the IDC Identity Center API. |
| `IdcDisplayName` | string | no | length 1..127; pattern `^[\w+=,.@-]+$` | The display name for the Amazon Redshift IAM Identity Center application to change. It appears on the console. |
| `AuthorizedTokenIssuerList` | list<[AuthorizedTokenIssuer](shapes-1.md#authorizedtokenissuer)> | no |  | The authorized token issuer list for the Amazon Redshift IAM Identity Center application to change. |
| `ServiceIntegrations` | list<[ServiceIntegrationsUnion](shapes-2.md#serviceintegrationsunion)> | no |  | A collection of service integrations associated with the application. |

Response (`ModifyRedshiftIdcApplicationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RedshiftIdcApplication` | [RedshiftIdcApplication](shapes-2.md#redshiftidcapplication) |  |  |

Errors: [`DependentServiceAccessDeniedFault`](shapes-1.md#dependentserviceaccessdeniedfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`RedshiftIdcApplicationNotExistsFault`](shapes-2.md#redshiftidcapplicationnotexistsfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `ModifyScheduledAction`

- Modifies a scheduled action.
- HTTP: `POST /` with `Action=ModifyScheduledAction`
- CLI: `aws redshift modify-scheduled-action`
- boto3: `modify_scheduled_action` (client `redshift`)
- IAM actions: `redshift:ModifyScheduledAction`, `redshift:PauseCluster`, `redshift:ResizeCluster`, `redshift:ResumeCluster`, `iam:PassRole`

Request (`ModifyScheduledActionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledActionName` | string | yes | length 0..2147483647 | The name of the scheduled action to modify. |
| `TargetAction` | [ScheduledActionType](shapes-2.md#scheduledactiontype) | no |  | A modified JSON format of the scheduled action. For more information about this parameter, see ScheduledAction. |
| `Schedule` | string | no | length 0..2147483647 | A modified schedule in either `at( )` or `cron( )` format. For more information about this parameter, see ScheduledAction. |
| `IamRole` | string | no | length 0..2147483647 | A different IAM role to assume to run the target action. For more information about this parameter, see ScheduledAction. |
| `ScheduledActionDescription` | string | no | length 0..2147483647 | A modified description of the scheduled action. |
| `StartTime` | timestamp | no |  | A modified start time of the scheduled action. For more information about this parameter, see ScheduledAction. |
| `EndTime` | timestamp | no |  | A modified end time of the scheduled action. For more information about this parameter, see ScheduledAction. |
| `Enable` | boolean | no |  | A modified enable flag of the scheduled action. If true, the scheduled action is active. If false, the scheduled action is disabled. |

Response (`ScheduledAction`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScheduledActionName` | string | length 0..2147483647 | The name of the scheduled action. |
| `TargetAction` | [ScheduledActionType](shapes-2.md#scheduledactiontype) |  | A JSON format string of the Amazon Redshift API operation with input parameters.<br>"`{\"ResizeCluster\":{\"NodeType\":\"ra3.4xlarge\",\"ClusterIdentifier\":\"my-test-cluster\",\"NumberOfNodes\":3}}`". |
| `Schedule` | string | length 0..2147483647 | The schedule for a one-time (at format) or recurring (cron format) scheduled action. Schedule invocations must be separated by at least one hour.<br>Format of at expressions is "`at(yyyy-mm-ddThh:mm:ss)`". For example, "`at(2016-03-04T17:27:00)`".<br>Format of cron expressions is "`cron(Minutes Hours Day-of-month Month Day-of-week Year)`". For example, "`cron(0 10 ? * MON *)`". For more information, see [Cron Expressions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/events/ScheduledEvents.html#CronExpressions) in the Amazon CloudWatch Events User Guide. |
| `IamRole` | string | length 0..2147483647 | The IAM role to assume to run the scheduled action. This IAM role must have permission to run the Amazon Redshift API operation in the scheduled action. This IAM role must allow the Amazon Redshift scheduler (Principal scheduler.redshift.amazonaws.com) to assume permissions on your behalf. For more information about the IAM role to use with the Amazon Redshift scheduler, see [Using Identity-Based Policies for Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-access-control-identity-based.html) in the Amazon Redshift Cluster Management Guide. |
| `ScheduledActionDescription` | string | length 0..2147483647 | The description of the scheduled action. |
| `State` | [ScheduledActionState](shapes-2.md#scheduledactionstate) |  | The state of the scheduled action. For example, `DISABLED`. |
| `NextInvocations` | list<timestamp> |  | List of times when the scheduled action will run. |
| `StartTime` | timestamp |  | The start time in UTC when the schedule is active. Before this time, the scheduled action does not trigger. |
| `EndTime` | timestamp |  | The end time in UTC when the schedule is no longer active. After this time, the scheduled action does not trigger. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidScheduledActionFault`](shapes-1.md#invalidscheduledactionfault), [`InvalidScheduleFault`](shapes-1.md#invalidschedulefault), [`ScheduledActionNotFoundFault`](shapes-2.md#scheduledactionnotfoundfault), [`ScheduledActionTypeUnsupportedFault`](shapes-2.md#scheduledactiontypeunsupportedfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `ModifySnapshotCopyRetentionPeriod`

- Modifies the number of days to retain snapshots in the destination Amazon Web Services Region after they are copied from the source Amazon Web Services Region. By default, this operation only changes the retention period of copied automated snapshots. The retention periods for both new and existing copied automated snapshots are updated with the new retention period. You can set the manual option to change only the retention periods of copied manual snapshots. If you set this option, only newly copied manual snapshots have the new retention period.
- HTTP: `POST /` with `Action=ModifySnapshotCopyRetentionPeriod`
- CLI: `aws redshift modify-snapshot-copy-retention-period`
- boto3: `modify_snapshot_copy_retention_period` (client `redshift`)
- IAM actions: `redshift:ModifySnapshotCopyRetentionPeriod`

Request (`ModifySnapshotCopyRetentionPeriodMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier of the cluster for which you want to change the retention period for either automated or manual snapshots that are copied to a destination Amazon Web Services Region.<br>Constraints: Must be the valid name of an existing cluster that has cross-region snapshot copy enabled. |
| `RetentionPeriod` | integer | yes |  | The number of days to retain automated snapshots in the destination Amazon Web Services Region after they are copied from the source Amazon Web Services Region.<br>By default, this only changes the retention period of copied automated snapshots.<br>If you decrease the retention period for automated snapshots that are copied to a destination Amazon Web Services Region, Amazon Redshift deletes any existing automated snapshots that were copied to the destination Amazon Web Services Region and that fall outside of the new retention period.<br>Constraints: Must be at least 1 and no more than 35 for automated snapshots.<br>If you specify the `manual` option, only newly copied manual snapshots will have the new retention period.<br>If you specify the value of -1 newly copied manual snapshots are retained indefinitely.<br>Constraints: The number of days must be either -1 or an integer between 1 and 3,653 for manual snapshots. |
| `Manual` | boolean | no |  | Indicates whether to apply the snapshot retention period to newly copied manual snapshots instead of automated snapshots. |

Response (`ModifySnapshotCopyRetentionPeriodResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidRetentionPeriodFault`](shapes-1.md#invalidretentionperiodfault), [`SnapshotCopyDisabledFault`](shapes-2.md#snapshotcopydisabledfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation)

### `ModifySnapshotSchedule`

- Modifies a snapshot schedule. Any schedule associated with a cluster is modified asynchronously.
- HTTP: `POST /` with `Action=ModifySnapshotSchedule`
- CLI: `aws redshift modify-snapshot-schedule`
- boto3: `modify_snapshot_schedule` (client `redshift`)
- IAM actions: `redshift:ModifySnapshotSchedule`

Request (`ModifySnapshotScheduleMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleIdentifier` | string | yes | length 0..2147483647 | A unique alphanumeric identifier of the schedule to modify. |
| `ScheduleDefinitions` | list<string> | yes |  | An updated list of schedule definitions. A schedule definition is made up of schedule expressions, for example, "cron(30 12 \*)" or "rate(12 hours)". |

Response (`SnapshotSchedule`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScheduleDefinitions` | list<string> |  | A list of ScheduleDefinitions. |
| `ScheduleIdentifier` | string | length 0..2147483647 | A unique identifier for the schedule. |
| `ScheduleDescription` | string | length 0..2147483647 | The description of the schedule. |
| `Tags` | list<[Tag](shapes-2.md#tag)> |  | An optional set of tags describing the schedule. |
| `NextInvocations` | list<timestamp> |  |  |
| `AssociatedClusterCount` | integer |  | The number of clusters associated with the schedule. |
| `AssociatedClusters` | list<[ClusterAssociatedToSchedule](shapes-2.md#clusterassociatedtoschedule)> |  | A list of clusters associated with the schedule. A maximum of 100 clusters is returned. |

Errors: [`InvalidScheduleFault`](shapes-1.md#invalidschedulefault), [`SnapshotScheduleNotFoundFault`](shapes-2.md#snapshotschedulenotfoundfault), [`SnapshotScheduleUpdateInProgressFault`](shapes-2.md#snapshotscheduleupdateinprogressfault)

### `ModifyUsageLimit`

- Modifies a usage limit in a cluster. You can't modify the feature type or period of a usage limit.
- HTTP: `POST /` with `Action=ModifyUsageLimit`
- CLI: `aws redshift modify-usage-limit`
- boto3: `modify_usage_limit` (client `redshift`)
- IAM actions: `redshift:ModifyUsageLimit`

Request (`ModifyUsageLimitMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UsageLimitId` | string | yes | length 0..2147483647 | The identifier of the usage limit to modify. |
| `Amount` | long | no |  | The new limit amount. For more information about this parameter, see UsageLimit. |
| `BreachAction` | [UsageLimitBreachAction](shapes-2.md#usagelimitbreachaction) | no |  | The new action that Amazon Redshift takes when the limit is reached. For more information about this parameter, see UsageLimit. |

Response (`UsageLimit`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UsageLimitId` | string | length 0..2147483647 | The identifier of the usage limit. |
| `ClusterIdentifier` | string | length 0..2147483647 | The identifier of the cluster with a usage limit. |
| `FeatureType` | [UsageLimitFeatureType](shapes-2.md#usagelimitfeaturetype) |  | The Amazon Redshift feature to which the limit applies. |
| `LimitType` | [UsageLimitLimitType](shapes-3.md#usagelimitlimittype) |  | The type of limit. Depending on the feature type, this can be based on a time duration or data size. |
| `Amount` | long |  | The limit amount. If time-based, this amount is in minutes. If data-based, this amount is in terabytes (TB). |
| `Period` | [UsageLimitPeriod](shapes-3.md#usagelimitperiod) |  | The time period that the amount applies to. A `weekly` period begins on Sunday. The default is `monthly`. |
| `BreachAction` | [UsageLimitBreachAction](shapes-2.md#usagelimitbreachaction) |  | The action that Amazon Redshift takes when the limit is reached. Possible values are:<br>- log - To log an event in a system table. The default is log.<br>- emit-metric - To emit CloudWatch metrics.<br>- disable - To disable the feature until the next usage period begins. |
| `Tags` | list<[Tag](shapes-2.md#tag)> |  | A list of tag instances. |

Errors: [`InvalidUsageLimitFault`](shapes-1.md#invalidusagelimitfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault), [`UsageLimitNotFoundFault`](shapes-3.md#usagelimitnotfoundfault)

### `PauseCluster`

- Pauses a cluster.
- HTTP: `POST /` with `Action=PauseCluster`
- CLI: `aws redshift pause-cluster`
- boto3: `pause_cluster` (client `redshift`)
- IAM actions: `redshift:PauseCluster`

Request (`PauseClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster to be paused. |

Response (`PauseClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `PurchaseReservedNodeOffering`

- Allows you to purchase reserved nodes. Amazon Redshift offers a predefined set of reserved node offerings. You can purchase one or more of the offerings. You can call the DescribeReservedNodeOfferings API to obtain the available reserved node offerings. You can call this API by providing a specific reserved node offering and the number of nodes you want to reserve.<br>For more information about reserved node offerings, go to [Purchasing Reserved Nodes](https://docs.aws.amazon.com/redshift/latest/mgmt/purchase-reserved-node-instance.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=PurchaseReservedNodeOffering`
- CLI: `aws redshift purchase-reserved-node-offering`
- boto3: `purchase_reserved_node_offering` (client `redshift`)
- IAM actions: `redshift:PurchaseReservedNodeOffering`

Request (`PurchaseReservedNodeOfferingMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedNodeOfferingId` | string | yes | length 0..2147483647 | The unique identifier of the reserved node offering you want to purchase. |
| `NodeCount` | integer | no |  | The number of reserved nodes that you want to purchase.<br>Default: `1` |

Response (`PurchaseReservedNodeOfferingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservedNode` | [ReservedNode](shapes-2.md#reservednode) |  |  |

Errors: [`ReservedNodeAlreadyExistsFault`](shapes-2.md#reservednodealreadyexistsfault), [`ReservedNodeOfferingNotFoundFault`](shapes-2.md#reservednodeofferingnotfoundfault), [`ReservedNodeQuotaExceededFault`](shapes-2.md#reservednodequotaexceededfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `PutResourcePolicy`

- Updates the resource policy for a specified resource.
- HTTP: `POST /` with `Action=PutResourcePolicy`
- CLI: `aws redshift put-resource-policy`
- boto3: `put_resource_policy` (client `redshift`)
- IAM actions: `redshift:PutResourcePolicy`

Request (`PutResourcePolicyMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) of the resource of which its resource policy is updated. |
| `Policy` | string | yes | length 0..2147483647 | The content of the resource policy being updated. |

Response (`PutResourcePolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourcePolicy` | [ResourcePolicy](shapes-2.md#resourcepolicy) |  | The content of the updated resource policy. |

Errors: [`ConflictPolicyUpdateFault`](shapes-1.md#conflictpolicyupdatefault), [`InvalidPolicyFault`](shapes-1.md#invalidpolicyfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `RebootCluster`

- Reboots a cluster. This action is taken as soon as possible. It results in a momentary outage to the cluster, during which the cluster status is set to `rebooting`. A cluster event is created when the reboot is completed. Any pending cluster modifications (see ModifyCluster) are applied at this reboot. For more information about managing clusters, go to [Amazon Redshift Clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=RebootCluster`
- CLI: `aws redshift reboot-cluster`
- boto3: `reboot_cluster` (client `redshift`)
- IAM actions: `redshift:RebootCluster`

Request (`RebootClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The cluster identifier. |

Response (`RebootClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault)

### `RegisterNamespace`

- Registers a cluster or serverless namespace to the Amazon Web Services Glue Data Catalog.
- HTTP: `POST /` with `Action=RegisterNamespace`
- CLI: `aws redshift register-namespace`
- boto3: `register_namespace` (client `redshift`)
- IAM actions: `redshift:RegisterNamespace`

Request (`RegisterNamespaceInputMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamespaceIdentifier` | [NamespaceIdentifierUnion](shapes-2.md#namespaceidentifierunion) | yes |  | The unique identifier of the cluster or serverless namespace that you want to register. |
| `ConsumerIdentifiers` | list<string> | yes | length 1..1 | An array containing the ID of the consumer account that you want to register the namespace to. |

Response (`RegisterNamespaceOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [NamespaceRegistrationStatus](shapes-1.md#namespaceregistrationstatus) |  | The registration status of the cluster or serverless namespace. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidNamespaceFault`](shapes-1.md#invalidnamespacefault)

### `RejectDataShare`

- From a datashare consumer account, rejects the specified datashare.
- HTTP: `POST /` with `Action=RejectDataShare`
- CLI: `aws redshift reject-data-share`
- boto3: `reject_data_share` (client `redshift`)
- IAM actions: `redshift:RejectDataShare`

Request (`RejectDataShareMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataShareArn` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) of the datashare to reject. |

Response (`DataShare`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataShareArn` | string | length 0..2147483647 | The Amazon Resource Name (ARN) of the datashare that the consumer is to use. |
| `ProducerArn` | string | length 0..2147483647 | The Amazon Resource Name (ARN) of the producer namespace. |
| `AllowPubliclyAccessibleConsumers` | boolean |  | A value that specifies whether the datashare can be shared to a publicly accessible cluster. |
| `DataShareAssociations` | list<[DataShareAssociation](shapes-1.md#datashareassociation)> |  | A value that specifies when the datashare has an association between producer and data consumers. |
| `ManagedBy` | string | length 0..2147483647 | The identifier of a datashare to show its managing entity. |
| `DataShareType` | [DataShareType](shapes-1.md#datasharetype) |  | The type of the datashare created by RegisterNamespace. |

Errors: [`InvalidDataShareFault`](shapes-1.md#invaliddatasharefault)

### `ResetClusterParameterGroup`

- Sets one or more parameters of the specified parameter group to their default values and sets the source values of the parameters to "engine-default". To reset the entire parameter group specify the ResetAllParameters parameter. For parameter changes to take effect you must reboot any associated clusters.
- HTTP: `POST /` with `Action=ResetClusterParameterGroup`
- CLI: `aws redshift reset-cluster-parameter-group`
- boto3: `reset_cluster_parameter_group` (client `redshift`)
- IAM actions: `redshift:ResetClusterParameterGroup`

Request (`ResetClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes | length 0..2147483647 | The name of the cluster parameter group to be reset. |
| `ResetAllParameters` | boolean | no |  | If `true`, all parameters in the specified parameter group will be reset to their default values.<br>Default: `true` |
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> | no |  | An array of names of parameters to be reset. If ResetAllParameters option is not used, then at least one parameter name must be supplied.<br>Constraints: A maximum of 20 parameters can be reset in a single request. |

Response (`ClusterParameterGroupNameMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ParameterGroupName` | string | length 0..2147483647 | The name of the cluster parameter group. |
| `ParameterGroupStatus` | string | length 0..2147483647 | The status of the parameter group. For example, if you made a change to a parameter group name-value pair, then the change could be pending a reboot of an associated cluster. |

Errors: [`ClusterParameterGroupNotFoundFault`](shapes-1.md#clusterparametergroupnotfoundfault), [`InvalidClusterParameterGroupStateFault`](shapes-1.md#invalidclusterparametergroupstatefault)

### `ResizeCluster`

- Changes the size of the cluster. You can change the cluster's type, or change the number or type of nodes. The default behavior is to use the elastic resize method. With an elastic resize, your cluster is available for read and write operations more quickly than with the classic resize method.<br>Elastic resize operations have the following restrictions:<br>- You can only resize clusters of the following types:<br>- dc2.large<br>- dc2.8xlarge<br>- rg.large<br>- rg.xlarge<br>- rg.4xlarge<br>- rg.12xlarge<br>- ra3.large<br>- ra3.xlplus<br>- ra3.4xlarge<br>- ra3.16xlarge<br>- The type of nodes that you add must match the node type for the cluster.
- HTTP: `POST /` with `Action=ResizeCluster`
- CLI: `aws redshift resize-cluster`
- boto3: `resize_cluster` (client `redshift`)
- IAM actions: `redshift:ResizeCluster`

Request (`ResizeClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier for the cluster to resize. |
| `ClusterType` | string | no | length 0..2147483647 | The new cluster type for the specified cluster. |
| `NodeType` | string | no | length 0..2147483647 | The new node type for the nodes you are adding. If not specified, the cluster's current node type is used. |
| `NumberOfNodes` | integer | no |  | The new number of nodes for the cluster. If not specified, the cluster's current number of nodes is used. |
| `Classic` | boolean | no |  | A boolean value indicating whether the resize operation is using the classic resize process. If you don't provide this parameter or set the value to `false`, the resize type is elastic. |
| `ReservedNodeId` | string | no | length 0..2147483647 | The identifier of the reserved node. |
| `TargetReservedNodeOfferingId` | string | no | length 0..2147483647 | The identifier of the target reserved node offering. |

Response (`ResizeClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`InsufficientClusterCapacityFault`](shapes-1.md#insufficientclustercapacityfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidReservedNodeStateFault`](shapes-1.md#invalidreservednodestatefault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`NumberOfNodesPerClusterLimitExceededFault`](shapes-1.md#numberofnodesperclusterlimitexceededfault), [`NumberOfNodesQuotaExceededFault`](shapes-1.md#numberofnodesquotaexceededfault), [`ReservedNodeAlreadyExistsFault`](shapes-2.md#reservednodealreadyexistsfault), [`ReservedNodeAlreadyMigratedFault`](shapes-2.md#reservednodealreadymigratedfault), [`ReservedNodeNotFoundFault`](shapes-2.md#reservednodenotfoundfault), [`ReservedNodeOfferingNotFoundFault`](shapes-2.md#reservednodeofferingnotfoundfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault), [`UnsupportedOptionFault`](shapes-2.md#unsupportedoptionfault)

### `RestoreFromClusterSnapshot`

- Creates a new cluster from a snapshot. By default, Amazon Redshift creates the resulting cluster with the same configuration as the original cluster from which the snapshot was created, except that the new cluster is created with the default cluster security and parameter groups. After Amazon Redshift creates the cluster, you can use the ModifyCluster API to associate a different security group and different parameter group with the restored cluster. If you are using a DS node type, you can also choose to change to another DS node type of the same size during restore.<br>If you restore a cluster into a VPC, you must provide a cluster subnet group where you want the cluster restored.<br>VPC Block Public Access (BPA) enables you to block resources in VPCs and subnets that you own in a Region from reaching or being reached from the internet through internet gateways and egress-only internet gateways. If a subnet group for a provisioned cluster is in an account with VPC BPA turned on, the following capabilities are blocked:<br>- Creating a public cluster<br>- Restoring a public cluster<br>- Modifying a private cluster to be public<br>- Adding a subnet with VPC BPA turned on to the subnet group when there's at least one public cluster within the group<br>For more information about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.<br>For more information about working with snapshots, go to [Amazon Redshift Snapshots](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=RestoreFromClusterSnapshot`
- CLI: `aws redshift restore-from-cluster-snapshot`
- boto3: `restore_from_cluster_snapshot` (client `redshift`)
- IAM actions: `redshift:AssociateDataShareConsumer`, `redshift:RegisterNamespace`, `redshift:RestoreFromClusterSnapshot`, `iam:PassRole`

Request (`RestoreFromClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster that will be created from restoring the snapshot.<br>Constraints:<br>- Must contain from 1 to 63 alphanumeric characters or hyphens.<br>- Alphabetic characters must be lowercase.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>- Must be unique for all clusters within an Amazon Web Services account. |
| `SnapshotIdentifier` | string | no | length 0..2147483647 | The name of the snapshot from which to create the new cluster. This parameter isn't case sensitive. You must specify this parameter or `snapshotArn`, but not both.<br>Example: `my-snapshot-id` |
| `SnapshotArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the snapshot associated with the message to restore from a cluster. You must specify this parameter or `snapshotIdentifier`, but not both. |
| `SnapshotClusterIdentifier` | string | no | length 0..2147483647 | The name of the cluster the source snapshot was created from. This parameter is required if your IAM user has a policy containing a snapshot resource element that specifies anything other than \* for the cluster name. |
| `Port` | integer | no |  | The port number on which the cluster accepts connections.<br>Default: The same port as the original cluster.<br>Valid values: For clusters with DC2 nodes, must be within the range `1150`-`65535`. For clusters with RG or RA3 nodes, must be within the ranges `5431`-`5455` or `8191`-`8215`. |
| `AvailabilityZone` | string | no | length 0..2147483647 | The Amazon EC2 Availability Zone in which to restore the cluster.<br>Default: A random, system-chosen Availability Zone.<br>Example: `us-east-2a` |
| `AllowVersionUpgrade` | boolean | no |  | If `true`, major version upgrades can be applied during the maintenance window to the Amazon Redshift engine that is running on the cluster.<br>Default: `true` |
| `ClusterSubnetGroupName` | string | no | length 0..2147483647 | The name of the subnet group where you want to cluster restored.<br>A snapshot of cluster in VPC can be restored only in VPC. Therefore, you must provide subnet group name where you want the cluster restored. |
| `PubliclyAccessible` | boolean | no |  | If `true`, the cluster can be accessed from a public network.<br>Default: false |
| `OwnerAccount` | string | no | length 0..2147483647 | The Amazon Web Services account used to create or copy the snapshot. Required if you are restoring a snapshot you do not own, optional if you own the snapshot. |
| `HsmClientCertificateIdentifier` | string | no | length 0..2147483647 | Specifies the name of the HSM client certificate the Amazon Redshift cluster uses to retrieve the data encryption keys stored in an HSM. |
| `HsmConfigurationIdentifier` | string | no | length 0..2147483647 | Specifies the name of the HSM configuration that contains the information the Amazon Redshift cluster can use to retrieve and store keys in an HSM. |
| `ElasticIp` | string | no | length 0..2147483647 | The Elastic IP (EIP) address for the cluster. Don't specify the Elastic IP address for a publicly accessible cluster with availability zone relocation turned on. |
| `ClusterParameterGroupName` | string | no | length 0..2147483647 | The name of the parameter group to be associated with this cluster.<br>Default: The default Amazon Redshift cluster parameter group. For information about the default parameter group, go to [Working with Amazon Redshift Parameter Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html).<br>Constraints:<br>- Must be 1 to 255 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens. |
| `ClusterSecurityGroups` | list<string> | no |  | A list of security groups to be associated with this cluster.<br>Default: The default cluster security group for Amazon Redshift.<br>Cluster security groups only apply to clusters outside of VPCs. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of Virtual Private Cloud (VPC) security groups to be associated with the cluster.<br>Default: The default VPC security group is associated with the cluster.<br>VPC security groups only apply to clusters in VPCs. |
| `PreferredMaintenanceWindow` | string | no | length 0..2147483647 | The weekly time range (in UTC) during which automated cluster maintenance can occur.<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>Default: The value selected for the cluster from which the snapshot was taken. For more information about the time blocks for each region, see [Maintenance Windows](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html#rs-maintenance-windows) in Amazon Redshift Cluster Management Guide.<br>Valid Days: Mon \| Tue \| Wed \| Thu \| Fri \| Sat \| Sun<br>Constraints: Minimum 30-minute window. |
| `AutomatedSnapshotRetentionPeriod` | integer | no |  | The number of days that automated snapshots are retained. If the value is 0, automated snapshots are disabled. Even if automated snapshots are disabled, you can still create manual snapshots when you want with CreateClusterSnapshot.<br>You can't disable automated snapshots for RG or RA3 node types. Set the automated retention period from 1-35 days.<br>Default: The value selected for the cluster from which the snapshot was taken.<br>Constraints: Must be a value from 0 to 35. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The default number of days to retain a manual snapshot. If the value is -1, the snapshot is retained indefinitely. This setting doesn't change the retention period of existing snapshots.<br>The value must be either -1 or an integer between 1 and 3,653. |
| `KmsKeyId` | string | no | length 0..2147483647 | The Key Management Service (KMS) key ID of the encryption key that encrypts data in the cluster restored from a shared snapshot. You can also provide the key ID when you restore from an unencrypted snapshot to an encrypted cluster in the same account. Additionally, you can specify a new KMS key ID when you restore from an encrypted snapshot in the same account in order to change it. In that case, the restored cluster is encrypted with the new KMS key ID. |
| `NodeType` | string | no | length 0..2147483647 | The node type that the restored cluster will be provisioned with.<br>If you have a DC instance type, you must restore into that same instance type and size. In other words, you can only restore a dc2.large node type into another dc2 type. For more information about node types, see [About Clusters and Nodes](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html#rs-about-clusters-and-nodes) in the Amazon Redshift Cluster Management Guide. |
| `EnhancedVpcRouting` | boolean | no |  | An option that specifies whether to create the cluster with enhanced VPC routing enabled. To create a cluster that uses enhanced VPC routing, the cluster must be in a VPC. For more information, see [Enhanced VPC Routing](https://docs.aws.amazon.com/redshift/latest/mgmt/enhanced-vpc-routing.html) in the Amazon Redshift Cluster Management Guide.<br>If this option is `true`, enhanced VPC routing is enabled.<br>Default: false |
| `AdditionalInfo` | string | no | length 0..2147483647 | Reserved. |
| `IamRoles` | list<string> | no |  | A list of Identity and Access Management (IAM) roles that can be used by the cluster to access other Amazon Web Services services. You must supply the IAM roles in their Amazon Resource Name (ARN) format.<br>The maximum number of IAM roles that you can associate is subject to a quota. For more information, go to [Quotas and limits](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide. |
| `MaintenanceTrackName` | string | no | length 0..2147483647 | The name of the maintenance track for the restored cluster. When you take a snapshot, the snapshot inherits the `MaintenanceTrack` value from the cluster. The snapshot might be on a different track than the cluster that was the source for the snapshot. For example, suppose that you take a snapshot of a cluster that is on the current track and then change the cluster to be on the trailing track. In this case, the snapshot and the source cluster are on different tracks. |
| `SnapshotScheduleIdentifier` | string | no | length 0..2147483647 | A unique identifier for the snapshot schedule. |
| `NumberOfNodes` | integer | no |  | The number of nodes specified when provisioning the restored cluster. |
| `AvailabilityZoneRelocation` | boolean | no |  | The option to enable relocation for an Amazon Redshift cluster between Availability Zones after the cluster is restored. |
| `AquaConfigurationStatus` | [AquaConfigurationStatus](shapes-1.md#aquaconfigurationstatus) | no |  | This parameter is retired. It does not set the AQUA configuration status. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator). |
| `DefaultIamRoleArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) for the IAM role that was set as default for the cluster when the cluster was last modified while it was restored from a snapshot. |
| `ReservedNodeId` | string | no | length 0..2147483647 | The identifier of the target reserved node offering. |
| `TargetReservedNodeOfferingId` | string | no | length 0..2147483647 | The identifier of the target reserved node offering. |
| `Encrypted` | boolean | no |  | Enables support for restoring an unencrypted snapshot to a cluster encrypted with Key Management Service (KMS) and a customer managed key. |
| `ManageMasterPassword` | boolean | no |  | If `true`, Amazon Redshift uses Secrets Manager to manage the restored cluster's admin credentials. If `ManageMasterPassword` is false or not set, Amazon Redshift uses the admin credentials the cluster had at the time the snapshot was taken. |
| `MasterPasswordSecretKmsKeyId` | string | no | length 0..2147483647 | The ID of the Key Management Service (KMS) key used to encrypt and store the cluster's admin credentials secret. You can only use this parameter if `ManageMasterPassword` is true. |
| `IpAddressType` | string | no | length 0..2147483647 | The IP address type for the cluster. Possible values are `ipv4` and `dualstack`. |
| `MultiAZ` | boolean | no |  | If true, the snapshot will be restored to a cluster deployed in two Availability Zones. |
| `CatalogName` | string | no | length 1..64; pattern `^[a-z0-9_-]*[a-z]+[a-z0-9_-]*$` | The name of the Glue Data Catalog that will be associated with the cluster enabled with Amazon Redshift federated permissions.<br>Constraints:<br>- Must contain at least one lowercase letter.<br>- Can only contain lowercase letters (a-z), numbers (0-9), underscores (\_), and hyphens (-).<br>Pattern: `^[a-z0-9_-]*[a-z]+[a-z0-9_-]*$`<br>Example: `my-catalog_01` |
| `RedshiftIdcApplicationArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the IAM Identity Center application used for enabling Amazon Web Services IAM Identity Center trusted identity propagation on a cluster enabled with Amazon Redshift federated permissions. |
| `IdentityConfiguration` | [IdentityConfiguration](shapes-2.md#identityconfiguration) | no |  | The identity configuration for the restored cluster. |

Response (`RestoreFromClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`AccessToSnapshotDeniedFault`](shapes-1.md#accesstosnapshotdeniedfault), [`ClusterAlreadyExistsFault`](shapes-1.md#clusteralreadyexistsfault), [`ClusterParameterGroupNotFoundFault`](shapes-1.md#clusterparametergroupnotfoundfault), [`ClusterQuotaExceededFault`](shapes-1.md#clusterquotaexceededfault), [`ClusterSecurityGroupNotFoundFault`](shapes-1.md#clustersecuritygroupnotfoundfault), [`ClusterSnapshotNotFoundFault`](shapes-1.md#clustersnapshotnotfoundfault), [`ClusterSubnetGroupNotFoundFault`](shapes-1.md#clustersubnetgroupnotfoundfault), [`DependentServiceAccessDeniedFault`](shapes-1.md#dependentserviceaccessdeniedfault), [`DependentServiceRequestThrottlingFault`](shapes-1.md#dependentservicerequestthrottlingfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`HsmClientCertificateNotFoundFault`](shapes-1.md#hsmclientcertificatenotfoundfault), [`HsmConfigurationNotFoundFault`](shapes-1.md#hsmconfigurationnotfoundfault), [`InsufficientClusterCapacityFault`](shapes-1.md#insufficientclustercapacityfault), [`InvalidClusterSnapshotStateFault`](shapes-1.md#invalidclustersnapshotstatefault), [`InvalidClusterSubnetGroupStateFault`](shapes-1.md#invalidclustersubnetgroupstatefault), [`InvalidClusterTrackFault`](shapes-1.md#invalidclustertrackfault), [`InvalidElasticIpFault`](shapes-1.md#invalidelasticipfault), [`InvalidReservedNodeStateFault`](shapes-1.md#invalidreservednodestatefault), [`InvalidRestoreFault`](shapes-1.md#invalidrestorefault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`Ipv6CidrBlockNotFoundFault`](shapes-1.md#ipv6cidrblocknotfoundfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`NumberOfNodesPerClusterLimitExceededFault`](shapes-1.md#numberofnodesperclusterlimitexceededfault), [`NumberOfNodesQuotaExceededFault`](shapes-1.md#numberofnodesquotaexceededfault), [`RedshiftIdcApplicationNotExistsFault`](shapes-2.md#redshiftidcapplicationnotexistsfault), [`ReservedNodeAlreadyExistsFault`](shapes-2.md#reservednodealreadyexistsfault), [`ReservedNodeAlreadyMigratedFault`](shapes-2.md#reservednodealreadymigratedfault), [`ReservedNodeNotFoundFault`](shapes-2.md#reservednodenotfoundfault), [`ReservedNodeOfferingNotFoundFault`](shapes-2.md#reservednodeofferingnotfoundfault), [`SnapshotScheduleNotFoundFault`](shapes-2.md#snapshotschedulenotfoundfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `RestoreTableFromClusterSnapshot`

- Creates a new table from a table in an Amazon Redshift cluster snapshot. You must create the new table within the Amazon Redshift cluster that the snapshot was taken from.<br>You cannot use `RestoreTableFromClusterSnapshot` to restore a table with the same name as an existing table in an Amazon Redshift cluster. That is, you cannot overwrite an existing table in a cluster with a restored table. If you want to replace your original table with a new, restored table, then rename or drop your original table before you call `RestoreTableFromClusterSnapshot`. When you have renamed your original table, then you can pass the original name of the table as the `NewTableName` parameter value in the call to `RestoreTableFromClusterSnapshot`. This way, you can replace the original table with the table created from the snapshot.<br>You can't use this operation to restore tables with [interleaved sort keys](https://docs.aws.amazon.com/redshift/latest/dg/t_Sorting_data.html#t_Sorting_data-interleaved).
- HTTP: `POST /` with `Action=RestoreTableFromClusterSnapshot`
- CLI: `aws redshift restore-table-from-cluster-snapshot`
- boto3: `restore_table_from_cluster_snapshot` (client `redshift`)
- IAM actions: `redshift:RestoreTableFromClusterSnapshot`

Request (`RestoreTableFromClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the Amazon Redshift cluster to restore the table to. |
| `SnapshotIdentifier` | string | yes | length 0..2147483647 | The identifier of the snapshot to restore the table from. This snapshot must have been created from the Amazon Redshift cluster specified by the `ClusterIdentifier` parameter. |
| `SourceDatabaseName` | string | yes | length 0..2147483647 | The name of the source database that contains the table to restore from. |
| `SourceSchemaName` | string | no | length 0..2147483647 | The name of the source schema that contains the table to restore from. If you do not specify a `SourceSchemaName` value, the default is `public`. |
| `SourceTableName` | string | yes | length 0..2147483647 | The name of the source table to restore from. |
| `TargetDatabaseName` | string | no | length 0..2147483647 | The name of the database to restore the table to. |
| `TargetSchemaName` | string | no | length 0..2147483647 | The name of the schema to restore the table to. |
| `NewTableName` | string | yes | length 0..2147483647 | The name of the table to create as a result of the current request. |
| `EnableCaseSensitiveIdentifier` | boolean | no |  | Indicates whether name identifiers for database, schema, and table are case sensitive. If `true`, the names are case sensitive. If `false` (default), the names are not case sensitive. |

Response (`RestoreTableFromClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableRestoreStatus` | [TableRestoreStatus](shapes-2.md#tablerestorestatus) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`ClusterSnapshotNotFoundFault`](shapes-1.md#clustersnapshotnotfoundfault), [`InProgressTableRestoreQuotaExceededFault`](shapes-1.md#inprogresstablerestorequotaexceededfault), [`InvalidClusterSnapshotStateFault`](shapes-1.md#invalidclustersnapshotstatefault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidTableRestoreArgumentFault`](shapes-1.md#invalidtablerestoreargumentfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `ResumeCluster`

- Resumes a paused cluster.
- HTTP: `POST /` with `Action=ResumeCluster`
- CLI: `aws redshift resume-cluster`
- boto3: `resume_cluster` (client `redshift`)
- IAM actions: `redshift:ResumeCluster`

Request (`ResumeClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster to be resumed. |

Response (`ResumeClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InsufficientClusterCapacityFault`](shapes-1.md#insufficientclustercapacityfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `RevokeClusterSecurityGroupIngress`

- Revokes an ingress rule in an Amazon Redshift security group for a previously authorized IP range or Amazon EC2 security group. To add an ingress rule, see AuthorizeClusterSecurityGroupIngress. For information about managing security groups, go to [Amazon Redshift Cluster Security Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-security-groups.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=RevokeClusterSecurityGroupIngress`
- CLI: `aws redshift revoke-cluster-security-group-ingress`
- boto3: `revoke_cluster_security_group_ingress` (client `redshift`)
- IAM actions: `redshift:RevokeClusterSecurityGroupIngress`

Request (`RevokeClusterSecurityGroupIngressMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSecurityGroupName` | string | yes | length 0..2147483647 | The name of the security Group from which to revoke the ingress rule. |
| `CIDRIP` | string | no | length 0..2147483647 | The IP range for which to revoke access. This range must be a valid Classless Inter-Domain Routing (CIDR) block of IP addresses. If `CIDRIP` is specified, `EC2SecurityGroupName` and `EC2SecurityGroupOwnerId` cannot be provided. |
| `EC2SecurityGroupName` | string | no | length 0..2147483647 | The name of the EC2 Security Group whose access is to be revoked. If `EC2SecurityGroupName` is specified, `EC2SecurityGroupOwnerId` must also be provided and `CIDRIP` cannot be provided. |
| `EC2SecurityGroupOwnerId` | string | no | length 0..2147483647 | The Amazon Web Services account number of the owner of the security group specified in the `EC2SecurityGroupName` parameter. The Amazon Web Services access key ID is not an acceptable value. If `EC2SecurityGroupOwnerId` is specified, `EC2SecurityGroupName` must also be provided. and `CIDRIP` cannot be provided.<br>Example: `111122223333` |

Response (`RevokeClusterSecurityGroupIngressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterSecurityGroup` | [ClusterSecurityGroup](shapes-2.md#clustersecuritygroup) |  |  |

Errors: [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`ClusterSecurityGroupNotFoundFault`](shapes-1.md#clustersecuritygroupnotfoundfault), [`InvalidClusterSecurityGroupStateFault`](shapes-1.md#invalidclustersecuritygroupstatefault)

### `RevokeEndpointAccess`

- Revokes access to a cluster.
- HTTP: `POST /` with `Action=RevokeEndpointAccess`
- CLI: `aws redshift revoke-endpoint-access`
- boto3: `revoke_endpoint_access` (client `redshift`)
- IAM actions: `redshift:RevokeEndpointAccess`

Request (`RevokeEndpointAccessMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The cluster to revoke access from. |
| `Account` | string | no | length 0..2147483647 | The Amazon Web Services account ID whose access is to be revoked. |
| `VpcIds` | list<string> | no |  | The virtual private cloud (VPC) identifiers for which access is to be revoked. |
| `Force` | boolean | no |  | Indicates whether to force the revoke action. If true, the Redshift-managed VPC endpoints associated with the endpoint authorization are also deleted. |

Response (`EndpointAuthorization`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Grantor` | string | length 0..2147483647 | The Amazon Web Services account ID of the cluster owner. |
| `Grantee` | string | length 0..2147483647 | The Amazon Web Services account ID of the grantee of the cluster. |
| `ClusterIdentifier` | string | length 0..2147483647 | The cluster identifier. |
| `AuthorizeTime` | timestamp |  | The time (UTC) when the authorization was created. |
| `ClusterStatus` | string | length 0..2147483647 | The status of the cluster. |
| `Status` | [AuthorizationStatus](shapes-1.md#authorizationstatus) |  | The status of the authorization action. |
| `AllowedAllVPCs` | boolean |  | Indicates whether all VPCs in the grantee account are allowed access to the cluster. |
| `AllowedVPCs` | list<string> |  | The VPCs allowed access to the cluster. |
| `EndpointCount` | integer |  | The number of Redshift-managed VPC endpoints created for the authorization. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`EndpointAuthorizationNotFoundFault`](shapes-1.md#endpointauthorizationnotfoundfault), [`EndpointNotFoundFault`](shapes-1.md#endpointnotfoundfault), [`InvalidAuthorizationStateFault`](shapes-1.md#invalidauthorizationstatefault), [`InvalidClusterSecurityGroupStateFault`](shapes-1.md#invalidclustersecuritygroupstatefault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidEndpointStateFault`](shapes-1.md#invalidendpointstatefault)

### `RevokeSnapshotAccess`

- Removes the ability of the specified Amazon Web Services account to restore the specified snapshot. If the account is currently restoring the snapshot, the restore will run to completion.<br>For more information about working with snapshots, go to [Amazon Redshift Snapshots](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=RevokeSnapshotAccess`
- CLI: `aws redshift revoke-snapshot-access`
- boto3: `revoke_snapshot_access` (client `redshift`)
- IAM actions: `redshift:RevokeSnapshotAccess`

Request (`RevokeSnapshotAccessMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotIdentifier` | string | no | length 0..2147483647 | The identifier of the snapshot that the account can no longer access. |
| `SnapshotArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the snapshot associated with the message to revoke access. |
| `SnapshotClusterIdentifier` | string | no | length 0..2147483647 | The identifier of the cluster the snapshot was created from. This parameter is required if your IAM user has a policy containing a snapshot resource element that specifies anything other than \* for the cluster name. |
| `AccountWithRestoreAccess` | string | yes | length 0..2147483647 | The identifier of the Amazon Web Services account that can no longer restore the specified snapshot. |

Response (`RevokeSnapshotAccessResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-2.md#snapshot) |  |  |

Errors: [`AccessToSnapshotDeniedFault`](shapes-1.md#accesstosnapshotdeniedfault), [`AuthorizationNotFoundFault`](shapes-1.md#authorizationnotfoundfault), [`ClusterSnapshotNotFoundFault`](shapes-1.md#clustersnapshotnotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `RotateEncryptionKey`

- Rotates the encryption keys for a cluster.
- HTTP: `POST /` with `Action=RotateEncryptionKey`
- CLI: `aws redshift rotate-encryption-key`
- boto3: `rotate_encryption_key` (client `redshift`)
- IAM actions: `redshift:RotateEncryptionKey`

Request (`RotateEncryptionKeyMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier of the cluster that you want to rotate the encryption keys for.<br>Constraints: Must be the name of valid cluster that has encryption enabled. |

Response (`RotateEncryptionKeyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`DependentServiceRequestThrottlingFault`](shapes-1.md#dependentservicerequestthrottlingfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `UpdatePartnerStatus`

- Updates the status of a partner integration.
- HTTP: `POST /` with `Action=UpdatePartnerStatus`
- CLI: `aws redshift update-partner-status`
- boto3: `update_partner_status` (client `redshift`)
- IAM actions: `redshift:UpdatePartnerStatus`

Request (`UpdatePartnerStatusInputMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that owns the cluster. |
| `ClusterIdentifier` | string | yes | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | The cluster identifier of the cluster whose partner integration status is being updated. |
| `DatabaseName` | string | yes | length 0..127; pattern `^[\p{L}_][\p{L}\p{N}@$#_]+$` | The name of the database whose partner integration status is being updated. |
| `PartnerName` | string | yes | length 0..255; pattern `^[a-zA-Z0-9\-_]+$` | The name of the partner whose integration status is being updated. |
| `Status` | [PartnerIntegrationStatus](shapes-2.md#partnerintegrationstatus) | yes |  | The value of the updated status. |
| `StatusMessage` | string | no | length 0..262144; pattern `^[\x20-\x7E]+$` | The status message provided by the partner. |

Response (`PartnerIntegrationOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatabaseName` | string | length 0..127; pattern `^[\p{L}_][\p{L}\p{N}@$#_]+$` | The name of the database that receives data from the partner. |
| `PartnerName` | string | length 0..255; pattern `^[a-zA-Z0-9\-_]+$` | The name of the partner that is authorized to send data. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`PartnerNotFoundFault`](shapes-2.md#partnernotfoundfault), [`UnauthorizedPartnerIntegrationFault`](shapes-2.md#unauthorizedpartnerintegrationfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/redshift/service/2012-12-01/redshift-2012-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `RestoreFromClusterSnapshot`: the model description of `AquaConfigurationStatus` says "This parameter is retired. It does not set the AQUA configuration status. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator).".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/redshift/2012-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/redshift/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift/service/2012-12-01/redshift-2012-12-01.json
---

# Amazon Redshift data types (redshift) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `redshift`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift/service/2012-12-01/redshift-2012-12-01.json#L4969-L4979 (shape `DataShareType`, lines 4969-4979 of the model file, verbatim):

```json
    "com.amazonaws.redshift#DataShareType": {
      "type": "enum",
      "members": {
        "INTERNAL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "INTERNAL"
          }
        }
      }
    },
```

## Options / Props

### AccessToClusterDeniedFault

- Kind: structure (error, client, HTTP 400)
- You are not authorized to access the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AccessToSnapshotDeniedFault

- Kind: structure (error, client, HTTP 400)
- The owner of the specified snapshot has not authorized your account to access the snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AccountAttribute

- Kind: structure
- A name value pair that describes an aspect of an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no | length 0..2147483647 | The name of the attribute. |
| `AttributeValues` | list<[AttributeValueTarget](shapes-1.md#attributevaluetarget)> | no |  | A list of attribute values. |

### AccountIdentityConfiguration

- Kind: structure
- The account-level identity configuration for Amazon Redshift in the current Amazon Web Services Region. These settings are the default for provisioned clusters and Redshift Serverless namespaces in the Region that don't override them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityFederation` | [AccountIdentityFederation](shapes-1.md#accountidentityfederation) | no |  | The account-level identity federation setting, which controls how a TIP for IAM federated user's login is handled. |
| `SystemRolesFederation` | [AccountSystemRolesFederation](shapes-1.md#accountsystemrolesfederation) | no |  | The account-level system roles federation setting, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant. |

### AccountIdentityFederation

- Kind: structure
- The account-level identity federation setting for Amazon Redshift in the current Amazon Web Services Region, which controls how a TIP for IAM federated user's login is handled. This is the default for provisioned clusters and Redshift Serverless namespaces in the Region that don't override it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [IdentityFederationValue](shapes-1.md#identityfederationvalue) | yes |  | The identity federation mode for the account, which determines how a TIP for IAM federated user's login is handled. This is the default mode for provisioned clusters and Redshift Serverless namespaces in the Region that don't override it.<br>Default: `DEFAULT`<br>Valid values are:<br>- `DEFAULT` – Preserves existing IAM role-based access and records the IAM federated user's subject in [STL_CONNECTION_LOG](https://docs.aws.amazon.com/redshift/latest/dg/r_STL_CONNECTION_LOG.html). If the IAM role has no database user, the federated user logs in as the database user with the same name, which is created if it doesn't exist. The login fails if that database user exists but is not enabled for federation. Does not associate IdP groups with database roles.<br>- `FEDERATED` – Logs the IAM federated user in as the database user with the same name, or creates that user if none exists. Does not associate IdP groups with database roles.<br>- `FEDERATED_WITH_GROUPS` – Everything in `FEDERATED`. In addition, associates each IdP group with the existing database role with the same name. Associates a group with a system-defined role only if the system roles federation setting allows it. |

### AccountSystemRolesFederation

- Kind: structure
- The account-level system roles federation setting for Amazon Redshift in the current Amazon Web Services Region, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant to a TIP for IAM federated user with groups. This is the default for provisioned clusters and Redshift Serverless namespaces in the Region that don't override it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Roles` | list<string> | no | length 0..20 | The Amazon Redshift system-defined roles that an identity provider (IdP) group can grant to a TIP for IAM federated user with groups. An empty list means no system-defined roles. For the available roles, see [System-defined roles](https://docs.aws.amazon.com/redshift/latest/dg/r_roles-default.html) in the Amazon Redshift Database Developer Guide.<br>Default: no system-defined roles |

### AccountWithRestoreAccess

- Kind: structure
- Describes an Amazon Web Services account authorized to restore a snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 0..2147483647 | The identifier of an Amazon Web Services account authorized to restore a snapshot. |
| `AccountAlias` | string | no | length 0..2147483647 | The identifier of an Amazon Web Services support account authorized to restore a snapshot. For Amazon Web Services Support, the identifier is `amazon-redshift-support`. |

### ActionType

- Kind: enum

| Value | Description |
|---|---|
| `restore-cluster` |  |
| `recommend-node-config` |  |
| `resize-cluster` |  |

### ApplicationType

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `Lakehouse` |  |

### AquaConfiguration

- Kind: structure
- The operation that uses this structure is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AquaStatus` | [AquaStatus](shapes-1.md#aquastatus) | no |  | This field is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator). |
| `AquaConfigurationStatus` | [AquaConfigurationStatus](shapes-1.md#aquaconfigurationstatus) | no |  | This field is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator). |

### AquaConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |
| `auto` |  |

### AquaStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |
| `applying` |  |

### Association

- Kind: structure
- Contains information about the custom domain name association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomDomainCertificateArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) for the certificate associated with the custom domain. |
| `CustomDomainCertificateExpiryDate` | timestamp | no |  | The expiration date for the certificate. |
| `CertificateAssociations` | list<[CertificateAssociation](shapes-1.md#certificateassociation)> | no |  | A list of all associated clusters and domain names tied to a specific certificate. |

### AttributeValueTarget

- Kind: structure
- Describes an attribute value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeValue` | string | no | length 0..2147483647 | The value of the attribute. |

### AuthenticationProfile

- Kind: structure
- Describes an authentication profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationProfileName` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | The name of the authentication profile. |
| `AuthenticationProfileContent` | string | no | length 0..2147483647 | The content of the authentication profile in JSON format. The maximum length of the JSON string is determined by a quota for your account. |

### AuthenticationProfileAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The authentication profile already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AuthenticationProfileNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The authentication profile can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AuthenticationProfileQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The size or number of authentication profiles has exceeded the quota. The maximum length of the JSON string and maximum number of authentication profiles is determined by a quota for your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AuthorizationAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified CIDR block or EC2 security group is already authorized for the specified cluster security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AuthorizationNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified CIDR IP range or EC2 security group is not authorized for the specified cluster security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AuthorizationQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The authorization quota for the cluster security group has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AuthorizationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Authorized` |  |
| `Revoking` |  |

### AuthorizedTokenIssuer

- Kind: structure
- The authorized token issuer for the Amazon Redshift IAM Identity Center application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustedTokenIssuerArn` | string | no | length 0..2147483647 | The ARN for the authorized token issuer for integrating Amazon Redshift with IDC Identity Center. |
| `AuthorizedAudiencesList` | list<string> | no |  | The list of audiences for the authorized token issuer for integrating Amazon Redshift with IDC Identity Center. |

### BatchDeleteRequestSizeExceededFault

- Kind: structure (error, client, HTTP 400)
- The maximum number for a batch delete of snapshots has been reached. The limit is 100.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BatchModifyClusterSnapshotsLimitExceededFault

- Kind: structure (error, client, HTTP 400)
- The maximum number for snapshot identifiers has been reached. The limit is 100.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BucketNotFoundFault

- Kind: structure (error, client, HTTP 400)
- Could not find the specified S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CertificateAssociation

- Kind: structure
- A cluster ID and custom domain name tied to a specific certificate. These are typically returned in a list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomDomainName` | string | no | length 0..2147483647 | The custom domain name for the certificate association. |
| `ClusterIdentifier` | string | no | length 0..2147483647 | The cluster identifier for the certificate association. |

### ClusterAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The account already has a cluster with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterIamRole

- Kind: structure
- An Identity and Access Management (IAM) role that can be used by the associated Amazon Redshift cluster to access other Amazon Web Services services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamRoleArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the IAM role, for example, `arn:aws:iam::123456789012:role/RedshiftCopyUnload`. |
| `ApplyStatus` | string | no | length 0..2147483647 | A value that describes the status of the IAM role's association with an Amazon Redshift cluster.<br>The following are possible statuses and descriptions.<br>- `in-sync`: The role is available for use by the cluster.<br>- `adding`: The role is in the process of being associated with the cluster.<br>- `removing`: The role is in the process of being disassociated with the cluster. |

### ClusterNode

- Kind: structure
- The identifier of a node in a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeRole` | string | no | length 0..2147483647 | Whether the node is a leader node or a compute node. |
| `PrivateIPAddress` | string | no | length 0..2147483647 | The private IP address of a node within a cluster. |
| `PublicIPAddress` | string | no | length 0..2147483647 | The public IP address of a node within a cluster. |

### ClusterNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The `ClusterIdentifier` parameter does not refer to an existing cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterOnLatestRevisionFault

- Kind: structure (error, client, HTTP 400)
- Cluster is already on the latest database revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterParameterGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A cluster parameter group with the same name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterParameterGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The parameter group name does not refer to an existing parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterParameterGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in the user exceeding the allowed number of cluster parameter groups. For information about increasing your quota, go to [Limits in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterParameterGroupStatus

- Kind: structure
- Describes the status of a parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | no | length 0..2147483647 | The name of the cluster parameter group. |
| `ParameterApplyStatus` | string | no | length 0..2147483647 | The status of parameter updates. |
| `ClusterParameterStatusList` | list<[ClusterParameterStatus](shapes-1.md#clusterparameterstatus)> | no |  | The list of parameter statuses.<br>For more information about parameters and parameter groups, go to [Amazon Redshift Parameter Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the Amazon Redshift Cluster Management Guide. |

### ClusterParameterStatus

- Kind: structure
- Describes the status of a parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no | length 0..2147483647 | The name of the parameter. |
| `ParameterApplyStatus` | string | no | length 0..2147483647 | The status of the parameter that indicates whether the parameter is in sync with the database, waiting for a cluster reboot, or encountered an error when being applied.<br>The following are possible statuses and descriptions.<br>- `in-sync`: The parameter value is in sync with the database.<br>- `pending-reboot`: The parameter value will be applied after the cluster reboots.<br>- `applying`: The parameter value is being applied to the database.<br>- `invalid-parameter`: Cannot apply the parameter value because it has an invalid value or syntax.<br>- `apply-deferred`: The parameter contains static property changes. The changes are deferred until the cluster reboots.<br>- `apply-error`: Cannot connect to the cluster. The parameter change will be applied after the cluster reboots.<br>- `unknown-error`: Cannot apply the parameter change right now. The change will be applied after the cluster reboots. |
| `ParameterApplyErrorDescription` | string | no | length 0..2147483647 | The error that prevented the parameter from being applied to the database. |

### ClusterQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would exceed the allowed number of cluster instances for this account. For information about increasing your quota, go to [Limits in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterSecurityGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A cluster security group with the same name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterSecurityGroupMembership

- Kind: structure
- Describes a cluster security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSecurityGroupName` | string | no | length 0..2147483647 | The name of the cluster security group. |
| `Status` | string | no | length 0..2147483647 | The status of the cluster security group. |

### ClusterSecurityGroupNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The cluster security group name does not refer to an existing cluster security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterSecurityGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in the user exceeding the allowed number of cluster security groups. For information about increasing your quota, go to [Limits in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterSnapshotAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The value specified as a snapshot identifier is already used by an existing snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterSnapshotCopyStatus

- Kind: structure
- Returns the destination region and retention period that are configured for cross-region snapshot copy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationRegion` | string | no | length 0..2147483647 | The destination region that snapshots are automatically copied to when cross-region snapshot copy is enabled. |
| `RetentionPeriod` | long | no |  | The number of days that automated snapshots are retained in the destination region after they are copied from a source region. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The number of days that automated snapshots are retained in the destination region after they are copied from a source region. If the value is -1, the manual snapshot is retained indefinitely.<br>The value must be either -1 or an integer between 1 and 3,653. |
| `SnapshotCopyGrantName` | string | no | length 0..2147483647 | The name of the snapshot copy grant. |

### ClusterSnapshotNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The snapshot identifier does not refer to an existing cluster snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterSnapshotQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in the user exceeding the allowed number of cluster snapshots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterSubnetGroupAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- A ClusterSubnetGroupName is already used by an existing cluster subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterSubnetGroupNotFoundFault

- Kind: structure (error, client, HTTP 400)
- The cluster subnet group name does not refer to an existing cluster subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterSubnetGroupQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in user exceeding the allowed number of cluster subnet groups. For information about increasing your quota, go to [Limits in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterSubnetQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would result in user exceeding the allowed number of subnets in a cluster subnet groups. For information about increasing your quota, go to [Limits in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClusterVersion

- Kind: structure
- Describes a cluster version, including the parameter group family and description of the version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterVersion` | string | no | length 0..2147483647 | The version number used by the cluster. |
| `ClusterParameterGroupFamily` | string | no | length 0..2147483647 | The name of the cluster parameter group family for the cluster. |
| `Description` | string | no | length 0..2147483647 | The description of the cluster version. |

### ConflictPolicyUpdateFault

- Kind: structure (error, client, HTTP 409)
- There is a conflict while updating the resource policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CopyToRegionDisabledFault

- Kind: structure (error, client, HTTP 400)
- Cross-region snapshot copy was temporarily disabled. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomCnameAssociationFault

- Kind: structure (error, client, HTTP 400)
- An error occurred when an attempt was made to change the custom domain association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomDomainAssociationNotFoundFault

- Kind: structure (error, client, HTTP 404)
- An error occurred. The custom domain name couldn't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DataShare

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataShareArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the datashare that the consumer is to use. |
| `ProducerArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the producer namespace. |
| `AllowPubliclyAccessibleConsumers` | boolean | no |  | A value that specifies whether the datashare can be shared to a publicly accessible cluster. |
| `DataShareAssociations` | list<[DataShareAssociation](shapes-1.md#datashareassociation)> | no |  | A value that specifies when the datashare has an association between producer and data consumers. |
| `ManagedBy` | string | no | length 0..2147483647 | The identifier of a datashare to show its managing entity. |
| `DataShareType` | [DataShareType](shapes-1.md#datasharetype) | no |  | The type of the datashare created by RegisterNamespace. |

### DataShareAssociation

- Kind: structure
- The association of a datashare from a producer account with a data consumer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsumerIdentifier` | string | no | length 0..2147483647 | The name of the consumer accounts that have an association with a producer datashare. |
| `Status` | [DataShareStatus](shapes-1.md#datasharestatus) | no |  | The status of the datashare that is associated. |
| `ConsumerRegion` | string | no | length 0..2147483647 | The Amazon Web Services Region of the consumer accounts that have an association with a producer datashare. |
| `CreatedDate` | timestamp | no |  | The creation date of the datashare that is associated. |
| `StatusChangeDate` | timestamp | no |  | The status change data of the datashare that is associated. |
| `ProducerAllowedWrites` | boolean | no |  | Specifies whether write operations were allowed during data share authorization. |
| `ConsumerAcceptedWrites` | boolean | no |  | Specifies whether write operations were allowed during data share association. |

### DataShareStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `PENDING_AUTHORIZATION` |  |
| `AUTHORIZED` |  |
| `DEAUTHORIZED` |  |
| `REJECTED` |  |
| `AVAILABLE` |  |

### DataShareStatusForConsumer

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `AVAILABLE` |  |

### DataShareStatusForProducer

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `AUTHORIZED` |  |
| `PENDING_AUTHORIZATION` |  |
| `DEAUTHORIZED` |  |
| `REJECTED` |  |

### DataShareType

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL` |  |

### DataTransferProgress

- Kind: structure
- Describes the status of a cluster while it is in the process of resizing with an incremental resize.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no | length 0..2147483647 | Describes the status of the cluster. While the transfer is in progress the status is `transferringdata`. |
| `CurrentRateInMegaBytesPerSecond` | double | no |  | Describes the data transfer rate in MB's per second. |
| `TotalDataInMegaBytes` | long | no |  | Describes the total amount of data to be transfered in megabytes. |
| `DataTransferredInMegaBytes` | long | no |  | Describes the total amount of data that has been transfered in MB's. |
| `EstimatedTimeToCompletionInSeconds` | long | no |  | Describes the estimated number of seconds remaining to complete the transfer. |
| `ElapsedTimeInSeconds` | long | no |  | Describes the number of seconds that have elapsed during the data transfer. |

### DeferredMaintenanceWindow

- Kind: structure
- Describes a deferred maintenance window

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeferMaintenanceIdentifier` | string | no | length 0..2147483647 | A unique identifier for the maintenance window. |
| `DeferMaintenanceStartTime` | timestamp | no |  | A timestamp for the beginning of the time period when we defer maintenance. |
| `DeferMaintenanceEndTime` | timestamp | no |  | A timestamp for the end of the time period when we defer maintenance. |

### DeleteClusterSnapshotMessage

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotIdentifier` | string | yes | length 0..2147483647 | The unique identifier of the manual snapshot to be deleted.<br>Constraints: Must be the name of an existing snapshot that is in the `available`, `failed`, or `cancelled` state. |
| `SnapshotClusterIdentifier` | string | no | length 0..2147483647 | The unique identifier of the cluster the snapshot was created from. This parameter is required if your IAM user has a policy containing a snapshot resource element that specifies anything other than \* for the cluster name.<br>Constraints: Must be the name of valid cluster. |

### DependentServiceAccessDeniedFault

- Kind: structure (error, client, HTTP 403)
- A dependent service denied access for the integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DependentServiceRequestThrottlingFault

- Kind: structure (error, client, HTTP 400)
- The request cannot be completed because a dependent service is throttling requests made by Amazon Redshift on your behalf. Wait and retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DependentServiceUnavailableFault

- Kind: structure (error, client, HTTP 400)
- Your request cannot be completed because a dependent internal service is temporarily unavailable. Wait 30 to 60 seconds and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DescribeIntegrationsFilter

- Kind: structure
- A set of elements to filter the returned integrations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [DescribeIntegrationsFilterName](shapes-1.md#describeintegrationsfiltername) | yes |  | Specifies the type of integration filter. |
| `Values` | list<string> | yes |  | Specifies the values to filter on. |

### DescribeIntegrationsFilterName

- Kind: enum

| Value | Description |
|---|---|
| `integration-arn` |  |
| `source-arn` |  |
| `source-types` |  |
| `status` |  |

### ElasticIpStatus

- Kind: structure
- Describes the status of the elastic IP (EIP) address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ElasticIp` | string | no | length 0..2147483647 | The elastic IP (EIP) address for the cluster. |
| `Status` | string | no | length 0..2147483647 | The status of the elastic IP (EIP) address. |

### EndpointAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The account already has a Redshift-managed VPC endpoint with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EndpointAuthorization

- Kind: structure
- Describes an endpoint authorization for authorizing Redshift-managed VPC endpoint access to a cluster across Amazon Web Services accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Grantor` | string | no | length 0..2147483647 | The Amazon Web Services account ID of the cluster owner. |
| `Grantee` | string | no | length 0..2147483647 | The Amazon Web Services account ID of the grantee of the cluster. |
| `ClusterIdentifier` | string | no | length 0..2147483647 | The cluster identifier. |
| `AuthorizeTime` | timestamp | no |  | The time (UTC) when the authorization was created. |
| `ClusterStatus` | string | no | length 0..2147483647 | The status of the cluster. |
| `Status` | [AuthorizationStatus](shapes-1.md#authorizationstatus) | no |  | The status of the authorization action. |
| `AllowedAllVPCs` | boolean | no |  | Indicates whether all VPCs in the grantee account are allowed access to the cluster. |
| `AllowedVPCs` | list<string> | no |  | The VPCs allowed access to the cluster. |
| `EndpointCount` | integer | no |  | The number of Redshift-managed VPC endpoints created for the authorization. |

### EndpointAuthorizationAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The authorization already exists for this endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EndpointAuthorizationNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The authorization for this endpoint can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EndpointAuthorizationsPerClusterLimitExceededFault

- Kind: structure (error, client, HTTP 400)
- The number of endpoint authorizations per cluster has exceeded its limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EndpointNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The endpoint name doesn't refer to an existing endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EndpointsPerAuthorizationLimitExceededFault

- Kind: structure (error, client, HTTP 400)
- The number of Redshift-managed VPC endpoints per authorization has exceeded its limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EndpointsPerClusterLimitExceededFault

- Kind: structure (error, client, HTTP 400)
- The number of Redshift-managed VPC endpoints per cluster has exceeded its limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EventCategoriesMap

- Kind: structure
- Describes event categories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | no | length 0..2147483647 | The source type, such as cluster or cluster-snapshot, that the returned categories belong to. |
| `Events` | list<[EventInfoMap](shapes-1.md#eventinfomap)> | no |  | The events in the event category. |

### EventInfoMap

- Kind: structure
- Describes event information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | no | length 0..2147483647 | The identifier of an Amazon Redshift event. |
| `EventCategories` | list<string> | no |  | The category of an Amazon Redshift event. |
| `EventDescription` | string | no | length 0..2147483647 | The description of an Amazon Redshift event. |
| `Severity` | string | no | length 0..2147483647 | The severity of the event.<br>Values: ERROR, INFO |

### EventSubscriptionQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The request would exceed the allowed number of event subscriptions for this account. For information about increasing your quota, go to [Limits in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HsmClientCertificateAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- There is already an existing Amazon Redshift HSM client certificate with the specified identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HsmClientCertificateNotFoundFault

- Kind: structure (error, client, HTTP 400)
- There is no Amazon Redshift HSM client certificate with the specified identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HsmClientCertificateQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The quota for HSM client certificates has been reached. For information about increasing your quota, go to [Limits in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HsmConfigurationAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- There is already an existing Amazon Redshift HSM configuration with the specified identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HsmConfigurationNotFoundFault

- Kind: structure (error, client, HTTP 400)
- There is no Amazon Redshift HSM configuration with the specified identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HsmConfigurationQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The quota for HSM configurations has been reached. For information about increasing your quota, go to [Limits in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HsmStatus

- Kind: structure
- Describes the status of changes to HSM settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmClientCertificateIdentifier` | string | no | length 0..2147483647 | Specifies the name of the HSM client certificate the Amazon Redshift cluster uses to retrieve the data encryption keys stored in an HSM. |
| `HsmConfigurationIdentifier` | string | no | length 0..2147483647 | Specifies the name of the HSM configuration that contains the information the Amazon Redshift cluster can use to retrieve and store keys in an HSM. |
| `Status` | string | no | length 0..2147483647 | Reports whether the Amazon Redshift cluster has finished applying any HSM settings changes specified in a modify cluster command.<br>Values: active, applying |

### IdentityFederationSetting

- Kind: structure
- The identity federation setting for a cluster, which controls how a TIP for IAM federated user's login is handled, and whether it is inherited from the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [IdentityFederationValue](shapes-1.md#identityfederationvalue) | no |  | The identity federation mode for the cluster, which determines how a TIP for IAM federated user's login is handled.<br>Valid values are:<br>- `DEFAULT` – Preserves existing IAM role-based access and records the IAM federated user's subject in [STL_CONNECTION_LOG](https://docs.aws.amazon.com/redshift/latest/dg/r_STL_CONNECTION_LOG.html). If the IAM role has no database user, the federated user logs in as the database user with the same name, which is created if it doesn't exist. The login fails if that database user exists but is not enabled for federation. Does not associate IdP groups with database roles.<br>- `FEDERATED` – Logs the IAM federated user in as the database user with the same name, or creates that user if none exists. Does not associate IdP groups with database roles.<br>- `FEDERATED_WITH_GROUPS` – Everything in `FEDERATED`. In addition, associates each IdP group with the existing database role with the same name. Associates a group with a system-defined role only if the system roles federation setting allows it. |
| `Inherited` | boolean | no |  | Whether the identity federation mode is inherited from the account. If `false`, the account-level mode is overridden for this cluster. |

### IdentityFederationValue

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `FEDERATED` |  |
| `FEDERATED_WITH_GROUPS` |  |

### ImpactRankingType

- Kind: enum

| Value | Description |
|---|---|
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |

### InProgressTableRestoreQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You have exceeded the allowed number of table restore requests. Wait for your current table restore requests to complete before making a new request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IncompatibleOrderableOptions

- Kind: structure (error, client, HTTP 400)
- The specified options are incompatible.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InsufficientClusterCapacityFault

- Kind: structure (error, client, HTTP 400)
- The number of nodes specified exceeds the allotted capacity of the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InsufficientS3BucketPolicyFault

- Kind: structure (error, client, HTTP 400)
- The cluster does not have read bucket or put object permissions on the S3 bucket specified when enabling logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegrationAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The integration you are trying to create already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegrationConflictOperationFault

- Kind: structure (error, client, HTTP 400)
- A conflicting conditional operation is currently in progress against this resource. This typically occurs when there are multiple requests being made to the same resource at the same time, and these requests conflict with each other.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegrationConflictStateFault

- Kind: structure (error, client, HTTP 400)
- The integration is in an invalid state and can't perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegrationError

- Kind: structure
- The error of an inbound integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 0..2147483647 | The error code of an inbound integration error. |
| `ErrorMessage` | string | no | length 0..2147483647 | The error message of an inbound integration error. |

### IntegrationNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The integration can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegrationQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You can't create any more zero-ETL or S3 event integrations because the quota has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegrationSourceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified integration source can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegrationTargetNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified integration target can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidAuthenticationProfileRequestFault

- Kind: structure (error, client, HTTP 400)
- The authentication profile request is not valid. The profile name can't be null or empty. The authentication profile API operation must be available in the Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidAuthorizationStateFault

- Kind: structure (error, client, HTTP 400)
- The status of the authorization is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidClusterParameterGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The cluster parameter group action can not be completed because another task is in progress that involves the parameter group. Wait a few moments and try the operation again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidClusterSecurityGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The state of the cluster security group is not `available`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidClusterSnapshotScheduleStateFault

- Kind: structure (error, client, HTTP 400)
- The cluster snapshot schedule state is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidClusterSnapshotStateFault

- Kind: structure (error, client, HTTP 400)
- The specified cluster snapshot is not in the `available` state, or other accounts are authorized to access the snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidClusterStateFault

- Kind: structure (error, client, HTTP 400)
- The specified cluster is not in the `available` state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidClusterSubnetGroupStateFault

- Kind: structure (error, client, HTTP 400)
- The cluster subnet group cannot be deleted because it is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidClusterSubnetStateFault

- Kind: structure (error, client, HTTP 400)
- The state of the subnet is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidClusterTrackFault

- Kind: structure (error, client, HTTP 400)
- The provided cluster track name is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDataShareFault

- Kind: structure (error, client, HTTP 400)
- There is an error with the datashare.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidElasticIpFault

- Kind: structure (error, client, HTTP 400)
- The Elastic IP (EIP) is invalid or cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidEndpointStateFault

- Kind: structure (error, client, HTTP 400)
- The status of the endpoint is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidHsmClientCertificateStateFault

- Kind: structure (error, client, HTTP 400)
- The specified HSM client certificate is not in the `available` state, or it is still in use by one or more Amazon Redshift clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidHsmConfigurationStateFault

- Kind: structure (error, client, HTTP 400)
- The specified HSM configuration is not in the `available` state, or it is still in use by one or more Amazon Redshift clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidNamespaceFault

- Kind: structure (error, client, HTTP 400)
- The namespace isn't valid because the namespace doesn't exist. Provide a valid namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidPolicyFault

- Kind: structure (error, client, HTTP 400)
- The resource policy isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidReservedNodeStateFault

- Kind: structure (error, client, HTTP 400)
- Indicates that the Reserved Node being exchanged is not in an active state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidRestoreFault

- Kind: structure (error, client, HTTP 406)
- The restore is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidRetentionPeriodFault

- Kind: structure (error, client, HTTP 400)
- The retention period specified is either in the past or is not a valid value.<br>The value must be either -1 or an integer between 1 and 3,653.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidS3BucketNameFault

- Kind: structure (error, client, HTTP 400)
- The S3 bucket name is invalid. For more information about naming rules, go to [Bucket Restrictions and Limitations](https://docs.aws.amazon.com/AmazonS3/latest/dev/BucketRestrictions.html) in the Amazon Simple Storage Service (S3) Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidS3KeyPrefixFault

- Kind: structure (error, client, HTTP 400)
- The string specified for the logging S3 key prefix does not comply with the documented constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidScheduleFault

- Kind: structure (error, client, HTTP 400)
- The schedule you submitted isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidScheduledActionFault

- Kind: structure (error, client, HTTP 400)
- The scheduled action is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSnapshotCopyGrantStateFault

- Kind: structure (error, client, HTTP 400)
- The snapshot copy grant can't be deleted because it is used by one or more clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSubnet

- Kind: structure (error, client, HTTP 400)
- The requested subnet is not valid, or not all of the subnets are in the same VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSubscriptionStateFault

- Kind: structure (error, client, HTTP 400)
- The subscription request is invalid because it is a duplicate request. This subscription request is already in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidTableRestoreArgumentFault

- Kind: structure (error, client, HTTP 400)
- The value specified for the `sourceDatabaseName`, `sourceSchemaName`, or `sourceTableName` parameter, or a combination of these, doesn't exist in the snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidTagFault

- Kind: structure (error, client, HTTP 400)
- The tag is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidUsageLimitFault

- Kind: structure (error, client, HTTP 400)
- The usage limit is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidVPCNetworkStateFault

- Kind: structure (error, client, HTTP 400)
- The cluster subnet group does not cover all Availability Zones.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Ipv6CidrBlockNotFoundFault

- Kind: structure (error, client, HTTP 400)
- There are no subnets in your VPC with associated IPv6 CIDR blocks. To use dual-stack mode, associate an IPv6 CIDR block with each subnet in your VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LakehouseIdcRegistration

- Kind: enum

| Value | Description |
|---|---|
| `Associate` |  |
| `Disassociate` |  |

### LakehouseRegistration

- Kind: enum

| Value | Description |
|---|---|
| `Register` |  |
| `Deregister` |  |

### LimitExceededFault

- Kind: structure (error, client, HTTP 400)
- The encryption key has exceeded its grant limit in Amazon Web Services KMS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LogDestinationType

- Kind: enum

| Value | Description |
|---|---|
| `s3` |  |
| `cloudwatch` |  |
| `s3table` |  |

### Mode

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `high-performance` |  |

### NamespaceRegistrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Registering` |  |
| `Deregistering` |  |

### NetworkInterface

- Kind: structure
- Describes a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInterfaceId` | string | no | length 0..2147483647 | The network interface identifier. |
| `SubnetId` | string | no | length 0..2147483647 | The subnet identifier. |
| `PrivateIpAddress` | string | no | length 0..2147483647 | The IPv4 address of the network interface within the subnet. |
| `AvailabilityZone` | string | no | length 0..2147483647 | The Availability Zone. |
| `Ipv6Address` | string | no | length 0..2147483647 | The IPv6 address of the network interface within the subnet. |

### NodeConfigurationOption

- Kind: structure
- A list of node configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeType` | string | no | length 0..2147483647 | The node type, such as, "ra3.4xlarge". |
| `NumberOfNodes` | integer | no |  | The number of nodes. |
| `EstimatedDiskUtilizationPercent` | double | no |  | The estimated disk utilizaton percentage. |
| `Mode` | [Mode](shapes-1.md#mode) | no |  | The category of the node configuration recommendation. |

### NodeConfigurationOptionsFilter

- Kind: structure
- A set of elements to filter the returned node configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [NodeConfigurationOptionsFilterName](shapes-1.md#nodeconfigurationoptionsfiltername) | no |  | The name of the element to filter. |
| `Operator` | [OperatorType](shapes-1.md#operatortype) | no |  | The filter operator. If filter Name is NodeType only the 'in' operator is supported. Provide one value to evaluate for 'eq', 'lt', 'le', 'gt', and 'ge'. Provide two values to evaluate for 'between'. Provide a list of values for 'in'. |
| `Values` | list<string> | no |  | List of values. Compare Name using Operator to Values. If filter Name is NumberOfNodes, then values can range from 0 to 200. If filter Name is EstimatedDiskUtilizationPercent, then values can range from 0 to 100. For example, filter NumberOfNodes (name) GT (operator) 3 (values). |

### NodeConfigurationOptionsFilterName

- Kind: enum

| Value | Description |
|---|---|
| `NodeType` |  |
| `NumberOfNodes` |  |
| `EstimatedDiskUtilizationPercent` |  |
| `Mode` |  |

### NumberOfNodesPerClusterLimitExceededFault

- Kind: structure (error, client, HTTP 400)
- The operation would exceed the number of nodes allowed for a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NumberOfNodesQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The operation would exceed the number of nodes allotted to the account. For information about increasing your quota, go to [Limits in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OperatorType

- Kind: enum

| Value | Description |
|---|---|
| `eq` |  |
| `lt` |  |
| `gt` |  |
| `le` |  |
| `ge` |  |
| `in` |  |
| `between` |  |

### ParameterApplyType

- Kind: enum

| Value | Description |
|---|---|
| `static` |  |
| `dynamic` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift/service/2012-12-01/redshift-2012-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `AquaConfiguration`: the model description of `AquaStatus` says "This field is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator)."; the model description of `AquaConfigurationStatus` says "This field is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator).".

## Related

- [README](README.md)

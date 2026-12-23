---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift/service/2012-12-01/redshift-2012-12-01.json
---

# Amazon Redshift data types (redshift) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `redshift`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift/service/2012-12-01/redshift-2012-12-01.json#L11934-L11947 (shape `LakeFormationScopeUnion`, lines 11934-11947 of the model file, verbatim):

```json
    "com.amazonaws.redshift#LakeFormationScopeUnion": {
      "type": "union",
      "members": {
        "LakeFormationQuery": {
          "target": "com.amazonaws.redshift#LakeFormationQuery",
          "traits": {
            "smithy.api#documentation": "<p>The Lake Formation scope.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A list of scopes set up for Lake Formation integration.</p>"
      }
    },
```

## Options / Props

### AvailabilityZone

- Kind: structure
- Describes an availability zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..2147483647 | The name of the availability zone. |
| `SupportedPlatforms` | list<[SupportedPlatform](shapes-2.md#supportedplatform)> | no |  |  |

### ClusterAssociatedToSchedule

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 |  |
| `ScheduleAssociationState` | [ScheduleState](shapes-2.md#schedulestate) | no |  |  |

### ClusterDbRevision

- Kind: structure
- Describes a `ClusterDbRevision`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The unique identifier of the cluster. |
| `CurrentDatabaseRevision` | string | no | length 0..2147483647 | A string representing the current cluster version. |
| `DatabaseRevisionReleaseDate` | timestamp | no |  | The date on which the database revision was released. |
| `RevisionTargets` | list<[RevisionTarget](shapes-2.md#revisiontarget)> | no |  | A list of `RevisionTarget` objects, where each object describes the database revision that a cluster can be updated to. |

### ClusterParameterGroup

- Kind: structure
- Describes a parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | no | length 0..2147483647 | The name of the cluster parameter group. |
| `ParameterGroupFamily` | string | no | length 0..2147483647 | The name of the cluster parameter group family that this cluster parameter group is compatible with. |
| `Description` | string | no | length 0..2147483647 | The description of the parameter group. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags for the cluster parameter group. |

### ClusterSecurityGroup

- Kind: structure
- Describes a security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSecurityGroupName` | string | no | length 0..2147483647 | The name of the cluster security group to which the operation was applied. |
| `Description` | string | no | length 0..2147483647 | A description of the security group. |
| `EC2SecurityGroups` | list<[EC2SecurityGroup](shapes-2.md#ec2securitygroup)> | no |  | A list of EC2 security groups that are permitted to access clusters associated with this cluster security group. |
| `IPRanges` | list<[IPRange](shapes-2.md#iprange)> | no |  | A list of IP ranges (CIDR blocks) that are permitted to access clusters associated with this cluster security group. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags for the cluster security group. |

### ClusterSubnetGroup

- Kind: structure
- Describes a subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSubnetGroupName` | string | no | length 0..2147483647 | The name of the cluster subnet group. |
| `Description` | string | no | length 0..2147483647 | The description of the cluster subnet group. |
| `VpcId` | string | no | length 0..2147483647 | The VPC ID of the cluster subnet group. |
| `SubnetGroupStatus` | string | no | length 0..2147483647 | The status of the cluster subnet group. Possible values are `Complete`, `Incomplete` and `Invalid`. |
| `Subnets` | list<[Subnet](shapes-2.md#subnet)> | no |  | A list of the VPC Subnet elements. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags for the cluster subnet group. |
| `SupportedClusterIpAddressTypes` | list<string> | no |  | The IP address types supported by this cluster subnet group. Possible values are `ipv4` and `dualstack`. |

### Connect

- Kind: structure
- A structure that defines the Amazon Redshift connect service integration scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Authorization` | [ServiceAuthorization](shapes-2.md#serviceauthorization) | yes |  | Determines whether the Amazon Redshift connect integration is enabled or disabled for the application. |

### DefaultClusterParameters

- Kind: structure
- Describes the default cluster parameters for a parameter group family.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupFamily` | string | no | length 0..2147483647 | The name of the cluster parameter group family to which the engine default parameters apply. |
| `Marker` | string | no | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> | no |  | The list of cluster default parameters. |

### EC2SecurityGroup

- Kind: structure
- Describes an Amazon EC2 security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no | length 0..2147483647 | The status of the EC2 security group. |
| `EC2SecurityGroupName` | string | no | length 0..2147483647 | The name of the EC2 Security Group. |
| `EC2SecurityGroupOwnerId` | string | no | length 0..2147483647 | The Amazon Web Services account ID of the owner of the EC2 security group specified in the `EC2SecurityGroupName` field. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags for the EC2 security group. |

### Event

- Kind: structure
- Describes an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | no | length 0..2147483647 | The identifier for the source of the event. |
| `SourceType` | [SourceType](shapes-2.md#sourcetype) | no |  | The source type for this event. |
| `Message` | string | no | length 0..2147483647 | The text of this event. |
| `EventCategories` | list<string> | no |  | A list of the event categories.<br>Values: Configuration, Management, Monitoring, Security, Pending |
| `Severity` | string | no | length 0..2147483647 | The severity of the event.<br>Values: ERROR, INFO |
| `Date` | timestamp | no |  | The date and time of the event. |
| `EventId` | string | no | length 0..2147483647 | The identifier of the event. |

### EventSubscription

- Kind: structure
- Describes event subscriptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerAwsId` | string | no | length 0..2147483647 | The Amazon Web Services account associated with the Amazon Redshift event notification subscription. |
| `CustSubscriptionId` | string | no | length 0..2147483647 | The name of the Amazon Redshift event notification subscription. |
| `SnsTopicArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the Amazon SNS topic used by the event notification subscription. |
| `Status` | string | no | length 0..2147483647 | The status of the Amazon Redshift event notification subscription.<br>Constraints:<br>- Can be one of the following: active \| no-permission \| topic-not-exist<br>- The status "no-permission" indicates that Amazon Redshift no longer has permission to post to the Amazon SNS topic. The status "topic-not-exist" indicates that the topic was deleted after the subscription was created. |
| `SubscriptionCreationTime` | timestamp | no |  | The date and time the Amazon Redshift event notification subscription was created. |
| `SourceType` | string | no | length 0..2147483647 | The source type of the events returned by the Amazon Redshift event notification, such as cluster, cluster-snapshot, cluster-parameter-group, cluster-security-group, or scheduled-action. |
| `SourceIdsList` | list<string> | no |  | A list of the sources that publish events to the Amazon Redshift event notification subscription. |
| `EventCategoriesList` | list<string> | no |  | The list of Amazon Redshift event categories specified in the event notification subscription.<br>Values: Configuration, Management, Monitoring, Security, Pending |
| `Severity` | string | no | length 0..2147483647 | The event severity specified in the Amazon Redshift event notification subscription.<br>Values: ERROR, INFO |
| `Enabled` | boolean | no |  | A boolean value indicating whether the subscription is enabled; `true` indicates that the subscription is enabled. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags for the event subscription. |

### HsmClientCertificate

- Kind: structure
- Returns information about an HSM client certificate. The certificate is stored in a secure Hardware Storage Module (HSM), and used by the Amazon Redshift cluster to encrypt data files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmClientCertificateIdentifier` | string | no | length 0..2147483647 | The identifier of the HSM client certificate. |
| `HsmClientCertificatePublicKey` | string | no | length 0..2147483647 | The public key that the Amazon Redshift cluster will use to connect to the HSM. You must register the public key in the HSM. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags for the HSM client certificate. |

### HsmConfiguration

- Kind: structure
- Returns information about an HSM configuration, which is an object that describes to Amazon Redshift clusters the information they require to connect to an HSM where they can store database encryption keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmConfigurationIdentifier` | string | no | length 0..2147483647 | The name of the Amazon Redshift HSM configuration. |
| `Description` | string | no | length 0..2147483647 | A text description of the HSM configuration. |
| `HsmIpAddress` | string | no | length 0..2147483647 | The IP address that the Amazon Redshift cluster must use to access the HSM. |
| `HsmPartitionName` | string | no | length 0..2147483647 | The name of the partition in the HSM where the Amazon Redshift clusters will store their database encryption keys. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags for the HSM configuration. |

### IPRange

- Kind: structure
- Describes an IP range used in a security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no | length 0..2147483647 | The status of the IP range, for example, "authorized". |
| `CIDRIP` | string | no | length 0..2147483647 | The IP range in Classless Inter-Domain Routing (CIDR) notation. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags for the IP range. |

### IdentityConfiguration

- Kind: structure
- The identity configuration of a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityFederation` | [IdentityFederationSetting](shapes-1.md#identityfederationsetting) | no |  | The identity federation setting for the cluster, which controls how a TIP for IAM federated user's login is handled. |
| `SystemRolesFederation` | [SystemRolesFederationSetting](shapes-2.md#systemrolesfederationsetting) | no |  | The system roles federation setting for the cluster, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant. |

### LakeFormationQuery

- Kind: structure
- The Lake Formation scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Authorization` | [ServiceAuthorization](shapes-2.md#serviceauthorization) | yes |  | Determines whether the query scope is enabled or disabled. |

### LakeFormationScopeUnion

- Kind: union
- A list of scopes set up for Lake Formation integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LakeFormationQuery` | [LakeFormationQuery](shapes-2.md#lakeformationquery) | no |  | The Lake Formation scope. |

### LoggingPublishStatus

- Kind: structure
- Describes the system table publishing status for a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Tables` | [S3TablePublishStatus](shapes-2.md#s3tablepublishstatus) | no |  | The status of system table publishing to S3 Tables. |

### MaintenanceTrack

- Kind: structure
- Defines a maintenance track that determines which Amazon Redshift version to apply during a maintenance window. If the value for `MaintenanceTrack` is `current`, the cluster is updated to the most recently certified maintenance release. If the value is `trailing`, the cluster is updated to the previously certified maintenance release.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaintenanceTrackName` | string | no | length 0..2147483647 | The name of the maintenance track. Possible values are `current` and `trailing`. |
| `DatabaseVersion` | string | no | length 0..2147483647 | The version number for the cluster release. |
| `UpdateTargets` | list<[UpdateTarget](shapes-2.md#updatetarget)> | no |  | An array of UpdateTarget objects to update with the maintenance track. |

### NamespaceIdentifierUnion

- Kind: union
- Object to store union of values for a provisioned cluster or serverless namespace’s identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessIdentifier` | [ServerlessIdentifier](shapes-2.md#serverlessidentifier) | no |  | The identifier for a serverless namespace. |
| `ProvisionedIdentifier` | [ProvisionedIdentifier](shapes-2.md#provisionedidentifier) | no |  | The identifier for a provisioned cluster. |

### OrderableClusterOption

- Kind: structure
- Describes an orderable cluster option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterVersion` | string | no | length 0..2147483647 | The version of the orderable cluster. |
| `ClusterType` | string | no | length 0..2147483647 | The cluster type, for example `multi-node`. |
| `NodeType` | string | no | length 0..2147483647 | The node type for the orderable cluster. |
| `AvailabilityZones` | list<[AvailabilityZone](shapes-2.md#availabilityzone)> | no |  | A list of availability zones for the orderable cluster. |

### Parameter

- Kind: structure
- Describes a parameter in a cluster parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no | length 0..2147483647 | The name of the parameter. |
| `ParameterValue` | string | no | length 0..2147483647 | The value of the parameter. If `ParameterName` is `wlm_json_configuration`, then the maximum size of `ParameterValue` is 8000 characters. |
| `Description` | string | no | length 0..2147483647 | A description of the parameter. |
| `Source` | string | no | length 0..2147483647 | The source of the parameter value, such as "engine-default" or "user". |
| `DataType` | string | no | length 0..2147483647 | The data type of the parameter. |
| `AllowedValues` | string | no | length 0..2147483647 | The valid range of values for the parameter. |
| `ApplyType` | [ParameterApplyType](shapes-1.md#parameterapplytype) | no |  | Specifies how to apply the WLM configuration parameter. Some properties can be applied dynamically, while other properties require that any associated clusters be rebooted for the configuration changes to be applied. For more information about parameters and parameter groups, go to [Amazon Redshift Parameter Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the Amazon Redshift Cluster Management Guide. |
| `IsModifiable` | boolean | no |  | If `true`, the parameter can be modified. Some parameters have security or operational implications that prevent them from being changed. |
| `MinimumEngineVersion` | string | no | length 0..2147483647 | The earliest engine version to which the parameter can apply. |

### PartnerIntegrationInfo

- Kind: structure
- Describes a partner integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | no | length 0..127; pattern `^[\p{L}_][\p{L}\p{N}@$#_]+$` | The name of the database that receives data from a partner. |
| `PartnerName` | string | no | length 0..255; pattern `^[a-zA-Z0-9\-_]+$` | The name of the partner. |
| `Status` | [PartnerIntegrationStatus](shapes-2.md#partnerintegrationstatus) | no |  | The partner integration status. |
| `StatusMessage` | string | no | length 0..262144; pattern `^[\x20-\x7E]+$` | The status message provided by the partner. |
| `CreatedAt` | timestamp | no |  | The date (UTC) that the partner integration was created. |
| `UpdatedAt` | timestamp | no |  | The date (UTC) that the partner integration status was last updated by the partner. |

### PartnerIntegrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |
| `RuntimeFailure` |  |
| `ConnectionFailure` |  |

### PartnerNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The name of the partner was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PauseClusterMessage

- Kind: structure
- Describes a pause cluster operation. For example, a scheduled action to run the `PauseCluster` API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster to be paused. |

### PendingModifiedValues

- Kind: structure
- Describes cluster attributes that are in a pending state. A change to one or more the attributes was requested and is in progress or will be applied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MasterUserPassword` | string | no | sensitive | The pending or in-progress change of the admin user password for the cluster. |
| `NodeType` | string | no | length 0..2147483647 | The pending or in-progress change of the cluster's node type. |
| `NumberOfNodes` | integer | no |  | The pending or in-progress change of the number of nodes in the cluster. |
| `ClusterType` | string | no | length 0..2147483647 | The pending or in-progress change of the cluster type. |
| `ClusterVersion` | string | no | length 0..2147483647 | The pending or in-progress change of the service version. |
| `AutomatedSnapshotRetentionPeriod` | integer | no |  | The pending or in-progress change of the automated snapshot retention period. |
| `ClusterIdentifier` | string | no | length 0..2147483647 | The pending or in-progress change of the new identifier for the cluster. |
| `PubliclyAccessible` | boolean | no |  | The pending or in-progress change of the ability to connect to the cluster from the public network. |
| `EnhancedVpcRouting` | boolean | no |  | An option that specifies whether to create the cluster with enhanced VPC routing enabled. To create a cluster that uses enhanced VPC routing, the cluster must be in a VPC. For more information, see [Enhanced VPC Routing](https://docs.aws.amazon.com/redshift/latest/mgmt/enhanced-vpc-routing.html) in the Amazon Redshift Cluster Management Guide.<br>If this option is `true`, enhanced VPC routing is enabled.<br>Default: false |
| `MaintenanceTrackName` | string | no | length 0..2147483647 | The name of the maintenance track that the cluster will change to during the next maintenance window. |
| `EncryptionType` | string | no | length 0..2147483647 | The encryption type for a cluster. Possible values are: KMS and None. |

### ProvisionedIdentifier

- Kind: structure
- The identifier for a provisioned cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier for the provisioned cluster. |

### Qev2IdcApplication

- Kind: structure
- Contains configuration and status information for an Amazon Redshift Query Editor (QEV2) application that is registered with IAM Identity Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdcInstanceArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) for the IAM Identity Center instance that the Amazon Redshift Query Editor (QEV2) application integrates with. |
| `Qev2IdcApplicationName` | string | no | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the Amazon Redshift Query Editor (QEV2) application in IAM Identity Center. |
| `Qev2IdcApplicationArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) for the Amazon Redshift Query Editor (QEV2) application that integrates with IAM Identity Center. |
| `IdcManagedApplicationArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) for the Amazon Redshift Query Editor (QEV2) IAM Identity Center managed application. |
| `IdcOnboardStatus` | string | no | length 0..2147483647 | The onboarding status for the Amazon Redshift Query Editor (QEV2) IAM Identity Center application. |
| `IdcDisplayName` | string | no | length 1..127; pattern `^[\w+=,.@-]+$` | The display name for the Amazon Redshift Query Editor (QEV2) IAM Identity Center application. It appears in the console. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags associated with the application. Tags are key-value pairs that you can use to organize and identify your resources. |

### Qev2IdcApplicationAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The Amazon Redshift Query Editor (QEV2) IAM Identity Center application already exists. Use a different application name or describe existing applications to find the ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Qev2IdcApplicationNotExistsFault

- Kind: structure (error, client, HTTP 404)
- The specified Amazon Redshift Query Editor (QEV2) IAM Identity Center application doesn't exist. Verify that the application ARN is correct and that the application exists in this Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReadWriteAccess

- Kind: structure
- The S3 Access Grants scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Authorization` | [ServiceAuthorization](shapes-2.md#serviceauthorization) | yes |  | Determines whether the read/write scope is enabled or disabled. |

### Recommendation

- Kind: structure
- An Amazon Redshift Advisor recommended action on the Amazon Redshift cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..2147483647 | A unique identifier of the Advisor recommendation. |
| `ClusterIdentifier` | string | no | length 0..2147483647 | The unique identifier of the cluster for which the recommendation is returned. |
| `NamespaceArn` | string | no | length 0..2147483647 | The Amazon Redshift cluster namespace ARN for which the recommendations is returned. |
| `CreatedAt` | timestamp | no |  | The date and time (UTC) that the recommendation was created. |
| `RecommendationType` | string | no | length 0..2147483647 | The type of Advisor recommendation. |
| `Title` | string | no | length 0..2147483647 | The title of the recommendation. |
| `Description` | string | no | length 0..2147483647 | The description of the recommendation. |
| `Observation` | string | no | length 0..2147483647 | The description of what was observed about your cluster. |
| `ImpactRanking` | [ImpactRankingType](shapes-1.md#impactrankingtype) | no |  | The scale of the impact that the Advisor recommendation has to the performance and cost of the cluster. |
| `RecommendationText` | string | no | length 0..2147483647 | The description of the recommendation. |
| `RecommendedActions` | list<[RecommendedAction](shapes-2.md#recommendedaction)> | no |  | List of Amazon Redshift recommended actions. |
| `ReferenceLinks` | list<[ReferenceLink](shapes-2.md#referencelink)> | no |  | List of helpful links for more information about the Advisor recommendation. |

### RecommendedAction

- Kind: structure
- The recommended action from the Amazon Redshift Advisor recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no | length 0..2147483647 | The specific instruction about the command. |
| `Database` | string | no | length 0..2147483647 | The database name to perform the action on. Only applicable if the type of command is SQL. |
| `Command` | string | no | length 0..2147483647 | The command to run. |
| `Type` | [RecommendedActionType](shapes-2.md#recommendedactiontype) | no |  | The type of command. |

### RecommendedActionType

- Kind: enum

| Value | Description |
|---|---|
| `SQL` |  |
| `CLI` |  |

### RecurringCharge

- Kind: structure
- Describes a recurring charge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecurringChargeAmount` | double | no |  | The amount charged per the period of time specified by the recurring charge frequency. |
| `RecurringChargeFrequency` | string | no | length 0..2147483647 | The frequency at which the recurring charge amount is applied. |

### RedshiftIdcApplication

- Kind: structure
- Contains properties for the Redshift IDC application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdcInstanceArn` | string | no | length 0..2147483647 | The ARN for the IAM Identity Center instance that Redshift integrates with. |
| `RedshiftIdcApplicationName` | string | no | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the Redshift application in IAM Identity Center. |
| `RedshiftIdcApplicationArn` | string | no | length 0..2147483647 | The ARN for the Redshift application that integrates with IAM Identity Center. |
| `IdentityNamespace` | string | no | length 1..127; pattern `^[a-zA-Z0-9_+.#@$-]+$` | The identity namespace for the Amazon Redshift IAM Identity Center application. It determines which managed application verifies the connection token. |
| `IdcDisplayName` | string | no | length 1..127; pattern `^[\w+=,.@-]+$` | The display name for the Amazon Redshift IAM Identity Center application. It appears on the console. |
| `IamRoleArn` | string | no | length 0..2147483647 | The ARN for the Amazon Redshift IAM Identity Center application. It has the required permissions to be assumed and invoke the IDC Identity Center API. |
| `IdcManagedApplicationArn` | string | no | length 0..2147483647 | The ARN for the Amazon Redshift IAM Identity Center application. |
| `IdcOnboardStatus` | string | no | length 0..2147483647 | The onboarding status for the Amazon Redshift IAM Identity Center application. |
| `AuthorizedTokenIssuerList` | list<[AuthorizedTokenIssuer](shapes-1.md#authorizedtokenissuer)> | no |  | The authorized token issuer list for the Amazon Redshift IAM Identity Center application. |
| `ServiceIntegrations` | list<[ServiceIntegrationsUnion](shapes-2.md#serviceintegrationsunion)> | no |  | A list of service integrations for the Redshift IAM Identity Center application. |
| `ApplicationType` | [ApplicationType](shapes-1.md#applicationtype) | no |  | The type of application being created. Valid values are `None` or `Lakehouse`. Use `Lakehouse` to enable Amazon Redshift federated permissions on cluster. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags. |
| `SsoTagKeys` | list<string> | no |  | A list of tags keys that Redshift Identity Center applications copy to IAM Identity Center. For each input key, the tag corresponding to the key-value pair is propagated. |

### RedshiftIdcApplicationAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The application you attempted to add already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RedshiftIdcApplicationNotExistsFault

- Kind: structure (error, client, HTTP 404)
- The application you attempted to find doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RedshiftIdcApplicationQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The maximum number of Redshift IAM Identity Center applications was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RedshiftInvalidParameterFault

- Kind: structure (error, client, HTTP 400)
- The request contains one or more invalid parameters. This error occurs when required parameters are missing, parameter values are outside acceptable ranges, or parameter formats are incorrect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RedshiftScopeUnion

- Kind: union
- A union structure that defines the scope of Amazon Redshift service integrations. Contains configuration for different integration types such as Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Connect` | [Connect](shapes-2.md#connect) | no |  | The Amazon Redshift connect integration scope configuration. Defines authorization settings for Amazon Redshift connect service integration. |

### ReferenceLink

- Kind: structure
- A link to an Amazon Redshift Advisor reference for more information about a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no | length 0..2147483647 | The hyperlink text that describes the link to more information. |
| `Link` | string | no | length 0..2147483647 | The URL address to find more information. |

### ReservedNode

- Kind: structure
- Describes a reserved node. You can call the DescribeReservedNodeOfferings API to obtain the available reserved node offerings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedNodeId` | string | no | length 0..2147483647 | The unique identifier for the reservation. |
| `ReservedNodeOfferingId` | string | no | length 0..2147483647 | The identifier for the reserved node offering. |
| `NodeType` | string | no | length 0..2147483647 | The node type of the reserved node. |
| `StartTime` | timestamp | no |  | The time the reservation started. You purchase a reserved node offering for a duration. This is the start time of that duration. |
| `Duration` | integer | no |  | The duration of the node reservation in seconds. |
| `FixedPrice` | double | no |  | The fixed cost Amazon Redshift charges you for this reserved node. |
| `UsagePrice` | double | no |  | The hourly rate Amazon Redshift charges you for this reserved node. |
| `CurrencyCode` | string | no | length 0..2147483647 | The currency code for the reserved cluster. |
| `NodeCount` | integer | no |  | The number of reserved compute nodes. |
| `State` | string | no | length 0..2147483647 | The state of the reserved compute node.<br>Possible Values:<br>- pending-payment-This reserved node has recently been purchased, and the sale has been approved, but payment has not yet been confirmed.<br>- active-This reserved node is owned by the caller and is available for use.<br>- payment-failed-Payment failed for the purchase attempt.<br>- retired-The reserved node is no longer available.<br>- exchanging-The owner is exchanging the reserved node for another reserved node. |
| `OfferingType` | string | no | length 0..2147483647 | The anticipated utilization of the reserved node, as defined in the reserved node offering. |
| `RecurringCharges` | list<[RecurringCharge](shapes-2.md#recurringcharge)> | no |  | The recurring charges for the reserved node. |
| `ReservedNodeOfferingType` | [ReservedNodeOfferingType](shapes-2.md#reservednodeofferingtype) | no |  |  |

### ReservedNodeAlreadyExistsFault

- Kind: structure (error, client, HTTP 404)
- User already has a reservation with the given identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedNodeAlreadyMigratedFault

- Kind: structure (error, client, HTTP 400)
- Indicates that the reserved node has already been exchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedNodeConfigurationOption

- Kind: structure
- Details for a reserved-node exchange. Examples include the node type for a reserved node, the price for a node, the node's state, and other details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceReservedNode` | [ReservedNode](shapes-2.md#reservednode) | no |  |  |
| `TargetReservedNodeCount` | integer | no |  | The target reserved-node count. |
| `TargetReservedNodeOffering` | [ReservedNodeOffering](shapes-2.md#reservednodeoffering) | no |  |  |

### ReservedNodeExchangeActionType

- Kind: enum

| Value | Description |
|---|---|
| `restore-cluster` |  |
| `resize-cluster` |  |

### ReservedNodeExchangeNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The reserved-node exchange status wasn't found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedNodeExchangeStatus

- Kind: structure
- Reserved-node status details, such as the source reserved-node identifier, the target reserved-node identifier, the node type, the node count, and other details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedNodeExchangeRequestId` | string | no | length 0..2147483647 | The identifier of the reserved-node exchange request. |
| `Status` | [ReservedNodeExchangeStatusType](shapes-2.md#reservednodeexchangestatustype) | no |  | The status of the reserved-node exchange request. Statuses include in-progress and requested. |
| `RequestTime` | timestamp | no |  | A date and time that indicate when the reserved-node exchange was requested. |
| `SourceReservedNodeId` | string | no | length 0..2147483647 | The identifier of the source reserved node. |
| `SourceReservedNodeType` | string | no | length 0..2147483647 | The source reserved-node type, for example ra3.4xlarge. |
| `SourceReservedNodeCount` | integer | no |  | The source reserved-node count in the cluster. |
| `TargetReservedNodeOfferingId` | string | no | length 0..2147483647 | The identifier of the target reserved node offering. |
| `TargetReservedNodeType` | string | no | length 0..2147483647 | The node type of the target reserved node, for example ra3.4xlarge. |
| `TargetReservedNodeCount` | integer | no |  | The count of target reserved nodes in the cluster. |

### ReservedNodeExchangeStatusType

- Kind: enum

| Value | Description |
|---|---|
| `REQUESTED` |  |
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `RETRYING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### ReservedNodeNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified reserved compute node not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedNodeOffering

- Kind: structure
- Describes a reserved node offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedNodeOfferingId` | string | no | length 0..2147483647 | The offering identifier. |
| `NodeType` | string | no | length 0..2147483647 | The node type offered by the reserved node offering. |
| `Duration` | integer | no |  | The duration, in seconds, for which the offering will reserve the node. |
| `FixedPrice` | double | no |  | The upfront fixed charge you will pay to purchase the specific reserved node offering. |
| `UsagePrice` | double | no |  | The rate you are charged for each hour the cluster that is using the offering is running. |
| `CurrencyCode` | string | no | length 0..2147483647 | The currency code for the compute nodes offering. |
| `OfferingType` | string | no | length 0..2147483647 | The anticipated utilization of the reserved node, as defined in the reserved node offering. |
| `RecurringCharges` | list<[RecurringCharge](shapes-2.md#recurringcharge)> | no |  | The charge to your account regardless of whether you are creating any clusters using the node offering. Recurring charges are only in effect for heavy-utilization reserved nodes. |
| `ReservedNodeOfferingType` | [ReservedNodeOfferingType](shapes-2.md#reservednodeofferingtype) | no |  |  |

### ReservedNodeOfferingNotFoundFault

- Kind: structure (error, client, HTTP 404)
- Specified offering does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReservedNodeOfferingType

- Kind: enum

| Value | Description |
|---|---|
| `Regular` |  |
| `Upgradable` |  |

### ReservedNodeQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- Request would exceed the user's compute node quota. For information about increasing your quota, go to [Limits in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResizeClusterMessage

- Kind: structure
- Describes a resize cluster operation. For example, a scheduled action to run the `ResizeCluster` API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier for the cluster to resize. |
| `ClusterType` | string | no | length 0..2147483647 | The new cluster type for the specified cluster. |
| `NodeType` | string | no | length 0..2147483647 | The new node type for the nodes you are adding. If not specified, the cluster's current node type is used. |
| `NumberOfNodes` | integer | no |  | The new number of nodes for the cluster. If not specified, the cluster's current number of nodes is used. |
| `Classic` | boolean | no |  | A boolean value indicating whether the resize operation is using the classic resize process. If you don't provide this parameter or set the value to `false`, the resize type is elastic. |
| `ReservedNodeId` | string | no | length 0..2147483647 | The identifier of the reserved node. |
| `TargetReservedNodeOfferingId` | string | no | length 0..2147483647 | The identifier of the target reserved node offering. |

### ResizeInfo

- Kind: structure
- Describes a resize operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResizeType` | string | no | length 0..2147483647 | Returns the value `ClassicResize`. |
| `AllowCancelResize` | boolean | no |  | A boolean value indicating if the resize operation can be cancelled. |

### ResizeNotFoundFault

- Kind: structure (error, client, HTTP 404)
- A resize operation for the specified cluster is not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourcePolicy

- Kind: structure
- The policy that is attached to a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | length 0..2147483647 | The resources that a policy is attached to. |
| `Policy` | string | no | length 0..2147483647 | The content of a resource policy. |

### RestoreStatus

- Kind: structure
- Describes the status of a cluster restore action. Returns null if the cluster was not created by restoring a snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no | length 0..2147483647 | The status of the restore action. Returns starting, restoring, completed, or failed. |
| `CurrentRestoreRateInMegaBytesPerSecond` | double | no |  | The number of megabytes per second being transferred from the backup storage. Returns the average rate for a completed backup. This field is only updated when you restore to DC2 node types. |
| `SnapshotSizeInMegaBytes` | long | no |  | The size of the set of snapshot data used to restore the cluster. This field is only updated when you restore to DC2 node types. |
| `ProgressInMegaBytes` | long | no |  | The number of megabytes that have been transferred from snapshot storage. This field is only updated when you restore to DC2 node types. |
| `ElapsedTimeInSeconds` | long | no |  | The amount of time an in-progress restore has been running, or the amount of time it took a completed restore to finish. This field is only updated when you restore to DC2 node types. |
| `EstimatedTimeToCompletionInSeconds` | long | no |  | The estimate of the time remaining before the restore will complete. Returns 0 for a completed restore. This field is only updated when you restore to DC2 node types. |

### ResumeClusterMessage

- Kind: structure
- Describes a resume cluster operation. For example, a scheduled action to run the `ResumeCluster` API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster to be resumed. |

### RevisionTarget

- Kind: structure
- Describes a `RevisionTarget`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseRevision` | string | no | length 0..2147483647 | A unique string that identifies the version to update the cluster to. You can use this value in ModifyClusterDbRevision. |
| `Description` | string | no | length 0..2147483647 | A string that describes the changes and features that will be applied to the cluster when it is updated to the corresponding ClusterDbRevision. |
| `DatabaseRevisionReleaseDate` | timestamp | no |  | The date on which the database revision was released. |

### S3AccessGrantsScopeUnion

- Kind: union
- A list of scopes set up for S3 Access Grants integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadWriteAccess` | [ReadWriteAccess](shapes-2.md#readwriteaccess) | no |  | The S3 Access Grants scope. |

### S3TablePublishStatus

- Kind: structure
- Describes the status of system table publishing to S3 Tables for a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Tables` | list<string> | no |  | The system tables currently being published. |
| `S3TableNamespace` | string | no | length 0..2147483647 | The namespace in the S3 table bucket that holds the published tables. |
| `S3TableGranularity` | string | no | length 0..2147483647 | The scope of system table publishing in effect. Possible values are `cluster` and `account`. |
| `EnabledAll` | boolean | no |  | `true` if the cluster is enrolled in all current and future system tables rather than an explicit subset. |
| `LastIngestionTimes` | map<string, string> | no |  | A map whose keys are the names of the published system tables and whose values are the time each table last received data. Use this to judge data freshness. |

### SNSInvalidTopicFault

- Kind: structure (error, client, HTTP 400)
- Amazon SNS has responded that there is a problem with the specified Amazon SNS topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SNSNoAuthorizationFault

- Kind: structure (error, client, HTTP 400)
- You do not have permission to publish to the specified Amazon SNS topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SNSTopicArnNotFoundFault

- Kind: structure (error, client, HTTP 404)
- An Amazon SNS topic with the specified Amazon Resource Name (ARN) does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ScheduleDefinitionTypeUnsupportedFault

- Kind: structure (error, client, HTTP 400)
- The definition you submitted is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ScheduleState

- Kind: enum

| Value | Description |
|---|---|
| `MODIFYING` |  |
| `ACTIVE` |  |
| `FAILED` |  |

### ScheduledAction

- Kind: structure
- Describes a scheduled action. You can use a scheduled action to trigger some Amazon Redshift API operations on a schedule. For information about which API operations can be scheduled, see ScheduledActionType.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledActionName` | string | no | length 0..2147483647 | The name of the scheduled action. |
| `TargetAction` | [ScheduledActionType](shapes-2.md#scheduledactiontype) | no |  | A JSON format string of the Amazon Redshift API operation with input parameters.<br>"`{\"ResizeCluster\":{\"NodeType\":\"ra3.4xlarge\",\"ClusterIdentifier\":\"my-test-cluster\",\"NumberOfNodes\":3}}`". |
| `Schedule` | string | no | length 0..2147483647 | The schedule for a one-time (at format) or recurring (cron format) scheduled action. Schedule invocations must be separated by at least one hour.<br>Format of at expressions is "`at(yyyy-mm-ddThh:mm:ss)`". For example, "`at(2016-03-04T17:27:00)`".<br>Format of cron expressions is "`cron(Minutes Hours Day-of-month Month Day-of-week Year)`". For example, "`cron(0 10 ? * MON *)`". For more information, see [Cron Expressions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/events/ScheduledEvents.html#CronExpressions) in the Amazon CloudWatch Events User Guide. |
| `IamRole` | string | no | length 0..2147483647 | The IAM role to assume to run the scheduled action. This IAM role must have permission to run the Amazon Redshift API operation in the scheduled action. This IAM role must allow the Amazon Redshift scheduler (Principal scheduler.redshift.amazonaws.com) to assume permissions on your behalf. For more information about the IAM role to use with the Amazon Redshift scheduler, see [Using Identity-Based Policies for Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-access-control-identity-based.html) in the Amazon Redshift Cluster Management Guide. |
| `ScheduledActionDescription` | string | no | length 0..2147483647 | The description of the scheduled action. |
| `State` | [ScheduledActionState](shapes-2.md#scheduledactionstate) | no |  | The state of the scheduled action. For example, `DISABLED`. |
| `NextInvocations` | list<timestamp> | no |  | List of times when the scheduled action will run. |
| `StartTime` | timestamp | no |  | The start time in UTC when the schedule is active. Before this time, the scheduled action does not trigger. |
| `EndTime` | timestamp | no |  | The end time in UTC when the schedule is no longer active. After this time, the scheduled action does not trigger. |

### ScheduledActionAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The scheduled action already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ScheduledActionFilter

- Kind: structure
- A set of elements to filter the returned scheduled actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ScheduledActionFilterName](shapes-2.md#scheduledactionfiltername) | yes |  | The type of element to filter. |
| `Values` | list<string> | yes |  | List of values. Compare if the value (of type defined by `Name`) equals an item in the list of scheduled actions. |

### ScheduledActionFilterName

- Kind: enum

| Value | Description |
|---|---|
| `cluster-identifier` |  |
| `iam-role` |  |

### ScheduledActionNotFoundFault

- Kind: structure (error, client, HTTP 400)
- The scheduled action cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ScheduledActionQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The quota for scheduled actions exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ScheduledActionState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DISABLED` |  |

### ScheduledActionType

- Kind: structure
- The action type that specifies an Amazon Redshift API operation that is supported by the Amazon Redshift scheduler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResizeCluster` | [ResizeClusterMessage](shapes-2.md#resizeclustermessage) | no |  | An action that runs a `ResizeCluster` API operation. |
| `PauseCluster` | [PauseClusterMessage](shapes-2.md#pauseclustermessage) | no |  | An action that runs a `PauseCluster` API operation. |
| `ResumeCluster` | [ResumeClusterMessage](shapes-2.md#resumeclustermessage) | no |  | An action that runs a `ResumeCluster` API operation. |

### ScheduledActionTypeUnsupportedFault

- Kind: structure (error, client, HTTP 400)
- The action type specified for a scheduled action is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ScheduledActionTypeValues

- Kind: enum

| Value | Description |
|---|---|
| `ResizeCluster` |  |
| `PauseCluster` |  |
| `ResumeCluster` |  |

### SecondaryClusterInfo

- Kind: structure
- The AvailabilityZone and ClusterNodes information of the secondary compute unit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no | length 0..2147483647 | The name of the Availability Zone in which the secondary compute unit of the cluster is located. |
| `ClusterNodes` | list<[ClusterNode](shapes-1.md#clusternode)> | no |  | The nodes in the secondary compute unit. |

### ServerlessIdentifier

- Kind: structure
- The identifier for a serverless namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamespaceIdentifier` | string | yes | length 0..2147483647 | The unique identifier for the serverless namespace. |
| `WorkgroupIdentifier` | string | yes | length 0..2147483647 | The unique identifier for the workgroup associated with the serverless namespace. |

### ServiceAuthorization

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ServiceIntegrationsUnion

- Kind: union
- A list of service integrations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LakeFormation` | list<[LakeFormationScopeUnion](shapes-2.md#lakeformationscopeunion)> | no |  | A list of scopes set up for Lake Formation integration. |
| `S3AccessGrants` | list<[S3AccessGrantsScopeUnion](shapes-2.md#s3accessgrantsscopeunion)> | no |  | A list of scopes set up for S3 Access Grants integration. |
| `Redshift` | list<[RedshiftScopeUnion](shapes-2.md#redshiftscopeunion)> | no |  | A list of scopes set up for Amazon Redshift integration. |

### Snapshot

- Kind: structure
- Describes a snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotIdentifier` | string | no | length 0..2147483647 | The snapshot identifier that is provided in the request. |
| `ClusterIdentifier` | string | no | length 0..2147483647 | The identifier of the cluster for which the snapshot was taken. |
| `SnapshotCreateTime` | timestamp | no |  | The time (in UTC format) when Amazon Redshift began the snapshot. A snapshot contains a copy of the cluster data as of this exact time. |
| `Status` | string | no | length 0..2147483647 | The snapshot status. The value of the status depends on the API operation used:<br>- CreateClusterSnapshot and CopyClusterSnapshot returns status as "creating".<br>- DescribeClusterSnapshots returns status as "creating", "available", "final snapshot", or "failed".<br>- DeleteClusterSnapshot returns status as "deleted". |
| `Port` | integer | no |  | The port that the cluster is listening on. |
| `AvailabilityZone` | string | no | length 0..2147483647 | The Availability Zone in which the cluster was created. |
| `ClusterCreateTime` | timestamp | no |  | The time (UTC) when the cluster was originally created. |
| `MasterUsername` | string | no | length 0..2147483647 | The admin user name for the cluster. |
| `ClusterVersion` | string | no | length 0..2147483647 | The version ID of the Amazon Redshift engine that is running on the cluster. |
| `EngineFullVersion` | string | no | length 0..2147483647 | The cluster version of the cluster used to create the snapshot. For example, 1.0.15503. |
| `SnapshotType` | string | no | length 0..2147483647 | The snapshot type. Snapshots created using CreateClusterSnapshot and CopyClusterSnapshot are of type "manual". |
| `NodeType` | string | no | length 0..2147483647 | The node type of the nodes in the cluster. |
| `NumberOfNodes` | integer | no |  | The number of nodes in the cluster. |
| `DBName` | string | no | length 0..2147483647 | The name of the database that was created when the cluster was created. |
| `VpcId` | string | no | length 0..2147483647 | The VPC identifier of the cluster if the snapshot is from a cluster in a VPC. Otherwise, this field is not in the output. |
| `Encrypted` | boolean | no |  | If `true`, the data in the snapshot is encrypted at rest. |
| `KmsKeyId` | string | no | length 0..2147483647 | The Key Management Service (KMS) key ID of the encryption key that was used to encrypt data in the cluster from which the snapshot was taken. |
| `EncryptedWithHSM` | boolean | no |  | A boolean that indicates whether the snapshot data is encrypted using the HSM keys of the source cluster. `true` indicates that the data is encrypted using HSM keys. |
| `AccountsWithRestoreAccess` | list<[AccountWithRestoreAccess](shapes-1.md#accountwithrestoreaccess)> | no |  | A list of the Amazon Web Services accounts authorized to restore the snapshot. Returns `null` if no accounts are authorized. Visible only to the snapshot owner. |
| `OwnerAccount` | string | no | length 0..2147483647 | For manual snapshots, the Amazon Web Services account used to create or copy the snapshot. For automatic snapshots, the owner of the cluster. The owner can perform all snapshot actions, such as sharing a manual snapshot. |
| `TotalBackupSizeInMegaBytes` | double | no |  | The size of the complete set of backup data that would be used to restore the cluster. |
| `ActualIncrementalBackupSizeInMegaBytes` | double | no |  | The size of the incremental backup. |
| `BackupProgressInMegaBytes` | double | no |  | The number of megabytes that have been transferred to the snapshot backup. |
| `CurrentBackupRateInMegaBytesPerSecond` | double | no |  | The number of megabytes per second being transferred to the snapshot backup. Returns `0` for a completed backup. |
| `EstimatedSecondsToCompletion` | long | no |  | The estimate of the time remaining before the snapshot backup will complete. Returns `0` for a completed backup. |
| `ElapsedTimeInSeconds` | long | no |  | The amount of time an in-progress snapshot backup has been running, or the amount of time it took a completed backup to finish. |
| `SourceRegion` | string | no | length 0..2147483647 | The source region from which the snapshot was copied. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The list of tags for the cluster snapshot. |
| `RestorableNodeTypes` | list<string> | no |  | The list of node types that this cluster snapshot is able to restore into. |
| `EnhancedVpcRouting` | boolean | no |  | An option that specifies whether to create the cluster with enhanced VPC routing enabled. To create a cluster that uses enhanced VPC routing, the cluster must be in a VPC. For more information, see [Enhanced VPC Routing](https://docs.aws.amazon.com/redshift/latest/mgmt/enhanced-vpc-routing.html) in the Amazon Redshift Cluster Management Guide.<br>If this option is `true`, enhanced VPC routing is enabled.<br>Default: false |
| `MaintenanceTrackName` | string | no | length 0..2147483647 | The name of the maintenance track for the snapshot. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The number of days that a manual snapshot is retained. If the value is -1, the manual snapshot is retained indefinitely.<br>The value must be either -1 or an integer between 1 and 3,653. |
| `ManualSnapshotRemainingDays` | integer | no |  | The number of days until a manual snapshot will pass its retention period. |
| `SnapshotRetentionStartTime` | timestamp | no |  | A timestamp representing the start of the retention period for the snapshot. |
| `MasterPasswordSecretArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) for the cluster's admin user credentials secret. |
| `MasterPasswordSecretKmsKeyId` | string | no | length 0..2147483647 | The ID of the Key Management Service (KMS) key used to encrypt and store the cluster's admin credentials secret. |
| `SnapshotArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the snapshot. |

### SnapshotAttributeToSortBy

- Kind: enum

| Value | Description |
|---|---|
| `SOURCE_TYPE` |  |
| `TOTAL_SIZE` |  |
| `CREATE_TIME` |  |

### SnapshotCopyAlreadyDisabledFault

- Kind: structure (error, client, HTTP 400)
- The cluster already has cross-region snapshot copy disabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotCopyAlreadyEnabledFault

- Kind: structure (error, client, HTTP 400)
- The cluster already has cross-region snapshot copy enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotCopyDisabledFault

- Kind: structure (error, client, HTTP 400)
- Cross-region snapshot copy was temporarily disabled. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotCopyGrant

- Kind: structure
- The snapshot copy grant that grants Amazon Redshift permission to encrypt copied snapshots with the specified encrypted symmetric key from Amazon Web Services KMS in the destination region.<br>For more information about managing snapshot copy grants, go to [Amazon Redshift Database Encryption](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-db-encryption.html) in the Amazon Redshift Cluster Management Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotCopyGrantName` | string | no | length 0..2147483647 | The name of the snapshot copy grant. |
| `KmsKeyId` | string | no | length 0..2147483647 | The unique identifier of the encrypted symmetric key in Amazon Web Services KMS to which Amazon Redshift is granted permission. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tag instances. |

### SnapshotCopyGrantAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The snapshot copy grant can't be created because a grant with the same name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotCopyGrantNotFoundFault

- Kind: structure (error, client, HTTP 400)
- The specified snapshot copy grant can't be found. Make sure that the name is typed correctly and that the grant exists in the destination region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotCopyGrantQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- The Amazon Web Services account has exceeded the maximum number of snapshot copy grants in this region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotErrorMessage

- Kind: structure
- Describes the errors returned by a snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotIdentifier` | string | no | length 0..2147483647 | A unique identifier for the snapshot returning the error. |
| `SnapshotClusterIdentifier` | string | no | length 0..2147483647 | A unique identifier for the cluster. |
| `FailureCode` | string | no | length 0..2147483647 | The failure code for the error. |
| `FailureReason` | string | no | length 0..2147483647 | The text message describing the error. |

### SnapshotSchedule

- Kind: structure
- Describes a snapshot schedule. You can set a regular interval for creating snapshots of a cluster. You can also schedule snapshots for specific dates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleDefinitions` | list<string> | no |  | A list of ScheduleDefinitions. |
| `ScheduleIdentifier` | string | no | length 0..2147483647 | A unique identifier for the schedule. |
| `ScheduleDescription` | string | no | length 0..2147483647 | The description of the schedule. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | An optional set of tags describing the schedule. |
| `NextInvocations` | list<timestamp> | no |  |  |
| `AssociatedClusterCount` | integer | no |  | The number of clusters associated with the schedule. |
| `AssociatedClusters` | list<[ClusterAssociatedToSchedule](shapes-2.md#clusterassociatedtoschedule)> | no |  | A list of clusters associated with the schedule. A maximum of 100 clusters is returned. |

### SnapshotScheduleAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The specified snapshot schedule already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotScheduleNotFoundFault

- Kind: structure (error, client, HTTP 400)
- We could not find the specified snapshot schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotScheduleQuotaExceededFault

- Kind: structure (error, client, HTTP 400)
- You have exceeded the quota of snapshot schedules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotScheduleUpdateInProgressFault

- Kind: structure (error, client, HTTP 400)
- The specified snapshot schedule is already being updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnapshotSortingEntity

- Kind: structure
- Describes a sorting entity

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [SnapshotAttributeToSortBy](shapes-2.md#snapshotattributetosortby) | yes |  | The category for sorting the snapshots. |
| `SortOrder` | [SortByOrder](shapes-2.md#sortbyorder) | no |  | The order for listing the attributes. |

### SortByOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### SourceNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The specified Amazon Redshift event source could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `cluster` |  |
| `cluster-parameter-group` |  |
| `cluster-security-group` |  |
| `cluster-snapshot` |  |
| `scheduled-action` |  |

### Subnet

- Kind: structure
- Describes a subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIdentifier` | string | no | length 0..2147483647 | The identifier of the subnet. |
| `SubnetAvailabilityZone` | [AvailabilityZone](shapes-2.md#availabilityzone) | no |  |  |
| `SubnetStatus` | string | no | length 0..2147483647 | The status of the subnet. |

### SubnetAlreadyInUse

- Kind: structure (error, client, HTTP 400)
- A specified subnet is already in use by another cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubscriptionAlreadyExistFault

- Kind: structure (error, client, HTTP 400)
- There is already an existing event notification subscription with the specified name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubscriptionCategoryNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The value specified for the event category was not one of the allowed values, or it specified a category that does not apply to the specified source type. The allowed values are Configuration, Management, Monitoring, and Security.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubscriptionEventIdNotFoundFault

- Kind: structure (error, client, HTTP 404)
- An Amazon Redshift event with the specified event ID does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubscriptionNotFoundFault

- Kind: structure (error, client, HTTP 404)
- An Amazon Redshift event notification subscription with the specified name does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubscriptionSeverityNotFoundFault

- Kind: structure (error, client, HTTP 404)
- The value specified for the event severity was not one of the allowed values, or it specified a severity that does not apply to the specified source type. The allowed values are ERROR and INFO.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SupportedOperation

- Kind: structure
- Describes the operations that are allowed on a maintenance track.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperationName` | string | no | length 0..2147483647 | A list of the supported operations. |

### SupportedPlatform

- Kind: structure
- A list of supported platforms for orderable clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..2147483647 |  |

### SystemRolesFederationSetting

- Kind: structure
- The system roles federation setting for a cluster, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant to a TIP for IAM federated user with groups, and whether it is inherited from the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Roles` | list<string> | no | length 0..20 | The Amazon Redshift system-defined roles that an IdP group can grant to a TIP for IAM federated user with groups. An empty list means no system-defined roles. For the available roles, see [System-defined roles](https://docs.aws.amazon.com/redshift/latest/dg/r_roles-default.html) in the Amazon Redshift Database Developer Guide. |
| `Inherited` | boolean | no |  | Whether the system roles federation setting is inherited from the account. If `false`, the account-level setting is overridden for this cluster. |

### TableLimitExceededFault

- Kind: structure (error, client, HTTP 400)
- The number of tables in the cluster exceeds the limit for the requested new cluster node type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TableRestoreNotFoundFault

- Kind: structure (error, client, HTTP 400)
- The specified `TableRestoreRequestId` value was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TableRestoreStatus

- Kind: structure
- Describes the status of a RestoreTableFromClusterSnapshot operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableRestoreRequestId` | string | no | length 0..2147483647 | The unique identifier for the table restore request. |
| `Status` | [TableRestoreStatusType](shapes-2.md#tablerestorestatustype) | no |  | A value that describes the current state of the table restore request.<br>Valid Values: `SUCCEEDED`, `FAILED`, `CANCELED`, `PENDING`, `IN_PROGRESS` |
| `Message` | string | no | length 0..2147483647 | A description of the status of the table restore request. Status values include `SUCCEEDED`, `FAILED`, `CANCELED`, `PENDING`, `IN_PROGRESS`. |
| `RequestTime` | timestamp | no |  | The time that the table restore request was made, in Universal Coordinated Time (UTC). |
| `ProgressInMegaBytes` | long | no |  | The amount of data restored to the new table so far, in megabytes (MB). |
| `TotalDataInMegaBytes` | long | no |  | The total amount of data to restore to the new table, in megabytes (MB). |
| `ClusterIdentifier` | string | no | length 0..2147483647 | The identifier of the Amazon Redshift cluster that the table is being restored to. |
| `SnapshotIdentifier` | string | no | length 0..2147483647 | The identifier of the snapshot that the table is being restored from. |
| `SourceDatabaseName` | string | no | length 0..2147483647 | The name of the source database that contains the table being restored. |
| `SourceSchemaName` | string | no | length 0..2147483647 | The name of the source schema that contains the table being restored. |
| `SourceTableName` | string | no | length 0..2147483647 | The name of the source table being restored. |
| `TargetDatabaseName` | string | no | length 0..2147483647 | The name of the database to restore the table to. |
| `TargetSchemaName` | string | no | length 0..2147483647 | The name of the schema to restore the table to. |
| `NewTableName` | string | no | length 0..2147483647 | The name of the table to create as a result of the table restore request. |

### TableRestoreStatusType

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `CANCELED` |  |

### Tag

- Kind: structure
- A tag consisting of a name/value pair for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 0..2147483647 | The key, or name, for the resource tag. |
| `Value` | string | no | length 0..2147483647 | The value for the resource tag. |

### TagLimitExceededFault

- Kind: structure (error, client, HTTP 400)
- You have exceeded the number of tags allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TaggedResource

- Kind: structure
- A tag and its associated resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tag` | [Tag](shapes-2.md#tag) | no |  | The tag for the resource. |
| `ResourceName` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) with which the tag is associated, for example: `arn:aws:redshift:us-east-2:123456789:cluster:t1`. |
| `ResourceType` | string | no | length 0..2147483647 | The type of resource with which the tag is associated. Valid resource types are:<br>- Cluster<br>- CIDR/IP<br>- EC2 security group<br>- Snapshot<br>- Cluster security group<br>- Subnet group<br>- HSM connection<br>- HSM certificate<br>- Parameter group<br>For more information about Amazon Redshift resource types and constructing ARNs, go to [Constructing an Amazon Redshift Amazon Resource Name (ARN)](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-access-control-overview.html#redshift-iam-access-control-specify-actions) in the Amazon Redshift Cluster Management Guide. |

### UnauthorizedOperation

- Kind: structure (error, client, HTTP 400)
- Your account is not authorized to perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnauthorizedPartnerIntegrationFault

- Kind: structure (error, client, HTTP 401)
- The partner integration is not authorized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnknownSnapshotCopyRegionFault

- Kind: structure (error, client, HTTP 404)
- The specified region is incorrect or does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnsupportedOperationFault

- Kind: structure (error, client, HTTP 400)
- The requested operation isn't supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnsupportedOptionFault

- Kind: structure (error, client, HTTP 400)
- A request option was specified that is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UpdateTarget

- Kind: structure
- A maintenance track that you can switch the current track to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaintenanceTrackName` | string | no | length 0..2147483647 | The name of the new maintenance track. |
| `DatabaseVersion` | string | no | length 0..2147483647 | The cluster version for the new maintenance track. |
| `SupportedOperations` | list<[SupportedOperation](shapes-2.md#supportedoperation)> | no |  | A list of operations supported by the maintenance track. |

### UsageLimitAlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- The usage limit already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UsageLimitBreachAction

- Kind: enum

| Value | Description |
|---|---|
| `log` |  |
| `emit-metric` |  |
| `disable` |  |

### UsageLimitFeatureType

- Kind: enum

| Value | Description |
|---|---|
| `spectrum` |  |
| `concurrency-scaling` |  |
| `cross-region-datasharing` |  |
| `extra-compute-for-automatic-optimization` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift/service/2012-12-01/redshift-2012-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)

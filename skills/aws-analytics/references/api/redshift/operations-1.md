---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/redshift/service/2012-12-01/redshift-2012-12-01.json
---

# Amazon Redshift operations (redshift) (part 1/3)

## Signature / Usage

Operations of `redshift` (sdkId `Redshift`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptReservedNodeExchange`, built from the `awsQuery` protocol (`Action` and the service `version`); no values or body.

```http
POST / HTTP/1.1

Action=AcceptReservedNodeExchange&Version=2012-12-01
```

## Options / Props

### `AcceptReservedNodeExchange`

- Exchanges a DC1 Reserved Node for a DC2 Reserved Node with no changes to the configuration (term, payment type, or number of nodes) and no additional costs.
- HTTP: `POST /` with `Action=AcceptReservedNodeExchange`
- CLI: `aws redshift accept-reserved-node-exchange`
- boto3: `accept_reserved_node_exchange` (client `redshift`)
- IAM actions: `redshift:AcceptReservedNodeExchange`

Request (`AcceptReservedNodeExchangeInputMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedNodeId` | string | yes | length 0..2147483647 | A string representing the node identifier of the DC1 Reserved Node to be exchanged. |
| `TargetReservedNodeOfferingId` | string | yes | length 0..2147483647 | The unique identifier of the DC2 Reserved Node offering to be used for the exchange. You can obtain the value for the parameter by calling GetReservedNodeExchangeOfferings |

Response (`AcceptReservedNodeExchangeOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExchangedReservedNode` | [ReservedNode](shapes-2.md#reservednode) |  |  |

Errors: [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`InvalidReservedNodeStateFault`](shapes-1.md#invalidreservednodestatefault), [`ReservedNodeAlreadyExistsFault`](shapes-2.md#reservednodealreadyexistsfault), [`ReservedNodeAlreadyMigratedFault`](shapes-2.md#reservednodealreadymigratedfault), [`ReservedNodeNotFoundFault`](shapes-2.md#reservednodenotfoundfault), [`ReservedNodeOfferingNotFoundFault`](shapes-2.md#reservednodeofferingnotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `AddPartner`

- Adds a partner integration to a cluster. This operation authorizes a partner to push status updates for the specified database. To complete the integration, you also set up the integration on the partner website.
- HTTP: `POST /` with `Action=AddPartner`
- CLI: `aws redshift add-partner`
- boto3: `add_partner` (client `redshift`)
- IAM actions: `redshift:AddPartner`, `redshift:DeletePartner`

Request (`PartnerIntegrationInputMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that owns the cluster. |
| `ClusterIdentifier` | string | yes | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | The cluster identifier of the cluster that receives data from the partner. |
| `DatabaseName` | string | yes | length 0..127; pattern `^[\p{L}_][\p{L}\p{N}@$#_]+$` | The name of the database that receives data from the partner. |
| `PartnerName` | string | yes | length 0..255; pattern `^[a-zA-Z0-9\-_]+$` | The name of the partner that is authorized to send data. |

Response (`PartnerIntegrationOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatabaseName` | string | length 0..127; pattern `^[\p{L}_][\p{L}\p{N}@$#_]+$` | The name of the database that receives data from the partner. |
| `PartnerName` | string | length 0..255; pattern `^[a-zA-Z0-9\-_]+$` | The name of the partner that is authorized to send data. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`PartnerNotFoundFault`](shapes-2.md#partnernotfoundfault), [`UnauthorizedPartnerIntegrationFault`](shapes-2.md#unauthorizedpartnerintegrationfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `AssociateDataShareConsumer`

- From a datashare consumer account, associates a datashare with the account (AssociateEntireAccount) or the specified namespace (ConsumerArn). If you make this association, the consumer can consume the datashare.
- HTTP: `POST /` with `Action=AssociateDataShareConsumer`
- CLI: `aws redshift associate-data-share-consumer`
- boto3: `associate_data_share_consumer` (client `redshift`)
- IAM actions: `redshift:AssociateDataShareConsumer`

Request (`AssociateDataShareConsumerMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataShareArn` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) of the datashare that the consumer is to use. |
| `AssociateEntireAccount` | boolean | no |  | A value that specifies whether the datashare is associated with the entire account. |
| `ConsumerArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the consumer namespace associated with the datashare. |
| `ConsumerRegion` | string | no | length 0..2147483647 | From a datashare consumer account, associates a datashare with all existing and future namespaces in the specified Amazon Web Services Region. |
| `AllowWrites` | boolean | no |  | If set to true, allows write operations for a datashare. |

Response (`DataShare`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataShareArn` | string | length 0..2147483647 | The Amazon Resource Name (ARN) of the datashare that the consumer is to use. |
| `ProducerArn` | string | length 0..2147483647 | The Amazon Resource Name (ARN) of the producer namespace. |
| `AllowPubliclyAccessibleConsumers` | boolean |  | A value that specifies whether the datashare can be shared to a publicly accessible cluster. |
| `DataShareAssociations` | list<[DataShareAssociation](shapes-1.md#datashareassociation)> |  | A value that specifies when the datashare has an association between producer and data consumers. |
| `ManagedBy` | string | length 0..2147483647 | The identifier of a datashare to show its managing entity. |
| `DataShareType` | [DataShareType](shapes-1.md#datasharetype) |  | The type of the datashare created by RegisterNamespace. |

Errors: [`InvalidDataShareFault`](shapes-1.md#invaliddatasharefault), [`InvalidNamespaceFault`](shapes-1.md#invalidnamespacefault)

### `AuthorizeClusterSecurityGroupIngress`

- Adds an inbound (ingress) rule to an Amazon Redshift security group. Depending on whether the application accessing your cluster is running on the Internet or an Amazon EC2 instance, you can authorize inbound access to either a Classless Interdomain Routing (CIDR)/Internet Protocol (IP) range or to an Amazon EC2 security group. You can add as many as 20 ingress rules to an Amazon Redshift security group.<br>If you authorize access to an Amazon EC2 security group, specify EC2SecurityGroupName and EC2SecurityGroupOwnerId. The Amazon EC2 security group and Amazon Redshift cluster must be in the same Amazon Web Services Region.<br>If you authorize access to a CIDR/IP address range, specify CIDRIP. For an overview of CIDR blocks, see the Wikipedia article on [Classless Inter-Domain Routing](http://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing).<br>You must also associate the security group with a cluster so that clients running on these IP addresses or the EC2 instance are authorized to connect to the cluster. For information about managing security groups, go to [Working with Security Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-security-groups.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=AuthorizeClusterSecurityGroupIngress`
- CLI: `aws redshift authorize-cluster-security-group-ingress`
- boto3: `authorize_cluster_security_group_ingress` (client `redshift`)
- IAM actions: `redshift:AuthorizeClusterSecurityGroupIngress`

Request (`AuthorizeClusterSecurityGroupIngressMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSecurityGroupName` | string | yes | length 0..2147483647 | The name of the security group to which the ingress rule is added. |
| `CIDRIP` | string | no | length 0..2147483647 | The IP range to be added the Amazon Redshift security group. |
| `EC2SecurityGroupName` | string | no | length 0..2147483647 | The EC2 security group to be added the Amazon Redshift security group. |
| `EC2SecurityGroupOwnerId` | string | no | length 0..2147483647 | The Amazon Web Services account number of the owner of the security group specified by the EC2SecurityGroupName parameter. The Amazon Web Services Access Key ID is not an acceptable value.<br>Example: `111122223333` |

Response (`AuthorizeClusterSecurityGroupIngressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterSecurityGroup` | [ClusterSecurityGroup](shapes-2.md#clustersecuritygroup) |  |  |

Errors: [`AuthorizationAlreadyExistsFault`](shapes-1.md#authorizationalreadyexistsfault), [`AuthorizationQuotaExceededFault`](shapes-1.md#authorizationquotaexceededfault), [`ClusterSecurityGroupNotFoundFault`](shapes-1.md#clustersecuritygroupnotfoundfault), [`InvalidClusterSecurityGroupStateFault`](shapes-1.md#invalidclustersecuritygroupstatefault)

### `AuthorizeDataShare`

- From a data producer account, authorizes the sharing of a datashare with one or more consumer accounts or managing entities. To authorize a datashare for a data consumer, the producer account must have the correct access permissions.
- HTTP: `POST /` with `Action=AuthorizeDataShare`
- CLI: `aws redshift authorize-data-share`
- boto3: `authorize_data_share` (client `redshift`)
- IAM actions: `redshift:AuthorizeDataShare`

Request (`AuthorizeDataShareMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataShareArn` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) of the datashare namespace that producers are to authorize sharing for. |
| `ConsumerIdentifier` | string | yes | length 0..2147483647 | The identifier of the data consumer that is authorized to access the datashare. This identifier is an Amazon Web Services account ID or a keyword, such as ADX. |
| `AllowWrites` | boolean | no |  | If set to true, allows write operations for a datashare. |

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

### `AuthorizeEndpointAccess`

- Grants access to a cluster.
- HTTP: `POST /` with `Action=AuthorizeEndpointAccess`
- CLI: `aws redshift authorize-endpoint-access`
- boto3: `authorize_endpoint_access` (client `redshift`)
- IAM actions: `redshift:AuthorizeEndpointAccess`

Request (`AuthorizeEndpointAccessMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The cluster identifier of the cluster to grant access to. |
| `Account` | string | yes | length 0..2147483647 | The Amazon Web Services account ID to grant access to. |
| `VpcIds` | list<string> | no |  | The virtual private cloud (VPC) identifiers to grant access to. |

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

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`EndpointAuthorizationAlreadyExistsFault`](shapes-1.md#endpointauthorizationalreadyexistsfault), [`EndpointAuthorizationsPerClusterLimitExceededFault`](shapes-1.md#endpointauthorizationsperclusterlimitexceededfault), [`InvalidAuthorizationStateFault`](shapes-1.md#invalidauthorizationstatefault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `AuthorizeSnapshotAccess`

- Authorizes the specified Amazon Web Services account to restore the specified snapshot.<br>For more information about working with snapshots, go to [Amazon Redshift Snapshots](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=AuthorizeSnapshotAccess`
- CLI: `aws redshift authorize-snapshot-access`
- boto3: `authorize_snapshot_access` (client `redshift`)
- IAM actions: `redshift:AuthorizeSnapshotAccess`

Request (`AuthorizeSnapshotAccessMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotIdentifier` | string | no | length 0..2147483647 | The identifier of the snapshot the account is authorized to restore. |
| `SnapshotArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the snapshot to authorize access to. |
| `SnapshotClusterIdentifier` | string | no | length 0..2147483647 | The identifier of the cluster the snapshot was created from.<br>- If the snapshot to access doesn't exist and the associated IAM policy doesn't allow access to all (\*) snapshots - This parameter is required. Otherwise, permissions aren't available to check if the snapshot exists.<br>- If the snapshot to access exists - This parameter isn't required. Redshift can retrieve the cluster identifier and use it to validate snapshot authorization. |
| `AccountWithRestoreAccess` | string | yes | length 0..2147483647 | The identifier of the Amazon Web Services account authorized to restore the specified snapshot.<br>To share a snapshot with Amazon Web Services Support, specify amazon-redshift-support. |

Response (`AuthorizeSnapshotAccessResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-2.md#snapshot) |  |  |

Errors: [`AuthorizationAlreadyExistsFault`](shapes-1.md#authorizationalreadyexistsfault), [`AuthorizationQuotaExceededFault`](shapes-1.md#authorizationquotaexceededfault), [`ClusterSnapshotNotFoundFault`](shapes-1.md#clustersnapshotnotfoundfault), [`DependentServiceRequestThrottlingFault`](shapes-1.md#dependentservicerequestthrottlingfault), [`InvalidClusterSnapshotStateFault`](shapes-1.md#invalidclustersnapshotstatefault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `BatchDeleteClusterSnapshots`

- Deletes a set of cluster snapshots.
- HTTP: `POST /` with `Action=BatchDeleteClusterSnapshots`
- CLI: `aws redshift batch-delete-cluster-snapshots`
- boto3: `batch_delete_cluster_snapshots` (client `redshift`)
- IAM actions: `redshift:BatchDeleteClusterSnapshots`

Request (`BatchDeleteClusterSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifiers` | list<[DeleteClusterSnapshotMessage](shapes-1.md#deleteclustersnapshotmessage)> | yes |  | A list of identifiers for the snapshots that you want to delete. |

Response (`BatchDeleteClusterSnapshotsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Resources` | list<string> |  | A list of the snapshot identifiers that were deleted. |
| `Errors` | list<[SnapshotErrorMessage](shapes-2.md#snapshoterrormessage)> |  | A list of any errors returned. |

Errors: [`BatchDeleteRequestSizeExceededFault`](shapes-1.md#batchdeleterequestsizeexceededfault)

### `BatchModifyClusterSnapshots`

- Modifies the settings for a set of cluster snapshots.
- HTTP: `POST /` with `Action=BatchModifyClusterSnapshots`
- CLI: `aws redshift batch-modify-cluster-snapshots`
- boto3: `batch_modify_cluster_snapshots` (client `redshift`)
- IAM actions: `redshift:BatchModifyClusterSnapshots`

Request (`BatchModifyClusterSnapshotsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotIdentifierList` | list<string> | yes |  | A list of snapshot identifiers you want to modify. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The number of days that a manual snapshot is retained. If you specify the value -1, the manual snapshot is retained indefinitely.<br>The number must be either -1 or an integer between 1 and 3,653.<br>If you decrease the manual snapshot retention period from its current value, existing manual snapshots that fall outside of the new retention period will return an error. If you want to suppress the errors and delete the snapshots, use the force option. |
| `Force` | boolean | no |  | A boolean value indicating whether to override an exception if the retention period has passed. |

Response (`BatchModifyClusterSnapshotsOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Resources` | list<string> |  | A list of the snapshots that were modified. |
| `Errors` | list<[SnapshotErrorMessage](shapes-2.md#snapshoterrormessage)> |  | A list of any errors returned. |

Errors: [`BatchModifyClusterSnapshotsLimitExceededFault`](shapes-1.md#batchmodifyclustersnapshotslimitexceededfault), [`InvalidRetentionPeriodFault`](shapes-1.md#invalidretentionperiodfault)

### `CancelResize`

- Cancels a resize operation for a cluster.
- HTTP: `POST /` with `Action=CancelResize`
- CLI: `aws redshift cancel-resize`
- boto3: `cancel_resize` (client `redshift`)
- IAM actions: `redshift:CancelResize`

Request (`CancelResizeMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier for the cluster that you want to cancel a resize operation for. |

Response (`ResizeProgressMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetNodeType` | string | length 0..2147483647 | The node type that the cluster will have after the resize operation is complete. |
| `TargetNumberOfNodes` | integer |  | The number of nodes that the cluster will have after the resize operation is complete. |
| `TargetClusterType` | string | length 0..2147483647 | The cluster type after the resize operation is complete.<br>Valid Values: `multi-node` \| `single-node` |
| `Status` | string | length 0..2147483647 | The status of the resize operation.<br>Valid Values: `NONE` \| `IN_PROGRESS` \| `FAILED` \| `SUCCEEDED` \| `CANCELLING` |
| `ImportTablesCompleted` | list<string> |  | The names of tables that have been completely imported .<br>Valid Values: List of table names. |
| `ImportTablesInProgress` | list<string> |  | The names of tables that are being currently imported.<br>Valid Values: List of table names. |
| `ImportTablesNotStarted` | list<string> |  | The names of tables that have not been yet imported.<br>Valid Values: List of table names |
| `AvgResizeRateInMegaBytesPerSecond` | double |  | The average rate of the resize operation over the last few minutes, measured in megabytes per second. After the resize operation completes, this value shows the average rate of the entire resize operation. |
| `TotalResizeDataInMegaBytes` | long |  | The estimated total amount of data, in megabytes, on the cluster before the resize operation began. |
| `ProgressInMegaBytes` | long |  | While the resize operation is in progress, this value shows the current amount of data, in megabytes, that has been processed so far. When the resize operation is complete, this value shows the total amount of data, in megabytes, on the cluster, which may be more or less than TotalResizeDataInMegaBytes (the estimated total amount of data before resize). |
| `ElapsedTimeInSeconds` | long |  | The amount of seconds that have elapsed since the resize operation began. After the resize operation completes, this value shows the total actual time, in seconds, for the resize operation. |
| `EstimatedTimeToCompletionInSeconds` | long |  | The estimated time remaining, in seconds, until the resize operation is complete. This value is calculated based on the average resize rate and the estimated amount of data remaining to be processed. Once the resize operation is complete, this value will be 0. |
| `ResizeType` | string | length 0..2147483647 | An enum with possible values of `ClassicResize` and `ElasticResize`. These values describe the type of resize operation being performed. |
| `Message` | string | length 0..2147483647 | An optional string to provide additional details about the resize action. |
| `TargetEncryptionType` | string | length 0..2147483647 | The type of encryption for the cluster after the resize is complete.<br>Possible values are `KMS` and `None`. |
| `DataTransferProgressPercent` | double |  | The percent of data transferred from source cluster to target cluster. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`ResizeNotFoundFault`](shapes-2.md#resizenotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `CopyClusterSnapshot`

- Copies the specified automated cluster snapshot to a new manual cluster snapshot. The source must be an automated snapshot and it must be in the available state.<br>When you delete a cluster, Amazon Redshift deletes any automated snapshots of the cluster. Also, when the retention period of the snapshot expires, Amazon Redshift automatically deletes it. If you want to keep an automated snapshot for a longer period, you can make a manual copy of the snapshot. Manual snapshots are retained until you delete them.<br>For more information about working with snapshots, go to [Amazon Redshift Snapshots](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=CopyClusterSnapshot`
- CLI: `aws redshift copy-cluster-snapshot`
- boto3: `copy_cluster_snapshot` (client `redshift`)
- IAM actions: `redshift:CopyClusterSnapshot`

Request (`CopyClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceSnapshotIdentifier` | string | yes | length 0..2147483647 | The identifier for the source snapshot.<br>Constraints:<br>- Must be the identifier for a valid automated snapshot whose state is `available`. |
| `SourceSnapshotClusterIdentifier` | string | no | length 0..2147483647 | The identifier of the cluster the source snapshot was created from. This parameter is required if your IAM user has a policy containing a snapshot resource element that specifies anything other than \* for the cluster name.<br>Constraints:<br>- Must be the identifier for a valid cluster. |
| `TargetSnapshotIdentifier` | string | yes | length 0..2147483647 | The identifier given to the new manual snapshot.<br>Constraints:<br>- Cannot be null, empty, or blank.<br>- Must contain from 1 to 255 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>- Must be unique for the Amazon Web Services account that is making the request. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The number of days that a manual snapshot is retained. If the value is -1, the manual snapshot is retained indefinitely.<br>The value must be either -1 or an integer between 1 and 3,653.<br>The default value is -1. |

Response (`CopyClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-2.md#snapshot) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`ClusterSnapshotAlreadyExistsFault`](shapes-1.md#clustersnapshotalreadyexistsfault), [`ClusterSnapshotNotFoundFault`](shapes-1.md#clustersnapshotnotfoundfault), [`ClusterSnapshotQuotaExceededFault`](shapes-1.md#clustersnapshotquotaexceededfault), [`InvalidClusterSnapshotStateFault`](shapes-1.md#invalidclustersnapshotstatefault), [`InvalidRetentionPeriodFault`](shapes-1.md#invalidretentionperiodfault)

### `CreateAuthenticationProfile`

- Creates an authentication profile with the specified parameters.
- HTTP: `POST /` with `Action=CreateAuthenticationProfile`
- CLI: `aws redshift create-authentication-profile`
- boto3: `create_authentication_profile` (client `redshift`)
- IAM actions: `redshift:CreateAuthenticationProfile`

Request (`CreateAuthenticationProfileMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationProfileName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | The name of the authentication profile to be created. |
| `AuthenticationProfileContent` | string | yes | length 0..2147483647 | The content of the authentication profile in JSON format. The maximum length of the JSON string is determined by a quota for your account. |

Response (`CreateAuthenticationProfileResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthenticationProfileName` | string | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | The name of the authentication profile that was created. |
| `AuthenticationProfileContent` | string | length 0..2147483647 | The content of the authentication profile in JSON format. |

Errors: [`AuthenticationProfileAlreadyExistsFault`](shapes-1.md#authenticationprofilealreadyexistsfault), [`AuthenticationProfileQuotaExceededFault`](shapes-1.md#authenticationprofilequotaexceededfault), [`InvalidAuthenticationProfileRequestFault`](shapes-1.md#invalidauthenticationprofilerequestfault)

### `CreateCluster`

- Creates a new cluster with the specified parameters.<br>To create a cluster in Virtual Private Cloud (VPC), you must provide a cluster subnet group name. The cluster subnet group identifies the subnets of your VPC that Amazon Redshift uses when creating the cluster. For more information about managing clusters, go to [Amazon Redshift Clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html) in the Amazon Redshift Cluster Management Guide.<br>VPC Block Public Access (BPA) enables you to block resources in VPCs and subnets that you own in a Region from reaching or being reached from the internet through internet gateways and egress-only internet gateways. If a subnet group for a provisioned cluster is in an account with VPC BPA turned on, the following capabilities are blocked:<br>- Creating a public cluster<br>- Restoring a public cluster<br>- Modifying a private cluster to be public<br>- Adding a subnet with VPC BPA turned on to the subnet group when there's at least one public cluster within the group<br>For more information about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateCluster`
- CLI: `aws redshift create-cluster`
- boto3: `create_cluster` (client `redshift`)
- IAM actions: `redshift:AssociateDataShareConsumer`, `redshift:CreateCluster`, `redshift:CreateTags`, `redshift:RegisterNamespace`, `iam:PassRole`

Request (`CreateClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DBName` | string | no | length 0..2147483647 | The name of the first database to be created when the cluster is created.<br>To create additional databases after the cluster is created, connect to the cluster with a SQL client and use SQL commands to create a database. For more information, go to [Create a Database](https://docs.aws.amazon.com/redshift/latest/dg/t_creating_database.html) in the Amazon Redshift Database Developer Guide.<br>Default: `dev`<br>Constraints:<br>- Must contain 1 to 64 alphanumeric characters.<br>- Must contain only lowercase letters.<br>- Cannot be a word that is reserved by the service. A list of reserved words can be found in [Reserved Words](https://docs.aws.amazon.com/redshift/latest/dg/r_pg_keywords.html) in the Amazon Redshift Database Developer Guide. |
| `ClusterIdentifier` | string | yes | length 0..2147483647 | A unique identifier for the cluster. You use this identifier to refer to the cluster for any subsequent cluster operations such as deleting or modifying. The identifier also appears in the Amazon Redshift console.<br>Constraints:<br>- Must contain from 1 to 63 alphanumeric characters or hyphens.<br>- Alphabetic characters must be lowercase.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>- Must be unique for all clusters within an Amazon Web Services account.<br>Example: `myexamplecluster` |
| `ClusterType` | string | no | length 0..2147483647 | The type of the cluster. When cluster type is specified as<br>- `single-node`, the NumberOfNodes parameter is not required.<br>- `multi-node`, the NumberOfNodes parameter is required.<br>Valid Values: `multi-node` \| `single-node`<br>Default: `multi-node` |
| `NodeType` | string | yes | length 0..2147483647 | The node type to be provisioned for the cluster. For information about node types, go to [Working with Clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html#how-many-nodes) in the Amazon Redshift Cluster Management Guide.<br>Valid Values: `dc2.large` \| `dc2.8xlarge` \| `rg.large` \| `rg.xlarge` \| `rg.4xlarge` \| `rg.12xlarge` \| `ra3.large` \| `ra3.xlplus` \| `ra3.4xlarge` \| `ra3.16xlarge` |
| `MasterUsername` | string | yes | length 0..2147483647 | The user name associated with the admin user account for the cluster that is being created.<br>Constraints:<br>- Must be 1 - 128 alphanumeric characters or hyphens. The user name can't be `PUBLIC`.<br>- Must contain only lowercase letters, numbers, underscore, plus sign, period (dot), at symbol (@), or hyphen.<br>- The first character must be a letter.<br>- Must not contain a colon (:) or a slash (/).<br>- Cannot be a reserved word. A list of reserved words can be found in [Reserved Words](https://docs.aws.amazon.com/redshift/latest/dg/r_pg_keywords.html) in the Amazon Redshift Database Developer Guide. |
| `MasterUserPassword` | string | no | sensitive | The password associated with the admin user account for the cluster that is being created.<br>You can't use `MasterUserPassword` if `ManageMasterPassword` is `true`.<br>Constraints:<br>- Must be between 8 and 64 characters in length.<br>- Must contain at least one uppercase letter.<br>- Must contain at least one lowercase letter.<br>- Must contain one number.<br>- Can be any printable ASCII character (ASCII code 33-126) except `'` (single quote), `"` (double quote), `\`, `/`, or `@`. |
| `ClusterSecurityGroups` | list<string> | no |  | A list of security groups to be associated with this cluster.<br>Default: The default cluster security group for Amazon Redshift. |
| `VpcSecurityGroupIds` | list<string> | no |  | A list of Virtual Private Cloud (VPC) security groups to be associated with the cluster.<br>Default: The default VPC security group is associated with the cluster. |
| `ClusterSubnetGroupName` | string | no | length 0..2147483647 | The name of a cluster subnet group to be associated with this cluster.<br>If this parameter is not provided the resulting cluster will be deployed outside virtual private cloud (VPC). |
| `AvailabilityZone` | string | no | length 0..2147483647 | The EC2 Availability Zone (AZ) in which you want Amazon Redshift to provision the cluster. For example, if you have several EC2 instances running in a specific Availability Zone, then you might want the cluster to be provisioned in the same zone in order to decrease network latency.<br>Default: A random, system-chosen Availability Zone in the region that is specified by the endpoint.<br>Example: `us-east-2d`<br>Constraint: The specified Availability Zone must be in the same region as the current endpoint. |
| `PreferredMaintenanceWindow` | string | no | length 0..2147483647 | The weekly time range (in UTC) during which automated cluster maintenance can occur.<br>Format: `ddd:hh24:mi-ddd:hh24:mi`<br>Default: A 30-minute window selected at random from an 8-hour block of time per region, occurring on a random day of the week. For more information about the time blocks for each region, see [Maintenance Windows](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html#rs-maintenance-windows) in Amazon Redshift Cluster Management Guide.<br>Valid Days: Mon \| Tue \| Wed \| Thu \| Fri \| Sat \| Sun<br>Constraints: Minimum 30-minute window. |
| `ClusterParameterGroupName` | string | no | length 0..2147483647 | The name of the parameter group to be associated with this cluster.<br>Default: The default Amazon Redshift cluster parameter group. For information about the default parameter group, go to [Working with Amazon Redshift Parameter Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html)<br>Constraints:<br>- Must be 1 to 255 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens. |
| `AutomatedSnapshotRetentionPeriod` | integer | no |  | The number of days that automated snapshots are retained. If the value is 0, automated snapshots are disabled. Even if automated snapshots are disabled, you can still create manual snapshots when you want with CreateClusterSnapshot.<br>You can't disable automated snapshots for RG or RA3 node types. Set the automated retention period from 1-35 days.<br>Default: `1`<br>Constraints: Must be a value from 0 to 35. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The default number of days to retain a manual snapshot. If the value is -1, the snapshot is retained indefinitely. This setting doesn't change the retention period of existing snapshots.<br>The value must be either -1 or an integer between 1 and 3,653. |
| `Port` | integer | no |  | The port number on which the cluster accepts incoming connections.<br>The cluster is accessible only via the JDBC and ODBC connection strings. Part of the connection string requires the port on which the cluster will listen for incoming connections.<br>Default: `5439`<br>Valid Values:<br>- For clusters with RG or RA3 nodes - Select a port within the ranges `5431-5455` or `8191-8215`. (If you have an existing cluster with RG or RA3 nodes, it isn't required that you change the port to these ranges.)<br>- For clusters with dc2 nodes - Select a port within the range `1150-65535`. |
| `ClusterVersion` | string | no | length 0..2147483647 | The version of the Amazon Redshift engine software that you want to deploy on the cluster.<br>The version selected runs on all the nodes in the cluster.<br>Constraints: Only version 1.0 is currently available.<br>Example: `1.0` |
| `AllowVersionUpgrade` | boolean | no |  | If `true`, major version upgrades can be applied during the maintenance window to the Amazon Redshift engine that is running on the cluster.<br>When a new major version of the Amazon Redshift engine is released, you can request that the service automatically apply upgrades during the maintenance window to the Amazon Redshift engine that is running on your cluster.<br>Default: `true` |
| `NumberOfNodes` | integer | no |  | The number of compute nodes in the cluster. This parameter is required when the ClusterType parameter is specified as `multi-node`.<br>For information about determining how many nodes you need, go to [Working with Clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html#how-many-nodes) in the Amazon Redshift Cluster Management Guide.<br>If you don't specify this parameter, you get a single-node cluster. When requesting a multi-node cluster, you must specify the number of nodes that you want in the cluster.<br>Default: `1`<br>Constraints: Value must be at least 1 and no more than 100. |
| `PubliclyAccessible` | boolean | no |  | If `true`, the cluster can be accessed from a public network.<br>Default: false |
| `Encrypted` | boolean | no |  | If `true`, the data in the cluster is encrypted at rest. If you set the value on this parameter to `false`, the request will fail.<br>Default: true |
| `HsmClientCertificateIdentifier` | string | no | length 0..2147483647 | Specifies the name of the HSM client certificate the Amazon Redshift cluster uses to retrieve the data encryption keys stored in an HSM. |
| `HsmConfigurationIdentifier` | string | no | length 0..2147483647 | Specifies the name of the HSM configuration that contains the information the Amazon Redshift cluster can use to retrieve and store keys in an HSM. |
| `ElasticIp` | string | no | length 0..2147483647 | The Elastic IP (EIP) address for the cluster.<br>Constraints: The cluster must be provisioned in EC2-VPC and publicly-accessible through an Internet gateway. Don't specify the Elastic IP address for a publicly accessible cluster with availability zone relocation turned on. For more information about provisioning clusters in EC2-VPC, go to [Supported Platforms to Launch Your Cluster](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html#cluster-platforms) in the Amazon Redshift Cluster Management Guide. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tag instances. |
| `KmsKeyId` | string | no | length 0..2147483647 | The Key Management Service (KMS) key ID of the encryption key that you want to use to encrypt data in the cluster. |
| `EnhancedVpcRouting` | boolean | no |  | An option that specifies whether to create the cluster with enhanced VPC routing enabled. To create a cluster that uses enhanced VPC routing, the cluster must be in a VPC. For more information, see [Enhanced VPC Routing](https://docs.aws.amazon.com/redshift/latest/mgmt/enhanced-vpc-routing.html) in the Amazon Redshift Cluster Management Guide.<br>If this option is `true`, enhanced VPC routing is enabled.<br>Default: false |
| `AdditionalInfo` | string | no | length 0..2147483647 | Reserved. |
| `IamRoles` | list<string> | no |  | A list of Identity and Access Management (IAM) roles that can be used by the cluster to access other Amazon Web Services services. You must supply the IAM roles in their Amazon Resource Name (ARN) format.<br>The maximum number of IAM roles that you can associate is subject to a quota. For more information, go to [Quotas and limits](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-limits.html) in the Amazon Redshift Cluster Management Guide. |
| `MaintenanceTrackName` | string | no | length 0..2147483647 | An optional parameter for the name of the maintenance track for the cluster. If you don't provide a maintenance track name, the cluster is assigned to the `current` track. |
| `SnapshotScheduleIdentifier` | string | no | length 0..2147483647 | A unique identifier for the snapshot schedule. |
| `AvailabilityZoneRelocation` | boolean | no |  | The option to enable relocation for an Amazon Redshift cluster between Availability Zones after the cluster is created. |
| `AquaConfigurationStatus` | [AquaConfigurationStatus](shapes-1.md#aquaconfigurationstatus) | no |  | This parameter is retired. It does not set the AQUA configuration status. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator). |
| `DefaultIamRoleArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) for the IAM role that was set as default for the cluster when the cluster was created. |
| `LoadSampleData` | string | no | length 0..2147483647 | A flag that specifies whether to load sample data once the cluster is created. |
| `ManageMasterPassword` | boolean | no |  | If `true`, Amazon Redshift uses Secrets Manager to manage this cluster's admin credentials. You can't use `MasterUserPassword` if `ManageMasterPassword` is true. If `ManageMasterPassword` is false or not set, Amazon Redshift uses `MasterUserPassword` for the admin user account's password. |
| `MasterPasswordSecretKmsKeyId` | string | no | length 0..2147483647 | The ID of the Key Management Service (KMS) key used to encrypt and store the cluster's admin credentials secret. You can only use this parameter if `ManageMasterPassword` is true. |
| `IpAddressType` | string | no | length 0..2147483647 | The IP address types that the cluster supports. Possible values are `ipv4` and `dualstack`. |
| `MultiAZ` | boolean | no |  | If true, Amazon Redshift will deploy the cluster in two Availability Zones (AZ). |
| `RedshiftIdcApplicationArn` | string | no | length 0..2147483647 | The Amazon resource name (ARN) of the Amazon Redshift IAM Identity Center application. |
| `CatalogName` | string | no | length 1..64; pattern `^[a-z0-9_-]*[a-z]+[a-z0-9_-]*$` | The name of the Glue data catalog that will be associated with the cluster enabled with Amazon Redshift federated permissions.<br>Constraints:<br>- Must contain at least one lowercase letter.<br>- Can only contain lowercase letters (a-z), numbers (0-9), underscores (\_), and hyphens (-).<br>Pattern: `^[a-z0-9_-]*[a-z]+[a-z0-9_-]*$`<br>Example: `my-catalog_01` |
| `ExtraComputeForAutomaticOptimization` | boolean | no |  | If `true`, allocates additional compute resources for running automatic optimization operations.<br>Default: false |
| `IdentityConfiguration` | [IdentityConfiguration](shapes-2.md#identityconfiguration) | no |  | The identity configuration for the cluster. |

Response (`CreateClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterAlreadyExistsFault`](shapes-1.md#clusteralreadyexistsfault), [`ClusterParameterGroupNotFoundFault`](shapes-1.md#clusterparametergroupnotfoundfault), [`ClusterQuotaExceededFault`](shapes-1.md#clusterquotaexceededfault), [`ClusterSecurityGroupNotFoundFault`](shapes-1.md#clustersecuritygroupnotfoundfault), [`ClusterSubnetGroupNotFoundFault`](shapes-1.md#clustersubnetgroupnotfoundfault), [`DependentServiceAccessDeniedFault`](shapes-1.md#dependentserviceaccessdeniedfault), [`DependentServiceRequestThrottlingFault`](shapes-1.md#dependentservicerequestthrottlingfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`HsmClientCertificateNotFoundFault`](shapes-1.md#hsmclientcertificatenotfoundfault), [`HsmConfigurationNotFoundFault`](shapes-1.md#hsmconfigurationnotfoundfault), [`InsufficientClusterCapacityFault`](shapes-1.md#insufficientclustercapacityfault), [`InvalidClusterSubnetGroupStateFault`](shapes-1.md#invalidclustersubnetgroupstatefault), [`InvalidClusterTrackFault`](shapes-1.md#invalidclustertrackfault), [`InvalidElasticIpFault`](shapes-1.md#invalidelasticipfault), [`InvalidRetentionPeriodFault`](shapes-1.md#invalidretentionperiodfault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`Ipv6CidrBlockNotFoundFault`](shapes-1.md#ipv6cidrblocknotfoundfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`NumberOfNodesPerClusterLimitExceededFault`](shapes-1.md#numberofnodesperclusterlimitexceededfault), [`NumberOfNodesQuotaExceededFault`](shapes-1.md#numberofnodesquotaexceededfault), [`RedshiftIdcApplicationNotExistsFault`](shapes-2.md#redshiftidcapplicationnotexistsfault), [`SnapshotScheduleNotFoundFault`](shapes-2.md#snapshotschedulenotfoundfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `CreateClusterParameterGroup`

- Creates an Amazon Redshift parameter group.<br>Creating parameter groups is independent of creating clusters. You can associate a cluster with a parameter group when you create the cluster. You can also associate an existing cluster with a parameter group after the cluster is created by using ModifyCluster.<br>Parameters in the parameter group define specific behavior that applies to the databases you create on the cluster. For more information about parameters and parameter groups, go to [Amazon Redshift Parameter Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=CreateClusterParameterGroup`
- CLI: `aws redshift create-cluster-parameter-group`
- boto3: `create_cluster_parameter_group` (client `redshift`)
- IAM actions: `redshift:CreateClusterParameterGroup`, `redshift:CreateTags`

Request (`CreateClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes | length 0..2147483647 | The name of the cluster parameter group.<br>Constraints:<br>- Must be 1 to 255 alphanumeric characters or hyphens<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>- Must be unique withing your Amazon Web Services account.<br>Note:<br>This value is stored as a lower-case string. |
| `ParameterGroupFamily` | string | yes | length 0..2147483647 | The Amazon Redshift engine version to which the cluster parameter group applies. The cluster engine version determines the set of parameters.<br>To get a list of valid parameter group family names, you can call DescribeClusterParameterGroups. By default, Amazon Redshift returns a list of all the parameter groups that are owned by your Amazon Web Services account, including the default parameter groups for each Amazon Redshift engine version. The parameter group family names associated with the default parameter groups provide you the valid values. For example, a valid family name is "redshift-1.0". |
| `Description` | string | yes | length 0..2147483647 | A description of the parameter group. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tag instances. |

Response (`CreateClusterParameterGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterParameterGroup` | [ClusterParameterGroup](shapes-2.md#clusterparametergroup) |  |  |

Errors: [`ClusterParameterGroupAlreadyExistsFault`](shapes-1.md#clusterparametergroupalreadyexistsfault), [`ClusterParameterGroupQuotaExceededFault`](shapes-1.md#clusterparametergroupquotaexceededfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault)

### `CreateClusterSecurityGroup`

- Creates a new Amazon Redshift security group. You use security groups to control access to non-VPC clusters.<br>For information about managing security groups, go to [Amazon Redshift Cluster Security Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-security-groups.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=CreateClusterSecurityGroup`
- CLI: `aws redshift create-cluster-security-group`
- boto3: `create_cluster_security_group` (client `redshift`)
- IAM actions: `redshift:CreateClusterSecurityGroup`, `redshift:CreateTags`

Request (`CreateClusterSecurityGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSecurityGroupName` | string | yes | length 0..2147483647 | The name for the security group. Amazon Redshift stores the value as a lowercase string.<br>Constraints:<br>- Must contain no more than 255 alphanumeric characters or hyphens.<br>- Must not be "Default".<br>- Must be unique for all security groups that are created by your Amazon Web Services account.<br>Example: `examplesecuritygroup` |
| `Description` | string | yes | length 0..2147483647 | A description for the security group. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tag instances. |

Response (`CreateClusterSecurityGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterSecurityGroup` | [ClusterSecurityGroup](shapes-2.md#clustersecuritygroup) |  |  |

Errors: [`ClusterSecurityGroupAlreadyExistsFault`](shapes-1.md#clustersecuritygroupalreadyexistsfault), [`ClusterSecurityGroupQuotaExceededFault`](shapes-1.md#clustersecuritygroupquotaexceededfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault)

### `CreateClusterSnapshot`

- Creates a manual snapshot of the specified cluster. The cluster must be in the `available` state.<br>For more information about working with snapshots, go to [Amazon Redshift Snapshots](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=CreateClusterSnapshot`
- CLI: `aws redshift create-cluster-snapshot`
- boto3: `create_cluster_snapshot` (client `redshift`)
- IAM actions: `redshift:CreateClusterSnapshot`, `redshift:CreateTags`

Request (`CreateClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotIdentifier` | string | yes | length 0..2147483647 | A unique identifier for the snapshot that you are requesting. This identifier must be unique for all snapshots within the Amazon Web Services account.<br>Constraints:<br>- Cannot be null, empty, or blank<br>- Must contain from 1 to 255 alphanumeric characters or hyphens<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens<br>Example: `my-snapshot-id` |
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The cluster identifier for which you want a snapshot. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The number of days that a manual snapshot is retained. If the value is -1, the manual snapshot is retained indefinitely.<br>The value must be either -1 or an integer between 1 and 3,653.<br>The default value is -1. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tag instances. |

Response (`CreateClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-2.md#snapshot) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`ClusterSnapshotAlreadyExistsFault`](shapes-1.md#clustersnapshotalreadyexistsfault), [`ClusterSnapshotQuotaExceededFault`](shapes-1.md#clustersnapshotquotaexceededfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidRetentionPeriodFault`](shapes-1.md#invalidretentionperiodfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault)

### `CreateClusterSubnetGroup`

- Creates a new Amazon Redshift subnet group. You must provide a list of one or more subnets in your existing Amazon Virtual Private Cloud (Amazon VPC) when creating Amazon Redshift subnet group.<br>For information about subnet groups, go to [Amazon Redshift Cluster Subnet Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-cluster-subnet-groups.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=CreateClusterSubnetGroup`
- CLI: `aws redshift create-cluster-subnet-group`
- boto3: `create_cluster_subnet_group` (client `redshift`)
- IAM actions: `redshift:CreateClusterSubnetGroup`, `redshift:CreateTags`

Request (`CreateClusterSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSubnetGroupName` | string | yes | length 0..2147483647 | The name for the subnet group. Amazon Redshift stores the value as a lowercase string.<br>Constraints:<br>- Must contain no more than 255 alphanumeric characters or hyphens.<br>- Must not be "Default".<br>- Must be unique for all subnet groups that are created by your Amazon Web Services account.<br>Example: `examplesubnetgroup` |
| `Description` | string | yes | length 0..2147483647 | A description for the subnet group. |
| `SubnetIds` | list<string> | yes |  | An array of VPC subnet IDs. A maximum of 20 subnets can be modified in a single request. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tag instances. |

Response (`CreateClusterSubnetGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterSubnetGroup` | [ClusterSubnetGroup](shapes-2.md#clustersubnetgroup) |  |  |

Errors: [`ClusterSubnetGroupAlreadyExistsFault`](shapes-1.md#clustersubnetgroupalreadyexistsfault), [`ClusterSubnetGroupQuotaExceededFault`](shapes-1.md#clustersubnetgroupquotaexceededfault), [`ClusterSubnetQuotaExceededFault`](shapes-1.md#clustersubnetquotaexceededfault), [`DependentServiceRequestThrottlingFault`](shapes-1.md#dependentservicerequestthrottlingfault), [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation)

### `CreateCustomDomainAssociation`

- Used to create a custom domain name for a cluster. Properties include the custom domain name, the cluster the custom domain is associated with, and the certificate Amazon Resource Name (ARN).
- HTTP: `POST /` with `Action=CreateCustomDomainAssociation`
- CLI: `aws redshift create-custom-domain-association`
- boto3: `create_custom_domain_association` (client `redshift`)
- IAM actions: `redshift:CreateCustomDomainAssociation`

Request (`CreateCustomDomainAssociationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomDomainName` | string | yes | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name for a custom domain association. |
| `CustomDomainCertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The certificate Amazon Resource Name (ARN) for the custom domain name association. |
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The cluster identifier that the custom domain is associated with. |

Response (`CreateCustomDomainAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CustomDomainName` | string | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name for the association result. |
| `CustomDomainCertificateArn` | string | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) for the certificate associated with the custom domain name. |
| `ClusterIdentifier` | string | length 0..2147483647 | The identifier of the cluster that the custom domain is associated with. |
| `CustomDomainCertExpiryTime` | string | length 0..2147483647 | The expiration time for the certificate for the custom domain. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`CustomCnameAssociationFault`](shapes-1.md#customcnameassociationfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `CreateEndpointAccess`

- Creates a Redshift-managed VPC endpoint.
- HTTP: `POST /` with `Action=CreateEndpointAccess`
- CLI: `aws redshift create-endpoint-access`
- boto3: `create_endpoint_access` (client `redshift`)
- IAM actions: `redshift:CreateEndpointAccess`

Request (`CreateEndpointAccessMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The cluster identifier of the cluster to access. |
| `ResourceOwner` | string | no | length 0..2147483647 | The Amazon Web Services account ID of the owner of the cluster. This is only required if the cluster is in another Amazon Web Services account. |
| `EndpointName` | string | yes | length 0..2147483647 | The Redshift-managed VPC endpoint name.<br>An endpoint name must contain 1-30 characters. Valid characters are A-Z, a-z, 0-9, and hyphen(-). The first character must be a letter. The name can't contain two consecutive hyphens or end with a hyphen. |
| `SubnetGroupName` | string | yes | length 0..2147483647 | The subnet group from which Amazon Redshift chooses the subnet to deploy the endpoint. |
| `VpcSecurityGroupIds` | list<string> | no |  | The security group that defines the ports, protocols, and sources for inbound traffic that you are authorizing into your endpoint. |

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

Errors: [`AccessToClusterDeniedFault`](shapes-1.md#accesstoclusterdeniedfault), [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`ClusterSubnetGroupNotFoundFault`](shapes-1.md#clustersubnetgroupnotfoundfault), [`EndpointAlreadyExistsFault`](shapes-1.md#endpointalreadyexistsfault), [`EndpointsPerAuthorizationLimitExceededFault`](shapes-1.md#endpointsperauthorizationlimitexceededfault), [`EndpointsPerClusterLimitExceededFault`](shapes-1.md#endpointsperclusterlimitexceededfault), [`InvalidClusterSecurityGroupStateFault`](shapes-1.md#invalidclustersecuritygroupstatefault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `CreateEventSubscription`

- Creates an Amazon Redshift event notification subscription. This action requires an ARN (Amazon Resource Name) of an Amazon SNS topic created by either the Amazon Redshift console, the Amazon SNS console, or the Amazon SNS API. To obtain an ARN with Amazon SNS, you must create a topic in Amazon SNS and subscribe to the topic. The ARN is displayed in the SNS console.<br>You can specify the source type, and lists of Amazon Redshift source IDs, event categories, and event severities. Notifications will be sent for all events you want that match those criteria. For example, you can specify source type = cluster, source ID = my-cluster-1 and mycluster2, event categories = Availability, Backup, and severity = ERROR. The subscription will only send notifications for those ERROR events in the Availability and Backup categories for the specified clusters.<br>If you specify both the source type and source IDs, such as source type = cluster and source identifier = my-cluster-1, notifications will be sent for all the cluster events for my-cluster-1. If you specify a source type but do not specify a source identifier, you will receive notice of the events for the objects of that type in your Amazon Web Services account. If you do not specify either the SourceType nor the SourceIdentifier, you will be notified of events generated from all Amazon Redshift sources belonging to your Amazon Web Services account. You must specify a source type if you specify a source ID.
- HTTP: `POST /` with `Action=CreateEventSubscription`
- CLI: `aws redshift create-event-subscription`
- boto3: `create_event_subscription` (client `redshift`)
- IAM actions: `redshift:CreateEventSubscription`, `redshift:CreateTags`

Request (`CreateEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes | length 0..2147483647 | The name of the event subscription to be created.<br>Constraints:<br>- Cannot be null, empty, or blank.<br>- Must contain from 1 to 255 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens. |
| `SnsTopicArn` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) of the Amazon SNS topic used to transmit the event notifications. The ARN is created by Amazon SNS when you create a topic and subscribe to it. |
| `SourceType` | string | no | length 0..2147483647 | The type of source that will be generating the events. For example, if you want to be notified of events generated by a cluster, you would set this parameter to cluster. If this value is not specified, events are returned for all Amazon Redshift objects in your Amazon Web Services account. You must specify a source type in order to specify source IDs.<br>Valid values: cluster, cluster-parameter-group, cluster-security-group, cluster-snapshot, and scheduled-action. |
| `SourceIds` | list<string> | no |  | A list of one or more identifiers of Amazon Redshift source objects. All of the objects must be of the same type as was specified in the source type parameter. The event subscription will return only events generated by the specified objects. If not specified, then events are returned for all objects within the source type specified.<br>Example: my-cluster-1, my-cluster-2<br>Example: my-snapshot-20131010 |
| `EventCategories` | list<string> | no |  | Specifies the Amazon Redshift event categories to be published by the event notification subscription.<br>Values: configuration, management, monitoring, security, pending |
| `Severity` | string | no | length 0..2147483647 | Specifies the Amazon Redshift event severity to be published by the event notification subscription.<br>Values: ERROR, INFO |
| `Enabled` | boolean | no |  | A boolean value; set to `true` to activate the subscription, and set to `false` to create the subscription but not activate it. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tag instances. |

Response (`CreateEventSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventSubscription` | [EventSubscription](shapes-2.md#eventsubscription) |  |  |

Errors: [`EventSubscriptionQuotaExceededFault`](shapes-1.md#eventsubscriptionquotaexceededfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`SNSInvalidTopicFault`](shapes-2.md#snsinvalidtopicfault), [`SNSNoAuthorizationFault`](shapes-2.md#snsnoauthorizationfault), [`SNSTopicArnNotFoundFault`](shapes-2.md#snstopicarnnotfoundfault), [`SourceNotFoundFault`](shapes-2.md#sourcenotfoundfault), [`SubscriptionAlreadyExistFault`](shapes-2.md#subscriptionalreadyexistfault), [`SubscriptionCategoryNotFoundFault`](shapes-2.md#subscriptioncategorynotfoundfault), [`SubscriptionEventIdNotFoundFault`](shapes-2.md#subscriptioneventidnotfoundfault), [`SubscriptionSeverityNotFoundFault`](shapes-2.md#subscriptionseveritynotfoundfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault)

### `CreateHsmClientCertificate`

- Creates an HSM client certificate that an Amazon Redshift cluster will use to connect to the client's HSM in order to store and retrieve the keys used to encrypt the cluster databases.<br>The command returns a public key, which you must store in the HSM. In addition to creating the HSM certificate, you must create an Amazon Redshift HSM configuration that provides a cluster the information needed to store and use encryption keys in the HSM. For more information, go to [Hardware Security Modules](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-db-encryption.html#working-with-HSM) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=CreateHsmClientCertificate`
- CLI: `aws redshift create-hsm-client-certificate`
- boto3: `create_hsm_client_certificate` (client `redshift`)
- IAM actions: `redshift:CreateHsmClientCertificate`, `redshift:CreateTags`

Request (`CreateHsmClientCertificateMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmClientCertificateIdentifier` | string | yes | length 0..2147483647 | The identifier to be assigned to the new HSM client certificate that the cluster will use to connect to the HSM to use the database encryption keys. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tag instances. |

Response (`CreateHsmClientCertificateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HsmClientCertificate` | [HsmClientCertificate](shapes-2.md#hsmclientcertificate) |  |  |

Errors: [`HsmClientCertificateAlreadyExistsFault`](shapes-1.md#hsmclientcertificatealreadyexistsfault), [`HsmClientCertificateQuotaExceededFault`](shapes-1.md#hsmclientcertificatequotaexceededfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault)

### `CreateHsmConfiguration`

- Creates an HSM configuration that contains the information required by an Amazon Redshift cluster to store and use database encryption keys in a Hardware Security Module (HSM). After creating the HSM configuration, you can specify it as a parameter when creating a cluster. The cluster will then store its encryption keys in the HSM.<br>In addition to creating an HSM configuration, you must also create an HSM client certificate. For more information, go to [Hardware Security Modules](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-HSM.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=CreateHsmConfiguration`
- CLI: `aws redshift create-hsm-configuration`
- boto3: `create_hsm_configuration` (client `redshift`)
- IAM actions: `redshift:CreateHsmConfiguration`, `redshift:CreateTags`

Request (`CreateHsmConfigurationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmConfigurationIdentifier` | string | yes | length 0..2147483647 | The identifier to be assigned to the new Amazon Redshift HSM configuration. |
| `Description` | string | yes | length 0..2147483647 | A text description of the HSM configuration to be created. |
| `HsmIpAddress` | string | yes | length 0..2147483647 | The IP address that the Amazon Redshift cluster must use to access the HSM. |
| `HsmPartitionName` | string | yes | length 0..2147483647 | The name of the partition in the HSM where the Amazon Redshift clusters will store their database encryption keys. |
| `HsmPartitionPassword` | string | yes | length 0..2147483647 | The password required to access the HSM partition. |
| `HsmServerPublicCertificate` | string | yes | length 0..2147483647 | The HSMs public certificate file. When using Cloud HSM, the file name is server.pem. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tag instances. |

Response (`CreateHsmConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HsmConfiguration` | [HsmConfiguration](shapes-2.md#hsmconfiguration) |  |  |

Errors: [`HsmConfigurationAlreadyExistsFault`](shapes-1.md#hsmconfigurationalreadyexistsfault), [`HsmConfigurationQuotaExceededFault`](shapes-1.md#hsmconfigurationquotaexceededfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault)

### `CreateIntegration`

- Creates a zero-ETL integration or S3 event integration with Amazon Redshift.
- HTTP: `POST /` with `Action=CreateIntegration`
- CLI: `aws redshift create-integration`
- boto3: `create_integration` (client `redshift`)
- IAM actions: `redshift:CreateIntegration`, `redshift:CreateTags`

Request (`CreateIntegrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes | length 1..255; pattern `^arn:aws[a-z\-]*:(s3\|dynamodb):.*:.*:[a-zA-Z0-9._\-\/]+$` | The Amazon Resource Name (ARN) of the database to use as the source for replication. |
| `TargetArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:redshift(-serverless)?:[a-z0-9\-]+:[0-9]{12}:(namespace\/\|namespace:)[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the Amazon Redshift data warehouse to use as the target for replication. |
| `IntegrationName` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The name of the integration. |
| `KMSKeyId` | string | no | length 0..2147483647 | An Key Management Service (KMS) key identifier for the key to use to encrypt the integration. If you don't specify an encryption key, the default Amazon Web Services owned key is used. |
| `TagList` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags. |
| `AdditionalEncryptionContext` | map<string, string> | no |  | An optional set of non-secret key–value pairs that contains additional contextual information about the data. For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the Amazon Web Services Key Management Service Developer Guide.<br>You can only include this parameter if you specify the `KMSKeyId` parameter. |
| `Description` | string | no | length 0..1000; pattern `^.*$` | A description of the integration. |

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

Errors: [`IntegrationAlreadyExistsFault`](shapes-1.md#integrationalreadyexistsfault), [`IntegrationConflictOperationFault`](shapes-1.md#integrationconflictoperationfault), [`IntegrationQuotaExceededFault`](shapes-1.md#integrationquotaexceededfault), [`IntegrationSourceNotFoundFault`](shapes-1.md#integrationsourcenotfoundfault), [`IntegrationTargetNotFoundFault`](shapes-1.md#integrationtargetnotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `CreateQev2IdcApplication`

- Creates an Amazon Redshift Query Editor (QEV2) IAM Identity Center application.
- HTTP: `POST /` with `Action=CreateQev2IdcApplication`
- CLI: `aws redshift create-qev2-idc-application`
- boto3: `create_qev2_idc_application` (client `redshift`)
- IAM actions: `redshift:CreateQev2IdcApplication`, `redshift:CreateTags`

Request (`CreateQev2IdcApplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdcInstanceArn` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) of the IAM Identity Center instance used to create the Amazon Redshift Query Editor (QEV2) managed application. |
| `Qev2IdcApplicationName` | string | yes | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the Amazon Redshift Query Editor (QEV2) application in IAM Identity Center. |
| `IdcDisplayName` | string | yes | length 1..127; pattern `^[\w+=,.@-]+$` | The display name for the Amazon Redshift Query Editor (QEV2) IAM Identity Center application. It appears in the console. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to associate with the application. Tags are key-value pairs that you can use to organize and identify your resources. |

Response (`CreateQev2IdcApplicationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Qev2IdcApplication` | [Qev2IdcApplication](shapes-2.md#qev2idcapplication) |  |  |

Errors: [`DependentServiceAccessDeniedFault`](shapes-1.md#dependentserviceaccessdeniedfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`Qev2IdcApplicationAlreadyExistsFault`](shapes-2.md#qev2idcapplicationalreadyexistsfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `CreateRedshiftIdcApplication`

- Creates an Amazon Redshift application for use with IAM Identity Center.
- HTTP: `POST /` with `Action=CreateRedshiftIdcApplication`
- CLI: `aws redshift create-redshift-idc-application`
- boto3: `create_redshift_idc_application` (client `redshift`)
- IAM actions: `redshift:CreateRedshiftIdcApplication`, `redshift:CreateTags`

Request (`CreateRedshiftIdcApplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdcInstanceArn` | string | yes | length 0..2147483647 | The Amazon resource name (ARN) of the IAM Identity Center instance where Amazon Redshift creates a new managed application. |
| `RedshiftIdcApplicationName` | string | yes | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the Redshift application in IAM Identity Center. |
| `IdentityNamespace` | string | no | length 1..127; pattern `^[a-zA-Z0-9_+.#@$-]+$` | The namespace for the Amazon Redshift IAM Identity Center application instance. It determines which managed application verifies the connection token. |
| `IdcDisplayName` | string | yes | length 1..127; pattern `^[\w+=,.@-]+$` | The display name for the Amazon Redshift IAM Identity Center application instance. It appears in the console. |
| `IamRoleArn` | string | yes | length 0..2147483647 | The IAM role ARN for the Amazon Redshift IAM Identity Center application instance. It has the required permissions to be assumed and invoke the IDC Identity Center API. |
| `AuthorizedTokenIssuerList` | list<[AuthorizedTokenIssuer](shapes-1.md#authorizedtokenissuer)> | no |  | The token issuer list for the Amazon Redshift IAM Identity Center application instance. |
| `ServiceIntegrations` | list<[ServiceIntegrationsUnion](shapes-2.md#serviceintegrationsunion)> | no |  | A collection of service integrations for the Redshift IAM Identity Center application. |
| `ApplicationType` | [ApplicationType](shapes-1.md#applicationtype) | no |  | The type of application being created. Valid values are `None` or `Lakehouse`. Use `Lakehouse` to enable Amazon Redshift federated permissions on cluster. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags. |
| `SsoTagKeys` | list<string> | no |  | A list of tags keys that Redshift Identity Center applications copy to IAM Identity Center. For each input key, the tag corresponding to the key-value pair is propagated. |

Response (`CreateRedshiftIdcApplicationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RedshiftIdcApplication` | [RedshiftIdcApplication](shapes-2.md#redshiftidcapplication) |  |  |

Errors: [`DependentServiceAccessDeniedFault`](shapes-1.md#dependentserviceaccessdeniedfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`RedshiftIdcApplicationAlreadyExistsFault`](shapes-2.md#redshiftidcapplicationalreadyexistsfault), [`RedshiftIdcApplicationQuotaExceededFault`](shapes-2.md#redshiftidcapplicationquotaexceededfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `CreateScheduledAction`

- Creates a scheduled action. A scheduled action contains a schedule and an Amazon Redshift API action. For example, you can create a schedule of when to run the `ResizeCluster` API operation.
- HTTP: `POST /` with `Action=CreateScheduledAction`
- CLI: `aws redshift create-scheduled-action`
- boto3: `create_scheduled_action` (client `redshift`)
- IAM actions: `redshift:CreateScheduledAction`, `redshift:PauseCluster`, `redshift:ResizeCluster`, `redshift:ResumeCluster`, `iam:PassRole`

Request (`CreateScheduledActionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledActionName` | string | yes | length 0..2147483647 | The name of the scheduled action. The name must be unique within an account. For more information about this parameter, see ScheduledAction. |
| `TargetAction` | [ScheduledActionType](shapes-2.md#scheduledactiontype) | yes |  | A JSON format string of the Amazon Redshift API operation with input parameters. For more information about this parameter, see ScheduledAction. |
| `Schedule` | string | yes | length 0..2147483647 | The schedule in `at( )` or `cron( )` format. For more information about this parameter, see ScheduledAction. |
| `IamRole` | string | yes | length 0..2147483647 | The IAM role to assume to run the target action. For more information about this parameter, see ScheduledAction. |
| `ScheduledActionDescription` | string | no | length 0..2147483647 | The description of the scheduled action. |
| `StartTime` | timestamp | no |  | The start time in UTC of the scheduled action. Before this time, the scheduled action does not trigger. For more information about this parameter, see ScheduledAction. |
| `EndTime` | timestamp | no |  | The end time in UTC of the scheduled action. After this time, the scheduled action does not trigger. For more information about this parameter, see ScheduledAction. |
| `Enable` | boolean | no |  | If true, the schedule is enabled. If false, the scheduled action does not trigger. For more information about `state` of the scheduled action, see ScheduledAction. |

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

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidScheduledActionFault`](shapes-1.md#invalidscheduledactionfault), [`InvalidScheduleFault`](shapes-1.md#invalidschedulefault), [`ScheduledActionAlreadyExistsFault`](shapes-2.md#scheduledactionalreadyexistsfault), [`ScheduledActionQuotaExceededFault`](shapes-2.md#scheduledactionquotaexceededfault), [`ScheduledActionTypeUnsupportedFault`](shapes-2.md#scheduledactiontypeunsupportedfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `CreateSnapshotCopyGrant`

- Creates a snapshot copy grant that permits Amazon Redshift to use an encrypted symmetric key from Key Management Service (KMS) to encrypt copied snapshots in a destination region.<br>For more information about managing snapshot copy grants, go to [Amazon Redshift Database Encryption](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-db-encryption.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=CreateSnapshotCopyGrant`
- CLI: `aws redshift create-snapshot-copy-grant`
- boto3: `create_snapshot_copy_grant` (client `redshift`)
- IAM actions: `redshift:CreateSnapshotCopyGrant`, `redshift:CreateTags`

Request (`CreateSnapshotCopyGrantMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotCopyGrantName` | string | yes | length 0..2147483647 | The name of the snapshot copy grant. This name must be unique in the region for the Amazon Web Services account.<br>Constraints:<br>- Must contain from 1 to 63 alphanumeric characters or hyphens.<br>- Alphabetic characters must be lowercase.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens.<br>- Must be unique for all clusters within an Amazon Web Services account. |
| `KmsKeyId` | string | no | length 0..2147483647 | The unique identifier of the encrypted symmetric key to which to grant Amazon Redshift permission. If no key is specified, the default key is used. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tag instances. |

Response (`CreateSnapshotCopyGrantResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotCopyGrant` | [SnapshotCopyGrant](shapes-2.md#snapshotcopygrant) |  |  |

Errors: [`DependentServiceRequestThrottlingFault`](shapes-1.md#dependentservicerequestthrottlingfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`SnapshotCopyGrantAlreadyExistsFault`](shapes-2.md#snapshotcopygrantalreadyexistsfault), [`SnapshotCopyGrantQuotaExceededFault`](shapes-2.md#snapshotcopygrantquotaexceededfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault)

### `CreateSnapshotSchedule`

- Create a snapshot schedule that can be associated to a cluster and which overrides the default system backup schedule.
- HTTP: `POST /` with `Action=CreateSnapshotSchedule`
- CLI: `aws redshift create-snapshot-schedule`
- boto3: `create_snapshot_schedule` (client `redshift`)
- IAM actions: `redshift:CreateSnapshotSchedule`, `redshift:CreateTags`

Request (`CreateSnapshotScheduleMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleDefinitions` | list<string> | no |  | The definition of the snapshot schedule. The definition is made up of schedule expressions, for example "cron(30 12 \*)" or "rate(12 hours)". |
| `ScheduleIdentifier` | string | no | length 0..2147483647 | A unique identifier for a snapshot schedule. Only alphanumeric characters are allowed for the identifier. |
| `ScheduleDescription` | string | no | length 0..2147483647 | The description of the snapshot schedule. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | An optional set of tags you can use to search for the schedule. |
| `DryRun` | boolean | no |  |  |
| `NextInvocations` | integer | no |  |  |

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

Errors: [`InvalidScheduleFault`](shapes-1.md#invalidschedulefault), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`ScheduleDefinitionTypeUnsupportedFault`](shapes-2.md#scheduledefinitiontypeunsupportedfault), [`SnapshotScheduleAlreadyExistsFault`](shapes-2.md#snapshotschedulealreadyexistsfault), [`SnapshotScheduleQuotaExceededFault`](shapes-2.md#snapshotschedulequotaexceededfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault)

### `CreateTags`

- Adds tags to a cluster.<br>A resource can have up to 50 tags. If you try to create more than 50 tags for a resource, you will receive an error and the attempt will fail.<br>If you specify a key that already exists for the resource, the value for that key will be updated with the new value.
- HTTP: `POST /` with `Action=CreateTags`
- CLI: `aws redshift create-tags`
- boto3: `create_tags` (client `redshift`)
- IAM actions: `redshift:CreateTags`, `redshift:DeleteTags`

Request (`CreateTagsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) to which you want to add the tag or tags. For example, `arn:aws:redshift:us-east-2:123456789:cluster:t1`. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes |  | One or more name/value pairs to add as tags to the specified resource. Each tag name is passed in with the parameter `Key` and the corresponding value is passed in with the parameter `Value`. The `Key` and `Value` parameters are separated by a comma (,). Separate multiple tags with a space. For example, `--tags "Key"="owner","Value"="admin" "Key"="environment","Value"="test" "Key"="version","Value"="1.0"`. |

Response: none

Errors: [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault)

### `CreateUsageLimit`

- Creates a usage limit for a specified Amazon Redshift feature on a cluster. The usage limit is identified by the returned usage limit identifier.
- HTTP: `POST /` with `Action=CreateUsageLimit`
- CLI: `aws redshift create-usage-limit`
- boto3: `create_usage_limit` (client `redshift`)
- IAM actions: `redshift:CreateTags`, `redshift:CreateUsageLimit`

Request (`CreateUsageLimitMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster that you want to limit usage. |
| `FeatureType` | [UsageLimitFeatureType](shapes-2.md#usagelimitfeaturetype) | yes |  | The Amazon Redshift feature that you want to limit. |
| `LimitType` | [UsageLimitLimitType](shapes-3.md#usagelimitlimittype) | yes |  | The type of limit. Depending on the feature type, this can be based on a time duration or data size. If `FeatureType` is `spectrum`, then `LimitType` must be `data-scanned`. If `FeatureType` is `concurrency-scaling`, then `LimitType` must be `time`. If `FeatureType` is `cross-region-datasharing`, then `LimitType` must be `data-scanned`. If `FeatureType` is `extra-compute-for-automatic-optimization`, then `LimitType` must be `time`. |
| `Amount` | long | yes |  | The limit amount. If time-based, this amount is in minutes. If data-based, this amount is in terabytes (TB). The value must be a positive number. |
| `Period` | [UsageLimitPeriod](shapes-3.md#usagelimitperiod) | no |  | The time period that the amount applies to. A `weekly` period begins on Sunday. The default is `monthly`. |
| `BreachAction` | [UsageLimitBreachAction](shapes-2.md#usagelimitbreachaction) | no |  | The action that Amazon Redshift takes when the limit is reached. The default is log. For more information about this parameter, see UsageLimit. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tag instances. |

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

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidUsageLimitFault`](shapes-1.md#invalidusagelimitfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`TagLimitExceededFault`](shapes-2.md#taglimitexceededfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault), [`UsageLimitAlreadyExistsFault`](shapes-2.md#usagelimitalreadyexistsfault)

### `DeauthorizeDataShare`

- From a datashare producer account, removes authorization from the specified datashare.
- HTTP: `POST /` with `Action=DeauthorizeDataShare`
- CLI: `aws redshift deauthorize-data-share`
- boto3: `deauthorize_data_share` (client `redshift`)
- IAM actions: `redshift:DeauthorizeDataShare`

Request (`DeauthorizeDataShareMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataShareArn` | string | yes | length 0..2147483647 | The namespace Amazon Resource Name (ARN) of the datashare to remove authorization from. |
| `ConsumerIdentifier` | string | yes | length 0..2147483647 | The identifier of the data consumer that is to have authorization removed from the datashare. This identifier is an Amazon Web Services account ID or a keyword, such as ADX. |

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

### `DeleteAuthenticationProfile`

- Deletes an authentication profile.
- HTTP: `POST /` with `Action=DeleteAuthenticationProfile`
- CLI: `aws redshift delete-authentication-profile`
- boto3: `delete_authentication_profile` (client `redshift`)
- IAM actions: `redshift:DeleteAuthenticationProfile`

Request (`DeleteAuthenticationProfileMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationProfileName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | The name of the authentication profile to delete. |

Response (`DeleteAuthenticationProfileResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthenticationProfileName` | string | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | The name of the authentication profile that was deleted. |

Errors: [`AuthenticationProfileNotFoundFault`](shapes-1.md#authenticationprofilenotfoundfault), [`InvalidAuthenticationProfileRequestFault`](shapes-1.md#invalidauthenticationprofilerequestfault)

### `DeleteCluster`

- Deletes a previously provisioned cluster without its final snapshot being created. A successful response from the web service indicates that the request was received correctly. Use DescribeClusters to monitor the status of the deletion. The delete operation cannot be canceled or reverted once submitted. For more information about managing clusters, go to [Amazon Redshift Clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html) in the Amazon Redshift Cluster Management Guide.<br>If you want to shut down the cluster and retain it for future use, set SkipFinalClusterSnapshot to `false` and specify a name for FinalClusterSnapshotIdentifier. You can later restore this snapshot to resume using the cluster. If a final cluster snapshot is requested, the status of the cluster will be "final-snapshot" while the snapshot is being taken, then it's "deleting" once Amazon Redshift begins deleting the cluster.<br>For more information about managing clusters, go to [Amazon Redshift Clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=DeleteCluster`
- CLI: `aws redshift delete-cluster`
- boto3: `delete_cluster` (client `redshift`)
- IAM actions: `redshift:CreateClusterSnapshot`, `redshift:DeleteCluster`

Request (`DeleteClusterMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster to be deleted.<br>Constraints:<br>- Must contain lowercase characters.<br>- Must contain from 1 to 63 alphanumeric characters or hyphens.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens. |
| `SkipFinalClusterSnapshot` | boolean | no |  | Determines whether a final snapshot of the cluster is created before Amazon Redshift deletes the cluster. If `true`, a final cluster snapshot is not created. If `false`, a final cluster snapshot is created before the cluster is deleted.<br>Note:<br>The FinalClusterSnapshotIdentifier parameter must be specified if SkipFinalClusterSnapshot is `false`.<br>Default: `false` |
| `FinalClusterSnapshotIdentifier` | string | no | length 0..2147483647 | The identifier of the final snapshot that is to be created immediately before deleting the cluster. If this parameter is provided, SkipFinalClusterSnapshot must be `false`.<br>Constraints:<br>- Must be 1 to 255 alphanumeric characters.<br>- First character must be a letter.<br>- Cannot end with a hyphen or contain two consecutive hyphens. |
| `FinalClusterSnapshotRetentionPeriod` | integer | no |  | The number of days that a manual snapshot is retained. If the value is -1, the manual snapshot is retained indefinitely.<br>The value must be either -1 or an integer between 1 and 3,653.<br>The default value is -1. |

Response (`DeleteClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`ClusterSnapshotAlreadyExistsFault`](shapes-1.md#clustersnapshotalreadyexistsfault), [`ClusterSnapshotQuotaExceededFault`](shapes-1.md#clustersnapshotquotaexceededfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidRetentionPeriodFault`](shapes-1.md#invalidretentionperiodfault)

### `DeleteClusterParameterGroup`

- Deletes a specified Amazon Redshift parameter group.<br>Note:<br>You cannot delete a parameter group if it is associated with a cluster.
- HTTP: `POST /` with `Action=DeleteClusterParameterGroup`
- CLI: `aws redshift delete-cluster-parameter-group`
- boto3: `delete_cluster_parameter_group` (client `redshift`)
- IAM actions: `redshift:DeleteClusterParameterGroup`

Request (`DeleteClusterParameterGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes | length 0..2147483647 | The name of the parameter group to be deleted.<br>Constraints:<br>- Must be the name of an existing cluster parameter group.<br>- Cannot delete a default cluster parameter group. |

Response: none

Errors: [`ClusterParameterGroupNotFoundFault`](shapes-1.md#clusterparametergroupnotfoundfault), [`InvalidClusterParameterGroupStateFault`](shapes-1.md#invalidclusterparametergroupstatefault)

### `DeleteClusterSecurityGroup`

- Deletes an Amazon Redshift security group.<br>Note:<br>You cannot delete a security group that is associated with any clusters. You cannot delete the default security group.<br>For information about managing security groups, go to [Amazon Redshift Cluster Security Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-security-groups.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=DeleteClusterSecurityGroup`
- CLI: `aws redshift delete-cluster-security-group`
- boto3: `delete_cluster_security_group` (client `redshift`)
- IAM actions: `redshift:DeleteClusterSecurityGroup`

Request (`DeleteClusterSecurityGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSecurityGroupName` | string | yes | length 0..2147483647 | The name of the cluster security group to be deleted. |

Response: none

Errors: [`ClusterSecurityGroupNotFoundFault`](shapes-1.md#clustersecuritygroupnotfoundfault), [`InvalidClusterSecurityGroupStateFault`](shapes-1.md#invalidclustersecuritygroupstatefault)

### `DeleteClusterSnapshot`

- Deletes the specified manual snapshot. The snapshot must be in the `available` state, with no other users authorized to access the snapshot.<br>Unlike automated snapshots, manual snapshots are retained even after you delete your cluster. Amazon Redshift does not delete your manual snapshots. You must delete manual snapshot explicitly to avoid getting charged. If other accounts are authorized to access the snapshot, you must revoke all of the authorizations before you can delete the snapshot.
- HTTP: `POST /` with `Action=DeleteClusterSnapshot`
- CLI: `aws redshift delete-cluster-snapshot`
- boto3: `delete_cluster_snapshot` (client `redshift`)
- IAM actions: `redshift:DeleteClusterSnapshot`

Request (`DeleteClusterSnapshotMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotIdentifier` | string | yes | length 0..2147483647 | The unique identifier of the manual snapshot to be deleted.<br>Constraints: Must be the name of an existing snapshot that is in the `available`, `failed`, or `cancelled` state. |
| `SnapshotClusterIdentifier` | string | no | length 0..2147483647 | The unique identifier of the cluster the snapshot was created from. This parameter is required if your IAM user has a policy containing a snapshot resource element that specifies anything other than \* for the cluster name.<br>Constraints: Must be the name of valid cluster. |

Response (`DeleteClusterSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-2.md#snapshot) |  |  |

Errors: [`ClusterSnapshotNotFoundFault`](shapes-1.md#clustersnapshotnotfoundfault), [`InvalidClusterSnapshotStateFault`](shapes-1.md#invalidclustersnapshotstatefault)

### `DeleteClusterSubnetGroup`

- Deletes the specified cluster subnet group.
- HTTP: `POST /` with `Action=DeleteClusterSubnetGroup`
- CLI: `aws redshift delete-cluster-subnet-group`
- boto3: `delete_cluster_subnet_group` (client `redshift`)
- IAM actions: `redshift:DeleteClusterSubnetGroup`

Request (`DeleteClusterSubnetGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSubnetGroupName` | string | yes | length 0..2147483647 | The name of the cluster subnet group name to be deleted. |

Response: none

Errors: [`ClusterSubnetGroupNotFoundFault`](shapes-1.md#clustersubnetgroupnotfoundfault), [`InvalidClusterSubnetGroupStateFault`](shapes-1.md#invalidclustersubnetgroupstatefault), [`InvalidClusterSubnetStateFault`](shapes-1.md#invalidclustersubnetstatefault)

### `DeleteCustomDomainAssociation`

- Contains information about deleting a custom domain association for a cluster.
- HTTP: `POST /` with `Action=DeleteCustomDomainAssociation`
- CLI: `aws redshift delete-custom-domain-association`
- boto3: `delete_custom_domain_association` (client `redshift`)
- IAM actions: `redshift:DeleteCustomDomainAssociation`

Request (`DeleteCustomDomainAssociationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster to delete a custom domain association for. |
| `CustomDomainName` | string | yes | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name for the custom domain association. |

Response: none

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`CustomCnameAssociationFault`](shapes-1.md#customcnameassociationfault), [`CustomDomainAssociationNotFoundFault`](shapes-1.md#customdomainassociationnotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DeleteEndpointAccess`

- Deletes a Redshift-managed VPC endpoint.
- HTTP: `POST /` with `Action=DeleteEndpointAccess`
- CLI: `aws redshift delete-endpoint-access`
- boto3: `delete_endpoint_access` (client `redshift`)
- IAM actions: `redshift:DeleteEndpointAccess`

Request (`DeleteEndpointAccessMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..2147483647 | The Redshift-managed VPC endpoint to delete. |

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

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`EndpointNotFoundFault`](shapes-1.md#endpointnotfoundfault), [`InvalidClusterSecurityGroupStateFault`](shapes-1.md#invalidclustersecuritygroupstatefault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidEndpointStateFault`](shapes-1.md#invalidendpointstatefault)

### `DeleteEventSubscription`

- Deletes an Amazon Redshift event notification subscription.
- HTTP: `POST /` with `Action=DeleteEventSubscription`
- CLI: `aws redshift delete-event-subscription`
- boto3: `delete_event_subscription` (client `redshift`)
- IAM actions: `redshift:DeleteEventSubscription`

Request (`DeleteEventSubscriptionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | yes | length 0..2147483647 | The name of the Amazon Redshift event notification subscription to be deleted. |

Response: none

Errors: [`InvalidSubscriptionStateFault`](shapes-1.md#invalidsubscriptionstatefault), [`SubscriptionNotFoundFault`](shapes-2.md#subscriptionnotfoundfault)

### `DeleteHsmClientCertificate`

- Deletes the specified HSM client certificate.
- HTTP: `POST /` with `Action=DeleteHsmClientCertificate`
- CLI: `aws redshift delete-hsm-client-certificate`
- boto3: `delete_hsm_client_certificate` (client `redshift`)
- IAM actions: `redshift:DeleteHsmClientCertificate`

Request (`DeleteHsmClientCertificateMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmClientCertificateIdentifier` | string | yes | length 0..2147483647 | The identifier of the HSM client certificate to be deleted. |

Response: none

Errors: [`HsmClientCertificateNotFoundFault`](shapes-1.md#hsmclientcertificatenotfoundfault), [`InvalidHsmClientCertificateStateFault`](shapes-1.md#invalidhsmclientcertificatestatefault)

### `DeleteHsmConfiguration`

- Deletes the specified Amazon Redshift HSM configuration.
- HTTP: `POST /` with `Action=DeleteHsmConfiguration`
- CLI: `aws redshift delete-hsm-configuration`
- boto3: `delete_hsm_configuration` (client `redshift`)
- IAM actions: `redshift:DeleteHsmConfiguration`

Request (`DeleteHsmConfigurationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmConfigurationIdentifier` | string | yes | length 0..2147483647 | The identifier of the Amazon Redshift HSM configuration to be deleted. |

Response: none

Errors: [`HsmConfigurationNotFoundFault`](shapes-1.md#hsmconfigurationnotfoundfault), [`InvalidHsmConfigurationStateFault`](shapes-1.md#invalidhsmconfigurationstatefault)

### `DeleteIntegration`

- Deletes a zero-ETL integration or S3 event integration with Amazon Redshift.
- HTTP: `POST /` with `Action=DeleteIntegration`
- CLI: `aws redshift delete-integration`
- boto3: `delete_integration` (client `redshift`)
- IAM actions: `redshift:DeleteIntegration`

Request (`DeleteIntegrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationArn` | string | yes | length 1..255; pattern `^arn:aws[a-z\-]*:redshift:[a-z0-9\-]*:[0-9]*:integration:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the integration to delete. |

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

Errors: [`IntegrationConflictOperationFault`](shapes-1.md#integrationconflictoperationfault), [`IntegrationConflictStateFault`](shapes-1.md#integrationconflictstatefault), [`IntegrationNotFoundFault`](shapes-1.md#integrationnotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DeletePartner`

- Deletes a partner integration from a cluster. Data can still flow to the cluster until the integration is deleted at the partner's website.
- HTTP: `POST /` with `Action=DeletePartner`
- CLI: `aws redshift delete-partner`
- boto3: `delete_partner` (client `redshift`)
- IAM actions: `redshift:DeletePartner`

Request (`PartnerIntegrationInputMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that owns the cluster. |
| `ClusterIdentifier` | string | yes | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | The cluster identifier of the cluster that receives data from the partner. |
| `DatabaseName` | string | yes | length 0..127; pattern `^[\p{L}_][\p{L}\p{N}@$#_]+$` | The name of the database that receives data from the partner. |
| `PartnerName` | string | yes | length 0..255; pattern `^[a-zA-Z0-9\-_]+$` | The name of the partner that is authorized to send data. |

Response (`PartnerIntegrationOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatabaseName` | string | length 0..127; pattern `^[\p{L}_][\p{L}\p{N}@$#_]+$` | The name of the database that receives data from the partner. |
| `PartnerName` | string | length 0..255; pattern `^[a-zA-Z0-9\-_]+$` | The name of the partner that is authorized to send data. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`PartnerNotFoundFault`](shapes-2.md#partnernotfoundfault), [`UnauthorizedPartnerIntegrationFault`](shapes-2.md#unauthorizedpartnerintegrationfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DeleteQev2IdcApplication`

- Deletes an Amazon Redshift Query Editor (QEV2) IAM Identity Center application.
- HTTP: `POST /` with `Action=DeleteQev2IdcApplication`
- CLI: `aws redshift delete-qev2-idc-application`
- boto3: `delete_qev2_idc_application` (client `redshift`)
- IAM actions: `redshift:DeleteQev2IdcApplication`

Request (`DeleteQev2IdcApplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Qev2IdcApplicationArn` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) for the Amazon Redshift Query Editor (QEV2) IAM Identity Center application to delete. |

Response: none

Errors: [`DependentServiceAccessDeniedFault`](shapes-1.md#dependentserviceaccessdeniedfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`Qev2IdcApplicationNotExistsFault`](shapes-2.md#qev2idcapplicationnotexistsfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DeleteRedshiftIdcApplication`

- Deletes an Amazon Redshift IAM Identity Center application.
- HTTP: `POST /` with `Action=DeleteRedshiftIdcApplication`
- CLI: `aws redshift delete-redshift-idc-application`
- boto3: `delete_redshift_idc_application` (client `redshift`)
- IAM actions: `redshift:DeleteRedshiftIdcApplication`

Request (`DeleteRedshiftIdcApplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RedshiftIdcApplicationArn` | string | yes | length 0..2147483647 | The ARN for a deleted Amazon Redshift IAM Identity Center application. |

Response: none

Errors: [`DependentServiceAccessDeniedFault`](shapes-1.md#dependentserviceaccessdeniedfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`RedshiftIdcApplicationNotExistsFault`](shapes-2.md#redshiftidcapplicationnotexistsfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DeleteResourcePolicy`

- Deletes the resource policy for a specified resource.
- HTTP: `POST /` with `Action=DeleteResourcePolicy`
- CLI: `aws redshift delete-resource-policy`
- boto3: `delete_resource_policy` (client `redshift`)
- IAM actions: `redshift:DeleteResourcePolicy`

Request (`DeleteResourcePolicyMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) of the resource of which its resource policy is deleted. |

Response: none

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DeleteScheduledAction`

- Deletes a scheduled action.
- HTTP: `POST /` with `Action=DeleteScheduledAction`
- CLI: `aws redshift delete-scheduled-action`
- boto3: `delete_scheduled_action` (client `redshift`)
- IAM actions: `redshift:DeleteScheduledAction`

Request (`DeleteScheduledActionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledActionName` | string | yes | length 0..2147483647 | The name of the scheduled action to delete. |

Response: none

Errors: [`ScheduledActionNotFoundFault`](shapes-2.md#scheduledactionnotfoundfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation)

### `DeleteSnapshotCopyGrant`

- Deletes the specified snapshot copy grant.
- HTTP: `POST /` with `Action=DeleteSnapshotCopyGrant`
- CLI: `aws redshift delete-snapshot-copy-grant`
- boto3: `delete_snapshot_copy_grant` (client `redshift`)
- IAM actions: `redshift:DeleteSnapshotCopyGrant`

Request (`DeleteSnapshotCopyGrantMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotCopyGrantName` | string | yes | length 0..2147483647 | The name of the snapshot copy grant to delete. |

Response: none

Errors: [`InvalidSnapshotCopyGrantStateFault`](shapes-1.md#invalidsnapshotcopygrantstatefault), [`SnapshotCopyGrantNotFoundFault`](shapes-2.md#snapshotcopygrantnotfoundfault)

### `DeleteSnapshotSchedule`

- Deletes a snapshot schedule.
- HTTP: `POST /` with `Action=DeleteSnapshotSchedule`
- CLI: `aws redshift delete-snapshot-schedule`
- boto3: `delete_snapshot_schedule` (client `redshift`)
- IAM actions: `redshift:DeleteSnapshotSchedule`

Request (`DeleteSnapshotScheduleMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleIdentifier` | string | yes | length 0..2147483647 | A unique identifier of the snapshot schedule to delete. |

Response: none

Errors: [`InvalidClusterSnapshotScheduleStateFault`](shapes-1.md#invalidclustersnapshotschedulestatefault), [`SnapshotScheduleNotFoundFault`](shapes-2.md#snapshotschedulenotfoundfault)

### `DeleteTags`

- Deletes tags from a resource. You must provide the ARN of the resource from which you want to delete the tag or tags.
- HTTP: `POST /` with `Action=DeleteTags`
- CLI: `aws redshift delete-tags`
- boto3: `delete_tags` (client `redshift`)
- IAM actions: `redshift:DeleteTags`

Request (`DeleteTagsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) from which you want to remove the tag or tags. For example, `arn:aws:redshift:us-east-2:123456789:cluster:t1`. |
| `TagKeys` | list<string> | yes |  | The tag key that you want to delete. |

Response: none

Errors: [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DeleteUsageLimit`

- Deletes a usage limit from a cluster.
- HTTP: `POST /` with `Action=DeleteUsageLimit`
- CLI: `aws redshift delete-usage-limit`
- boto3: `delete_usage_limit` (client `redshift`)
- IAM actions: `redshift:DeleteUsageLimit`

Request (`DeleteUsageLimitMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UsageLimitId` | string | yes | length 0..2147483647 | The identifier of the usage limit to delete. |

Response: none

Errors: [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault), [`UsageLimitNotFoundFault`](shapes-3.md#usagelimitnotfoundfault)

### `DeregisterNamespace`

- Deregisters a cluster or serverless namespace from the Amazon Web Services Glue Data Catalog.
- HTTP: `POST /` with `Action=DeregisterNamespace`
- CLI: `aws redshift deregister-namespace`
- boto3: `deregister_namespace` (client `redshift`)
- IAM actions: `redshift:DeregisterNamespace`

Request (`DeregisterNamespaceInputMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamespaceIdentifier` | [NamespaceIdentifierUnion](shapes-2.md#namespaceidentifierunion) | yes |  | The unique identifier of the cluster or serverless namespace that you want to deregister. |
| `ConsumerIdentifiers` | list<string> | yes | length 1..1 | An array containing the ID of the consumer account that you want to deregister the cluster or serverless namespace from. |

Response (`DeregisterNamespaceOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [NamespaceRegistrationStatus](shapes-1.md#namespaceregistrationstatus) |  | The registration status of the cluster or serverless namespace. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidNamespaceFault`](shapes-1.md#invalidnamespacefault)

### `DescribeAccountAttributes`

- Returns the attributes and account-level settings of your Amazon Redshift account, grouped by functional area.
- HTTP: `POST /` with `Action=DescribeAccountAttributes`
- CLI: `aws redshift describe-account-attributes`
- boto3: `describe_account_attributes` (client `redshift`)
- IAM actions: `redshift:DescribeAccountAttributes`

Request (`DescribeAccountAttributesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeNames` | list<string> | no |  | A list of attribute names. |

Response (`AccountAttributeList`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountAttributes` | list<[AccountAttribute](shapes-1.md#accountattribute)> |  | A list of attributes assigned to an account. |
| `IdentityConfiguration` | [AccountIdentityConfiguration](shapes-1.md#accountidentityconfiguration) |  | The account-level identity configuration. Account-level settings are the default for provisioned clusters and Redshift Serverless namespaces in the Region that don't override them. |

### `DescribeAuthenticationProfiles`

- Describes an authentication profile.
- HTTP: `POST /` with `Action=DescribeAuthenticationProfiles`
- CLI: `aws redshift describe-authentication-profiles`
- boto3: `describe_authentication_profiles` (client `redshift`)
- IAM actions: `redshift:DescribeAuthenticationProfiles`

Request (`DescribeAuthenticationProfilesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationProfileName` | string | no | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | The name of the authentication profile to describe. If not specified then all authentication profiles owned by the account are listed. |

Response (`DescribeAuthenticationProfilesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthenticationProfiles` | list<[AuthenticationProfile](shapes-1.md#authenticationprofile)> |  | The list of authentication profiles. |

Errors: [`AuthenticationProfileNotFoundFault`](shapes-1.md#authenticationprofilenotfoundfault), [`InvalidAuthenticationProfileRequestFault`](shapes-1.md#invalidauthenticationprofilerequestfault)

### `DescribeClusterDbRevisions`

- Returns an array of `ClusterDbRevision` objects.
- HTTP: `POST /` with `Action=DescribeClusterDbRevisions`
- CLI: `aws redshift describe-cluster-db-revisions`
- boto3: `describe_cluster_db_revisions` (client `redshift`)
- IAM actions: `redshift:DescribeClusterDbRevisions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ClusterDbRevisions`, pageSize `MaxRecords`

Request (`DescribeClusterDbRevisionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | A unique identifier for a cluster whose `ClusterDbRevisions` you are requesting. This parameter is case sensitive. All clusters defined for an account are returned by default. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified MaxRecords value, a value is returned in the `marker` field of the response. You can retrieve the next set of response records by providing the returned `marker` value in the `marker` parameter and retrying the request.<br>Default: 100<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point for returning a set of response records. When the results of a `DescribeClusterDbRevisions` request exceed the value specified in `MaxRecords`, Amazon Redshift returns a value in the `marker` field of the response. You can retrieve the next set of response records by providing the returned `marker` value in the `marker` parameter and retrying the request.<br>Constraints: You can specify either the `ClusterIdentifier` parameter, or the `marker` parameter, but not both. |

Response (`ClusterDbRevisionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A string representing the starting point for the next set of revisions. If a value is returned in a response, you can retrieve the next set of revisions by providing the value in the `marker` parameter and retrying the command. If the `marker` field is empty, all revisions have already been returned. |
| `ClusterDbRevisions` | list<[ClusterDbRevision](shapes-2.md#clusterdbrevision)> |  | A list of revisions. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault)

### `DescribeClusterParameterGroups`

- Returns a list of Amazon Redshift parameter groups, including parameter groups you created and the default parameter group. For each parameter group, the response includes the parameter group name, description, and parameter group family name. You can optionally specify a name to retrieve the description of a specific parameter group.<br>For more information about parameters and parameter groups, go to [Amazon Redshift Parameter Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the Amazon Redshift Cluster Management Guide.<br>If you specify both tag keys and tag values in the same request, Amazon Redshift returns all parameter groups that match any combination of the specified keys and values. For example, if you have `owner` and `environment` for tag keys, and `admin` and `test` for tag values, all parameter groups that have any combination of those values are returned.<br>If both tag keys and values are omitted from the request, parameter groups are returned regardless of whether they have tag keys or values associated with them.
- HTTP: `POST /` with `Action=DescribeClusterParameterGroups`
- CLI: `aws redshift describe-cluster-parameter-groups`
- boto3: `describe_cluster_parameter_groups` (client `redshift`)
- IAM actions: `redshift:DescribeClusterParameterGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ParameterGroups`, pageSize `MaxRecords`

Request (`DescribeClusterParameterGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | no | length 0..2147483647 | The name of a specific parameter group for which to return details. By default, details about all parameter groups and the default parameter group are returned. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeClusterParameterGroups request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |
| `TagKeys` | list<string> | no |  | A tag key or keys for which you want to return all matching cluster parameter groups that are associated with the specified key or keys. For example, suppose that you have parameter groups that are tagged with keys called `owner` and `environment`. If you specify both of these tag keys in the request, Amazon Redshift returns a response with the parameter groups that have either or both of these tag keys associated with them. |
| `TagValues` | list<string> | no |  | A tag value or values for which you want to return all matching cluster parameter groups that are associated with the specified tag value or values. For example, suppose that you have parameter groups that are tagged with values called `admin` and `test`. If you specify both of these tag values in the request, Amazon Redshift returns a response with the parameter groups that have either or both of these tag values associated with them. |

Response (`ClusterParameterGroupsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `ParameterGroups` | list<[ClusterParameterGroup](shapes-2.md#clusterparametergroup)> |  | A list of ClusterParameterGroup instances. Each instance describes one cluster parameter group. |

Errors: [`ClusterParameterGroupNotFoundFault`](shapes-1.md#clusterparametergroupnotfoundfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/redshift/service/2012-12-01/redshift-2012-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateCluster`: the model description of `AquaConfigurationStatus` says "This parameter is retired. It does not set the AQUA configuration status. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator).".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/redshift/2012-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/redshift/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

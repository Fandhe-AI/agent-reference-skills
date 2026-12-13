---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm-v2/service/2017-04-28/cloudhsm-v2-2017-04-28.json
---

# AWS CloudHSM V2 operations (cloudhsm-v2)

## Signature / Usage

Operations of `cloudhsm-v2` (sdkId `CloudHSM V2`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CopyBackupToRegion`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: BaldrApiService.CopyBackupToRegion
```

## Options / Props

### `CopyBackupToRegion`

- Copy an CloudHSM cluster backup to a different region.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM backup in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.CopyBackupToRegion`
- CLI: `aws cloudhsmv2 copy-backup-to-region`
- boto3: `copy_backup_to_region` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:CopyBackupToRegion`, `cloudhsm:TagResource`, `cloudhsm:UntagResource`

Request (`CopyBackupToRegionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationRegion` | string | yes | pattern `^[a-z]{2}(-(gov))?-(east\|west\|north\|south\|central){1,2}-\d$` | The AWS region that will contain your copied CloudHSM cluster backup. |
| `BackupId` | string | yes | pattern `^backup-[2-7a-zA-Z]{11,16}$` | The ID of the backup that will be copied to the destination region. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Tags to apply to the destination backup during creation. If you specify tags, only these tags will be applied to the destination backup. If you do not specify tags, the service copies tags from the source backup to the destination backup. |

Response (`CopyBackupToRegionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DestinationBackup` | [DestinationBackup](shapes-1.md#destinationbackup) |  | Information on the backup that will be copied to the destination region, including CreateTimestamp, SourceBackup, SourceCluster, and Source Region. CreateTimestamp of the destination backup will be the same as that of the source backup.<br>You will need to use the `sourceBackupID` returned in this operation to use the DescribeBackups operation on the backup that will be copied to the destination region. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`CloudHsmTagException`](shapes-1.md#cloudhsmtagexception)

### `CreateCluster`

- Creates a new CloudHSM cluster.<br>Cross-account use: Yes. To perform this operation with an CloudHSM backup in a different AWS account, specify the full backup ARN in the value of the SourceBackupId parameter.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.CreateCluster`
- CLI: `aws cloudhsmv2 create-cluster`
- boto3: `create_cluster` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:CreateCluster`, `cloudhsm:TagResource`, `ec2:AuthorizeSecurityGroupEgress`, `ec2:AuthorizeSecurityGroupIngress`, `ec2:CreateSecurityGroup`, `ec2:DescribeSecurityGroups`, `ec2:DescribeSubnets`, `ec2:RevokeSecurityGroupEgress`

Request (`CreateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupRetentionPolicy` | [BackupRetentionPolicy](shapes-1.md#backupretentionpolicy) | no |  | A policy that defines how the service retains backups. |
| `HsmType` | string | yes | length 0..32; pattern `^((p\|)hsm[0-9][a-z.]*\.[a-zA-Z]+)$` | The type of HSM to use in the cluster. The allowed values are `hsm1.medium` and `hsm2m.medium`. |
| `SourceBackupId` | string | no | pattern `^(arn:aws(-(us-gov))?:cloudhsm:([a-z]{2}(-(gov\|isob\|iso))?-(east\|west\|north\|south\|central){1,2}-[0-9]{1}):[0-9]{12}:backup/)?backup-[2-7a-zA-Z]{11,16}$` | The identifier (ID) or the Amazon Resource Name (ARN) of the cluster backup to restore. Use this value to restore the cluster from a backup instead of creating a new cluster. To find the backup ID or ARN, use DescribeBackups. If using a backup in another account, the full ARN must be supplied. |
| `SubnetIds` | list<string> | yes | length 1..10 | The identifiers (IDs) of the subnets where you are creating the cluster. You must specify at least one subnet. If you specify multiple subnets, they must meet the following criteria:<br>- All subnets must be in the same virtual private cloud (VPC).<br>- You can specify only one subnet per Availability Zone. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The NetworkType to create a cluster with. The allowed values are `IPV4` and `DUALSTACK`. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Tags to apply to the CloudHSM cluster during creation. |
| `Mode` | [ClusterMode](shapes-1.md#clustermode) | no |  | The mode to use in the cluster. The allowed values are `FIPS` and `NON_FIPS`. |

Response (`CreateClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  | Information about the cluster that was created. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`CloudHsmTagException`](shapes-1.md#cloudhsmtagexception)

### `CreateHsm`

- Creates a new hardware security module (HSM) in the specified CloudHSM cluster.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web Service account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.CreateHsm`
- CLI: `aws cloudhsmv2 create-hsm`
- boto3: `create_hsm` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:CreateHsm`, `ec2:AuthorizeSecurityGroupEgress`, `ec2:AuthorizeSecurityGroupIngress`, `ec2:CreateNetworkInterface`, `ec2:CreateSecurityGroup`, `ec2:DeleteNetworkInterface`, `ec2:DescribeNetworkInterfaces`, `ec2:DescribeSecurityGroups`, `ec2:DescribeSubnets`, `ec2:RevokeSecurityGroupEgress`

Request (`CreateHsmRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | pattern `^cluster-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the HSM's cluster. To find the cluster ID, use DescribeClusters. |
| `AvailabilityZone` | string | yes | pattern `^[a-z]{2}(-(gov))?-(east\|west\|north\|south\|central){1,2}-\d[a-z]$` | The Availability Zone where you are creating the HSM. To find the cluster's Availability Zones, use DescribeClusters. |
| `IpAddress` | string | no | pattern `^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$` | The HSM's IP address. If you specify an IP address, use an available address from the subnet that maps to the Availability Zone where you are creating the HSM. If you don't specify an IP address, one is chosen for you from that subnet. |

Response (`CreateHsmResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Hsm` | [Hsm](shapes-1.md#hsm) |  | Information about the HSM that was created. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception)

### `DeleteBackup`

- Deletes a specified CloudHSM backup. A backup can be restored up to 7 days after the DeleteBackup request is made. For more information on restoring a backup, see RestoreBackup.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM backup in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.DeleteBackup`
- CLI: `aws cloudhsmv2 delete-backup`
- boto3: `delete_backup` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:DeleteBackup`

Request (`DeleteBackupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupId` | string | yes | pattern `^backup-[2-7a-zA-Z]{11,16}$` | The ID of the backup to be deleted. To find the ID of a backup, use the DescribeBackups operation. |

Response (`DeleteBackupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Backup` | [Backup](shapes-1.md#backup) |  | Information on the `Backup` object deleted. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception)

### `DeleteCluster`

- Deletes the specified CloudHSM cluster. Before you can delete a cluster, you must delete all HSMs in the cluster. To see if the cluster contains any HSMs, use DescribeClusters. To delete an HSM, use DeleteHsm.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.DeleteCluster`
- CLI: `aws cloudhsmv2 delete-cluster`
- boto3: `delete_cluster` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:DeleteCluster`

Request (`DeleteClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | pattern `^cluster-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the cluster that you are deleting. To find the cluster ID, use DescribeClusters. |

Response (`DeleteClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  | Information about the cluster that was deleted. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`CloudHsmTagException`](shapes-1.md#cloudhsmtagexception)

### `DeleteHsm`

- Deletes the specified HSM. To specify an HSM, you can use its identifier (ID), the IP address of the HSM's elastic network interface (ENI), or the ID of the HSM's ENI. You need to specify only one of these values. To find these values, use DescribeClusters.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM hsm in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.DeleteHsm`
- CLI: `aws cloudhsmv2 delete-hsm`
- boto3: `delete_hsm` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:DeleteHsm`, `ec2:DeleteNetworkInterface`

Request (`DeleteHsmRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | pattern `^cluster-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the cluster that contains the HSM that you are deleting. |
| `HsmId` | string | no | pattern `^hsm-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the HSM that you are deleting. |
| `EniId` | string | no | pattern `^eni-[0-9a-fA-F]{8,17}$` | The identifier (ID) of the elastic network interface (ENI) of the HSM that you are deleting. |
| `EniIp` | string | no | pattern `^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$` | The IP address of the elastic network interface (ENI) of the HSM that you are deleting. |

Response (`DeleteHsmResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HsmId` | string | pattern `^hsm-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the HSM that was deleted. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception)

### `DeleteResourcePolicy`

- Deletes an CloudHSM resource policy. Deleting a resource policy will result in the resource being unshared and removed from any RAM resource shares. Deleting the resource policy attached to a backup will not impact any clusters created from that backup.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.DeleteResourcePolicy`
- CLI: `aws cloudhsmv2 delete-resource-policy`
- boto3: `delete_resource_policy` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | pattern `^arn:aws(-(us-gov))?:cloudhsm:([a-z]{2}(-(gov\|isob\|iso))?-(east\|west\|north\|south\|central){1,2}-[0-9]{1}):[0-9]{12}:(backup/backup\|cluster/cluster\|hsm/hsm)-[2-7a-zA-Z]{11,16}$` | Amazon Resource Name (ARN) of the resource from which the policy will be removed. |

Response (`DeleteResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | pattern `^arn:aws(-(us-gov))?:cloudhsm:([a-z]{2}(-(gov\|isob\|iso))?-(east\|west\|north\|south\|central){1,2}-[0-9]{1}):[0-9]{12}:(backup/backup\|cluster/cluster\|hsm/hsm)-[2-7a-zA-Z]{11,16}$` | Amazon Resource Name (ARN) of the resource from which the policy was deleted. |
| `Policy` | string | length 1..20000 | The policy previously attached to the resource. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception)

### `DescribeBackups`

- Gets information about backups of CloudHSM clusters. Lists either the backups you own or the backups shared with you when the Shared parameter is true.<br>This is a paginated operation, which means that each response might contain only a subset of all the backups. When the response contains only a subset of backups, it includes a `NextToken` value. Use this value in a subsequent `DescribeBackups` request to get more backups. When you receive a response with no `NextToken` (or an empty or null value), that means there are no more backups to get.<br>Cross-account use: Yes. Customers can describe backups in other Amazon Web Services accounts that are shared with them.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.DescribeBackups`
- CLI: `aws cloudhsmv2 describe-backups`
- boto3: `describe_backups` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:DescribeBackups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeBackupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..256; pattern `.*` | The `NextToken` value that you received in the previous response. Use this value to get more backups. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of backups to return in the response. When there are more backups than the number you specify, the response contains a `NextToken` value. |
| `Filters` | map<string, list<string>> | no | length 0..30 | One or more filters to limit the items returned in the response.<br>Use the `backupIds` filter to return only the specified backups. Specify backups by their backup identifier (ID).<br>Use the `sourceBackupIds` filter to return only the backups created from a source backup. The `sourceBackupID` of a source backup is returned by the CopyBackupToRegion operation.<br>Use the `clusterIds` filter to return only the backups for the specified clusters. Specify clusters by their cluster identifier (ID).<br>Use the `states` filter to return only backups that match the specified state.<br>Use the `neverExpires` filter to return backups filtered by the value in the `neverExpires` parameter. `True` returns all backups exempt from the backup retention policy. `False` returns all backups with a backup retention policy defined at the cluster. |
| `Shared` | boolean | no |  | Describe backups that are shared with you.<br>Note:<br>By default when using this option, the command returns backups that have been shared using a standard Resource Access Manager resource share. In order for a backup that was shared using the PutResourcePolicy command to be returned, the share must be promoted to a standard resource share using the RAM [PromoteResourceShareCreatedFromPolicy](https://docs.aws.amazon.com/cli/latest/reference/ram/promote-resource-share-created-from-policy.html) API operation. For more information about sharing backups, see [Working with shared backups](https://docs.aws.amazon.com/cloudhsm/latest/userguide/sharing.html) in the CloudHSM User Guide. |
| `SortAscending` | boolean | no |  | Designates whether or not to sort the return backups by ascending chronological order of generation. |

Response (`DescribeBackupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Backups` | list<[Backup](shapes-1.md#backup)> |  | A list of backups. |
| `NextToken` | string | length 0..256; pattern `.*` | An opaque string that indicates that the response contains only a subset of backups. Use this value in a subsequent `DescribeBackups` request to get more backups. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`CloudHsmTagException`](shapes-1.md#cloudhsmtagexception)

### `DescribeClusters`

- Gets information about CloudHSM clusters.<br>This is a paginated operation, which means that each response might contain only a subset of all the clusters. When the response contains only a subset of clusters, it includes a `NextToken` value. Use this value in a subsequent `DescribeClusters` request to get more clusters. When you receive a response with no `NextToken` (or an empty or null value), that means there are no more clusters to get.<br>Cross-account use: No. You cannot perform this operation on CloudHSM clusters in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.DescribeClusters`
- CLI: `aws cloudhsmv2 describe-clusters`
- boto3: `describe_clusters` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:DescribeClusters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeClustersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | map<string, list<string>> | no | length 0..30 | One or more filters to limit the items returned in the response.<br>Use the `clusterIds` filter to return only the specified clusters. Specify clusters by their cluster identifier (ID).<br>Use the `vpcIds` filter to return only the clusters in the specified virtual private clouds (VPCs). Specify VPCs by their VPC identifier (ID).<br>Use the `states` filter to return only clusters that match the specified state. |
| `NextToken` | string | no | length 0..256; pattern `.*` | The `NextToken` value that you received in the previous response. Use this value to get more clusters. |
| `MaxResults` | integer | no | range 1..25 | The maximum number of clusters to return in the response. When there are more clusters than the number you specify, the response contains a `NextToken` value. |

Response (`DescribeClustersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Clusters` | list<[Cluster](shapes-1.md#cluster)> |  | A list of clusters. |
| `NextToken` | string | length 0..256; pattern `.*` | An opaque string that indicates that the response contains only a subset of clusters. Use this value in a subsequent `DescribeClusters` request to get more clusters. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`CloudHsmTagException`](shapes-1.md#cloudhsmtagexception)

### `GetResourcePolicy`

- Retrieves the resource policy document attached to a given resource.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.GetResourcePolicy`
- CLI: `aws cloudhsmv2 get-resource-policy`
- boto3: `get_resource_policy` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:GetResourcePolicy`

Request (`GetResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | pattern `^arn:aws(-(us-gov))?:cloudhsm:([a-z]{2}(-(gov\|isob\|iso))?-(east\|west\|north\|south\|central){1,2}-[0-9]{1}):[0-9]{12}:(backup/backup\|cluster/cluster\|hsm/hsm)-[2-7a-zA-Z]{11,16}$` | Amazon Resource Name (ARN) of the resource to which a policy is attached. |

Response (`GetResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | string | length 1..20000 | The policy attached to a resource. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception)

### `InitializeCluster`

- Claims an CloudHSM cluster by submitting the cluster certificate issued by your issuing certificate authority (CA) and the CA's root certificate. Before you can claim a cluster, you must sign the cluster's certificate signing request (CSR) with your issuing CA. To get the cluster's CSR, use DescribeClusters.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.InitializeCluster`
- CLI: `aws cloudhsmv2 initialize-cluster`
- boto3: `initialize_cluster` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:InitializeCluster`

Request (`InitializeClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | pattern `^cluster-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the cluster that you are claiming. To find the cluster ID, use DescribeClusters. |
| `SignedCert` | string | yes | length 0..20000; pattern `^[a-zA-Z0-9+-/=\s]*$` | The cluster certificate issued (signed) by your issuing certificate authority (CA). The certificate must be in PEM format and can contain a maximum of 5000 characters. |
| `TrustAnchor` | string | yes | length 0..20000; pattern `^[a-zA-Z0-9+-/=\s]*$` | The issuing certificate of the issuing certificate authority (CA) that issued (signed) the cluster certificate. You must use a self-signed certificate. The certificate used to sign the HSM CSR must be directly available, and thus must be the root certificate. The certificate must be in PEM format and can contain a maximum of 5000 characters. |

Response (`InitializeClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `State` | [ClusterState](shapes-1.md#clusterstate) |  | The cluster's state. |
| `StateMessage` | string | length 0..300; pattern `.*` | A description of the cluster's state. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception)

### `ListTags`

- Gets a list of tags for the specified CloudHSM cluster.<br>This is a paginated operation, which means that each response might contain only a subset of all the tags. When the response contains only a subset of tags, it includes a `NextToken` value. Use this value in a subsequent `ListTags` request to get more tags. When you receive a response with no `NextToken` (or an empty or null value), that means there are no more tags to get.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.ListTags`
- CLI: `aws cloudhsmv2 list-tags`
- boto3: `list_tags` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:ListTags`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | pattern `^(?:cluster\|backup)-[2-7a-zA-Z]{11,16}$` | The cluster identifier (ID) for the cluster whose tags you are getting. To find the cluster ID, use DescribeClusters. |
| `NextToken` | string | no | length 0..256; pattern `.*` | The `NextToken` value that you received in the previous response. Use this value to get more tags. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of tags to return in the response. When there are more tags than the number you specify, the response contains a `NextToken` value. |

Response (`ListTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-1.md#tag)> | length 1..50 | A list of tags. |
| `NextToken` | string | length 0..256; pattern `.*` | An opaque string that indicates that the response contains only a subset of tags. Use this value in a subsequent `ListTags` request to get more tags. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`CloudHsmTagException`](shapes-1.md#cloudhsmtagexception)

### `ModifyBackupAttributes`

- Modifies attributes for CloudHSM backup.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM backup in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.ModifyBackupAttributes`
- CLI: `aws cloudhsmv2 modify-backup-attributes`
- boto3: `modify_backup_attributes` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:ModifyBackupAttributes`

Request (`ModifyBackupAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupId` | string | yes | pattern `^backup-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the backup to modify. To find the ID of a backup, use the DescribeBackups operation. |
| `NeverExpires` | boolean | yes |  | Specifies whether the service should exempt a backup from the retention policy for the cluster. `True` exempts a backup from the retention policy. `False` means the service applies the backup retention policy defined at the cluster. |

Response (`ModifyBackupAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Backup` | [Backup](shapes-1.md#backup) |  |  |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception)

### `ModifyCluster`

- Modifies CloudHSM cluster.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.ModifyCluster`
- CLI: `aws cloudhsmv2 modify-cluster`
- boto3: `modify_cluster` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:ModifyCluster`

Request (`ModifyClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmType` | string | no | length 0..32; pattern `^((p\|)hsm[0-9][a-z.]*\.[a-zA-Z]+)$` | The desired HSM type of the cluster. |
| `BackupRetentionPolicy` | [BackupRetentionPolicy](shapes-1.md#backupretentionpolicy) | no |  | A policy that defines how the service retains backups. |
| `ClusterId` | string | yes | pattern `^cluster-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the cluster that you want to modify. To find the cluster ID, use DescribeClusters. |

Response (`ModifyClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  |  |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception)

### `PutResourcePolicy`

- Creates or updates an CloudHSM resource policy. A resource policy helps you to define the IAM entity (for example, an Amazon Web Services account) that can manage your CloudHSM resources. The following resources support CloudHSM resource policies:<br>- Backup - The resource policy allows you to describe the backup and restore a cluster from the backup in another Amazon Web Services account.<br>In order to share a backup, it must be in a 'READY' state and you must own it.<br>Important:<br>While you can share a backup using the CloudHSM PutResourcePolicy operation, we recommend using Resource Access Manager (RAM) instead. Using RAM provides multiple benefits as it creates the policy for you, allows multiple resources to be shared at one time, and increases the discoverability of shared resources. If you use PutResourcePolicy and want consumers to be able to describe the backups you share with them, you must promote the backup to a standard RAM Resource Share using the RAM PromoteResourceShareCreatedFromPolicy API operation. For more information, see [Working with shared backups](https://docs.aws.amazon.com/cloudhsm/latest/userguide/sharing.html) in the CloudHSM User Guide<br>Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.PutResourcePolicy`
- CLI: `aws cloudhsmv2 put-resource-policy`
- boto3: `put_resource_policy` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:PutResourcePolicy`

Request (`PutResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | pattern `^arn:aws(-(us-gov))?:cloudhsm:([a-z]{2}(-(gov\|isob\|iso))?-(east\|west\|north\|south\|central){1,2}-[0-9]{1}):[0-9]{12}:(backup/backup\|cluster/cluster\|hsm/hsm)-[2-7a-zA-Z]{11,16}$` | Amazon Resource Name (ARN) of the resource to which you want to attach a policy. |
| `Policy` | string | no | length 1..20000 | The policy you want to associate with a resource.<br>For an example policy, see [Working with shared backups](https://docs.aws.amazon.com/cloudhsm/latest/userguide/sharing.html) in the CloudHSM User Guide |

Response (`PutResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | pattern `^arn:aws(-(us-gov))?:cloudhsm:([a-z]{2}(-(gov\|isob\|iso))?-(east\|west\|north\|south\|central){1,2}-[0-9]{1}):[0-9]{12}:(backup/backup\|cluster/cluster\|hsm/hsm)-[2-7a-zA-Z]{11,16}$` | Amazon Resource Name (ARN) of the resource to which a policy is attached. |
| `Policy` | string | length 1..20000 | The policy attached to a resource. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception)

### `RestoreBackup`

- Restores a specified CloudHSM backup that is in the `PENDING_DELETION` state. For more information on deleting a backup, see DeleteBackup.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM backup in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.RestoreBackup`
- CLI: `aws cloudhsmv2 restore-backup`
- boto3: `restore_backup` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:RestoreBackup`

Request (`RestoreBackupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupId` | string | yes | pattern `^backup-[2-7a-zA-Z]{11,16}$` | The ID of the backup to be restored. To find the ID of a backup, use the DescribeBackups operation. |

Response (`RestoreBackupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Backup` | [Backup](shapes-1.md#backup) |  | Information on the `Backup` object created. |

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception)

### `TagResource`

- Adds or overwrites one or more tags for the specified CloudHSM cluster.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.TagResource`
- CLI: `aws cloudhsmv2 tag-resource`
- boto3: `tag_resource` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | pattern `^(?:cluster\|backup)-[2-7a-zA-Z]{11,16}$` | The cluster identifier (ID) for the cluster that you are tagging. To find the cluster ID, use DescribeClusters. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | yes | length 1..50 | A list of one or more tags. |

Response (`TagResourceResponse`):

(no members)

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceLimitExceededException`](shapes-1.md#cloudhsmresourcelimitexceededexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`CloudHsmTagException`](shapes-1.md#cloudhsmtagexception)

### `UntagResource`

- Removes the specified tag or tags from the specified CloudHSM cluster.<br>Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: BaldrApiService.UntagResource`
- CLI: `aws cloudhsmv2 untag-resource`
- boto3: `untag_resource` (client `cloudhsmv2`)
- IAM actions: `cloudhsm:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | pattern `^(?:cluster\|backup)-[2-7a-zA-Z]{11,16}$` | The cluster identifier (ID) for the cluster whose tags you are removing. To find the cluster ID, use DescribeClusters. |
| `TagKeyList` | list<string> | yes | length 1..50 | A list of one or more tag keys for the tags that you are removing. Specify only the tag keys, not the tag values. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`CloudHsmAccessDeniedException`](shapes-1.md#cloudhsmaccessdeniedexception), [`CloudHsmInternalFailureException`](shapes-1.md#cloudhsminternalfailureexception), [`CloudHsmInvalidRequestException`](shapes-1.md#cloudhsminvalidrequestexception), [`CloudHsmResourceNotFoundException`](shapes-1.md#cloudhsmresourcenotfoundexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`CloudHsmTagException`](shapes-1.md#cloudhsmtagexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm-v2/service/2017-04-28/cloudhsm-v2-2017-04-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudhsmv2/2017-04-28/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudhsmv2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

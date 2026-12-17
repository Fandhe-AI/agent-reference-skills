---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json
---

# Amazon FSx operations (fsx) (part 1/2)

## Signature / Usage

Operations of `fsx` (sdkId `FSx`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateFileSystemAliases`

- Use this action to associate one or more Domain Name Server (DNS) aliases with an existing Amazon FSx for Windows File Server file system. A file system can have a maximum of 50 DNS aliases associated with it at any one time. If you try to associate a DNS alias that is already associated with the file system, FSx takes no action on that alias in the request. For more information, see [Working with DNS Aliases](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/managing-dns-aliases.html) and [Walkthrough 5: Using DNS aliases to access your file system](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/walkthrough05-file-system-custom-CNAME.html), including additional steps you must take to be able to access your file system using a DNS alias.<br>The system response shows the DNS aliases that Amazon FSx is attempting to associate with the file system. Use the API operation to monitor the status of the aliases Amazon FSx is associating with the file system.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.AssociateFileSystemAliases`
- CLI: `aws fsx associate-file-system-aliases`
- boto3: `associate_file_system_aliases` (client `fsx`)
- IAM actions: `fsx:AssociateFileSystemAliases`

Request (`AssociateFileSystemAliasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | Specifies the file system with which you want to associate one or more DNS aliases. |
| `Aliases` | list<string> | yes | length 0..50 | An array of one or more DNS alias names to associate with the file system. The alias name has to comply with the following formatting requirements:<br>- Formatted as a fully-qualified domain name (FQDN), `hostname.domain` , for example, `accounting.corp.example.com`.<br>- Can contain alphanumeric characters and the hyphen (-).<br>- Cannot start or end with a hyphen.<br>- Can start with a numeric.<br>For DNS alias names, Amazon FSx stores alphabetic characters as lowercase letters (a-z), regardless of how you specify them: as uppercase letters, lowercase letters, or the corresponding letters in escape codes. |

Response (`AssociateFileSystemAliasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Aliases` | list<[Alias](shapes-1.md#alias)> | length 0..50 | An array of the DNS aliases that Amazon FSx is associating with the file system. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

### `CancelDataRepositoryTask`

- Cancels an existing Amazon FSx for Lustre data repository task if that task is in either the `PENDING` or `EXECUTING` state. When you cancel an export task, Amazon FSx does the following.<br>- Any files that FSx has already exported are not reverted.<br>- FSx continues to export any files that are in-flight when the cancel operation is received.<br>- FSx does not export any files that have not yet been exported.<br>For a release task, Amazon FSx will stop releasing files upon cancellation. Any files that have already been released will remain in the released state.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CancelDataRepositoryTask`
- CLI: `aws fsx cancel-data-repository-task`
- boto3: `cancel_data_repository_task` (client `fsx`)
- IAM actions: `fsx:CancelDataRepositoryTask`
- Idempotent

Request (`CancelDataRepositoryTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskId` | string | yes | length 12..128; pattern `^(task-[0-9a-f]{17,})$` | Specifies the data repository task to cancel. |

Response (`CancelDataRepositoryTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Lifecycle` | [DataRepositoryTaskLifecycle](shapes-1.md#datarepositorytasklifecycle) |  | The lifecycle status of the data repository task, as follows:<br>- `PENDING` - Amazon FSx has not started the task.<br>- `EXECUTING` - Amazon FSx is processing the task.<br>- `FAILED` - Amazon FSx was not able to complete the task. For example, there may be files the task failed to process. The DataRepositoryTaskFailureDetails property provides more information about task failures.<br>- `SUCCEEDED` - FSx completed the task successfully.<br>- `CANCELED` - Amazon FSx canceled the task and it did not complete.<br>- `CANCELING` - FSx is in process of canceling the task. |
| `TaskId` | string | length 12..128; pattern `^(task-[0-9a-f]{17,})$` | The ID of the task being canceled. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`DataRepositoryTaskEnded`](shapes-1.md#datarepositorytaskended), [`DataRepositoryTaskNotFound`](shapes-1.md#datarepositorytasknotfound), [`InternalServerError`](shapes-1.md#internalservererror), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation)

### `CopyBackup`

- Copies an existing backup within the same Amazon Web Services account to another Amazon Web Services Region (cross-Region copy) or within the same Amazon Web Services Region (in-Region copy). You can have up to five backup copy requests in progress to a single destination Region per account.<br>You can use cross-Region backup copies for cross-Region disaster recovery. You can periodically take backups and copy them to another Region so that in the event of a disaster in the primary Region, you can restore from backup and recover availability quickly in the other Region. You can make cross-Region copies only within your Amazon Web Services partition. A partition is a grouping of Regions. Amazon Web Services currently has three partitions: `aws` (Standard Regions), `aws-cn` (China Regions), and `aws-us-gov` (Amazon Web Services GovCloud [US] Regions).<br>You can also use backup copies to clone your file dataset to another Region or within the same Region.<br>You can use the `SourceRegion` parameter to specify the Amazon Web Services Region from which the backup will be copied. For example, if you make the call from the `us-west-1` Region and want to copy a backup from the `us-east-2` Region, you specify `us-east-2` in the `SourceRegion` parameter to make a cross-Region copy. If you don't specify a Region, the backup copy is created in the same Region where the request is sent from (in-Region copy).<br>For more information about creating backup copies, see [Copying backups](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/using-backups.html#copy-backups) in the Amazon FSx for Windows User Guide, [Copying backups](https://docs.aws.amazon.com/fsx/latest/LustreGuide/using-backups-fsx.html#copy-backups) in the Amazon FSx for Lustre User Guide, and [Copying backups](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/using-backups.html#copy-backups) in the Amazon FSx for OpenZFS User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CopyBackup`
- CLI: `aws fsx copy-backup`
- boto3: `copy_backup` (client `fsx`)
- IAM actions: `fsx:CopyBackup`, `fsx:TagResource`
- Idempotent

Request (`CopyBackupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `SourceBackupId` | string | yes | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` | The ID of the source backup. Specifies the ID of the backup that's being copied. |
| `SourceRegion` | string | no | length 1..20; pattern `^[a-z0-9-]{1,20}$` | The source Amazon Web Services Region of the backup. Specifies the Amazon Web Services Region from which the backup is being copied. The source and destination Regions must be in the same Amazon Web Services partition. If you don't specify a Region, `SourceRegion` defaults to the Region where the request is sent from (in-Region copy). |
| `KmsKeyId` | string | no | length 1..2048; pattern `^.{1,2048}$` |  |
| `CopyTags` | boolean | no |  | A Boolean flag indicating whether tags from the source backup should be copied to the backup copy. This value defaults to `false`.<br>If you set `CopyTags` to `true` and the source backup has existing tags, you can use the `Tags` parameter to create new tags, provided that the sum of the source backup tags and the new tags doesn't exceed 50. Both sets of tags are merged. If there are tag conflicts (for example, two tags with the same key but different values), the tags created with the `Tags` parameter take precedence. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |

Response (`CopyBackupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Backup` | [Backup](shapes-3.md#backup) |  |  |

Errors: [`BackupNotFound`](shapes-1.md#backupnotfound), [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`IncompatibleRegionForMultiAZ`](shapes-1.md#incompatibleregionformultiaz), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDestinationKmsKey`](shapes-1.md#invaliddestinationkmskey), [`InvalidRegion`](shapes-1.md#invalidregion), [`InvalidSourceKmsKey`](shapes-1.md#invalidsourcekmskey), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`SourceBackupUnavailable`](shapes-2.md#sourcebackupunavailable), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `CopyBackup`, lines 2894-2931 of the model file, verbatim): To copy a backup

```json
          {
            "title": "To copy a backup",
            "documentation": "This operation copies an Amazon FSx backup.",
            "input": {
              "SourceBackupId": "backup-03e3c82e0183b7b6b",
              "SourceRegion": "us-east-2"
            },
            "output": {
              "Backup": {
                "BackupId": "backup-0a3364eded1014b28",
                "OwnerId": "123456789012",
                "Lifecycle": "COPYING",
                "Type": "USER_INITIATED",
                "CreationTime": 1617954808.068,
                "KmsKeyId": "arn:aws:fsx:us-east-1:012345678912:key/d1234e22-543a-12b7-a98f-e12c2b54001a",
                "ResourceARN": "arn:aws:fsx:us-east-1:012345678912:backup/backup-0a3364eded1014b28",
                "Tags": [
                  {
                    "Key": "Name",
                    "Value": "MyBackup"
                  }
                ],
                "FileSystem": {
                  "FileSystemId": "fs-0498eed5fe91001ec",
                  "FileSystemType": "LUSTRE",
                  "StorageCapacity": 2400,
                  "StorageType": "SSD",
                  "ResourceARN": "arn:aws:fsx:us-east-1:012345678912:file-system/fs-0f5179e395f597e66",
                  "LustreConfiguration": {
                    "WeeklyMaintenanceStartTime": "1:05:00",
                    "DeploymentType": "PERSISTENT_1",
                    "PerUnitStorageThroughput": 50,
                    "AutomaticBackupRetentionDays": 0
                  }
                }
              }
            }
          }
```

### `CopySnapshotAndUpdateVolume`

- Updates an existing volume by using a snapshot from another Amazon FSx for OpenZFS file system. For more information, see [on-demand data replication](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/on-demand-replication.html) in the Amazon FSx for OpenZFS User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CopySnapshotAndUpdateVolume`
- CLI: `aws fsx copy-snapshot-and-update-volume`
- boto3: `copy_snapshot_and_update_volume` (client `fsx`)
- IAM actions: `fsx:CopySnapshotAndUpdateVolume`
- Idempotent

Request (`CopySnapshotAndUpdateVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `VolumeId` | string | yes | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | Specifies the ID of the volume that you are copying the snapshot to. |
| `SourceSnapshotARN` | string | yes | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `CopyStrategy` | [OpenZFSCopyStrategy](shapes-1.md#openzfscopystrategy) | no |  | Specifies the strategy to use when copying data from a snapshot to the volume.<br>- `FULL_COPY` - Copies all data from the snapshot to the volume.<br>- `INCREMENTAL_COPY` - Copies only the snapshot data that's changed since the previous replication.<br>Note:<br>`CLONE` isn't a valid copy strategy option for the `CopySnapshotAndUpdateVolume` operation. |
| `Options` | list<[UpdateOpenZFSVolumeOption](shapes-3.md#updateopenzfsvolumeoption)> | no |  | Confirms that you want to delete data on the destination volume that wasn’t there during the previous snapshot replication.<br>Your replication will fail if you don’t include an option for a specific type of data and that data is on your destination. For example, if you don’t include `DELETE_INTERMEDIATE_SNAPSHOTS` and there are intermediate snapshots on the destination, you can’t copy the snapshot.<br>- `DELETE_INTERMEDIATE_SNAPSHOTS` - Deletes snapshots on the destination volume that aren’t on the source volume.<br>- `DELETE_CLONED_VOLUMES` - Deletes snapshot clones on the destination volume that aren't on the source volume.<br>- `DELETE_INTERMEDIATE_DATA` - Overwrites snapshots on the destination volume that don’t match the source snapshot that you’re copying. |

Response (`CopySnapshotAndUpdateVolumeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeId` | string | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the volume that you copied the snapshot to. |
| `Lifecycle` | [VolumeLifecycle](shapes-3.md#volumelifecycle) |  | The lifecycle state of the destination volume. |
| `AdministrativeActions` | list<[AdministrativeAction](shapes-3.md#administrativeaction)> | length 0..50 | A list of administrative actions for the file system that are in process or waiting to be processed. Administrative actions describe changes to the Amazon FSx system. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded)

### `CreateAndAttachS3AccessPoint`

- Creates an S3 access point and attaches it to an Amazon FSx volume. For FSx for OpenZFS file systems, the volume must be hosted on a high-availability file system, either Single-AZ or Multi-AZ. For more information, see [Accessing your data using Amazon S3 access points](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/s3accesspoints-for-FSx.html) in the Amazon FSx for OpenZFS User Guide. For FSx for ONTAP file systems, see [Accessing data using Amazon S3 access points](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/s3-access-points.html) in the Amazon FSx for NetApp ONTAP User Guide.<br>The requester requires the following permissions to perform these actions:<br>- `fsx:CreateAndAttachS3AccessPoint`<br>- `s3:CreateAccessPoint`<br>- `s3:GetAccessPoint`<br>- `s3:PutAccessPointPolicy`<br>- `s3:DeleteAccessPoint`<br>The following actions are related to `CreateAndAttachS3AccessPoint`:<br>- DescribeS3AccessPointAttachments<br>- DetachAndDeleteS3AccessPoint
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateAndAttachS3AccessPoint`
- CLI: `aws fsx create-and-attach-s3-access-point`
- boto3: `create_and_attach_s3_access_point` (client `fsx`)
- IAM actions: `fsx:CreateAndAttachS3AccessPoint`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3:CreateAccessPoint`, `s3:GetAccessPoint`, `s3:PutAccessPointPolicy`, `s3:DeleteAccessPoint`

Request (`CreateAndAttachS3AccessPointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `Name` | string | yes | length 3..50; pattern `^(?=[a-z0-9])[a-z0-9-]{1,48}[a-z0-9]$` | The name you want to assign to this S3 access point. |
| `Type` | [S3AccessPointAttachmentType](shapes-2.md#s3accesspointattachmenttype) | yes |  | The type of S3 access point you want to create. Valid values are `OPENZFS` and `ONTAP`. |
| `OpenZFSConfiguration` | [CreateAndAttachS3AccessPointOpenZFSConfiguration](shapes-1.md#createandattachs3accesspointopenzfsconfiguration) | no |  | Specifies the configuration to use when creating and attaching an S3 access point to an FSx for OpenZFS volume. |
| `OntapConfiguration` | [CreateAndAttachS3AccessPointOntapConfiguration](shapes-1.md#createandattachs3accesspointontapconfiguration) | no |  |  |
| `S3AccessPoint` | [CreateAndAttachS3AccessPointS3Configuration](shapes-2.md#createandattachs3accesspoints3configuration) | no |  | Specifies the virtual private cloud (VPC) configuration if you're creating an access point that is restricted to a VPC. For more information, see [Creating access points restricted to a virtual private cloud](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/access-points-vpc.html). |

Response (`CreateAndAttachS3AccessPointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `S3AccessPointAttachment` | [S3AccessPointAttachment](shapes-2.md#s3accesspointattachment) |  | Describes the configuration of the S3 access point created. |

Errors: [`AccessPointAlreadyOwnedByYou`](shapes-1.md#accesspointalreadyownedbyyou), [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidAccessPoint`](shapes-1.md#invalidaccesspoint), [`InvalidRequest`](shapes-1.md#invalidrequest), [`TooManyAccessPoints`](shapes-2.md#toomanyaccesspoints), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation), [`VolumeNotFound`](shapes-3.md#volumenotfound)

### `CreateBackup`

- Creates a backup of an existing Amazon FSx for Windows File Server file system, Amazon FSx for Lustre file system, Amazon FSx for NetApp ONTAP volume, or Amazon FSx for OpenZFS file system. We recommend creating regular backups so that you can restore a file system or volume from a backup if an issue arises with the original file system or volume.<br>For Amazon FSx for Lustre file systems, you can create a backup only for file systems that have the following configuration:<br>- A Persistent deployment type<br>- Are not linked to a data repository<br>For more information about backups, see the following:<br>- For Amazon FSx for Lustre, see [Working with FSx for Lustre backups](https://docs.aws.amazon.com/fsx/latest/LustreGuide/using-backups-fsx.html).<br>- For Amazon FSx for Windows, see [Working with FSx for Windows backups](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/using-backups.html).<br>- For Amazon FSx for NetApp ONTAP, see [Working with FSx for NetApp ONTAP backups](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/using-backups.html).<br>- For Amazon FSx for OpenZFS, see [Working with FSx for OpenZFS backups](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/using-backups.html).<br>If a backup with the specified client request token exists and the parameters match, this operation returns the description of the existing backup. If a backup with the specified client request token exists and the parameters don't match, this operation returns `IncompatibleParameterError`. If a backup with the specified client request token doesn't exist, `CreateBackup` does the following:<br>- Creates a new Amazon FSx backup with an assigned ID, and an initial lifecycle state of `CREATING`.<br>- Returns the description of the backup.<br>By using the idempotent operation, you can retry a `CreateBackup` operation without the risk of creating an extra backup. This approach can be useful when an initial call fails in a way that makes it unclear whether a backup was created. If you use the same client request token and the initial call created a backup, the operation returns a successful result because all the parameters are the same.<br>The `CreateBackup` operation returns while the backup's lifecycle state is still `CREATING`. You can check the backup creation status by calling the [DescribeBackups](https://docs.aws.amazon.com/fsx/latest/APIReference/API_DescribeBackups.html) operation, which returns the backup state along with other information.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateBackup`
- CLI: `aws fsx create-backup`
- boto3: `create_backup` (client `fsx`)
- IAM actions: `fsx:CreateBackup`, `fsx:TagResource`
- Idempotent

Request (`CreateBackupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The ID of the file system to back up. |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` | (Optional) A string of up to 63 ASCII characters that Amazon FSx uses to ensure idempotent creation. This string is automatically filled on your behalf when you use the Command Line Interface (CLI) or an Amazon Web Services SDK. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | (Optional) The tags to apply to the backup at backup creation. The key value of the `Name` tag appears in the console as the backup name. If you have set `CopyTagsToBackups` to `true`, and you specify one or more tags using the `CreateBackup` operation, no existing file system tags are copied from the file system to the backup. |
| `VolumeId` | string | no | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | (Optional) The ID of the FSx for ONTAP volume to back up. |

Response (`CreateBackupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Backup` | [Backup](shapes-3.md#backup) |  | A description of the backup. |

Errors: [`BackupInProgress`](shapes-1.md#backupinprogress), [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation), [`VolumeNotFound`](shapes-3.md#volumenotfound)

### `CreateClusterPeer`

- Creates a cluster peer relationship between an Amazon FSx for NetApp ONTAP file system and another ONTAP cluster.<br>The `CreateClusterPeer` operation returns while the cluster peer's lifecycle state is still `CREATING`. You can check the cluster peer creation status by calling the DescribeClusterPeers operation.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateClusterPeer`
- CLI: `aws fsx create-cluster-peer`
- boto3: `create_cluster_peer` (client `fsx`)
- IAM actions: `fsx:CreateClusterPeer`, `fsx:TagResource`
- Idempotent

Request (`CreateClusterPeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | Specifies the ID of the Amazon FSx for NetApp ONTAP file system on which to create the cluster peer relationship. |
| `PeerAddresses` | list<string> | yes | length 1..288 | Specifies the IP addresses of the intercluster logical interfaces (LIFs) on the peer cluster. |
| `PassphraseSecretArn` | string | yes | length 64..1024; pattern `^arn:[^:]{1,63}:secretsmanager:[a-z0-9-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]+-[a-zA-Z0-9]{6}$` | Specifies the Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret containing the cluster peering passphrase. Store the passphrase as a plaintext secret value, not as a key-value pair. The secret must be in the same Amazon Web Services Region as the file system. You must use the same passphrase when you create the cluster peer relationship on the peer cluster. |
| `PeerClusterName` | string | no | length 1..44; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,44}$` | Specifies the name that the file system uses to identify the peer cluster. |
| `AllowedSvmMode` | [AllowedSvmMode](shapes-1.md#allowedsvmmode) | yes |  | Specifies which SVMs on the file system are preauthorized for SVM peering with the peer cluster.<br>- `ALL` – All SVMs on the file system are preauthorized. You can't specify `AllowedSvmIds` along with this property.<br>- `NONE` – No SVMs on the file system are preauthorized. You can't specify `AllowedSvmIds` along with this property.<br>- `SPECIFIED` – Only the SVMs in `AllowedSvmIds` are preauthorized. You must specify `AllowedSvmIds` along with this property. |
| `AllowedSvmIds` | list<string> | no | length 0..24 | Specifies the IDs of the SVMs on the file system that are preauthorized for SVM peering with the peer cluster. You can specify `AllowedSvmIds` only when `AllowedSvmMode` is `SPECIFIED`. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |

Response (`CreateClusterPeerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterPeer` | [ClusterPeer](shapes-2.md#clusterpeer) |  | A description of the cluster peer. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation)

### `CreateDataRepositoryAssociation`

- Creates an Amazon FSx for Lustre data repository association (DRA). A data repository association is a link between a directory on the file system and an Amazon S3 bucket or prefix. You can have a maximum of 8 data repository associations on a file system. Data repository associations are supported on all FSx for Lustre 2.12 and 2.15 file systems, excluding `scratch_1` deployment type.<br>Each data repository association must have a unique Amazon FSx file system directory and a unique S3 bucket or prefix associated with it. You can configure a data repository association for automatic import only, for automatic export only, or for both. To learn more about linking a data repository to your file system, see [Linking your file system to an S3 bucket](https://docs.aws.amazon.com/fsx/latest/LustreGuide/create-dra-linked-data-repo.html).<br>Note:<br>`CreateDataRepositoryAssociation` isn't supported on Amazon File Cache resources. To create a DRA on Amazon File Cache, use the `CreateFileCache` operation.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateDataRepositoryAssociation`
- CLI: `aws fsx create-data-repository-association`
- boto3: `create_data_repository_association` (client `fsx`)
- IAM actions: `fsx:CreateDataRepositoryAssociation`, `fsx:TagResource`
- Idempotent

Request (`CreateDataRepositoryAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` |  |
| `FileSystemPath` | string | no | length 1..4096; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,4096}$` | A path on the file system that points to a high-level directory (such as `/ns1/`) or subdirectory (such as `/ns1/subdir/`) that will be mapped 1-1 with `DataRepositoryPath`. The leading forward slash in the name is required. Two data repository associations cannot have overlapping file system paths. For example, if a data repository is associated with file system path `/ns1/`, then you cannot link another data repository with file system path `/ns1/ns2`.<br>You must specify this path when you create a data repository association. There is no default value; a request that omits it fails with a `BadRequest` error.<br>This path specifies where in your file system files will be exported from or imported to. This file system directory can be linked to only one Amazon S3 bucket, and no other S3 bucket can be linked to the directory.<br>Note:<br>If you specify only a forward slash (`/`) as the file system path, you can link only one data repository to the file system. You can only specify "/" as the file system path for the first data repository associated with a file system. |
| `DataRepositoryPath` | string | yes | length 3..4357; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{3,4357}$` | The path to the Amazon S3 data repository that will be linked to the file system. The path can be an S3 bucket or prefix in the format `s3://bucket-name/prefix/` (where `prefix` is optional). This path specifies where in the S3 data repository files will be imported from or exported to. |
| `BatchImportMetaDataOnCreate` | boolean | no |  | Set to `true` to run an import data repository task to import metadata from the data repository to the file system after the data repository association is created. Default is `false`. |
| `ImportedFileChunkSize` | integer | no | range 1..512000 | For files imported from a data repository, this value determines the stripe count and maximum amount of data per file (in MiB) stored on a single physical disk. The maximum number of disks that a single file can be striped across is limited by the total number of disks that make up the file system.<br>The default chunk size is 1,024 MiB (1 GiB) and can go as high as 512,000 MiB (500 GiB). Amazon S3 objects have a maximum size of 5 TB. |
| `S3` | [S3DataRepositoryConfiguration](shapes-2.md#s3datarepositoryconfiguration) | no |  | The configuration for an Amazon S3 data repository linked to an Amazon FSx Lustre file system with a data repository association. The configuration defines which file events (new, changed, or deleted files or directories) are automatically imported from the linked data repository to the file system or automatically exported from the file system to the data repository. |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |

Response (`CreateDataRepositoryAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Association` | [DataRepositoryAssociation](shapes-2.md#datarepositoryassociation) |  | The response object returned after the data repository association is created. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation)

### `CreateDataRepositoryTask`

- Creates an Amazon FSx for Lustre data repository task. A `CreateDataRepositoryTask` operation will fail if a data repository is not linked to the FSx file system.<br>You use import and export data repository tasks to perform bulk operations between your FSx for Lustre file system and its linked data repositories. An example of a data repository task is exporting any data and metadata changes, including POSIX metadata, to files, directories, and symbolic links (symlinks) from your FSx file system to a linked data repository.<br>You use release data repository tasks to release data from your file system for files that are exported to S3. The metadata of released files remains on the file system so users or applications can still access released files by reading the files again, which will restore data from Amazon S3 to the FSx for Lustre file system.<br>To learn more about data repository tasks, see [Data Repository Tasks](https://docs.aws.amazon.com/fsx/latest/LustreGuide/data-repository-tasks.html). To learn more about linking a data repository to your file system, see [Linking your file system to an S3 bucket](https://docs.aws.amazon.com/fsx/latest/LustreGuide/create-dra-linked-data-repo.html).
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateDataRepositoryTask`
- CLI: `aws fsx create-data-repository-task`
- boto3: `create_data_repository_task` (client `fsx`)
- IAM actions: `fsx:CreateDataRepositoryTask`, `fsx:TagResource`
- Idempotent

Request (`CreateDataRepositoryTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [DataRepositoryTaskType](shapes-1.md#datarepositorytasktype) | yes |  | Specifies the type of data repository task to create.<br>- `EXPORT_TO_REPOSITORY` tasks export from your Amazon FSx for Lustre file system to a linked data repository.<br>- `IMPORT_METADATA_FROM_REPOSITORY` tasks import metadata changes from a linked S3 bucket to your Amazon FSx for Lustre file system.<br>- `RELEASE_DATA_FROM_FILESYSTEM` tasks release files in your Amazon FSx for Lustre file system that have been exported to a linked S3 bucket and that meet your specified release criteria.<br>- `AUTO_RELEASE_DATA` tasks automatically release files from an Amazon File Cache resource. |
| `Paths` | list<string> | no | length 0..100 | A list of paths for the data repository task to use when the task is processed. If a path that you provide isn't valid, the task fails. If you don't provide paths, the default behavior is to export all files to S3 (for export tasks), import all files from S3 (for import tasks), or release all exported files that meet the last accessed time criteria (for release tasks).<br>- For export tasks, the list contains paths on the FSx for Lustre file system from which the files are exported to the Amazon S3 bucket. The default path is the file system root directory. The paths you provide need to be relative to the mount point of the file system. If the mount point is `/mnt/fsx` and `/mnt/fsx/path1` is a directory or file on the file system you want to export, then the path to provide is `path1`.<br>- For import tasks, the list contains paths in the Amazon S3 bucket from which POSIX metadata changes are imported to the FSx for Lustre file system. The path can be an S3 bucket or prefix in the format `s3://bucket-name/prefix` (where `prefix` is optional).<br>- For release tasks, the list contains directory or file paths on the FSx for Lustre file system from which to release exported files. If a directory is specified, files within the directory are released. If a file path is specified, only that file is released. To release all exported files in the file system, specify a forward slash (/) as the path.<br>Note:<br>A file must also meet the last accessed time criteria specified in for the file to be released. |
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` |  |
| `Report` | [CompletionReport](shapes-2.md#completionreport) | yes |  | Defines whether or not Amazon FSx provides a CompletionReport once the task has completed. A CompletionReport provides a detailed report on the files that Amazon FSx processed that meet the criteria specified by the `Scope` parameter. For more information, see [Working with Task Completion Reports](https://docs.aws.amazon.com/fsx/latest/LustreGuide/task-completion-report.html). |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `CapacityToRelease` | long | no | range 1..2147483647 | Specifies the amount of data to release, in GiB, by an Amazon File Cache `AUTO_RELEASE_DATA` task that automatically releases files from the cache. |
| `ReleaseConfiguration` | [ReleaseConfiguration](shapes-2.md#releaseconfiguration) | no |  | The configuration that specifies the last accessed time criteria for files that will be released from an Amazon FSx for Lustre file system. |

Response (`CreateDataRepositoryTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataRepositoryTask` | [DataRepositoryTask](shapes-2.md#datarepositorytask) |  | The description of the data repository task that you just created. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`DataRepositoryTaskExecuting`](shapes-1.md#datarepositorytaskexecuting), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation)

### `CreateFileCache`

- Creates a new Amazon File Cache resource.<br>You can use this operation with a client request token in the request that Amazon File Cache uses to ensure idempotent creation. If a cache with the specified client request token exists and the parameters match, `CreateFileCache` returns the description of the existing cache. If a cache with the specified client request token exists and the parameters don't match, this call returns `IncompatibleParameterError`. If a file cache with the specified client request token doesn't exist, `CreateFileCache` does the following:<br>- Creates a new, empty Amazon File Cache resource with an assigned ID, and an initial lifecycle state of `CREATING`.<br>- Returns the description of the cache in JSON format.<br>Note:<br>The `CreateFileCache` call returns while the cache's lifecycle state is still `CREATING`. You can check the cache creation status by calling the [DescribeFileCaches](https://docs.aws.amazon.com/fsx/latest/APIReference/API_DescribeFileCaches.html) operation, which returns the cache state along with other information.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateFileCache`
- CLI: `aws fsx create-file-cache`
- boto3: `create_file_cache` (client `fsx`)
- IAM actions: `fsx:CreateDataRepositoryAssociation`, `fsx:CreateFileCache`, `fsx:TagResource`
- Idempotent

Request (`CreateFileCacheRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` | An idempotency token for resource creation, in a string of up to 63 ASCII characters. This token is automatically filled on your behalf when you use the Command Line Interface (CLI) or an Amazon Web Services SDK.<br>By using the idempotent operation, you can retry a `CreateFileCache` operation without the risk of creating an extra cache. This approach can be useful when an initial call fails in a way that makes it unclear whether a cache was created. Examples are if a transport level timeout occurred, or your connection was reset. If you use the same client request token and the initial call created a cache, the client receives success as long as the parameters are the same. |
| `FileCacheType` | [FileCacheType](shapes-1.md#filecachetype) | yes |  | The type of cache that you're creating, which must be `LUSTRE`. |
| `FileCacheTypeVersion` | string | yes | length 1..20; pattern `^[0-9](.[0-9]*)*$` | Sets the Lustre version for the cache that you're creating, which must be `2.12`. |
| `StorageCapacity` | integer | yes | range 0..2147483647 | The storage capacity of the cache in gibibytes (GiB). Valid values are 1200 GiB, 2400 GiB, and increments of 2400 GiB. |
| `SubnetIds` | list<string> | yes | length 0..50 |  |
| `SecurityGroupIds` | list<string> | no | length 0..50 | A list of IDs specifying the security groups to apply to all network interfaces created for Amazon File Cache access. This list isn't returned in later requests to describe the cache. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `CopyTagsToDataRepositoryAssociations` | boolean | no |  | A boolean flag indicating whether tags for the cache should be copied to data repository associations. This value defaults to false. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^.{1,2048}$` | Specifies the ID of the Key Management Service (KMS) key to use for encrypting data on an Amazon File Cache. If a `KmsKeyId` isn't specified, the Amazon FSx-managed KMS key for your account is used. For more information, see [Encrypt](https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html) in the Key Management Service API Reference. |
| `LustreConfiguration` | [CreateFileCacheLustreConfiguration](shapes-1.md#createfilecachelustreconfiguration) | no |  | The configuration for the Amazon File Cache resource being created. |
| `DataRepositoryAssociations` | list<[FileCacheDataRepositoryAssociation](shapes-1.md#filecachedatarepositoryassociation)> | no | length 0..8 | A list of up to 8 configurations for data repository associations (DRAs) to be created during the cache creation. The DRAs link the cache to either an Amazon S3 data repository or a Network File System (NFS) data repository that supports the NFSv3 protocol.<br>The DRA configurations must meet the following requirements:<br>- All configurations on the list must be of the same data repository type, either all S3 or all NFS. A cache can't link to different data repository types at the same time.<br>- An NFS DRA must link to an NFS file system that supports the NFSv3 protocol.<br>DRA automatic import and automatic export is not supported. |

Response (`CreateFileCacheResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileCache` | [FileCacheCreating](shapes-2.md#filecachecreating) |  | A description of the cache that was created. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidNetworkSettings`](shapes-1.md#invalidnetworksettings), [`InvalidPerUnitStorageThroughput`](shapes-1.md#invalidperunitstoragethroughput), [`MissingFileCacheConfiguration`](shapes-1.md#missingfilecacheconfiguration), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded)

### `CreateFileSystem`

- Creates a new, empty Amazon FSx file system. You can create the following supported Amazon FSx file systems using the `CreateFileSystem` API operation:<br>- Amazon FSx for Lustre<br>- Amazon FSx for NetApp ONTAP<br>- Amazon FSx for OpenZFS<br>- Amazon FSx for Windows File Server<br>This operation requires a client request token in the request that Amazon FSx uses to ensure idempotent creation. This means that calling the operation multiple times with the same client request token has no effect. By using the idempotent operation, you can retry a `CreateFileSystem` operation without the risk of creating an extra file system. This approach can be useful when an initial call fails in a way that makes it unclear whether a file system was created. Examples are if a transport level timeout occurred, or your connection was reset. If you use the same client request token and the initial call created a file system, the client receives success as long as the parameters are the same.<br>If a file system with the specified client request token exists and the parameters match, `CreateFileSystem` returns the description of the existing file system. If a file system with the specified client request token exists and the parameters don't match, this call returns `IncompatibleParameterError`. If a file system with the specified client request token doesn't exist, `CreateFileSystem` does the following:<br>- Creates a new, empty Amazon FSx file system with an assigned ID, and an initial lifecycle state of `CREATING`.<br>- Returns the description of the file system in JSON format.<br>Note:<br>The `CreateFileSystem` call returns while the file system's lifecycle state is still `CREATING`. You can check the file-system creation status by calling the [DescribeFileSystems](https://docs.aws.amazon.com/fsx/latest/APIReference/API_DescribeFileSystems.html) operation, which returns the file system state along with other information.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateFileSystem`
- CLI: `aws fsx create-file-system`
- boto3: `create_file_system` (client `fsx`)
- IAM actions: `fsx:CreateFileSystem`, `fsx:TagResource`

Request (`CreateFileSystemRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` | A string of up to 63 ASCII characters that Amazon FSx uses to ensure idempotent creation. This string is automatically filled on your behalf when you use the Command Line Interface (CLI) or an Amazon Web Services SDK. |
| `FileSystemType` | [FileSystemType](shapes-1.md#filesystemtype) | yes |  | The type of Amazon FSx file system to create. Valid values are `WINDOWS`, `LUSTRE`, `ONTAP`, and `OPENZFS`. |
| `StorageCapacity` | integer | no | range 0..2147483647 | Sets the storage capacity of the file system that you're creating, in gibibytes (GiB).<br>FSx for Lustre file systems - The amount of storage capacity that you can configure depends on the value that you set for `StorageType` and the Lustre `DeploymentType`, as follows:<br>- For `SCRATCH_2`, `PERSISTENT_2`, and `PERSISTENT_1` deployment types using SSD storage type, the valid values are 1200 GiB, 2400 GiB, and increments of 2400 GiB.<br>- For `PERSISTENT_1` HDD file systems, valid values are increments of 6000 GiB for 12 MB/s/TiB file systems and increments of 1800 GiB for 40 MB/s/TiB file systems.<br>- For `SCRATCH_1` deployment type, valid values are 1200 GiB, 2400 GiB, and increments of 3600 GiB.<br>FSx for ONTAP file systems - The amount of storage capacity that you can configure depends on the value of the `HAPairs` property. The minimum value is calculated as 1,024 \* `HAPairs` and the maximum is calculated as 524,288 \* `HAPairs`.<br>FSx for OpenZFS file systems - The amount of storage capacity that you can configure is from 64 GiB up to 524,288 GiB (512 TiB).<br>FSx for Windows File Server file systems - The amount of storage capacity that you can configure depends on the value that you set for `StorageType` as follows:<br>- For SSD storage, valid values are 32 GiB-65,536 GiB (64 TiB).<br>- For HDD storage, valid values are 2000 GiB-65,536 GiB (64 TiB). |
| `StorageType` | [StorageType](shapes-2.md#storagetype) | no |  | Sets the storage class for the file system that you're creating. Valid values are `SSD`, `HDD`, and `INTELLIGENT_TIERING`.<br>- Set to `SSD` to use solid state drive storage. SSD is supported on all Windows, Lustre, ONTAP, and OpenZFS deployment types.<br>- Set to `HDD` to use hard disk drive storage, which is supported on `SINGLE_AZ_2` and `MULTI_AZ_1` Windows file system deployment types, and on `PERSISTENT_1` Lustre file system deployment types.<br>- Set to `INTELLIGENT_TIERING` to use fully elastic, intelligently-tiered storage. Intelligent-Tiering is only available for OpenZFS file systems with the Multi-AZ deployment type and for Lustre file systems with the Persistent_2 deployment type.<br>Default value is `SSD`. For more information, see [Storage type options](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/optimize-fsx-costs.html#storage-type-options) in the FSx for Windows File Server User Guide, [FSx for Lustre storage classes](https://docs.aws.amazon.com/fsx/latest/LustreGuide/using-fsx-lustre.html#lustre-storage-classes) in the FSx for Lustre User Guide, and [Working with Intelligent-Tiering](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/performance-intelligent-tiering) in the Amazon FSx for OpenZFS User Guide. |
| `SubnetIds` | list<string> | yes | length 0..50 | Specifies the IDs of the subnets that the file system will be accessible from. For Windows and ONTAP `MULTI_AZ_1` deployment types,provide exactly two subnet IDs, one for the preferred file server and one for the standby file server. You specify one of these subnets as the preferred subnet using the `WindowsConfiguration > PreferredSubnetID` or `OntapConfiguration > PreferredSubnetID` properties. For more information about Multi-AZ file system configuration, see [Availability and durability: Single-AZ and Multi-AZ file systems](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/high-availability-multiAZ.html) in the Amazon FSx for Windows User Guide and [Availability and durability](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/high-availability-multiAZ.html) in the Amazon FSx for ONTAP User Guide.<br>For Windows `SINGLE_AZ_1` and `SINGLE_AZ_2` and all Lustre deployment types, provide exactly one subnet ID. The file server is launched in that subnet's Availability Zone. |
| `SecurityGroupIds` | list<string> | no | length 0..50 | A list of IDs specifying the security groups to apply to all network interfaces created for file system access. This list isn't returned in later requests to describe the file system.<br>Important:<br>You must specify a security group if you are creating a Multi-AZ FSx for ONTAP file system in a VPC subnet that has been shared with you. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | The tags to apply to the file system that's being created. The key value of the `Name` tag appears in the console as the file system name. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^.{1,2048}$` |  |
| `WindowsConfiguration` | [CreateFileSystemWindowsConfiguration](shapes-3.md#createfilesystemwindowsconfiguration) | no |  | The Microsoft Windows configuration for the file system that's being created. |
| `LustreConfiguration` | [CreateFileSystemLustreConfiguration](shapes-1.md#createfilesystemlustreconfiguration) | no |  |  |
| `OntapConfiguration` | [CreateFileSystemOntapConfiguration](shapes-1.md#createfilesystemontapconfiguration) | no |  |  |
| `FileSystemTypeVersion` | string | no | length 1..20; pattern `^[0-9](.[0-9]*)*$` | For FSx for Lustre file systems, sets the Lustre version for the file system that you're creating. Valid values are `2.10`, `2.12`, and `2.15`:<br>- `2.10` is supported by the Scratch and Persistent_1 Lustre deployment types.<br>- `2.12` is supported by all Lustre deployment types, except for `PERSISTENT_2` with a metadata configuration mode.<br>- `2.15` is supported by all Lustre deployment types and is recommended for all new file systems.<br>Default value is `2.10`, except for the following deployments:<br>- Default value is `2.12` when `DeploymentType` is set to `PERSISTENT_2` without a metadata configuration mode.<br>- Default value is `2.15` when `DeploymentType` is set to `PERSISTENT_2` with a metadata configuration mode. |
| `OpenZFSConfiguration` | [CreateFileSystemOpenZFSConfiguration](shapes-2.md#createfilesystemopenzfsconfiguration) | no |  | The OpenZFS configuration for the file system that's being created. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The network type of the Amazon FSx file system that you are creating. Valid values are `IPV4` (which supports IPv4 only) and `DUAL` (for dual-stack mode, which supports both IPv4 and IPv6). The default is `IPV4`. Supported for FSx for OpenZFS, FSx for ONTAP, and FSx for Windows File Server file systems. |

Response (`CreateFileSystemResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileSystem` | [FileSystem](shapes-3.md#filesystem) |  | The configuration of the file system that was created. |

Errors: [`ActiveDirectoryError`](shapes-1.md#activedirectoryerror), [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidExportPath`](shapes-1.md#invalidexportpath), [`InvalidImportPath`](shapes-1.md#invalidimportpath), [`InvalidNetworkSettings`](shapes-1.md#invalidnetworksettings), [`InvalidPerUnitStorageThroughput`](shapes-1.md#invalidperunitstoragethroughput), [`MissingFileSystemConfiguration`](shapes-1.md#missingfilesystemconfiguration), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded)

### `CreateFileSystemFromBackup`

- Creates a new Amazon FSx for Lustre, Amazon FSx for Windows File Server, or Amazon FSx for OpenZFS file system from an existing Amazon FSx backup.<br>If a file system with the specified client request token exists and the parameters match, this operation returns the description of the file system. If a file system with the specified client request token exists but the parameters don't match, this call returns `IncompatibleParameterError`. If a file system with the specified client request token doesn't exist, this operation does the following:<br>- Creates a new Amazon FSx file system from backup with an assigned ID, and an initial lifecycle state of `CREATING`.<br>- Returns the description of the file system.<br>Parameters like the Active Directory, default share name, automatic backup, and backup settings default to the parameters of the file system that was backed up, unless overridden. You can explicitly supply other settings.<br>By using the idempotent operation, you can retry a `CreateFileSystemFromBackup` call without the risk of creating an extra file system. This approach can be useful when an initial call fails in a way that makes it unclear whether a file system was created. Examples are if a transport level timeout occurred, or your connection was reset. If you use the same client request token and the initial call created a file system, the client receives a success message as long as the parameters are the same.<br>Note:<br>The `CreateFileSystemFromBackup` call returns while the file system's lifecycle state is still `CREATING`. You can check the file-system creation status by calling the [DescribeFileSystems](https://docs.aws.amazon.com/fsx/latest/APIReference/API_DescribeFileSystems.html) operation, which returns the file system state along with other information.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateFileSystemFromBackup`
- CLI: `aws fsx create-file-system-from-backup`
- boto3: `create_file_system_from_backup` (client `fsx`)
- IAM actions: `fsx:CreateFileSystemFromBackup`, `fsx:TagResource`

Request (`CreateFileSystemFromBackupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupId` | string | yes | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` |  |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` | A string of up to 63 ASCII characters that Amazon FSx uses to ensure idempotent creation. This string is automatically filled on your behalf when you use the Command Line Interface (CLI) or an Amazon Web Services SDK. |
| `SubnetIds` | list<string> | yes | length 0..50 | Specifies the IDs of the subnets that the file system will be accessible from. For Windows `MULTI_AZ_1` file system deployment types, provide exactly two subnet IDs, one for the preferred file server and one for the standby file server. You specify one of these subnets as the preferred subnet using the `WindowsConfiguration > PreferredSubnetID` property.<br>Windows `SINGLE_AZ_1` and `SINGLE_AZ_2` file system deployment types, Lustre file systems, and OpenZFS file systems provide exactly one subnet ID. The file server is launched in that subnet's Availability Zone. |
| `SecurityGroupIds` | list<string> | no | length 0..50 | A list of IDs for the security groups that apply to the specified network interfaces created for file system access. These security groups apply to all network interfaces. This value isn't returned in later `DescribeFileSystem` requests. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | The tags to be applied to the file system at file system creation. The key value of the `Name` tag appears in the console as the file system name. |
| `WindowsConfiguration` | [CreateFileSystemWindowsConfiguration](shapes-3.md#createfilesystemwindowsconfiguration) | no |  | The configuration for this Microsoft Windows file system. |
| `LustreConfiguration` | [CreateFileSystemLustreConfiguration](shapes-1.md#createfilesystemlustreconfiguration) | no |  |  |
| `StorageType` | [StorageType](shapes-2.md#storagetype) | no |  | Sets the storage type for the Windows, OpenZFS, or Lustre file system that you're creating from a backup. Valid values are `SSD`, `HDD`, and `INTELLIGENT_TIERING`.<br>- Set to `SSD` to use solid state drive storage. SSD is supported on all Windows and OpenZFS deployment types.<br>- Set to `HDD` to use hard disk drive storage. HDD is supported on `SINGLE_AZ_2` and `MULTI_AZ_1` FSx for Windows File Server file system deployment types.<br>- Set to `INTELLIGENT_TIERING` to use fully elastic, intelligently-tiered storage. Intelligent-Tiering is only available for OpenZFS file systems with the Multi-AZ deployment type and for Lustre file systems with the Persistent_2 deployment type.<br>The default value is `SSD`.<br>Note:<br>HDD and SSD storage types have different minimum storage capacity requirements. A restored file system's storage capacity is tied to the file system that was backed up. You can create a file system that uses HDD storage from a backup of a file system that used SSD storage if the original SSD file system had a storage capacity of at least 2000 GiB. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^.{1,2048}$` |  |
| `FileSystemTypeVersion` | string | no | length 1..20; pattern `^[0-9](.[0-9]*)*$` | Sets the version for the Amazon FSx for Lustre file system that you're creating from a backup. Valid values are `2.10`, `2.12`, and `2.15`.<br>You can enter a Lustre version that is newer than the backup's `FileSystemTypeVersion` setting. If you don't enter a newer Lustre version, it defaults to the backup's setting. |
| `OpenZFSConfiguration` | [CreateFileSystemOpenZFSConfiguration](shapes-2.md#createfilesystemopenzfsconfiguration) | no |  | The OpenZFS configuration for the file system that's being created. |
| `StorageCapacity` | integer | no | range 0..2147483647 | Sets the storage capacity of the OpenZFS file system that you're creating from a backup, in gibibytes (GiB). Valid values are from 64 GiB up to 524,288 GiB (512 TiB). However, the value that you specify must be equal to or greater than the backup's storage capacity value. If you don't use the `StorageCapacity` parameter, the default is the backup's `StorageCapacity` value.<br>If used to create a file system other than OpenZFS, you must provide a value that matches the backup's `StorageCapacity` value. If you provide any other value, Amazon FSx responds with an HTTP status code 400 Bad Request. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | Sets the network type for the Amazon FSx for OpenZFS file system that you're creating from a backup. |

Response (`CreateFileSystemFromBackupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileSystem` | [FileSystem](shapes-3.md#filesystem) |  | A description of the file system. |

Errors: [`ActiveDirectoryError`](shapes-1.md#activedirectoryerror), [`BackupNotFound`](shapes-1.md#backupnotfound), [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidNetworkSettings`](shapes-1.md#invalidnetworksettings), [`InvalidPerUnitStorageThroughput`](shapes-1.md#invalidperunitstoragethroughput), [`MissingFileSystemConfiguration`](shapes-1.md#missingfilesystemconfiguration), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded)

### `CreateSnapmirrorPolicy`

- Creates a SnapMirror policy for an Amazon FSx for NetApp ONTAP file system or storage virtual machine (SVM). A SnapMirror policy defines how the SnapMirror relationships that use the policy replicate data, including which snapshots to transfer, the maximum number of snapshots to retain on the destination volume, and when to transfer data.<br>The `CreateSnapmirrorPolicy` operation returns while the SnapMirror policy's lifecycle state is still `CREATING`. You can check the SnapMirror policy creation status by calling the DescribeSnapmirrorPolicies operation.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateSnapmirrorPolicy`
- CLI: `aws fsx create-snapmirror-policy`
- boto3: `create_snapmirror_policy` (client `fsx`)
- IAM actions: `fsx:CreateSnapmirrorPolicy`, `fsx:TagResource`
- Idempotent

Request (`CreateSnapmirrorPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | Specifies the ID of the Amazon FSx for NetApp ONTAP file system on which to create the SnapMirror policy. You must specify either a `FileSystemId` or a `StorageVirtualMachineId`, but not both. |
| `StorageVirtualMachineId` | string | no | length 21..21; pattern `^(svm-[0-9a-f]{17,})$` | Specifies the ID of the SVM on which to create the SnapMirror policy. You must specify either a `FileSystemId` or a `StorageVirtualMachineId`, but not both. |
| `Name` | string | yes | length 1..256 | Specifies the name of the SnapMirror policy. |
| `SnapshotCopyMode` | [SnapmirrorPolicySnapshotCopyMode](shapes-2.md#snapmirrorpolicysnapshotcopymode) | no |  | Specifies which snapshots SnapMirror transfers to the destination volume:<br>- `COPY_ALL_SOURCE_SNAPSHOTS` – SnapMirror copies all snapshots of the source volume to the destination volume on a transfer. You can't specify `RetentionRules` along with this property.<br>- `COPY_LATEST_SOURCE_SNAPSHOT` – SnapMirror copies the latest snapshot of the source volume to the destination volume on a transfer. You can't specify `RetentionRules` along with this property.<br>- `NO_CREATE_SNAPSHOT_ON_SOURCE` – SnapMirror doesn't create a snapshot on the source volume at beginning of an update or resync operation. You must specify `RetentionRules` along with this property.<br>If you don't specify a `SnapshotCopyMode`, SnapMirror creates a new snapshot of the source volume and copies it, along with any snapshots that match `RetentionRules`, to the destination volume on a transfer. `RetentionRules` is optional. |
| `RetentionRules` | list<[SnapmirrorPolicyRetentionRule](shapes-2.md#snapmirrorpolicyretentionrule)> | no | length 0..10 | Specifies the rules that determine which snapshots SnapMirror retains on the destination volume, based on their SnapMirror labels. |
| `TransferSchedule` | string | no | length 0..256; pattern `^[a-zA-Z0-9_:.-]{0,256}$` | Specifies the name of the ONTAP schedule that determines when SnapMirror transfers data. |
| `NetworkCompressionEnabled` | boolean | no |  | Specifies whether SnapMirror compresses data when it transfers the data over the network. This value defaults to `false`. |
| `ThrottleInKbps` | long | no | range 0.. | Specifies the maximum bandwidth, in kilobytes per second (KBps), that SnapMirror uses to transfer data. A value of `0` means that the bandwidth is unlimited. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |

Response (`CreateSnapmirrorPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapmirrorPolicy` | [SnapmirrorPolicy](shapes-2.md#snapmirrorpolicy) |  | A description of the SnapMirror policy. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`StorageVirtualMachineNotFound`](shapes-2.md#storagevirtualmachinenotfound)

### `CreateSnapmirrorRelationship`

- Creates a SnapMirror relationship that replicates data from a source volume to a destination volume on an Amazon FSx for NetApp ONTAP file system.<br>The `CreateSnapmirrorRelationship` operation returns while the SnapMirror relationship's lifecycle state is still `CREATING`. You can check the SnapMirror relationship creation status by calling the DescribeSnapmirrorRelationships operation.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateSnapmirrorRelationship`
- CLI: `aws fsx create-snapmirror-relationship`
- boto3: `create_snapmirror_relationship` (client `fsx`)
- IAM actions: `fsx:CreateSnapmirrorRelationship`, `fsx:TagResource`
- Idempotent

Request (`CreateSnapmirrorRelationshipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `Source` | [CreateSnapmirrorSource](shapes-1.md#createsnapmirrorsource) | yes |  | Specifies the source endpoint of the SnapMirror relationship. |
| `Destination` | [CreateSnapmirrorDestination](shapes-1.md#createsnapmirrordestination) | yes |  | Specifies the destination endpoint of the SnapMirror relationship. |
| `PolicyId` | string | no | pattern `^(snapmirrorpol-[0-9a-f]{17})$` | Specifies the ID of the SnapMirror policy that the SnapMirror relationship uses. |
| `TransferSchedule` | string | no | length 0..256; pattern `^[a-zA-Z0-9_:.-]{0,256}$` | Specifies the name of the ONTAP schedule that determines when SnapMirror transfers data for the relationship. This schedule overrides the transfer schedule of the SnapMirror policy. |
| `ThrottleInKbps` | long | no | range 0.. | Specifies the maximum bandwidth, in kilobytes per second (KBps), that SnapMirror uses to transfer data for the relationship. A value of `0` means that the bandwidth is unlimited. This value overrides the throttle of the SnapMirror policy. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |

Response (`CreateSnapmirrorRelationshipResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapmirrorRelationship` | [SnapmirrorRelationship](shapes-2.md#snapmirrorrelationship) |  | A description of the SnapMirror relationship. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation), [`VolumeNotFound`](shapes-3.md#volumenotfound)

### `CreateSnapshot`

- Creates a snapshot of an existing Amazon FSx for OpenZFS or Amazon FSx for NetApp ONTAP volume. With snapshots, you can easily undo file changes and compare file versions by restoring the volume to a previous version.<br>If a snapshot with the specified client request token exists, and the parameters match, this operation returns the description of the existing snapshot. If a snapshot with the specified client request token exists, and the parameters don't match, this operation returns `IncompatibleParameterError`. If a snapshot with the specified client request token doesn't exist, `CreateSnapshot` does the following:<br>- Creates a new snapshot with an assigned ID, and an initial lifecycle state of `CREATING`.<br>- Returns the description of the snapshot.<br>By using the idempotent operation, you can retry a `CreateSnapshot` operation without the risk of creating an extra snapshot. This approach can be useful when an initial call fails in a way that makes it unclear whether a snapshot was created. If you use the same client request token and the initial call created a snapshot, the operation returns a successful result because all the parameters are the same.<br>The `CreateSnapshot` operation returns while the snapshot's lifecycle state is still `CREATING`. You can check the snapshot creation status by calling the [DescribeSnapshots](https://docs.aws.amazon.com/fsx/latest/APIReference/API_DescribeSnapshots.html) operation, which returns the snapshot state along with other information.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateSnapshot`
- CLI: `aws fsx create-snapshot`
- boto3: `create_snapshot` (client `fsx`)
- IAM actions: `fsx:CreateSnapshot`, `fsx:TagResource`
- Idempotent

Request (`CreateSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `Name` | string | yes | length 1..203; pattern `^[a-zA-Z0-9_:.-]{1,203}$` | The name of the snapshot. |
| `VolumeId` | string | yes | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the volume that you are taking a snapshot of. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `OntapConfiguration` | [CreateOntapSnapshotConfiguration](shapes-1.md#createontapsnapshotconfiguration) | no |  | Specifies the configuration to use when creating the ONTAP snapshot. |

Response (`CreateSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-3.md#snapshot) |  | A description of the snapshot. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`VolumeNotFound`](shapes-3.md#volumenotfound)

### `CreateSnapshotPolicy`

- Creates a snapshot policy for an Amazon FSx for NetApp ONTAP file system or storage virtual machine (SVM). A snapshot policy defines the schedules on which ONTAP automatically creates snapshots of the volumes that use the policy, and the maximum number of snapshots to retain for each schedule.<br>The `CreateSnapshotPolicy` operation returns while the snapshot policy's lifecycle state is still `CREATING`. You can check the snapshot policy creation status by calling the DescribeSnapshotPolicies operation.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateSnapshotPolicy`
- CLI: `aws fsx create-snapshot-policy`
- boto3: `create_snapshot_policy` (client `fsx`)
- IAM actions: `fsx:CreateSnapshotPolicy`, `fsx:TagResource`
- Idempotent

Request (`CreateSnapshotPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | Specifies the ID of the Amazon FSx for NetApp ONTAP file system on which to create the snapshot policy. You must specify either a `FileSystemId` or a `StorageVirtualMachineId`, but not both. |
| `StorageVirtualMachineId` | string | no | length 21..21; pattern `^(svm-[0-9a-f]{17,})$` | Specifies the ID of the SVM on which to create the snapshot policy. You must specify either a `FileSystemId` or a `StorageVirtualMachineId`, but not both. |
| `Name` | string | yes | length 1..255 | Specifies the name of the snapshot policy. |
| `Enabled` | boolean | no |  | Specifies whether the snapshot policy is enabled. This value defaults to `true`. |
| `Schedules` | list<[SnapshotPolicySchedule](shapes-2.md#snapshotpolicyschedule)> | yes | length 1..5 | Specifies the schedules on which ONTAP creates snapshots for the snapshot policy. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |

Response (`CreateSnapshotPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotPolicy` | [SnapshotPolicy](shapes-2.md#snapshotpolicy) |  | A description of the snapshot policy. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`StorageVirtualMachineNotFound`](shapes-2.md#storagevirtualmachinenotfound)

### `CreateStorageVirtualMachine`

- Creates a storage virtual machine (SVM) for an Amazon FSx for ONTAP file system.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateStorageVirtualMachine`
- CLI: `aws fsx create-storage-virtual-machine`
- boto3: `create_storage_virtual_machine` (client `fsx`)
- IAM actions: `fsx:CreateStorageVirtualMachine`, `fsx:TagResource`

Request (`CreateStorageVirtualMachineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActiveDirectoryConfiguration` | [CreateSvmActiveDirectoryConfiguration](shapes-2.md#createsvmactivedirectoryconfiguration) | no |  | Describes the self-managed Microsoft Active Directory to which you want to join the SVM. Joining an Active Directory provides user authentication and access control for SMB clients, including Microsoft Windows and macOS clients accessing the file system. |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` |  |
| `Name` | string | yes | length 1..47; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,47}$` | The name of the SVM. |
| `SvmAdminPassword` | string | no | length 8..50; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{8,50}$`; sensitive | The password to use when managing the SVM using the NetApp ONTAP CLI or REST API. If you do not specify a password, you can still use the file system's `fsxadmin` user to manage the SVM. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `RootVolumeSecurityStyle` | [StorageVirtualMachineRootVolumeSecurityStyle](shapes-2.md#storagevirtualmachinerootvolumesecuritystyle) | no |  | The security style of the root volume of the SVM. Specify one of the following values:<br>- `UNIX` if the file system is managed by a UNIX administrator, the majority of users are NFS clients, and an application accessing the data uses a UNIX user as the service account.<br>- `NTFS` if the file system is managed by a Microsoft Windows administrator, the majority of users are SMB clients, and an application accessing the data uses a Microsoft Windows user as the service account.<br>- `MIXED` This is an advanced setting. For more information, see [Volume security style](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/volume-security-style.html) in the Amazon FSx for NetApp ONTAP User Guide. |

Response (`CreateStorageVirtualMachineResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StorageVirtualMachine` | [StorageVirtualMachine](shapes-2.md#storagevirtualmachine) |  | Returned after a successful `CreateStorageVirtualMachine` operation; describes the SVM just created. |

Errors: [`ActiveDirectoryError`](shapes-1.md#activedirectoryerror), [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation)

### `CreateStorageVirtualMachinePeer`

- Creates a storage virtual machine (SVM) peer relationship between an SVM on an Amazon FSx for NetApp ONTAP file system and another SVM.<br>The `CreateStorageVirtualMachinePeer` operation returns while the SVM peer's lifecycle state is still `CREATING`. You can check the SVM peer creation status by calling the DescribeStorageVirtualMachinePeers operation.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateStorageVirtualMachinePeer`
- CLI: `aws fsx create-storage-virtual-machine-peer`
- boto3: `create_storage_virtual_machine_peer` (client `fsx`)
- IAM actions: `fsx:CreateStorageVirtualMachinePeer`, `fsx:TagResource`
- Idempotent

Request (`CreateStorageVirtualMachinePeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `StorageVirtualMachineId` | string | yes | length 21..21; pattern `^(svm-[0-9a-f]{17,})$` | Specifies the ID of the SVM on which to create the SVM peer relationship. |
| `PeerSvmName` | string | yes | length 1..47; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,47}$` | Specifies the name of the SVM to peer with. |
| `PeerClusterName` | string | no | length 1..44; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,44}$` | Specifies the name of the peer cluster that the peer SVM is on. |
| `Applications` | list<[StorageVirtualMachinePeerApplication](shapes-2.md#storagevirtualmachinepeerapplication)> | yes | length 1..4 | Specifies the applications that the SVM peer relationship authorizes. |
| `PeerSvmAlias` | string | no | length 1..41; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,41}$` | Specifies the name that the local cluster uses to identify the peer SVM. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |

Response (`CreateStorageVirtualMachinePeerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StorageVirtualMachinePeer` | [StorageVirtualMachinePeer](shapes-2.md#storagevirtualmachinepeer) |  | A description of the SVM peer. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`StorageVirtualMachineNotFound`](shapes-2.md#storagevirtualmachinenotfound), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation)

### `CreateVolume`

- Creates an FSx for ONTAP or Amazon FSx for OpenZFS storage volume.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateVolume`
- CLI: `aws fsx create-volume`
- boto3: `create_volume` (client `fsx`)
- IAM actions: `fsx:CreateVolume`, `fsx:TagResource`

Request (`CreateVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `VolumeType` | [VolumeType](shapes-3.md#volumetype) | yes |  | Specifies the type of volume to create; `ONTAP` and `OPENZFS` are the only valid volume types. |
| `Name` | string | yes | length 1..203; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,203}$` | Specifies the name of the volume that you're creating. |
| `OntapConfiguration` | [CreateOntapVolumeConfiguration](shapes-3.md#createontapvolumeconfiguration) | no |  | Specifies the configuration to use when creating the ONTAP volume. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `OpenZFSConfiguration` | [CreateOpenZFSVolumeConfiguration](shapes-2.md#createopenzfsvolumeconfiguration) | no |  | Specifies the configuration to use when creating the OpenZFS volume. |

Response (`CreateVolumeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Volume` | [Volume](shapes-3.md#volume) |  | Returned after a successful `CreateVolume` API operation, describing the volume just created. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`MissingVolumeConfiguration`](shapes-1.md#missingvolumeconfiguration), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`StorageVirtualMachineNotFound`](shapes-2.md#storagevirtualmachinenotfound), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation), [`VolumeNotFound`](shapes-3.md#volumenotfound)

### `CreateVolumeFromBackup`

- Creates a new Amazon FSx for NetApp ONTAP volume from an existing Amazon FSx volume backup.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.CreateVolumeFromBackup`
- CLI: `aws fsx create-volume-from-backup`
- boto3: `create_volume_from_backup` (client `fsx`)
- IAM actions: `fsx:CreateVolumeFromBackup`, `fsx:TagResource`

Request (`CreateVolumeFromBackupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupId` | string | yes | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` |  |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `Name` | string | yes | length 1..203; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,203}$` | The name of the new volume you're creating. |
| `OntapConfiguration` | [CreateOntapVolumeConfiguration](shapes-3.md#createontapvolumeconfiguration) | no |  | Specifies the configuration of the ONTAP volume that you are creating. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |

Response (`CreateVolumeFromBackupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Volume` | [Volume](shapes-3.md#volume) |  | Returned after a successful `CreateVolumeFromBackup` API operation, describing the volume just created. |

Errors: [`BackupNotFound`](shapes-1.md#backupnotfound), [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`MissingVolumeConfiguration`](shapes-1.md#missingvolumeconfiguration), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`StorageVirtualMachineNotFound`](shapes-2.md#storagevirtualmachinenotfound)

### `DeleteBackup`

- Deletes an Amazon FSx backup. After deletion, the backup no longer exists, and its data is gone.<br>The `DeleteBackup` call returns instantly. The backup won't show up in later `DescribeBackups` calls.<br>Important:<br>The data in a deleted backup is also deleted and can't be recovered by any means.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DeleteBackup`
- CLI: `aws fsx delete-backup`
- boto3: `delete_backup` (client `fsx`)
- IAM actions: `fsx:DeleteBackup`
- Idempotent

Request (`DeleteBackupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupId` | string | yes | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` | The ID of the backup that you want to delete. |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` | A string of up to 63 ASCII characters that Amazon FSx uses to ensure idempotent deletion. This parameter is automatically filled on your behalf when using the CLI or SDK. |

Response (`DeleteBackupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BackupId` | string | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` | The ID of the backup that was deleted. |
| `Lifecycle` | [BackupLifecycle](shapes-1.md#backuplifecycle) |  | The lifecycle status of the backup. If the `DeleteBackup` operation is successful, the status is `DELETED`. |

Errors: [`BackupBeingCopied`](shapes-1.md#backupbeingcopied), [`BackupInProgress`](shapes-1.md#backupinprogress), [`BackupNotFound`](shapes-1.md#backupnotfound), [`BackupRestoring`](shapes-1.md#backuprestoring), [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror)

Example from the model (`smithy.api#examples` of `DeleteBackup`, lines 6335-6345 of the model file, verbatim): To delete a backup

```json
          {
            "title": "To delete a backup",
            "documentation": "This operation deletes an Amazon FSx file system backup.",
            "input": {
              "BackupId": "backup-03e3c82e0183b7b6b"
            },
            "output": {
              "BackupId": "backup-03e3c82e0183b7b6b",
              "Lifecycle": "DELETED"
            }
          }
```

### `DeleteClusterPeer`

- Deletes an Amazon FSx for NetApp ONTAP cluster peer relationship.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DeleteClusterPeer`
- CLI: `aws fsx delete-cluster-peer`
- boto3: `delete_cluster_peer` (client `fsx`)
- IAM actions: `fsx:DeleteClusterPeer`
- Idempotent

Request (`DeleteClusterPeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `ClusterPeerId` | string | yes | pattern `^(clusterpeer-[0-9a-f]{17})$` | The ID of the cluster peer that you are deleting. |

Response (`DeleteClusterPeerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterPeerId` | string | pattern `^(clusterpeer-[0-9a-f]{17})$` | The ID of the cluster peer that's being deleted. |
| `Lifecycle` | [ClusterPeerLifecycle](shapes-1.md#clusterpeerlifecycle) |  | The lifecycle state of the cluster peer being deleted. If the `DeleteClusterPeer` operation is successful, this value is `DELETING`. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`ClusterPeerNotFound`](shapes-1.md#clusterpeernotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror)

### `DeleteDataRepositoryAssociation`

- Deletes a data repository association on an Amazon FSx for Lustre file system. Deleting the data repository association unlinks the file system from the Amazon S3 bucket. When deleting a data repository association, you have the option of deleting the data in the file system that corresponds to the data repository association. Data repository associations are supported on all FSx for Lustre 2.12 and 2.15 file systems, excluding `scratch_1` deployment type.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DeleteDataRepositoryAssociation`
- CLI: `aws fsx delete-data-repository-association`
- boto3: `delete_data_repository_association` (client `fsx`)
- IAM actions: `fsx:DeleteDataRepositoryAssociation`
- Idempotent

Request (`DeleteDataRepositoryAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | yes | length 13..23; pattern `^(dra-[0-9a-f]{8,})$` | The ID of the data repository association that you want to delete. |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `DeleteDataInFileSystem` | boolean | no |  | Set to `true` to delete the data in the file system that corresponds to the data repository association. |

Response (`DeleteDataRepositoryAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationId` | string | length 13..23; pattern `^(dra-[0-9a-f]{8,})$` | The ID of the data repository association being deleted. |
| `Lifecycle` | [DataRepositoryLifecycle](shapes-1.md#datarepositorylifecycle) |  | Describes the lifecycle state of the data repository association being deleted. |
| `DeleteDataInFileSystem` | boolean |  | Indicates whether data in the file system that corresponds to the data repository association is being deleted. Default is `false`. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`DataRepositoryAssociationNotFound`](shapes-1.md#datarepositoryassociationnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded)

### `DeleteFileCache`

- Deletes an Amazon File Cache resource. After deletion, the cache no longer exists, and its data is gone.<br>The `DeleteFileCache` operation returns while the cache has the `DELETING` status. You can check the cache deletion status by calling the [DescribeFileCaches](https://docs.aws.amazon.com/fsx/latest/APIReference/API_DescribeFileCaches.html) operation, which returns a list of caches in your account. If you pass the cache ID for a deleted cache, the `DescribeFileCaches` operation returns a `FileCacheNotFound` error.<br>Important:<br>The data in a deleted cache is also deleted and can't be recovered by any means.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DeleteFileCache`
- CLI: `aws fsx delete-file-cache`
- boto3: `delete_file_cache` (client `fsx`)
- IAM actions: `fsx:DeleteDataRepositoryAssociation`, `fsx:DeleteFileCache`
- Idempotent

Request (`DeleteFileCacheRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileCacheId` | string | yes | length 11..21; pattern `^(fc-[0-9a-f]{8,})$` | The ID of the cache that's being deleted. |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |

Response (`DeleteFileCacheResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileCacheId` | string | length 11..21; pattern `^(fc-[0-9a-f]{8,})$` | The ID of the cache that's being deleted. |
| `Lifecycle` | [FileCacheLifecycle](shapes-1.md#filecachelifecycle) |  | The cache lifecycle for the deletion request. If the `DeleteFileCache` operation is successful, this status is `DELETING`. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileCacheNotFound`](shapes-1.md#filecachenotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded)

### `DeleteFileSystem`

- Deletes a file system. After deletion, the file system no longer exists, and its data is gone. Any existing automatic backups and snapshots are also deleted.<br>To delete an Amazon FSx for NetApp ONTAP file system, first delete all the volumes and storage virtual machines (SVMs) on the file system. Then provide a `FileSystemId` value to the `DeleteFileSystem` operation.<br>Before deleting an Amazon FSx for OpenZFS file system, make sure that there aren't any Amazon S3 access points attached to any volume. For more information on how to list S3 access points that are attached to volumes, see [Listing S3 access point attachments](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/access-points-list.html). For more information on how to delete S3 access points, see [Deleting an S3 access point attachment](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/delete-access-point.html).<br>By default, when you delete an Amazon FSx for Windows File Server file system, a final backup is created upon deletion. This final backup isn't subject to the file system's retention policy, and must be manually deleted.<br>To delete an Amazon FSx for Lustre file system, first [unmount](https://docs.aws.amazon.com/fsx/latest/LustreGuide/unmounting-fs.html) it from every connected Amazon EC2 instance, then provide a `FileSystemId` value to the `DeleteFileSystem` operation. By default, Amazon FSx will not take a final backup when the `DeleteFileSystem` operation is invoked. On file systems not linked to an Amazon S3 bucket, set `SkipFinalBackup` to `false` to take a final backup of the file system you are deleting. Backups cannot be enabled on S3-linked file systems. To ensure all of your data is written back to S3 before deleting your file system, you can either monitor for the [AgeOfOldestQueuedMessage](https://docs.aws.amazon.com/fsx/latest/LustreGuide/monitoring-cloudwatch.html#auto-import-export-metrics) metric to be zero (if using automatic export) or you can run an [export data repository task](https://docs.aws.amazon.com/fsx/latest/LustreGuide/export-data-repo-task-dra.html). If you have automatic export enabled and want to use an export data repository task, you have to disable automatic export before executing the export data repository task.<br>The `DeleteFileSystem` operation returns while the file system has the `DELETING` status. You can check the file system deletion status by calling the [DescribeFileSystems](https://docs.aws.amazon.com/fsx/latest/APIReference/API_DescribeFileSystems.html) operation, which returns a list of file systems in your account. If you pass the file system ID for a deleted file system, the `DescribeFileSystems` operation returns a `FileSystemNotFound` error.<br>Note:<br>If a data repository task is in a `PENDING` or `EXECUTING` state, deleting an Amazon FSx for Lustre file system will fail with an HTTP status code 400 (Bad Request).<br>Important:<br>The data in a deleted file system is also deleted and can't be recovered by any means.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DeleteFileSystem`
- CLI: `aws fsx delete-file-system`
- boto3: `delete_file_system` (client `fsx`)
- IAM actions: `fsx:CreateBackup`, `fsx:DeleteFileSystem`, `fsx:TagResource`
- Idempotent

Request (`DeleteFileSystemRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The ID of the file system that you want to delete. |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` | A string of up to 63 ASCII characters that Amazon FSx uses to ensure idempotent deletion. This token is automatically filled on your behalf when using the Command Line Interface (CLI) or an Amazon Web Services SDK. |
| `WindowsConfiguration` | [DeleteFileSystemWindowsConfiguration](shapes-2.md#deletefilesystemwindowsconfiguration) | no |  |  |
| `LustreConfiguration` | [DeleteFileSystemLustreConfiguration](shapes-2.md#deletefilesystemlustreconfiguration) | no |  |  |
| `OpenZFSConfiguration` | [DeleteFileSystemOpenZFSConfiguration](shapes-2.md#deletefilesystemopenzfsconfiguration) | no |  | The configuration object for the OpenZFS file system used in the `DeleteFileSystem` operation. |

Response (`DeleteFileSystemResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileSystemId` | string | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The ID of the file system that's being deleted. |
| `Lifecycle` | [FileSystemLifecycle](shapes-1.md#filesystemlifecycle) |  | The file system lifecycle for the deletion request. If the `DeleteFileSystem` operation is successful, this status is `DELETING`. |
| `WindowsResponse` | [DeleteFileSystemWindowsResponse](shapes-2.md#deletefilesystemwindowsresponse) |  |  |
| `LustreResponse` | [DeleteFileSystemLustreResponse](shapes-2.md#deletefilesystemlustreresponse) |  |  |
| `OpenZFSResponse` | [DeleteFileSystemOpenZFSResponse](shapes-2.md#deletefilesystemopenzfsresponse) |  | The response object for the OpenZFS file system that's being deleted in the `DeleteFileSystem` operation. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded)

Example from the model (`smithy.api#examples` of `DeleteFileSystem`, lines 6651-6661 of the model file, verbatim): To delete a file system

```json
          {
            "title": "To delete a file system",
            "documentation": "This operation deletes an Amazon FSx file system.",
            "input": {
              "FileSystemId": "fs-0498eed5fe91001ec"
            },
            "output": {
              "FileSystemId": "fs-0498eed5fe91001ec",
              "Lifecycle": "DELETING"
            }
          }
```

### `DeleteSnapmirrorPolicy`

- Deletes an Amazon FSx for NetApp ONTAP SnapMirror policy.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DeleteSnapmirrorPolicy`
- CLI: `aws fsx delete-snapmirror-policy`
- boto3: `delete_snapmirror_policy` (client `fsx`)
- IAM actions: `fsx:DeleteSnapmirrorPolicy`
- Idempotent

Request (`DeleteSnapmirrorPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `SnapmirrorPolicyId` | string | yes | pattern `^(snapmirrorpol-[0-9a-f]{17})$` | The ID of the SnapMirror policy that you are deleting. |

Response (`DeleteSnapmirrorPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapmirrorPolicyId` | string | pattern `^(snapmirrorpol-[0-9a-f]{17})$` | The ID of the SnapMirror policy that's being deleted. |
| `Lifecycle` | [SnapmirrorPolicyLifecycle](shapes-2.md#snapmirrorpolicylifecycle) |  | The lifecycle state of the SnapMirror policy being deleted. If the `DeleteSnapmirrorPolicy` operation is successful, this value is `DELETING`. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`SnapmirrorPolicyNotFound`](shapes-2.md#snapmirrorpolicynotfound)

### `DeleteSnapmirrorRelationship`

- Deletes an Amazon FSx for NetApp ONTAP SnapMirror relationship.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DeleteSnapmirrorRelationship`
- CLI: `aws fsx delete-snapmirror-relationship`
- boto3: `delete_snapmirror_relationship` (client `fsx`)
- IAM actions: `fsx:DeleteSnapmirrorRelationship`
- Idempotent

Request (`DeleteSnapmirrorRelationshipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `SnapmirrorRelationshipId` | string | yes | pattern `^(snapmirror-[0-9a-f]{17})$` | The ID of the SnapMirror relationship that you are deleting. |

Response (`DeleteSnapmirrorRelationshipResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapmirrorRelationshipId` | string | pattern `^(snapmirror-[0-9a-f]{17})$` | The ID of the SnapMirror relationship that's being deleted. |
| `Lifecycle` | [SnapmirrorRelationshipLifecycle](shapes-2.md#snapmirrorrelationshiplifecycle) |  | The lifecycle state of the SnapMirror relationship being deleted. If the `DeleteSnapmirrorRelationship` operation is successful, this value is `DELETING`. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`SnapmirrorRelationshipNotFound`](shapes-2.md#snapmirrorrelationshipnotfound)

### `DeleteSnapshot`

- Deletes an Amazon FSx for OpenZFS or Amazon FSx for NetApp ONTAP snapshot. After deletion, the snapshot no longer exists, and its data is gone. Deleting a snapshot doesn't affect snapshots stored in a file system backup.<br>The `DeleteSnapshot` operation returns instantly. The snapshot appears with the lifecycle status of `DELETING` until the deletion is complete.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DeleteSnapshot`
- CLI: `aws fsx delete-snapshot`
- boto3: `delete_snapshot` (client `fsx`)
- IAM actions: `fsx:DeleteSnapshot`
- Idempotent

Request (`DeleteSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `SnapshotId` | string | yes | length 11..28; pattern `^((fs)?volsnap-[0-9a-f]{8,})$` | The ID of the snapshot that you want to delete. |

Response (`DeleteSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotId` | string | length 11..28; pattern `^((fs)?volsnap-[0-9a-f]{8,})$` | The ID of the deleted snapshot. |
| `Lifecycle` | [SnapshotLifecycle](shapes-2.md#snapshotlifecycle) |  | The lifecycle status of the snapshot. If the `DeleteSnapshot` operation is successful, this status is `DELETING`. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`SnapshotNotFound`](shapes-2.md#snapshotnotfound)

### `DeleteSnapshotPolicy`

- Deletes an Amazon FSx for NetApp ONTAP snapshot policy.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DeleteSnapshotPolicy`
- CLI: `aws fsx delete-snapshot-policy`
- boto3: `delete_snapshot_policy` (client `fsx`)
- IAM actions: `fsx:DeleteSnapshotPolicy`
- Idempotent

Request (`DeleteSnapshotPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `SnapshotPolicyId` | string | yes | length 29..29; pattern `^snapshotpol-[0-9a-f]{17}$` | The ID of the snapshot policy that you are deleting. |

Response (`DeleteSnapshotPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotPolicyId` | string | length 29..29; pattern `^snapshotpol-[0-9a-f]{17}$` | The ID of the snapshot policy that's being deleted. |
| `Lifecycle` | [SnapshotPolicyLifecycle](shapes-2.md#snapshotpolicylifecycle) |  | The lifecycle state of the snapshot policy being deleted. If the `DeleteSnapshotPolicy` operation is successful, this value is `DELETING`. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`SnapshotPolicyNotFound`](shapes-2.md#snapshotpolicynotfound)

### `DeleteStorageVirtualMachine`

- Deletes an existing Amazon FSx for ONTAP storage virtual machine (SVM). Prior to deleting an SVM, you must delete all non-root volumes in the SVM, otherwise the operation will fail.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DeleteStorageVirtualMachine`
- CLI: `aws fsx delete-storage-virtual-machine`
- boto3: `delete_storage_virtual_machine` (client `fsx`)
- IAM actions: `fsx:DeleteStorageVirtualMachine`

Request (`DeleteStorageVirtualMachineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `StorageVirtualMachineId` | string | yes | length 21..21; pattern `^(svm-[0-9a-f]{17,})$` | The ID of the SVM that you want to delete. |

Response (`DeleteStorageVirtualMachineResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StorageVirtualMachineId` | string | length 21..21; pattern `^(svm-[0-9a-f]{17,})$` | The ID of the SVM Amazon FSx is deleting. |
| `Lifecycle` | [StorageVirtualMachineLifecycle](shapes-2.md#storagevirtualmachinelifecycle) |  | Describes the lifecycle state of the SVM being deleted. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`StorageVirtualMachineNotFound`](shapes-2.md#storagevirtualmachinenotfound)

### `DeleteStorageVirtualMachinePeer`

- Deletes an Amazon FSx for NetApp ONTAP storage virtual machine (SVM) peer relationship.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DeleteStorageVirtualMachinePeer`
- CLI: `aws fsx delete-storage-virtual-machine-peer`
- boto3: `delete_storage_virtual_machine_peer` (client `fsx`)
- IAM actions: `fsx:DeleteStorageVirtualMachinePeer`
- Idempotent

Request (`DeleteStorageVirtualMachinePeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `StorageVirtualMachinePeerId` | string | yes | pattern `^(svmpeer-[0-9a-f]{17})$` | The ID of the SVM peer that you are deleting. |

Response (`DeleteStorageVirtualMachinePeerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StorageVirtualMachinePeerId` | string | pattern `^(svmpeer-[0-9a-f]{17})$` | The ID of the SVM peer that's being deleted. |
| `Lifecycle` | [StorageVirtualMachinePeerLifecycle](shapes-2.md#storagevirtualmachinepeerlifecycle) |  | The lifecycle state of the SVM peer being deleted. If the `DeleteStorageVirtualMachinePeer` operation is successful, this value is `DELETING`. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`StorageVirtualMachinePeerNotFound`](shapes-2.md#storagevirtualmachinepeernotfound)

### `DeleteVolume`

- Deletes an Amazon FSx for NetApp ONTAP or Amazon FSx for OpenZFS volume.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DeleteVolume`
- CLI: `aws fsx delete-volume`
- boto3: `delete_volume` (client `fsx`)
- IAM actions: `fsx:BypassSnaplockEnterpriseRetention`, `fsx:DeleteVolume`, `fsx:TagResource`

Request (`DeleteVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `VolumeId` | string | yes | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the volume that you are deleting. |
| `OntapConfiguration` | [DeleteVolumeOntapConfiguration](shapes-2.md#deletevolumeontapconfiguration) | no |  | For Amazon FSx for ONTAP volumes, specify whether to take a final backup of the volume and apply tags to the backup. To apply tags to the backup, you must have the `fsx:TagResource` permission. |
| `OpenZFSConfiguration` | [DeleteVolumeOpenZFSConfiguration](shapes-1.md#deletevolumeopenzfsconfiguration) | no |  | For Amazon FSx for OpenZFS volumes, specify whether to delete all child volumes and snapshots. |

Response (`DeleteVolumeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeId` | string | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the volume that's being deleted. |
| `Lifecycle` | [VolumeLifecycle](shapes-3.md#volumelifecycle) |  | The lifecycle state of the volume being deleted. If the `DeleteVolume` operation is successful, this value is `DELETING`. |
| `OntapResponse` | [DeleteVolumeOntapResponse](shapes-2.md#deletevolumeontapresponse) |  | Returned after a `DeleteVolume` request, showing the status of the delete request. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`VolumeNotFound`](shapes-3.md#volumenotfound)

### `DescribeBackups`

- Returns the description of a specific Amazon FSx backup, if a `BackupIds` value is provided for that backup. Otherwise, it returns all backups owned by your Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling.<br>When retrieving all backups, you can optionally specify the `MaxResults` parameter to limit the number of backups in a response. If more backups remain, Amazon FSx returns a `NextToken` value in the response. In this case, send a later request with the `NextToken` request parameter set to the value of the `NextToken` value from the last response.<br>This operation is used in an iterative process to retrieve a list of your backups. `DescribeBackups` is called first without a `NextToken` value. Then the operation continues to be called with the `NextToken` parameter set to the value of the last `NextToken` value until a response has no `NextToken` value.<br>When using this operation, keep the following in mind:<br>- The operation might return fewer than the `MaxResults` value of backup descriptions while still including a `NextToken` value.<br>- The order of the backups returned in the response of one `DescribeBackups` call and the order of the backups returned across the responses of a multi-call iteration is unspecified.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeBackups`
- CLI: `aws fsx describe-backups`
- boto3: `describe_backups` (client `fsx`)
- IAM actions: `fsx:DescribeBackups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeBackupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupIds` | list<string> | no | length 0..50 | The IDs of the backups that you want to retrieve. This parameter value overrides any filters. If any IDs aren't found, a `BackupNotFound` error occurs. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no | length 0..10 | The filters structure. The supported names are `file-system-id`, `backup-type`, `file-system-type`, and `volume-id`. |
| `MaxResults` | integer | no | range 1..2147483647 | Maximum number of backups to return in the response. This parameter value must be greater than 0. The number of items that Amazon FSx returns is the minimum of the `MaxResults` parameter specified in the request and the service's internal maximum number of items per page. |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` | An opaque pagination token returned from a previous `DescribeBackups` operation. If a token is present, the operation continues the list from where the returning call left off. |

Response (`DescribeBackupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Backups` | list<[Backup](shapes-3.md#backup)> | length 0..50 | An array of backups. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` | A `NextToken` value is present if there are more backups than returned in the response. You can use the `NextToken` value in the subsequent request to fetch the backups. |

Errors: [`BackupNotFound`](shapes-1.md#backupnotfound), [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror), [`VolumeNotFound`](shapes-3.md#volumenotfound)

### `DescribeClusterPeers`

- Returns the description of specific Amazon FSx for NetApp ONTAP cluster peers, if a `ClusterPeerIds` value is provided. Otherwise, this operation returns all cluster peers owned by your Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling.<br>When retrieving all cluster peers, you can optionally specify the `MaxResults` parameter to limit the number of cluster peers in a response. If more cluster peers remain, Amazon FSx returns a `NextToken` value in the response. In this case, send a later request with the `NextToken` request parameter set to the value of `NextToken` from the last response.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeClusterPeers`
- CLI: `aws fsx describe-cluster-peers`
- boto3: `describe_cluster_peers` (client `fsx`)
- IAM actions: `fsx:DescribeClusterPeers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClusterPeers`, pageSize `MaxResults`

Request (`DescribeClusterPeersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterPeerIds` | list<string> | no | length 0..50 | The IDs of the cluster peers that you want to retrieve. If you also specify `Filters`, only cluster peers that match both the IDs and the filters are returned. If any IDs aren't found, or if a filter excludes any of them, a `ClusterPeerNotFound` error occurs. |
| `Filters` | list<[ClusterPeerFilter](shapes-1.md#clusterpeerfilter)> | no | length 0..1 | The filters structure. The supported name is `file-system-id`. |
| `MaxResults` | integer | no | range 1..2147483647 |  |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Response (`DescribeClusterPeersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterPeers` | list<[ClusterPeer](shapes-2.md#clusterpeer)> | length 0..50 | Describes each cluster peer returned by the `DescribeClusterPeers` operation. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`ClusterPeerNotFound`](shapes-1.md#clusterpeernotfound), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeDataRepositoryAssociations`

- Returns the description of specific Amazon FSx for Lustre or Amazon File Cache data repository associations, if one or more `AssociationIds` values are provided in the request, or if filters are used in the request. Data repository associations are supported on Amazon File Cache resources and all FSx for Lustre 2.12 and 2,15 file systems, excluding `scratch_1` deployment type.<br>You can use filters to narrow the response to include just data repository associations for specific file systems (use the `file-system-id` filter with the ID of the file system) or caches (use the `file-cache-id` filter with the ID of the cache), or data repository associations for a specific repository type (use the `data-repository-type` filter with a value of `S3` or `NFS`). If you don't use filters, the response returns all data repository associations owned by your Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling.<br>When retrieving all data repository associations, you can paginate the response by using the optional `MaxResults` parameter to limit the number of data repository associations returned in a response. If more data repository associations remain, a `NextToken` value is returned in the response. In this case, send a later request with the `NextToken` request parameter set to the value of `NextToken` from the last response.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeDataRepositoryAssociations`
- CLI: `aws fsx describe-data-repository-associations`
- boto3: `describe_data_repository_associations` (client `fsx`)
- IAM actions: `fsx:DescribeDataRepositoryAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Idempotent

Request (`DescribeDataRepositoryAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationIds` | list<string> | no | length 0..50 | IDs of the data repository associations whose descriptions you want to retrieve (String). |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no | length 0..10 |  |
| `MaxResults` | integer | no | range 1..25 | The maximum number of resources to return in the response. This value must be an integer greater than zero. |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Response (`DescribeDataRepositoryAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Associations` | list<[DataRepositoryAssociation](shapes-2.md#datarepositoryassociation)> | length 0..100 | An array of one or more data repository association descriptions. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`DataRepositoryAssociationNotFound`](shapes-1.md#datarepositoryassociationnotfound), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDataRepositoryType`](shapes-1.md#invaliddatarepositorytype)

### `DescribeDataRepositoryTasks`

- Returns the description of specific Amazon FSx for Lustre or Amazon File Cache data repository tasks, if one or more `TaskIds` values are provided in the request, or if filters are used in the request. You can use filters to narrow the response to include just tasks for specific file systems or caches, or tasks in a specific lifecycle state. Otherwise, it returns all data repository tasks owned by your Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling.<br>When retrieving all tasks, you can paginate the response by using the optional `MaxResults` parameter to limit the number of tasks returned in a response. If more tasks remain, a `NextToken` value is returned in the response. In this case, send a later request with the `NextToken` request parameter set to the value of `NextToken` from the last response.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeDataRepositoryTasks`
- CLI: `aws fsx describe-data-repository-tasks`
- boto3: `describe_data_repository_tasks` (client `fsx`)
- IAM actions: `fsx:DescribeDataRepositoryTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeDataRepositoryTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskIds` | list<string> | no | length 0..50 | (Optional) IDs of the tasks whose descriptions you want to retrieve (String). |
| `Filters` | list<[DataRepositoryTaskFilter](shapes-1.md#datarepositorytaskfilter)> | no | length 0..3 | (Optional) You can use filters to narrow the `DescribeDataRepositoryTasks` response to include just tasks for specific file systems, or tasks in a specific lifecycle state. |
| `MaxResults` | integer | no | range 1..2147483647 |  |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Response (`DescribeDataRepositoryTasksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataRepositoryTasks` | list<[DataRepositoryTask](shapes-2.md#datarepositorytask)> | length 0..50 | The collection of data repository task descriptions returned. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`DataRepositoryTaskNotFound`](shapes-1.md#datarepositorytasknotfound), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeFileCaches`

- Returns the description of a specific Amazon File Cache resource, if a `FileCacheIds` value is provided for that cache. Otherwise, it returns descriptions of all caches owned by your Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling.<br>When retrieving all cache descriptions, you can optionally specify the `MaxResults` parameter to limit the number of descriptions in a response. If more cache descriptions remain, the operation returns a `NextToken` value in the response. In this case, send a later request with the `NextToken` request parameter set to the value of `NextToken` from the last response.<br>This operation is used in an iterative process to retrieve a list of your cache descriptions. `DescribeFileCaches` is called first without a `NextToken`value. Then the operation continues to be called with the `NextToken` parameter set to the value of the last `NextToken` value until a response has no `NextToken`.<br>When using this operation, keep the following in mind:<br>- The implementation might return fewer than `MaxResults` cache descriptions while still including a `NextToken` value.<br>- The order of caches returned in the response of one `DescribeFileCaches` call and the order of caches returned across the responses of a multicall iteration is unspecified.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeFileCaches`
- CLI: `aws fsx describe-file-caches`
- boto3: `describe_file_caches` (client `fsx`)
- IAM actions: `fsx:DescribeFileCaches`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Idempotent

Request (`DescribeFileCachesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileCacheIds` | list<string> | no | length 0..50 | IDs of the caches whose descriptions you want to retrieve (String). |
| `MaxResults` | integer | no | range 1..2147483647 |  |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Response (`DescribeFileCachesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileCaches` | list<[FileCache](shapes-1.md#filecache)> | length 0..50 | The response object for the `DescribeFileCaches` operation. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileCacheNotFound`](shapes-1.md#filecachenotfound), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeFileSystemAliases`

- Returns the DNS aliases that are associated with the specified Amazon FSx for Windows File Server file system. A history of all DNS aliases that have been associated with and disassociated from the file system is available in the list of AdministrativeAction provided in the DescribeFileSystems operation response.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeFileSystemAliases`
- CLI: `aws fsx describe-file-system-aliases`
- boto3: `describe_file_system_aliases` (client `fsx`)
- IAM actions: `fsx:DescribeFileSystemAliases`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeFileSystemAliasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The ID of the file system to return the associated DNS aliases for (String). |
| `MaxResults` | integer | no | range 1..2147483647 | Maximum number of DNS aliases to return in the response (integer). This parameter value must be greater than 0. The number of items that Amazon FSx returns is the minimum of the `MaxResults` parameter specified in the request and the service's internal maximum number of items per page. |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` | Opaque pagination token returned from a previous `DescribeFileSystemAliases` operation (String). If a token is included in the request, the action continues the list from where the previous returning call left off. |

Response (`DescribeFileSystemAliasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Aliases` | list<[Alias](shapes-1.md#alias)> | length 0..50 | An array of one or more DNS aliases currently associated with the specified file system. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` | Present if there are more DNS aliases than returned in the response (String). You can use the `NextToken` value in a later request to fetch additional descriptions. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeFileSystems`

- Returns the description of specific Amazon FSx file systems, if a `FileSystemIds` value is provided for that file system. Otherwise, it returns descriptions of all file systems owned by your Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling.<br>When retrieving all file system descriptions, you can optionally specify the `MaxResults` parameter to limit the number of descriptions in a response. If more file system descriptions remain, Amazon FSx returns a `NextToken` value in the response. In this case, send a later request with the `NextToken` request parameter set to the value of `NextToken` from the last response.<br>This operation is used in an iterative process to retrieve a list of your file system descriptions. `DescribeFileSystems` is called first without a `NextToken`value. Then the operation continues to be called with the `NextToken` parameter set to the value of the last `NextToken` value until a response has no `NextToken`.<br>When using this operation, keep the following in mind:<br>- The implementation might return fewer than `MaxResults` file system descriptions while still including a `NextToken` value.<br>- The order of file systems returned in the response of one `DescribeFileSystems` call and the order of file systems returned across the responses of a multicall iteration is unspecified.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeFileSystems`
- CLI: `aws fsx describe-file-systems`
- boto3: `describe_file_systems` (client `fsx`)
- IAM actions: `fsx:DescribeFileSystems`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeFileSystemsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemIds` | list<string> | no | length 0..50 | IDs of the file systems whose descriptions you want to retrieve (String). |
| `MaxResults` | integer | no | range 1..2147483647 | Maximum number of file systems to return in the response (integer). This parameter value must be greater than 0. The number of items that Amazon FSx returns is the minimum of the `MaxResults` parameter specified in the request and the service's internal maximum number of items per page. |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` | Opaque pagination token returned from a previous `DescribeFileSystems` operation (String). If a token present, the operation continues the list from where the returning call left off. |

Response (`DescribeFileSystemsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileSystems` | list<[FileSystem](shapes-3.md#filesystem)> | length 0..50 | An array of file system descriptions. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` | Present if there are more file systems than returned in the response (String). You can use the `NextToken` value in the later request to fetch the descriptions. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeS3AccessPointAttachments`

- Describes one or more S3 access points attached to Amazon FSx volumes.<br>The requester requires the following permission to perform this action:<br>- `fsx:DescribeS3AccessPointAttachments`
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeS3AccessPointAttachments`
- CLI: `aws fsx describe-s3-access-point-attachments`
- boto3: `describe_s3_access_point_attachments` (client `fsx`)
- IAM actions: `fsx:DescribeS3AccessPointAttachments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `S3AccessPointAttachments`, pageSize `MaxResults`

Request (`DescribeS3AccessPointAttachmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Names` | list<string> | no | length 0..50 | The names of the S3 access point attachments whose descriptions you want to retrieve. |
| `Filters` | list<[S3AccessPointAttachmentsFilter](shapes-2.md#s3accesspointattachmentsfilter)> | no | length 0..2 | Enter a filter Name and Values pair to view a select set of S3 access point attachments. |
| `MaxResults` | integer | no | range 1..2147483647 |  |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Response (`DescribeS3AccessPointAttachmentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `S3AccessPointAttachments` | list<[S3AccessPointAttachment](shapes-2.md#s3accesspointattachment)> | length 0..1000 | Array of S3 access point attachments returned after a successful `DescribeS3AccessPointAttachments` operation. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror), [`S3AccessPointAttachmentNotFound`](shapes-2.md#s3accesspointattachmentnotfound), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation)

### `DescribeSharedVpcConfiguration`

- Indicates whether participant accounts in your organization can create Amazon FSx for NetApp ONTAP Multi-AZ file systems in subnets that are shared by a virtual private cloud (VPC) owner. For more information, see [Creating FSx for ONTAP file systems in shared subnets](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/creating-file-systems.html#fsxn-vpc-shared-subnets).
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeSharedVpcConfiguration`
- CLI: `aws fsx describe-shared-vpc-configuration`
- boto3: `describe_shared_vpc_configuration` (client `fsx`)
- IAM actions: `fsx:DescribeSharedVpcConfiguration`

Request (`DescribeSharedVpcConfigurationRequest`):

(no members)

Response (`DescribeSharedVpcConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnableFsxRouteTableUpdatesFromParticipantAccounts` | string | length 4..5; pattern `^(?i)(true\|false)$` | Indicates whether participant accounts can create FSx for ONTAP Multi-AZ file systems in shared subnets. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeSnapmirrorPolicies`

- Returns the description of specific Amazon FSx for NetApp ONTAP SnapMirror policies, if a `SnapmirrorPolicyIds` value is provided. Otherwise, this operation returns all SnapMirror policies owned by your Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling.<br>When retrieving all SnapMirror policies, you can optionally specify the `MaxResults` parameter to limit the number of SnapMirror policies in a response. If more SnapMirror policies remain, Amazon FSx returns a `NextToken` value in the response. In this case, send a later request with the `NextToken` request parameter set to the value of `NextToken` from the last response.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeSnapmirrorPolicies`
- CLI: `aws fsx describe-snapmirror-policies`
- boto3: `describe_snapmirror_policies` (client `fsx`)
- IAM actions: `fsx:DescribeSnapmirrorPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SnapmirrorPolicies`, pageSize `MaxResults`

Request (`DescribeSnapmirrorPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapmirrorPolicyIds` | list<string> | no | length 0..50 | The IDs of the SnapMirror policies that you want to retrieve. If you also specify `Filters`, only SnapMirror policies that match both the IDs and the filters are returned. If any IDs aren't found, or if a filter excludes any of them, a `SnapmirrorPolicyNotFound` error occurs. |
| `Filters` | list<[SnapmirrorPolicyFilter](shapes-2.md#snapmirrorpolicyfilter)> | no | length 0..1 | The filters structure. The supported names are `file-system-id` or `storage-virtual-machine-id`. |
| `MaxResults` | integer | no | range 1..2147483647 |  |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Response (`DescribeSnapmirrorPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapmirrorPolicies` | list<[SnapmirrorPolicy](shapes-2.md#snapmirrorpolicy)> | length 0..50 | Describes each SnapMirror policy returned by the `DescribeSnapmirrorPolicies` operation. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror), [`SnapmirrorPolicyNotFound`](shapes-2.md#snapmirrorpolicynotfound)

### `DescribeSnapmirrorRelationships`

- Returns the description of specific Amazon FSx for NetApp ONTAP SnapMirror relationships, if a `SnapmirrorRelationshipIds` value is provided. Otherwise, this operation returns all SnapMirror relationships owned by your Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling.<br>When retrieving all SnapMirror relationships, you can optionally specify the `MaxResults` parameter to limit the number of SnapMirror relationships in a response. If more SnapMirror relationships remain, Amazon FSx returns a `NextToken` value in the response. In this case, send a later request with the `NextToken` request parameter set to the value of `NextToken` from the last response.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeSnapmirrorRelationships`
- CLI: `aws fsx describe-snapmirror-relationships`
- boto3: `describe_snapmirror_relationships` (client `fsx`)
- IAM actions: `fsx:DescribeSnapmirrorRelationships`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SnapmirrorRelationships`, pageSize `MaxResults`

Request (`DescribeSnapmirrorRelationshipsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapmirrorRelationshipIds` | list<string> | no | length 0..50 | The IDs of the SnapMirror relationships that you want to retrieve. If you also specify `Filters`, only SnapMirror relationships that match both the IDs and the filters are returned. If any IDs aren't found, or if a filter excludes any of them, a `SnapmirrorRelationshipNotFound` error occurs. |
| `Filters` | list<[SnapmirrorRelationshipFilter](shapes-2.md#snapmirrorrelationshipfilter)> | no | length 0..1 | The filters structure. The supported names are `file-system-id` or `destination-volume-id`. |
| `MaxResults` | integer | no | range 1..2147483647 |  |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Response (`DescribeSnapmirrorRelationshipsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapmirrorRelationships` | list<[SnapmirrorRelationship](shapes-2.md#snapmirrorrelationship)> | length 0..50 | Describes each SnapMirror relationship returned by the `DescribeSnapmirrorRelationships` operation. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror), [`SnapmirrorRelationshipNotFound`](shapes-2.md#snapmirrorrelationshipnotfound), [`VolumeNotFound`](shapes-3.md#volumenotfound)

### `DescribeSnapshotPolicies`

- Returns the description of specific Amazon FSx for NetApp ONTAP snapshot policies, if a `SnapshotPolicyIds` value is provided. Otherwise, this operation returns all snapshot policies owned by your Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling.<br>When retrieving all snapshot policies, you can optionally specify the `MaxResults` parameter to limit the number of snapshot policies in a response. If more snapshot policies remain, Amazon FSx returns a `NextToken` value in the response. In this case, send a later request with the `NextToken` request parameter set to the value of `NextToken` from the last response.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeSnapshotPolicies`
- CLI: `aws fsx describe-snapshot-policies`
- boto3: `describe_snapshot_policies` (client `fsx`)
- IAM actions: `fsx:DescribeSnapshotPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SnapshotPolicies`, pageSize `MaxResults`

Request (`DescribeSnapshotPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotPolicyIds` | list<string> | no | length 0..50 | The IDs of the snapshot policies that you want to retrieve. If you also specify `Filters`, only snapshot policies that match both the IDs and the filters are returned. If any IDs aren't found, or if a filter excludes any of them, a `SnapshotPolicyNotFound` error occurs. |
| `Filters` | list<[SnapshotPolicyFilter](shapes-2.md#snapshotpolicyfilter)> | no | length 0..1 | The filters structure. The supported names are `file-system-id` or `storage-virtual-machine-id`. |
| `MaxResults` | integer | no | range 1..2147483647 |  |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Response (`DescribeSnapshotPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotPolicies` | list<[SnapshotPolicy](shapes-2.md#snapshotpolicy)> | length 0..50 | Describes each snapshot policy returned by the `DescribeSnapshotPolicies` operation. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror), [`SnapshotPolicyNotFound`](shapes-2.md#snapshotpolicynotfound)

### `DescribeSnapshots`

- Returns the description of specific Amazon FSx for OpenZFS and Amazon FSx for NetApp ONTAP snapshots, if a `SnapshotIds` value is provided. Otherwise, this operation returns all snapshots owned by your Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling.<br>When retrieving all snapshots, you can optionally specify the `MaxResults` parameter to limit the number of snapshots in a response. If more snapshots remain, Amazon FSx returns a `NextToken` value in the response. In this case, send a later request with the `NextToken` request parameter set to the value of `NextToken` from the last response.<br>Use this operation in an iterative process to retrieve a list of your snapshots. `DescribeSnapshots` is called first without a `NextToken` value. Then the operation continues to be called with the `NextToken` parameter set to the value of the last `NextToken` value until a response has no `NextToken` value.<br>When using this operation, keep the following in mind:<br>- The operation might return fewer than the `MaxResults` value of snapshot descriptions while still including a `NextToken` value.<br>- The order of snapshots returned in the response of one `DescribeSnapshots` call and the order of snapshots returned across the responses of a multi-call iteration is unspecified.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeSnapshots`
- CLI: `aws fsx describe-snapshots`
- boto3: `describe_snapshots` (client `fsx`)
- IAM actions: `fsx:DescribeSnapshots`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Snapshots`, pageSize `MaxResults`

Request (`DescribeSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotIds` | list<string> | no | length 0..50 | The IDs of the snapshots that you want to retrieve. You can include snapshots of Amazon FSx for OpenZFS and Amazon FSx for NetApp ONTAP volumes in the same request. If you also specify `Filters`, only snapshots that match both the IDs and the filters are returned. If any IDs aren't found, or if a filter excludes any of them, a `SnapshotNotFound` error occurs. |
| `Filters` | list<[SnapshotFilter](shapes-2.md#snapshotfilter)> | no | length 0..2 | The filters structure. The supported names are `file-system-id` or `volume-id`. |
| `MaxResults` | integer | no | range 1..2147483647 |  |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |
| `IncludeShared` | boolean | no |  | Set to `false` (default) if you want to only see the snapshots owned by your Amazon Web Services account. Set to `true` if you want to see the snapshots in your account and the ones shared with you from another account. |

Response (`DescribeSnapshotsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshots` | list<[Snapshot](shapes-3.md#snapshot)> | length 0..50 | An array of snapshots. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror), [`SnapshotNotFound`](shapes-2.md#snapshotnotfound)

### `DescribeStorageVirtualMachinePeers`

- Returns the description of specific Amazon FSx for NetApp ONTAP storage virtual machine (SVM) peers, if a `StorageVirtualMachinePeerIds` value is provided. Otherwise, this operation returns all SVM peers owned by your Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling.<br>When retrieving all SVM peers, you can optionally specify the `MaxResults` parameter to limit the number of SVM peers in a response. If more SVM peers remain, Amazon FSx returns a `NextToken` value in the response. In this case, send a later request with the `NextToken` request parameter set to the value of `NextToken` from the last response.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeStorageVirtualMachinePeers`
- CLI: `aws fsx describe-storage-virtual-machine-peers`
- boto3: `describe_storage_virtual_machine_peers` (client `fsx`)
- IAM actions: `fsx:DescribeStorageVirtualMachinePeers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StorageVirtualMachinePeers`, pageSize `MaxResults`

Request (`DescribeStorageVirtualMachinePeersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageVirtualMachinePeerIds` | list<string> | no | length 0..50 | The IDs of the SVM peers that you want to retrieve. If you also specify `Filters`, only SVM peers that match both the IDs and the filters are returned. If any IDs aren't found, or if a filter excludes any of them, a `StorageVirtualMachinePeerNotFound` error occurs. |
| `Filters` | list<[StorageVirtualMachinePeerFilter](shapes-2.md#storagevirtualmachinepeerfilter)> | no | length 0..1 | The filters structure. The supported names are `file-system-id` or `storage-virtual-machine-id`. |
| `MaxResults` | integer | no | range 1..2147483647 |  |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Response (`DescribeStorageVirtualMachinePeersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StorageVirtualMachinePeers` | list<[StorageVirtualMachinePeer](shapes-2.md#storagevirtualmachinepeer)> | length 0..50 | Describes each SVM peer returned by the `DescribeStorageVirtualMachinePeers` operation. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror), [`StorageVirtualMachineNotFound`](shapes-2.md#storagevirtualmachinenotfound), [`StorageVirtualMachinePeerNotFound`](shapes-2.md#storagevirtualmachinepeernotfound)

### `DescribeStorageVirtualMachines`

- Describes one or more Amazon FSx for NetApp ONTAP storage virtual machines (SVMs).
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeStorageVirtualMachines`
- CLI: `aws fsx describe-storage-virtual-machines`
- boto3: `describe_storage_virtual_machines` (client `fsx`)
- IAM actions: `fsx:DescribeStorageVirtualMachines`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StorageVirtualMachines`, pageSize `MaxResults`

Request (`DescribeStorageVirtualMachinesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageVirtualMachineIds` | list<string> | no | length 0..50 | Enter the ID of one or more SVMs that you want to view. |
| `Filters` | list<[StorageVirtualMachineFilter](shapes-2.md#storagevirtualmachinefilter)> | no | length 0..1 | Enter a filter name:value pair to view a select set of SVMs. |
| `MaxResults` | integer | no | range 1..2147483647 |  |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Response (`DescribeStorageVirtualMachinesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StorageVirtualMachines` | list<[StorageVirtualMachine](shapes-2.md#storagevirtualmachine)> | length 0..50 | Returned after a successful `DescribeStorageVirtualMachines` operation, describing each SVM. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror), [`StorageVirtualMachineNotFound`](shapes-2.md#storagevirtualmachinenotfound)

### `DescribeVolumes`

- Describes one or more Amazon FSx for NetApp ONTAP or Amazon FSx for OpenZFS volumes.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DescribeVolumes`
- CLI: `aws fsx describe-volumes`
- boto3: `describe_volumes` (client `fsx`)
- IAM actions: `fsx:DescribeVolumes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Volumes`, pageSize `MaxResults`

Request (`DescribeVolumesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeIds` | list<string> | no | length 0..50 | The IDs of the volumes whose descriptions you want to retrieve. |
| `Filters` | list<[VolumeFilter](shapes-3.md#volumefilter)> | no | length 0..2 | Enter a filter `Name` and `Values` pair to view a select set of volumes. |
| `MaxResults` | integer | no | range 1..2147483647 |  |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Response (`DescribeVolumesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Volumes` | list<[Volume](shapes-3.md#volume)> | length 0..50 | Returned after a successful `DescribeVolumes` operation, describing each volume. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror), [`VolumeNotFound`](shapes-3.md#volumenotfound)

### `DetachAndDeleteS3AccessPoint`

- Detaches an S3 access point from an Amazon FSx volume and deletes the S3 access point.<br>The requester requires the following permission to perform this action:<br>- `fsx:DetachAndDeleteS3AccessPoint`<br>- `s3:DeleteAccessPoint`
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DetachAndDeleteS3AccessPoint`
- CLI: `aws fsx detach-and-delete-s3-access-point`
- boto3: `detach_and_delete_s3_access_point` (client `fsx`)
- IAM actions: `fsx:DetachAndDeleteS3AccessPoint`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3:DeleteAccessPoint`

Request (`DetachAndDeleteS3AccessPointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `Name` | string | yes | length 3..50; pattern `^(?=[a-z0-9])[a-z0-9-]{1,48}[a-z0-9]$` | The name of the S3 access point attachment that you want to delete. |

Response (`DetachAndDeleteS3AccessPointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Lifecycle` | [S3AccessPointAttachmentLifecycle](shapes-2.md#s3accesspointattachmentlifecycle) |  | The lifecycle status of the S3 access point attachment. |
| `Name` | string | length 3..50; pattern `^(?=[a-z0-9])[a-z0-9-]{1,48}[a-z0-9]$` | The name of the S3 access point attachment being deleted. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`S3AccessPointAttachmentNotFound`](shapes-2.md#s3accesspointattachmentnotfound), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation)

### `DisassociateFileSystemAliases`

- Use this action to disassociate, or remove, one or more Domain Name Service (DNS) aliases from an Amazon FSx for Windows File Server file system. If you attempt to disassociate a DNS alias that is not associated with the file system, Amazon FSx responds with an HTTP status code 400 (Bad Request). For more information, see [Working with DNS Aliases](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/managing-dns-aliases.html).<br>The system generated response showing the DNS aliases that Amazon FSx is attempting to disassociate from the file system. Use the API operation to monitor the status of the aliases Amazon FSx is disassociating with the file system.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.DisassociateFileSystemAliases`
- CLI: `aws fsx disassociate-file-system-aliases`
- boto3: `disassociate_file_system_aliases` (client `fsx`)
- IAM actions: `fsx:DisassociateFileSystemAliases`

Request (`DisassociateFileSystemAliasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | Specifies the file system from which to disassociate the DNS aliases. |
| `Aliases` | list<string> | yes | length 0..50 | An array of one or more DNS alias names to disassociate, or remove, from the file system. |

Response (`DisassociateFileSystemAliasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Aliases` | list<[Alias](shapes-1.md#alias)> | length 0..50 | An array of one or more DNS aliases that Amazon FSx is attempting to disassociate from the file system. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_fsx.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/fsx/2018-03-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/fsx/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

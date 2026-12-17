---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json
---

# Amazon FSx operations (fsx) (part 2/2)

## Signature / Usage

Operations of `fsx` (sdkId `FSx`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListTagsForResource`

- Lists tags for Amazon FSx resources.<br>When retrieving all tags, you can optionally specify the `MaxResults` parameter to limit the number of tags in a response. If more tags remain, Amazon FSx returns a `NextToken` value in the response. In this case, send a later request with the `NextToken` request parameter set to the value of `NextToken` from the last response.<br>This action is used in an iterative process to retrieve a list of your tags. `ListTagsForResource` is called first without a `NextToken`value. Then the action continues to be called with the `NextToken` parameter set to the value of the last `NextToken` value until a response has no `NextToken`.<br>When using this action, keep the following in mind:<br>- The implementation might return fewer than `MaxResults` file system descriptions while still including a `NextToken` value.<br>- The order of tags returned in the response of one `ListTagsForResource` call and the order of tags returned across the responses of a multi-call iteration is unspecified.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.ListTagsForResource`
- CLI: `aws fsx list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `fsx`)
- IAM actions: `fsx:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` | The ARN of the Amazon FSx resource that will have its tags listed. |
| `MaxResults` | integer | no | range 1..2147483647 | Maximum number of tags to return in the response (integer). This parameter value must be greater than 0. The number of items that Amazon FSx returns is the minimum of the `MaxResults` parameter specified in the request and the service's internal maximum number of items per page. |
| `NextToken` | string | no | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` | Opaque pagination token returned from a previous `ListTagsForResource` operation (String). If a token present, the action continues the list from where the returning call left off. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-2.md#tag)> | length 1..50 | A list of tags on the resource. |
| `NextToken` | string | length 1..255; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$` | This is present if there are more tags than returned in the response (String). You can use the `NextToken` value in the later request to fetch the tags. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror), [`NotServiceResourceError`](shapes-1.md#notserviceresourceerror), [`ResourceDoesNotSupportTagging`](shapes-2.md#resourcedoesnotsupporttagging), [`ResourceNotFound`](shapes-2.md#resourcenotfound)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 10315-10329 of the model file, verbatim): To list tags for a resource

```json
          {
            "title": "To list tags for a resource",
            "documentation": "This operation lists tags for an Amazon FSx resource.",
            "input": {
              "ResourceARN": "arn:aws:fsx:us-east-1:012345678912:file-system/fs-0498eed5fe91001ec"
            },
            "output": {
              "Tags": [
                {
                  "Key": "Name",
                  "Value": "MyFileSystem"
                }
              ]
            }
          }
```

### `ReleaseFileSystemNfsV3Locks`

- Releases the file system lock from an Amazon FSx for OpenZFS file system.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.ReleaseFileSystemNfsV3Locks`
- CLI: `aws fsx release-file-system-nfs-v3-locks`
- boto3: `release_file_system_nfs_v3_locks` (client `fsx`)
- IAM actions: `fsx:ReleaseFileSystemNfsV3Locks`
- Idempotent

Request (`ReleaseFileSystemNfsV3LocksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` |  |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |

Response (`ReleaseFileSystemNfsV3LocksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileSystem` | [FileSystem](shapes-3.md#filesystem) |  |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded)

### `RestoreVolumeFromSnapshot`

- Returns an Amazon FSx for OpenZFS volume to the state saved by the specified snapshot.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.RestoreVolumeFromSnapshot`
- CLI: `aws fsx restore-volume-from-snapshot`
- boto3: `restore_volume_from_snapshot` (client `fsx`)
- IAM actions: `fsx:RestoreVolumeFromSnapshot`
- Idempotent

Request (`RestoreVolumeFromSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `VolumeId` | string | yes | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the volume that you are restoring. |
| `SnapshotId` | string | yes | length 11..28; pattern `^((fs)?volsnap-[0-9a-f]{8,})$` | The ID of the source snapshot. Specifies the snapshot that you are restoring from. |
| `Options` | list<[RestoreOpenZFSVolumeOption](shapes-2.md#restoreopenzfsvolumeoption)> | no | length 0..2 | The settings used when restoring the specified volume from snapshot.<br>- `DELETE_INTERMEDIATE_SNAPSHOTS` - Deletes snapshots between the current state and the specified snapshot. If there are intermediate snapshots and this option isn't used, `RestoreVolumeFromSnapshot` fails.<br>- `DELETE_CLONED_VOLUMES` - Deletes any dependent clone volumes created from intermediate snapshots. If there are any dependent clone volumes and this option isn't used, `RestoreVolumeFromSnapshot` fails. |

Response (`RestoreVolumeFromSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeId` | string | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the volume that you restored. |
| `Lifecycle` | [VolumeLifecycle](shapes-3.md#volumelifecycle) |  | The lifecycle state of the volume being restored. |
| `AdministrativeActions` | list<[AdministrativeAction](shapes-3.md#administrativeaction)> | length 0..50 | A list of administrative actions for the file system that are in process or waiting to be processed. Administrative actions describe changes to the Amazon FSx system. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror), [`VolumeNotFound`](shapes-3.md#volumenotfound)

### `StartMisconfiguredStateRecovery`

- After performing steps to repair the Active Directory configuration of an FSx for Windows File Server file system, use this action to initiate the process of Amazon FSx attempting to reconnect to the file system.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.StartMisconfiguredStateRecovery`
- CLI: `aws fsx start-misconfigured-state-recovery`
- boto3: `start_misconfigured_state_recovery` (client `fsx`)
- IAM actions: `fsx:StartMisconfiguredStateRecovery`

Request (`StartMisconfiguredStateRecoveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` |  |

Response (`StartMisconfiguredStateRecoveryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileSystem` | [FileSystem](shapes-3.md#filesystem) |  |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

### `TagResource`

- Tags an Amazon FSx resource.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.TagResource`
- CLI: `aws fsx tag-resource`
- boto3: `tag_resource` (client `fsx`)
- IAM actions: `fsx:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` | The Amazon Resource Name (ARN) of the Amazon FSx resource that you want to tag. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes | length 1..50 | A list of tags for the resource. If a tag with a given key already exists, the value is replaced by the one specified in this parameter. |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror), [`NotServiceResourceError`](shapes-1.md#notserviceresourceerror), [`ResourceDoesNotSupportTagging`](shapes-2.md#resourcedoesnotsupporttagging), [`ResourceNotFound`](shapes-2.md#resourcenotfound)

Example from the model (`smithy.api#examples` of `TagResource`, lines 15658-15670 of the model file, verbatim): To tag a resource

```json
          {
            "title": "To tag a resource",
            "documentation": "This operation tags an Amazon FSx resource.",
            "input": {
              "ResourceARN": "arn:aws:fsx:us-east-1:012345678912:file-system/fs-0498eed5fe91001ec",
              "Tags": [
                {
                  "Key": "Name",
                  "Value": "MyFileSystem"
                }
              ]
            }
          }
```

### `UntagResource`

- This action removes a tag from an Amazon FSx resource.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UntagResource`
- CLI: `aws fsx untag-resource`
- boto3: `untag_resource` (client `fsx`)
- IAM actions: `fsx:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` | The ARN of the Amazon FSx resource to untag. |
| `TagKeys` | list<string> | yes | length 1..50 | A list of keys of tags on the resource to untag. In case the tag key doesn't exist, the call will still succeed to be idempotent. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror), [`NotServiceResourceError`](shapes-1.md#notserviceresourceerror), [`ResourceDoesNotSupportTagging`](shapes-2.md#resourcedoesnotsupporttagging), [`ResourceNotFound`](shapes-2.md#resourcenotfound)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 15930-15939 of the model file, verbatim): To untag a resource

```json
          {
            "title": "To untag a resource",
            "documentation": "This operation untags an Amazon FSx resource.",
            "input": {
              "ResourceARN": "arn:aws:fsx:us-east-1:012345678912:file-system/fs-0498eed5fe91001ec",
              "TagKeys": [
                "Name"
              ]
            }
          }
```

### `UpdateClusterPeer`

- Updates an Amazon FSx for NetApp ONTAP cluster peer relationship.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UpdateClusterPeer`
- CLI: `aws fsx update-cluster-peer`
- boto3: `update_cluster_peer` (client `fsx`)
- IAM actions: `fsx:UpdateClusterPeer`
- Idempotent

Request (`UpdateClusterPeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `ClusterPeerId` | string | yes | pattern `^(clusterpeer-[0-9a-f]{17})$` | The ID of the cluster peer that you want to update. |
| `PeerClusterName` | string | no | length 1..44; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,44}$` | Specifies the name that the file system uses to identify the peer cluster. |
| `PeerAddresses` | list<string> | no | length 1..288 | Specifies the IP addresses of the intercluster logical interfaces (LIFs) on the peer cluster. The addresses that you specify replace the existing peer addresses. |

Response (`UpdateClusterPeerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterPeer` | [ClusterPeer](shapes-2.md#clusterpeer) |  | A description of the cluster peer that was just updated. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`ClusterPeerNotFound`](shapes-1.md#clusterpeernotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror)

### `UpdateDataRepositoryAssociation`

- Updates the configuration of an existing data repository association on an Amazon FSx for Lustre file system. Data repository associations are supported on all FSx for Lustre 2.12 and 2.15 file systems, excluding `scratch_1` deployment type.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UpdateDataRepositoryAssociation`
- CLI: `aws fsx update-data-repository-association`
- boto3: `update_data_repository_association` (client `fsx`)
- IAM actions: `fsx:UpdateDataRepositoryAssociation`
- Idempotent

Request (`UpdateDataRepositoryAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | yes | length 13..23; pattern `^(dra-[0-9a-f]{8,})$` | The ID of the data repository association that you are updating. |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `ImportedFileChunkSize` | integer | no | range 1..512000 | For files imported from a data repository, this value determines the stripe count and maximum amount of data per file (in MiB) stored on a single physical disk. The maximum number of disks that a single file can be striped across is limited by the total number of disks that make up the file system.<br>The default chunk size is 1,024 MiB (1 GiB) and can go as high as 512,000 MiB (500 GiB). Amazon S3 objects have a maximum size of 5 TB. |
| `S3` | [S3DataRepositoryConfiguration](shapes-2.md#s3datarepositoryconfiguration) | no |  | The configuration for an Amazon S3 data repository linked to an Amazon FSx Lustre file system with a data repository association. The configuration defines which file events (new, changed, or deleted files or directories) are automatically imported from the linked data repository to the file system or automatically exported from the file system to the data repository. |

Response (`UpdateDataRepositoryAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Association` | [DataRepositoryAssociation](shapes-2.md#datarepositoryassociation) |  | The response object returned after the data repository association is updated. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`DataRepositoryAssociationNotFound`](shapes-1.md#datarepositoryassociationnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded)

### `UpdateFileCache`

- Updates the configuration of an existing Amazon File Cache resource. You can update multiple properties in a single request.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UpdateFileCache`
- CLI: `aws fsx update-file-cache`
- boto3: `update_file_cache` (client `fsx`)
- IAM actions: `fsx:UpdateFileCache`
- Idempotent

Request (`UpdateFileCacheRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileCacheId` | string | yes | length 11..21; pattern `^(fc-[0-9a-f]{8,})$` | The ID of the cache that you are updating. |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `LustreConfiguration` | [UpdateFileCacheLustreConfiguration](shapes-2.md#updatefilecachelustreconfiguration) | no |  | The configuration updates for an Amazon File Cache resource. |

Response (`UpdateFileCacheResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileCache` | [FileCache](shapes-1.md#filecache) |  | A description of the cache that was updated. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileCacheNotFound`](shapes-1.md#filecachenotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`MissingFileCacheConfiguration`](shapes-1.md#missingfilecacheconfiguration), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation)

### `UpdateFileSystem`

- Use this operation to update the configuration of an existing Amazon FSx file system. You can update multiple properties in a single request.<br>For FSx for Windows File Server file systems, you can update the following properties:<br>- `AuditLogConfiguration`<br>- `AutomaticBackupRetentionDays`<br>- `DailyAutomaticBackupStartTime`<br>- `DiskIopsConfiguration`<br>- `SelfManagedActiveDirectoryConfiguration`<br>- `StorageCapacity`<br>- `StorageType`<br>- `ThroughputCapacity`<br>- `WeeklyMaintenanceStartTime`<br>For FSx for Lustre file systems, you can update the following properties:<br>- `AutoImportPolicy`<br>- `AutomaticBackupRetentionDays`<br>- `DailyAutomaticBackupStartTime`<br>- `DataCompressionType`<br>- `FileSystemTypeVersion`<br>- `LogConfiguration`<br>- `LustreReadCacheConfiguration`<br>- `LustreRootSquashConfiguration`<br>- `MetadataConfiguration`<br>- `PerUnitStorageThroughput`<br>- `StorageCapacity`<br>- `ThroughputCapacity`<br>- `WeeklyMaintenanceStartTime`<br>For FSx for ONTAP file systems, you can update the following properties:<br>- `AddRouteTableIds`<br>- `AutomaticBackupRetentionDays`<br>- `DailyAutomaticBackupStartTime`<br>- `DiskIopsConfiguration`<br>- `EndpointIpv6AddressRange`<br>- `FsxAdminPassword`<br>- `HAPairs`<br>- `RemoveRouteTableIds`<br>- `StorageCapacity`<br>- `ThroughputCapacity`<br>- `ThroughputCapacityPerHAPair`<br>- `WeeklyMaintenanceStartTime`<br>For FSx for OpenZFS file systems, you can update the following properties:<br>- `AddRouteTableIds`<br>- `AutomaticBackupRetentionDays`<br>- `CopyTagsToBackups`<br>- `CopyTagsToVolumes`<br>- `DailyAutomaticBackupStartTime`<br>- `DiskIopsConfiguration`<br>- `EndpointIpv6AddressRange`<br>- `ReadCacheConfiguration`<br>- `RemoveRouteTableIds`<br>- `StorageCapacity`<br>- `ThroughputCapacity`<br>- `WeeklyMaintenanceStartTime`
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UpdateFileSystem`
- CLI: `aws fsx update-file-system`
- boto3: `update_file_system` (client `fsx`)
- IAM actions: `fsx:UpdateFileSystem`

Request (`UpdateFileSystemRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The ID of the file system that you are updating. |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` | A string of up to 63 ASCII characters that Amazon FSx uses to ensure idempotent updates. This string is automatically filled on your behalf when you use the Command Line Interface (CLI) or an Amazon Web Services SDK. |
| `StorageCapacity` | integer | no | range 0..2147483647 | Use this parameter to increase the storage capacity of an FSx for Windows File Server, FSx for Lustre, FSx for OpenZFS, or FSx for ONTAP file system. For second-generation and third-generation FSx for ONTAP file systems, you can also decrease the storage capacity. Specifies the storage capacity target value, in GiB, for the file system that you're updating.<br>Note:<br>You can't make a storage capacity increase request if there is an existing storage capacity increase request in progress.<br>For Lustre file systems, the storage capacity target value can be the following:<br>- For `SCRATCH_2`, `PERSISTENT_1`, and `PERSISTENT_2 SSD` deployment types, valid values are in multiples of 2400 GiB. The value must be greater than the current storage capacity.<br>- For `PERSISTENT HDD` file systems, valid values are multiples of 6000 GiB for 12-MBps throughput per TiB file systems and multiples of 1800 GiB for 40-MBps throughput per TiB file systems. The values must be greater than the current storage capacity.<br>- For `SCRATCH_1` file systems, you can't increase the storage capacity.<br>For more information, see [Managing storage and throughput capacity](https://docs.aws.amazon.com/fsx/latest/LustreGuide/managing-storage-capacity.html) in the FSx for Lustre User Guide.<br>For FSx for OpenZFS file systems, the storage capacity target value must be at least 10 percent greater than the current storage capacity value. For more information, see [Managing storage capacity](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/managing-storage-capacity.html) in the FSx for OpenZFS User Guide.<br>For Windows file systems, the storage capacity target value must be at least 10 percent greater than the current storage capacity value. To increase storage capacity, the file system must have at least 16 MBps of throughput capacity. For more information, see [Managing storage capacity](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/managing-storage-capacity.html) in the Amazon FSxfor Windows File Server User Guide.<br>For ONTAP file systems, when increasing storage capacity, the storage capacity target value must be at least 10 percent greater than the current storage capacity value. If that increase would reach or exceed the maximum SSD storage capacity for your file system's configuration, you can specify any greater value up to that maximum. When decreasing storage capacity on second-generation and third-generation file systems, the target value must be at least 9 percent smaller than the current SSD storage capacity. For more information, see [File system storage capacity and IOPS](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/storage-capacity-and-IOPS.html) in the Amazon FSx for NetApp ONTAP User Guide. |
| `WindowsConfiguration` | [UpdateFileSystemWindowsConfiguration](shapes-3.md#updatefilesystemwindowsconfiguration) | no |  | The configuration updates for an Amazon FSx for Windows File Server file system. |
| `LustreConfiguration` | [UpdateFileSystemLustreConfiguration](shapes-2.md#updatefilesystemlustreconfiguration) | no |  |  |
| `OntapConfiguration` | [UpdateFileSystemOntapConfiguration](shapes-3.md#updatefilesystemontapconfiguration) | no |  |  |
| `OpenZFSConfiguration` | [UpdateFileSystemOpenZFSConfiguration](shapes-3.md#updatefilesystemopenzfsconfiguration) | no |  | The configuration updates for an FSx for OpenZFS file system. |
| `StorageType` | [StorageType](shapes-2.md#storagetype) | no |  |  |
| `FileSystemTypeVersion` | string | no | length 1..20; pattern `^[0-9](.[0-9]*)*$` | The Lustre version you are updating an FSx for Lustre file system to. Valid values are `2.12` and `2.15`. The value you choose must be newer than the file system's current Lustre version. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | Changes the network type of an FSx for OpenZFS file system. |

Response (`UpdateFileSystemResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileSystem` | [FileSystem](shapes-3.md#filesystem) |  | A description of the file system that was updated. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidNetworkSettings`](shapes-1.md#invalidnetworksettings), [`MissingFileSystemConfiguration`](shapes-1.md#missingfilesystemconfiguration), [`ServiceLimitExceeded`](shapes-2.md#servicelimitexceeded), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation)

### `UpdateSharedVpcConfiguration`

- Configures whether participant accounts in your organization can create Amazon FSx for NetApp ONTAP Multi-AZ file systems in subnets that are shared by a virtual private cloud (VPC) owner. For more information, see the [Amazon FSx for NetApp ONTAP User Guide](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/maz-shared-vpc.html).<br>Note:<br>We strongly recommend that participant-created Multi-AZ file systems in the shared VPC are deleted before you disable this feature. Once the feature is disabled, these file systems will enter a `MISCONFIGURED` state and behave like Single-AZ file systems. For more information, see [Important considerations before disabling shared VPC support for Multi-AZ file systems](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/maz-shared-vpc.html#disabling-maz-vpc-sharing).
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UpdateSharedVpcConfiguration`
- CLI: `aws fsx update-shared-vpc-configuration`
- boto3: `update_shared_vpc_configuration` (client `fsx`)
- IAM actions: `fsx:UpdateSharedVpcConfiguration`

Request (`UpdateSharedVpcConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableFsxRouteTableUpdatesFromParticipantAccounts` | string | no | length 4..5; pattern `^(?i)(true\|false)$` | Specifies whether participant accounts can create FSx for ONTAP Multi-AZ file systems in shared subnets. Set to `true` to enable or `false` to disable. |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |

Response (`UpdateSharedVpcConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnableFsxRouteTableUpdatesFromParticipantAccounts` | string | length 4..5; pattern `^(?i)(true\|false)$` | Indicates whether participant accounts can create FSx for ONTAP Multi-AZ file systems in shared subnets. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror)

### `UpdateSnapmirrorPolicy`

- Updates an Amazon FSx for NetApp ONTAP SnapMirror policy.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UpdateSnapmirrorPolicy`
- CLI: `aws fsx update-snapmirror-policy`
- boto3: `update_snapmirror_policy` (client `fsx`)
- IAM actions: `fsx:UpdateSnapmirrorPolicy`
- Idempotent

Request (`UpdateSnapmirrorPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `SnapmirrorPolicyId` | string | yes | pattern `^(snapmirrorpol-[0-9a-f]{17})$` | The ID of the SnapMirror policy that you want to update. |
| `RetentionRules` | list<[SnapmirrorPolicyRetentionRule](shapes-2.md#snapmirrorpolicyretentionrule)> | no | length 0..10 | Specifies the rules that determine which snapshots SnapMirror retains on the destination volume, based on their SnapMirror labels. The rules that you specify replace all the SnapMirror policy's existing retention rules. To keep an existing rule, include it in the list. To remove all retention rules, specify an empty list. |
| `TransferSchedule` | string | no | length 0..256; pattern `^[a-zA-Z0-9_:.-]{0,256}$` | Specifies the name of the ONTAP schedule that determines when SnapMirror transfers data. To remove the transfer schedule, specify an empty string. |
| `NetworkCompressionEnabled` | boolean | no |  | Specifies whether SnapMirror compresses data when it transfers the data over the network. |
| `ThrottleInKbps` | long | no | range 0.. | Specifies the maximum bandwidth, in kilobytes per second (KBps), that SnapMirror uses to transfer data. A value of `0` means that the bandwidth is unlimited. |

Response (`UpdateSnapmirrorPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapmirrorPolicy` | [SnapmirrorPolicy](shapes-2.md#snapmirrorpolicy) |  | A description of the SnapMirror policy that was just updated. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`SnapmirrorPolicyNotFound`](shapes-2.md#snapmirrorpolicynotfound)

### `UpdateSnapmirrorRelationship`

- Updates an Amazon FSx for NetApp ONTAP SnapMirror relationship.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UpdateSnapmirrorRelationship`
- CLI: `aws fsx update-snapmirror-relationship`
- boto3: `update_snapmirror_relationship` (client `fsx`)
- IAM actions: `fsx:UpdateSnapmirrorRelationship`
- Idempotent

Request (`UpdateSnapmirrorRelationshipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `SnapmirrorRelationshipId` | string | yes | pattern `^(snapmirror-[0-9a-f]{17})$` | The ID of the SnapMirror relationship that you want to update. |
| `PolicyId` | string | no | pattern `^(snapmirrorpol-[0-9a-f]{17})$` | Specifies the ID of the SnapMirror policy that the SnapMirror relationship uses. |
| `TransferSchedule` | string | no | length 0..256; pattern `^[a-zA-Z0-9_:.-]{0,256}$` | Specifies the name of the ONTAP schedule that determines when SnapMirror transfers data for the relationship. This schedule overrides the transfer schedule of the SnapMirror policy. |
| `ThrottleInKbps` | long | no | range 0.. | Specifies the maximum bandwidth, in kilobytes per second (KBps), that SnapMirror uses to transfer data for the relationship. A value of `0` means that the bandwidth is unlimited. This value overrides the throttle of the SnapMirror policy. |
| `State` | [UpdatableSnapmirrorRelationshipState](shapes-2.md#updatablesnapmirrorrelationshipstate) | no |  | Specifies the state to set for the SnapMirror relationship:<br>- `SNAPMIRRORED` – Resumes a paused SnapMirror relationship, or resynchronizes a broken-off SnapMirror relationship.<br>- `PAUSED` – Pauses SnapMirror transfers for the relationship.<br>- `BROKEN_OFF` – Breaks off the SnapMirror relationship, which makes the destination volume writable.<br>Important:<br>Setting `State` to `SNAPMIRRORED` on a relationship that is `BROKEN_OFF` might resynchronize the relationship. A resync overwrites the destination volume with data from the source volume, and discards any data written to the destination volume that isn't present on the source volume. Use caution when you resynchronize a relationship. |

Response (`UpdateSnapmirrorRelationshipResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapmirrorRelationship` | [SnapmirrorRelationship](shapes-2.md#snapmirrorrelationship) |  | A description of the SnapMirror relationship that was just updated. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`SnapmirrorRelationshipNotFound`](shapes-2.md#snapmirrorrelationshipnotfound)

### `UpdateSnapshot`

- Updates an Amazon FSx for OpenZFS or Amazon FSx for NetApp ONTAP snapshot.<br>For Amazon FSx for OpenZFS snapshots, you can update only the name. For Amazon FSx for NetApp ONTAP snapshots, you can update the name and the properties in `OntapConfiguration`.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UpdateSnapshot`
- CLI: `aws fsx update-snapshot`
- boto3: `update_snapshot` (client `fsx`)
- IAM actions: `fsx:UpdateSnapshot`
- Idempotent

Request (`UpdateSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `Name` | string | no | length 1..203; pattern `^[a-zA-Z0-9_:.-]{1,203}$` | The name of the snapshot to update. |
| `SnapshotId` | string | yes | length 11..28; pattern `^((fs)?volsnap-[0-9a-f]{8,})$` | The ID of the snapshot that you want to update, in the format `fsvolsnap-0123456789abcdef0`. |
| `OntapConfiguration` | [UpdateOntapSnapshotConfiguration](shapes-3.md#updateontapsnapshotconfiguration) | no |  | The configuration of the ONTAP snapshot that you are updating. |

Response (`UpdateSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshot` | [Snapshot](shapes-3.md#snapshot) |  | Returned after a successful `UpdateSnapshot` operation, describing the snapshot that you updated. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`SnapshotNotFound`](shapes-2.md#snapshotnotfound)

### `UpdateSnapshotPolicy`

- Updates an Amazon FSx for NetApp ONTAP snapshot policy. You can enable or disable the snapshot policy.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UpdateSnapshotPolicy`
- CLI: `aws fsx update-snapshot-policy`
- boto3: `update_snapshot_policy` (client `fsx`)
- IAM actions: `fsx:UpdateSnapshotPolicy`
- Idempotent

Request (`UpdateSnapshotPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `SnapshotPolicyId` | string | yes | length 29..29; pattern `^snapshotpol-[0-9a-f]{17}$` | The ID of the snapshot policy that you want to update. |
| `Enabled` | boolean | no |  | Specifies whether the snapshot policy is enabled. |

Response (`UpdateSnapshotPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotPolicy` | [SnapshotPolicy](shapes-2.md#snapshotpolicy) |  | A description of the snapshot policy that was just updated. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`SnapshotPolicyNotFound`](shapes-2.md#snapshotpolicynotfound)

### `UpdateStorageVirtualMachine`

- Updates an FSx for ONTAP storage virtual machine (SVM).
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UpdateStorageVirtualMachine`
- CLI: `aws fsx update-storage-virtual-machine`
- boto3: `update_storage_virtual_machine` (client `fsx`)
- IAM actions: `fsx:UpdateStorageVirtualMachine`

Request (`UpdateStorageVirtualMachineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActiveDirectoryConfiguration` | [UpdateSvmActiveDirectoryConfiguration](shapes-3.md#updatesvmactivedirectoryconfiguration) | no |  | Specifies updates to an SVM's Microsoft Active Directory (AD) configuration. |
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `StorageVirtualMachineId` | string | yes | length 21..21; pattern `^(svm-[0-9a-f]{17,})$` | The ID of the SVM that you want to update, in the format `svm-0123456789abcdef0`. |
| `SvmAdminPassword` | string | no | length 8..50; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{8,50}$`; sensitive | Specifies a new SvmAdminPassword. |

Response (`UpdateStorageVirtualMachineResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StorageVirtualMachine` | [StorageVirtualMachine](shapes-2.md#storagevirtualmachine) |  |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`StorageVirtualMachineNotFound`](shapes-2.md#storagevirtualmachinenotfound), [`UnsupportedOperation`](shapes-2.md#unsupportedoperation)

### `UpdateStorageVirtualMachinePeer`

- Updates an Amazon FSx for NetApp ONTAP storage virtual machine (SVM) peer relationship.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UpdateStorageVirtualMachinePeer`
- CLI: `aws fsx update-storage-virtual-machine-peer`
- boto3: `update_storage_virtual_machine_peer` (client `fsx`)
- IAM actions: `fsx:UpdateStorageVirtualMachinePeer`
- Idempotent

Request (`UpdateStorageVirtualMachinePeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `StorageVirtualMachinePeerId` | string | yes | pattern `^(svmpeer-[0-9a-f]{17})$` | The ID of the SVM peer that you want to update. |
| `Applications` | list<[StorageVirtualMachinePeerApplication](shapes-2.md#storagevirtualmachinepeerapplication)> | no | length 1..4 | Specifies the applications that the SVM peer relationship authorizes. The applications that you specify replace the existing applications. |
| `PeerSvmAlias` | string | no | length 1..41; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,41}$` | Specifies the name that the local cluster uses to identify the peer SVM. |
| `State` | [StorageVirtualMachinePeerUpdateState](shapes-2.md#storagevirtualmachinepeerupdatestate) | no |  | Specifies the state to set for the SVM peer relationship:<br>- `PEERED` – Accepts a pending peering request, or resumes a suspended SVM peer relationship.<br>- `SUSPENDED` – Suspends the SVM peer relationship.<br>- `REJECTED` – Rejects a pending peering request. |

Response (`UpdateStorageVirtualMachinePeerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StorageVirtualMachinePeer` | [StorageVirtualMachinePeer](shapes-2.md#storagevirtualmachinepeer) |  | A description of the SVM peer that was just updated. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`StorageVirtualMachinePeerNotFound`](shapes-2.md#storagevirtualmachinepeernotfound)

### `UpdateVolume`

- Updates the configuration of an Amazon FSx for NetApp ONTAP or Amazon FSx for OpenZFS volume.
- HTTP: `POST /` with `X-Amz-Target: AWSSimbaAPIService_v20180301.UpdateVolume`
- CLI: `aws fsx update-volume`
- boto3: `update_volume` (client `fsx`)
- IAM actions: `fsx:UpdateVolume`

Request (`UpdateVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..63; pattern `^[A-za-z0-9_.-]{0,63}$` |  |
| `VolumeId` | string | yes | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the volume that you want to update, in the format `fsvol-0123456789abcdef0`. |
| `OntapConfiguration` | [UpdateOntapVolumeConfiguration](shapes-3.md#updateontapvolumeconfiguration) | no |  | The configuration of the ONTAP volume that you are updating. |
| `Name` | string | no | length 1..203; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,203}$` | The name of the OpenZFS volume. OpenZFS root volumes are automatically named `FSX`. Child volume names must be unique among their parent volume's children. The name of the volume is part of the mount string for the OpenZFS volume. |
| `OpenZFSConfiguration` | [UpdateOpenZFSVolumeConfiguration](shapes-3.md#updateopenzfsvolumeconfiguration) | no |  | The configuration of the OpenZFS volume that you are updating. |

Response (`UpdateVolumeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Volume` | [Volume](shapes-3.md#volume) |  | A description of the volume just updated. Returned after a successful `UpdateVolume` API operation. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncompatibleParameterError`](shapes-1.md#incompatibleparametererror), [`InternalServerError`](shapes-1.md#internalservererror), [`MissingVolumeConfiguration`](shapes-1.md#missingvolumeconfiguration), [`VolumeNotFound`](shapes-3.md#volumenotfound)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_fsx.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/fsx/2018-03-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/fsx/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

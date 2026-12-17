---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json
---

# Amazon FSx data types (fsx) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `fsx`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json#L2525-L2535 (shape `CloneSplitAction`, lines 2525-2535 of the model file, verbatim):

```json
    "com.amazonaws.fsx#CloneSplitAction": {
      "type": "enum",
      "members": {
        "START": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "START"
          }
        }
      }
    },
```

## Options / Props

### AccessPointAlreadyOwnedByYou

- Kind: structure (error, client, HTTP 409)
- An access point with that name already exists in the Amazon Web Services Region in your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1..128 | An error code indicating that an access point with that name already exists in the Amazon Web Services Region in your Amazon Web Services account. |
| `Message` | string | no | length 1..256 |  |

### ActiveDirectoryBackupAttributes

- Kind: structure
- The Microsoft Active Directory attributes of the Amazon FSx for Windows File Server file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no | length 1..255; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,255}$` | The fully qualified domain name of the self-managed Active Directory directory. |
| `ActiveDirectoryId` | string | no | length 12..12; pattern `^d-[0-9a-f]{10}$` | The ID of the Amazon Web Services Managed Microsoft Active Directory instance to which the file system is joined. |
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |

### ActiveDirectoryError

- Kind: structure (error, client)
- An Active Directory error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActiveDirectoryId` | string | yes | length 12..12; pattern `^d-[0-9a-f]{10}$` | The directory ID of the directory that an error pertains to. |
| `Type` | [ActiveDirectoryErrorType](shapes-1.md#activedirectoryerrortype) | no |  | The type of Active Directory error. |
| `Message` | string | no | length 1..256 |  |

### ActiveDirectoryErrorType

- Kind: enum
- The type of error relating to Microsoft Active Directory. NOT_FOUND means that no directory was found by specifying the given directory. INCOMPATIBLE_MODE means that the directory specified is not a Microsoft AD directory. WRONG_VPC means that the specified directory isn't accessible from the specified VPC. WRONG_STAGE means that the specified directory isn't currently in the ACTIVE state.

| Value | Description |
|---|---|
| `DOMAIN_NOT_FOUND` |  |
| `INCOMPATIBLE_DOMAIN_MODE` |  |
| `WRONG_VPC` |  |
| `INVALID_NETWORK_TYPE` |  |
| `INVALID_DOMAIN_STAGE` |  |

### AdministrativeActionFailureDetails

- Kind: structure
- Provides information about a failed administrative action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 | Error message providing details about the failed administrative action. |

### AdministrativeActionType

- Kind: enum
- Describes the type of administrative action, as follows:<br>- `FILE_SYSTEM_UPDATE` - A file system update administrative action initiated from the Amazon FSx console, API (`UpdateFileSystem`), or CLI (`update-file-system`).<br>- `THROUGHPUT_OPTIMIZATION` - After the `FILE_SYSTEM_UPDATE` task to increase a file system's throughput capacity has been completed successfully, a `THROUGHPUT_OPTIMIZATION` task starts.<br>You can track the storage-optimization progress using the `ProgressPercent` property. When `THROUGHPUT_OPTIMIZATION` has been completed successfully, the parent `FILE_SYSTEM_UPDATE` action status changes to `COMPLETED`. For more information, see [Managing throughput capacity](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/managing-throughput-capacity.html) in the Amazon FSx for Windows File Server User Guide.<br>- `STORAGE_OPTIMIZATION` - After the `FILE_SYSTEM_UPDATE` task to increase a file system's storage capacity has completed successfully, a `STORAGE_OPTIMIZATION` task starts.<br>- For Windows and ONTAP, storage optimization is the process of migrating the file system data to newer larger disks.<br>- For Lustre, storage optimization consists of rebalancing the data across the existing and newly added file servers.<br>You can track the storage-optimization progress using the `ProgressPercent` property. When `STORAGE_OPTIMIZATION` has been completed successfully, the parent `FILE_SYSTEM_UPDATE` action status changes to `COMPLETED`. For more information, see [Managing storage capacity](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/managing-storage-capacity.html) in the Amazon FSx for Windows File Server User Guide, [Managing storage capacity](https://docs.aws.amazon.com/fsx/latest/LustreGuide/managing-storage-capacity.html) in the Amazon FSx for Lustre User Guide, and [Managing storage capacity and provisioned IOPS](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/managing-storage-capacity.html) in the Amazon FSx for NetApp ONTAP User Guide.<br>- `FILE_SYSTEM_ALIAS_ASSOCIATION` - A file system update to associate a new Domain Name System (DNS) alias with the file system. For more information, see [AssociateFileSystemAliases](https://docs.aws.amazon.com/fsx/latest/APIReference/API_AssociateFileSystemAliases.html).<br>- `FILE_SYSTEM_ALIAS_DISASSOCIATION` - A file system update to disassociate a DNS alias from the file system. For more information, see [DisassociateFileSystemAliases](https://docs.aws.amazon.com/fsx/latest/APIReference/API_DisassociateFileSystemAliases.html).<br>- `IOPS_OPTIMIZATION` - After the `FILE_SYSTEM_UPDATE` task to increase a file system's throughput capacity has been completed successfully, a `IOPS_OPTIMIZATION` task starts.<br>You can track the storage-optimization progress using the `ProgressPercent` property. When `IOPS_OPTIMIZATION` has been completed successfully, the parent `FILE_SYSTEM_UPDATE` action status changes to `COMPLETED`. For more information, see [Managing provisioned SSD IOPS](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/managing-provisioned-ssd-iops.html) in the Amazon FSx for Windows File Server User Guide.<br>- `STORAGE_TYPE_OPTIMIZATION` - After the `FILE_SYSTEM_UPDATE` task to increase a file system's throughput capacity has been completed successfully, a `STORAGE_TYPE_OPTIMIZATION` task starts.<br>You can track the storage-optimization progress using the `ProgressPercent` property. When `STORAGE_TYPE_OPTIMIZATION` has been completed successfully, the parent `FILE_SYSTEM_UPDATE` action status changes to `COMPLETED`.<br>- `VOLUME_UPDATE` - A volume update to an Amazon FSx for OpenZFS volume initiated from the Amazon FSx console, API (`UpdateVolume`), or CLI (`update-volume`).<br>- `VOLUME_RESTORE` - An Amazon FSx for OpenZFS volume is returned to the state saved by the specified snapshot, initiated from an API (`RestoreVolumeFromSnapshot`) or CLI (`restore-volume-from-snapshot`).<br>- `SNAPSHOT_UPDATE` - A snapshot update to an Amazon FSx for OpenZFS volume initiated from the Amazon FSx console, API (`UpdateSnapshot`), or CLI (`update-snapshot`).<br>- `RELEASE_NFS_V3_LOCKS` - Tracks the release of Network File System (NFS) V3 locks on an Amazon FSx for OpenZFS file system.<br>- `DOWNLOAD_DATA_FROM_BACKUP` - An FSx for ONTAP backup is being restored to a new volume on a second-generation or third-generation file system. Once the all the file metadata is loaded onto the volume, you can mount the volume with read-only access. during this process.<br>- `VOLUME_INITIALIZE_WITH_SNAPSHOT` - A volume is being created from a snapshot on a different FSx for OpenZFS file system. You can initiate this from the Amazon FSx console, API (`CreateVolume`), or CLI (`create-volume`) when using the using the `FULL_COPY` strategy.<br>- `VOLUME_UPDATE_WITH_SNAPSHOT` - A volume is being updated from a snapshot on a different FSx for OpenZFS file system. You can initiate this from the Amazon FSx console, API (`CopySnapshotAndUpdateVolume`), or CLI (`copy-snapshot-and-update-volume`).<br>- `VOLUME_CLONE_SPLIT` - An FSx for ONTAP volume clone is being split from its parent volume. You can initiate this from the Amazon FSx console, Amazon FSx API (`UpdateVolume`) or CLI (`update-volume`) by setting `SplitAction` to `START` in the volume's `CloneConfiguration`.

| Value | Description |
|---|---|
| `FILE_SYSTEM_UPDATE` |  |
| `STORAGE_OPTIMIZATION` |  |
| `FILE_SYSTEM_ALIAS_ASSOCIATION` |  |
| `FILE_SYSTEM_ALIAS_DISASSOCIATION` |  |
| `VOLUME_UPDATE` |  |
| `SNAPSHOT_UPDATE` |  |
| `RELEASE_NFS_V3_LOCKS` |  |
| `VOLUME_RESTORE` |  |
| `THROUGHPUT_OPTIMIZATION` |  |
| `IOPS_OPTIMIZATION` |  |
| `STORAGE_TYPE_OPTIMIZATION` |  |
| `MISCONFIGURED_STATE_RECOVERY` |  |
| `VOLUME_UPDATE_WITH_SNAPSHOT` |  |
| `VOLUME_INITIALIZE_WITH_SNAPSHOT` |  |
| `DOWNLOAD_DATA_FROM_BACKUP` |  |
| `VOLUME_CLONE_SPLIT` |  |

### AggregateConfiguration

- Kind: structure
- Used to specify configuration options for a volume’s storage aggregate or aggregates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Aggregates` | list<string> | no | length 0..6 | The list of aggregates that this volume resides on. Aggregates are storage pools which make up your primary storage tier. Each high-availability (HA) pair has one aggregate. The names of the aggregates map to the names of the aggregates in the ONTAP CLI and REST API. For FlexVols, there will always be a single entry.<br>Amazon FSx responds with an HTTP status code 400 (Bad Request) for the following conditions:<br>- The strings in the value of `Aggregates` are not are not formatted as `aggrX`, where X is a number between 1 and 12.<br>- The value of `Aggregates` contains aggregates that are not present.<br>- One or more of the aggregates supplied are too close to the volume limit to support adding more volumes. |
| `TotalConstituents` | integer | no | range 1..200 | The total number of constituents this FlexGroup volume has. Not applicable for FlexVols. |

### Alias

- Kind: structure
- A DNS alias that is associated with the file system. You can use a DNS alias to access a file system using user-defined DNS names, in addition to the default DNS name that Amazon FSx assigns to the file system. For more information, see [DNS aliases](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/managing-dns-aliases.html) in the FSx for Windows File Server User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 4..253; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{4,253}$` | The name of the DNS alias. The alias name has to meet the following requirements:<br>- Formatted as a fully-qualified domain name (FQDN), `hostname.domain`, for example, `accounting.example.com`.<br>- Can contain alphanumeric characters, the underscore (\_), and the hyphen (-).<br>- Cannot start or end with a hyphen.<br>- Can start with a numeric.<br>For DNS names, Amazon FSx stores alphabetic characters as lowercase letters (a-z), regardless of how you specify them: as uppercase letters, lowercase letters, or the corresponding letters in escape codes. |
| `Lifecycle` | [AliasLifecycle](shapes-1.md#aliaslifecycle) | no |  | Describes the state of the DNS alias.<br>- AVAILABLE - The DNS alias is associated with an Amazon FSx file system.<br>- CREATING - Amazon FSx is creating the DNS alias and associating it with the file system.<br>- CREATE_FAILED - Amazon FSx was unable to associate the DNS alias with the file system.<br>- DELETING - Amazon FSx is disassociating the DNS alias from the file system and deleting it.<br>- DELETE_FAILED - Amazon FSx was unable to disassociate the DNS alias from the file system. |

### AliasLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `CREATING` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `DELETE_FAILED` |  |

### AllowedSvmMode

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `NONE` |  |
| `SPECIFIED` |  |

### AutoExportPolicy

- Kind: structure
- Describes a data repository association's automatic export policy. The `AutoExportPolicy` defines the types of updated objects on the file system that will be automatically exported to the data repository. As you create, modify, or delete files, Amazon FSx for Lustre automatically exports the defined changes asynchronously once your application finishes modifying the file.<br>The `AutoExportPolicy` is only supported on Amazon FSx for Lustre file systems with a data repository association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Events` | list<[EventType](shapes-1.md#eventtype)> | no | length 0..3 | The `AutoExportPolicy` can have the following event values:<br>- `NEW` - New files and directories are automatically exported to the data repository as they are added to the file system.<br>- `CHANGED` - Changes to files and directories on the file system are automatically exported to the data repository.<br>- `DELETED` - Files and directories are automatically deleted on the data repository when they are deleted on the file system.<br>You can define any combination of event types for your `AutoExportPolicy`. |

### AutoImportPolicy

- Kind: structure
- Describes the data repository association's automatic import policy. The AutoImportPolicy defines how Amazon FSx keeps your file metadata and directory listings up to date by importing changes to your Amazon FSx for Lustre file system as you modify objects in a linked S3 bucket.<br>The `AutoImportPolicy` is only supported on Amazon FSx for Lustre file systems with a data repository association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Events` | list<[EventType](shapes-1.md#eventtype)> | no | length 0..3 | The `AutoImportPolicy` can have the following event values:<br>- `NEW` - Amazon FSx automatically imports metadata of files added to the linked S3 bucket that do not currently exist in the FSx file system.<br>- `CHANGED` - Amazon FSx automatically updates file metadata and invalidates existing file content on the file system as files change in the data repository.<br>- `DELETED` - Amazon FSx automatically deletes files on the file system as corresponding files are deleted in the data repository.<br>You can define any combination of event types for your `AutoImportPolicy`. |

### AutoImportPolicyType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `NEW` |  |
| `NEW_CHANGED` |  |
| `NEW_CHANGED_DELETED` |  |

### AutocommitPeriod

- Kind: structure
- Sets the autocommit period of files in an FSx for ONTAP SnapLock volume, which determines how long the files must remain unmodified before they're automatically transitioned to the write once, read many (WORM) state.<br>For more information, see [Autocommit](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/worm-state.html#worm-state-autocommit).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AutocommitPeriodType](shapes-1.md#autocommitperiodtype) | yes |  | Defines the type of time for the autocommit period of a file in an FSx for ONTAP SnapLock volume. Setting this value to `NONE` disables autocommit. The default value is `NONE`. |
| `Value` | integer | no | range 1..65535 | Defines the amount of time for the autocommit period of a file in an FSx for ONTAP SnapLock volume. The following ranges are valid:<br>- `Minutes`: 5 - 65,535<br>- `Hours`: 1 - 65,535<br>- `Days`: 1 - 3,650<br>- `Months`: 1 - 120<br>- `Years`: 1 - 10 |

### AutocommitPeriodType

- Kind: enum

| Value | Description |
|---|---|
| `MINUTES` |  |
| `HOURS` |  |
| `DAYS` |  |
| `MONTHS` |  |
| `YEARS` |  |
| `NONE` |  |

### BackupBeingCopied

- Kind: structure (error, client)
- You can't delete a backup while it's being copied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |
| `BackupId` | string | no | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` |  |

### BackupFailureDetails

- Kind: structure
- If backup creation fails, this structure contains the details of that failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 | A message describing the backup-creation failure. |

### BackupInProgress

- Kind: structure (error, client)
- Another backup is already under way. Wait for completion before initiating additional backups of this file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### BackupLifecycle

- Kind: enum
- The lifecycle status of the backup.<br>- `AVAILABLE` - The backup is fully available.<br>- `PENDING` - For user-initiated backups on Lustre file systems only; Amazon FSx hasn't started creating the backup.<br>- `CREATING` - Amazon FSx is creating the new user-initiated backup.<br>- `TRANSFERRING` - For user-initiated backups on Lustre file systems only; Amazon FSx is backing up the file system.<br>- `COPYING` - Amazon FSx is copying the backup.<br>- `DELETED` - Amazon FSx deleted the backup and it's no longer available.<br>- `FAILED` - Amazon FSx couldn't finish the backup.

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `CREATING` |  |
| `TRANSFERRING` |  |
| `DELETED` |  |
| `FAILED` |  |
| `PENDING` |  |
| `COPYING` |  |

### BackupNotFound

- Kind: structure (error, client)
- No Amazon FSx backups were found based upon the supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### BackupRestoring

- Kind: structure (error, client)
- You can't delete a backup while it's being used to restore a file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The ID of a file system being restored from the backup. |

### BackupType

- Kind: enum
- The type of the backup.

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `USER_INITIATED` |  |
| `AWS_BACKUP` |  |

### BadRequest

- Kind: structure (error, client)
- A generic error indicating a failure with a client request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### CloneConfiguration

- Kind: structure
- Describes the parent volume, and the snapshot if one was specified, that an FSx for ONTAP volume clone was created from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentVolumeId` | string | no | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the parent volume that the clone was created from. |
| `SnapshotId` | string | no | length 11..28; pattern `^((fs)?volsnap-[0-9a-f]{8,})$` | The ID of the snapshot of the parent volume that the clone was created from, if you specified one when you created the clone. |

### CloneSplitAction

- Kind: enum

| Value | Description |
|---|---|
| `START` |  |

### ClusterPeerAuthenticationStatus

- Kind: structure
- Describes the authentication status of an Amazon FSx for NetApp ONTAP cluster peer relationship.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | string | no | length 1..64 | The authentication state of the cluster peer relationship. |
| `InUse` | string | no | length 1..64 | The status of the authentication that the cluster peer relationship is using. |

### ClusterPeerFilter

- Kind: structure
- A filter used to restrict the results of describe calls for Amazon FSx for NetApp ONTAP cluster peers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ClusterPeerFilterName](shapes-1.md#clusterpeerfiltername) | no |  | The name for this filter. |
| `Values` | list<string> | no | length 0..20 | The values of the filter. These are all the values for any of the applied filters. |

### ClusterPeerFilterName

- Kind: enum

| Value | Description |
|---|---|
| `file-system-id` |  |

### ClusterPeerLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `DELETING` |  |
| `FAILED` |  |

### ClusterPeerNotFound

- Kind: structure (error, client)
- No Amazon FSx cluster peers were found based on the supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### CreateAggregateConfiguration

- Kind: structure
- Used to specify the configuration options for an FSx for ONTAP volume's storage aggregate or aggregates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Aggregates` | list<string> | no | length 0..6 | Used to specify the names of aggregates on which the volume will be created. |
| `ConstituentsPerAggregate` | integer | no | range 1..200 | Used to explicitly set the number of constituents within the FlexGroup per storage aggregate. This field is optional when creating a FlexGroup volume. If unspecified, the default value will be 8. This field cannot be provided when creating a FlexVol volume. |

### CreateAndAttachS3AccessPointOntapConfiguration

- Kind: structure
- Specifies the FSx for ONTAP volume that the S3 access point will be attached to, and the file system user identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeId` | string | yes | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the FSx for ONTAP volume to which you want the S3 access point attached. |
| `FileSystemIdentity` | [OntapFileSystemIdentity](shapes-1.md#ontapfilesystemidentity) | yes |  | Specifies the file system user identity to use for authorizing file read and write requests that are made using this S3 access point. |

### CreateAndAttachS3AccessPointOpenZFSConfiguration

- Kind: structure
- Specifies the FSx for OpenZFS volume that the S3 access point will be attached to, and the file system user identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeId` | string | yes | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the FSx for OpenZFS volume to which you want the S3 access point attached. |
| `FileSystemIdentity` | [OpenZFSFileSystemIdentity](shapes-1.md#openzfsfilesystemidentity) | yes |  | Specifies the file system user identity to use for authorizing file read and write requests that are made using this S3 access point. |

### CreateCloneConfiguration

- Kind: structure
- Specifies the parent volume, and optionally the snapshot, that an FSx for ONTAP volume clone is created from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentVolumeId` | string | yes | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | Specifies the ID of the volume to clone. |
| `SnapshotId` | string | no | length 11..28; pattern `^((fs)?volsnap-[0-9a-f]{8,})$` | Specifies the ID of a snapshot of the parent volume to create the clone from. The snapshot's lifecycle state must be `AVAILABLE`. If you don't specify a snapshot, ONTAP creates a new snapshot of the parent volume and creates the clone from it. |

### CreateFileCacheLustreConfiguration

- Kind: structure
- The Amazon File Cache configuration for the cache that you are creating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PerUnitStorageThroughput` | integer | yes | range 12..1000 | Provisions the amount of read and write throughput for each 1 tebibyte (TiB) of cache storage capacity, in MB/s/TiB. The only supported value is `1000`. |
| `DeploymentType` | [FileCacheLustreDeploymentType](shapes-1.md#filecachelustredeploymenttype) | yes |  | Specifies the cache deployment type, which must be `CACHE_1`. |
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `MetadataConfiguration` | [FileCacheLustreMetadataConfiguration](shapes-1.md#filecachelustremetadataconfiguration) | yes |  | The configuration for a Lustre MDT (Metadata Target) storage volume. |

### CreateFileSystemLustreConfiguration

- Kind: structure
- The Lustre configuration for the file system being created.<br>Note:<br>The following parameters are not supported for file systems with a data repository association created with .<br>- `AutoImportPolicy`<br>- `ExportPath`<br>- `ImportedFileChunkSize`<br>- `ImportPath`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` | (Optional) The preferred start time to perform weekly maintenance, formatted d:HH:MM in the UTC time zone, where d is the weekday number, from 1 through 7, beginning with Monday and ending with Sunday. |
| `ImportPath` | string | no | length 3..4357; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{3,4357}$` | (Optional) The path to the Amazon S3 bucket (including the optional prefix) that you're using as the data repository for your Amazon FSx for Lustre file system. The root of your FSx for Lustre file system will be mapped to the root of the Amazon S3 bucket you select. An example is `s3://import-bucket/optional-prefix`. If you specify a prefix after the Amazon S3 bucket name, only object keys with that prefix are loaded into the file system.<br>Note:<br>This parameter is not supported for file systems with a data repository association. |
| `ExportPath` | string | no | length 3..4357; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{3,4357}$` | (Optional) Specifies the path in the Amazon S3 bucket where the root of your Amazon FSx file system is exported. The path must use the same Amazon S3 bucket as specified in ImportPath. You can provide an optional prefix to which new and changed data is to be exported from your Amazon FSx for Lustre file system. If an `ExportPath` value is not provided, Amazon FSx sets a default export path, `s3://import-bucket/FSxLustre[creation-timestamp]`. The timestamp is in UTC format, for example `s3://import-bucket/FSxLustre20181105T222312Z`.<br>The Amazon S3 export bucket must be the same as the import bucket specified by `ImportPath`. If you specify only a bucket name, such as `s3://import-bucket`, you get a 1:1 mapping of file system objects to S3 bucket objects. This mapping means that the input data in S3 is overwritten on export. If you provide a custom prefix in the export path, such as `s3://import-bucket/[custom-optional-prefix]`, Amazon FSx exports the contents of your file system to that export prefix in the Amazon S3 bucket.<br>Note:<br>This parameter is not supported for file systems with a data repository association. |
| `ImportedFileChunkSize` | integer | no | range 1..512000 | (Optional) For files imported from a data repository, this value determines the stripe count and maximum amount of data per file (in MiB) stored on a single physical disk. The maximum number of disks that a single file can be striped across is limited by the total number of disks that make up the file system.<br>The default chunk size is 1,024 MiB (1 GiB) and can go as high as 512,000 MiB (500 GiB). Amazon S3 objects have a maximum size of 5 TB.<br>Note:<br>This parameter is not supported for file systems with a data repository association. |
| `DeploymentType` | [LustreDeploymentType](shapes-1.md#lustredeploymenttype) | no |  | (Optional) Choose `SCRATCH_1` and `SCRATCH_2` deployment types when you need temporary storage and shorter-term processing of data. The `SCRATCH_2` deployment type provides in-transit encryption of data and higher burst throughput capacity than `SCRATCH_1`.<br>Choose `PERSISTENT_1` for longer-term storage and for throughput-focused workloads that aren’t latency-sensitive. `PERSISTENT_1` supports encryption of data in transit, and is available in all Amazon Web Services Regions in which FSx for Lustre is available.<br>Choose `PERSISTENT_2` for longer-term storage and for latency-sensitive workloads that require the highest levels of IOPS/throughput. `PERSISTENT_2` supports the SSD and Intelligent-Tiering storage classes. You can optionally specify a metadata configuration mode for `PERSISTENT_2` which supports increasing metadata performance. `PERSISTENT_2` is available in a limited number of Amazon Web Services Regions. For more information, and an up-to-date list of Amazon Web Services Regions in which `PERSISTENT_2` is available, see [Deployment and storage class options for FSx for Lustre file systems](https://docs.aws.amazon.com/fsx/latest/LustreGuide/using-fsx-lustre.html) in the Amazon FSx for Lustre User Guide.<br>Note:<br>If you choose `PERSISTENT_2`, and you set `FileSystemTypeVersion` to `2.10`, the `CreateFileSystem` operation fails.<br>Encryption of data in transit is automatically turned on when you access `SCRATCH_2`, `PERSISTENT_1`, and `PERSISTENT_2` file systems from Amazon EC2 instances that support automatic encryption in the Amazon Web Services Regions where they are available. For more information about encryption in transit for FSx for Lustre file systems, see [Encrypting data in transit](https://docs.aws.amazon.com/fsx/latest/LustreGuide/encryption-in-transit-fsxl.html) in the Amazon FSx for Lustre User Guide.<br>(Default = `SCRATCH_1`) |
| `AutoImportPolicy` | [AutoImportPolicyType](shapes-1.md#autoimportpolicytype) | no |  | (Optional) When you create your file system, your existing S3 objects appear as file and directory listings. Use this parameter to choose how Amazon FSx keeps your file and directory listings up to date as you add or modify objects in your linked S3 bucket. `AutoImportPolicy` can have the following values:<br>- `NONE` - (Default) AutoImport is off. Amazon FSx only updates file and directory listings from the linked S3 bucket when the file system is created. FSx does not update file and directory listings for any new or changed objects after choosing this option.<br>- `NEW` - AutoImport is on. Amazon FSx automatically imports directory listings of any new objects added to the linked S3 bucket that do not currently exist in the FSx file system.<br>- `NEW_CHANGED` - AutoImport is on. Amazon FSx automatically imports file and directory listings of any new objects added to the S3 bucket and any existing objects that are changed in the S3 bucket after you choose this option.<br>- `NEW_CHANGED_DELETED` - AutoImport is on. Amazon FSx automatically imports file and directory listings of any new objects added to the S3 bucket, any existing objects that are changed in the S3 bucket, and any objects that were deleted in the S3 bucket.<br>For more information, see [Automatically import updates from your S3 bucket](https://docs.aws.amazon.com/fsx/latest/LustreGuide/older-deployment-types.html#legacy-auto-import-from-s3).<br>Note:<br>This parameter is not supported for file systems with a data repository association. |
| `PerUnitStorageThroughput` | integer | no | range 12..1000 | Required with `PERSISTENT_1` and `PERSISTENT_2` deployment types using an SSD or HDD storage class, provisions the amount of read and write throughput for each 1 tebibyte (TiB) of file system storage capacity, in MB/s/TiB. File system throughput capacity is calculated by multiplying ﬁle system storage capacity (TiB) by the `PerUnitStorageThroughput` (MB/s/TiB). For a 2.4-TiB ﬁle system, provisioning 50 MB/s/TiB of `PerUnitStorageThroughput` yields 120 MB/s of ﬁle system throughput. You pay for the amount of throughput that you provision.<br>Valid values:<br>- For `PERSISTENT_1` SSD storage: 50, 100, 200 MB/s/TiB.<br>- For `PERSISTENT_1` HDD storage: 12, 40 MB/s/TiB.<br>- For `PERSISTENT_2` SSD storage: 125, 250, 500, 1000 MB/s/TiB. |
| `DailyAutomaticBackupStartTime` | string | no | length 5..5; pattern `^([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `AutomaticBackupRetentionDays` | integer | no | range 0..90 | The number of days to retain automatic backups. Setting this property to `0` disables automatic backups. You can retain automatic backups for a maximum of 90 days. The default is `0`. |
| `CopyTagsToBackups` | boolean | no |  | (Optional) Not available for use with file systems that are linked to a data repository. A boolean flag indicating whether tags for the file system should be copied to backups. The default value is false. If `CopyTagsToBackups` is set to true, all file system tags are copied to all automatic and user-initiated backups when the user doesn't specify any backup-specific tags. If `CopyTagsToBackups` is set to true and you specify one or more backup tags, only the specified tags are copied to backups. If you specify one or more tags when creating a user-initiated backup, no tags are copied from the file system, regardless of this value.<br>(Default = `false`)<br>For more information, see [Working with backups](https://docs.aws.amazon.com/fsx/latest/LustreGuide/using-backups-fsx.html) in the Amazon FSx for Lustre User Guide. |
| `DriveCacheType` | [DriveCacheType](shapes-1.md#drivecachetype) | no |  | The type of drive cache used by `PERSISTENT_1` file systems that are provisioned with HDD storage devices. This parameter is required when storage type is HDD. Set this property to `READ` to improve the performance for frequently accessed files by caching up to 20% of the total storage capacity of the file system.<br>This parameter is required when `StorageType` is set to `HDD`. |
| `DataCompressionType` | [DataCompressionType](shapes-1.md#datacompressiontype) | no |  | Sets the data compression configuration for the file system. `DataCompressionType` can have the following values:<br>- `NONE` - (Default) Data compression is turned off when the file system is created.<br>- `LZ4` - Data compression is turned on with the LZ4 algorithm.<br>For more information, see [Lustre data compression](https://docs.aws.amazon.com/fsx/latest/LustreGuide/data-compression.html) in the Amazon FSx for Lustre User Guide. |
| `EfaEnabled` | boolean | no |  | (Optional) Specifies whether Elastic Fabric Adapter (EFA) and GPUDirect Storage (GDS) support is enabled for the Amazon FSx for Lustre file system.<br>On file systems that use the Intelligent-Tiering storage class, you can enable EFA only when `ThroughputCapacity` is 4000 MBps or a multiple of 4000 MBps.<br>(Default = `false`) |
| `LogConfiguration` | [LustreLogCreateConfiguration](shapes-1.md#lustrelogcreateconfiguration) | no |  | The Lustre logging configuration used when creating an Amazon FSx for Lustre file system. When logging is enabled, Lustre logs error and warning events for data repositories associated with your file system to Amazon CloudWatch Logs. |
| `RootSquashConfiguration` | [LustreRootSquashConfiguration](shapes-1.md#lustrerootsquashconfiguration) | no |  | The Lustre root squash configuration used when creating an Amazon FSx for Lustre file system. When enabled, root squash restricts root-level access from clients that try to access your file system as a root user. |
| `MetadataConfiguration` | [CreateFileSystemLustreMetadataConfiguration](shapes-1.md#createfilesystemlustremetadataconfiguration) | no |  | The Lustre metadata performance configuration for the creation of an FSx for Lustre file system using a `PERSISTENT_2` deployment type. |
| `ThroughputCapacity` | integer | no | range 4000..2000000 | Specifies the throughput of an FSx for Lustre file system using the Intelligent-Tiering storage class, measured in megabytes per second (MBps). Valid values are 1000 MBps, 2000 MBps, and multiples of 4000 MBps, up to a maximum of 2000000 MBps. You pay for the amount of throughput that you provision. |
| `DataReadCacheConfiguration` | [LustreReadCacheConfiguration](shapes-1.md#lustrereadcacheconfiguration) | no |  | Specifies the optional provisioned SSD read cache on FSx for Lustre file systems that use the Intelligent-Tiering storage class. Required when `StorageType` is set to `INTELLIGENT_TIERING`. |

### CreateFileSystemLustreMetadataConfiguration

- Kind: structure
- The Lustre metadata performance configuration for the creation of an Amazon FSx for Lustre file system using a `PERSISTENT_2` deployment type. The configuration uses a Metadata IOPS value to set the maximum rate of metadata disk IOPS supported by the file system.<br>After creation, the file system supports increasing metadata performance. For more information on Metadata IOPS, see [Lustre metadata performance configuration](https://docs.aws.amazon.com/fsx/latest/LustreGuide/managing-metadata-performance.html#metadata-configuration) in the Amazon FSx for Lustre User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Iops` | integer | no | range 1500..192000 | (USER_PROVISIONED mode only) Specifies the number of Metadata IOPS to provision for the file system. This parameter sets the maximum rate of metadata disk IOPS supported by the file system.<br>- For SSD file systems, valid values are `1500`, `3000`, `6000`, `12000`, and multiples of `12000` up to a maximum of `192000`.<br>- For Intelligent-Tiering file systems, valid values are `1500`, `3000`, `6000`, `12000`, and multiples of `12000` up to a maximum of `192000`.<br>You can't provision fewer Metadata IOPS than AUTOMATIC mode provisions for your file system.<br>Note:<br>`Iops` doesn’t have a default value. If you're using USER_PROVISIONED mode, you can choose to specify a valid value. If you're using AUTOMATIC mode, you cannot specify a value because FSx for Lustre automatically sets the value based on your file system's storage capacity for SSD file systems, and on throughput capacity for Intelligent-Tiering file systems. |
| `Mode` | [MetadataConfigurationMode](shapes-1.md#metadataconfigurationmode) | yes |  | The metadata configuration mode for provisioning Metadata IOPS for an FSx for Lustre file system using a `PERSISTENT_2` deployment type.<br>- In AUTOMATIC mode, FSx for Lustre provisions and scales Metadata IOPS for you. For SSD file systems, the number is based on storage capacity. For Intelligent-Tiering file systems, it is based on throughput capacity.<br>- In USER_PROVISIONED mode, you specify the number of Metadata IOPS to provision for your file system. |

### CreateFileSystemOntapConfiguration

- Kind: structure
- The ONTAP configuration properties of the FSx for ONTAP file system that you are creating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomaticBackupRetentionDays` | integer | no | range 0..90 | The number of days to retain automatic backups. Setting this property to `0` disables automatic backups and deletes all existing automatic backups for the file system's volumes. You can retain automatic backups for a maximum of 90 days. The default is `30`. |
| `DailyAutomaticBackupStartTime` | string | no | length 5..5; pattern `^([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `DeploymentType` | [OntapDeploymentType](shapes-1.md#ontapdeploymenttype) | yes |  | Specifies the FSx for ONTAP file system deployment type to use in creating the file system.<br>- `MULTI_AZ_1` - A high availability file system configured for Multi-AZ redundancy to tolerate temporary Availability Zone (AZ) unavailability. This is a first-generation FSx for ONTAP file system.<br>- `MULTI_AZ_2` - A high availability file system configured for Multi-AZ redundancy to tolerate temporary AZ unavailability. This is a second-generation FSx for ONTAP file system.<br>- `SINGLE_AZ_1` - A file system configured for Single-AZ redundancy. This is a first-generation FSx for ONTAP file system.<br>- `SINGLE_AZ_2` - A file system configured with multiple high-availability (HA) pairs for Single-AZ redundancy. This is a second-generation FSx for ONTAP file system.<br>- `MULTI_AZ_3` - A high availability file system configured for Multi-AZ redundancy to tolerate temporary AZ unavailability. This is a third-generation FSx for ONTAP file system.<br>- `SINGLE_AZ_3` - A file system configured with multiple high-availability (HA) pairs for Single-AZ redundancy. This is a third-generation FSx for ONTAP file system.<br>For information about the use cases for Multi-AZ and Single-AZ deployments, refer to [Choosing a file system deployment type](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/high-availability-AZ.html). |
| `EndpointIpAddressRange` | string | no | length 9..17; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{9,17}$` | (Multi-AZ only) Specifies the IPv4 address range in which the endpoints to access your file system will be created. By default in the Amazon FSx API, Amazon FSx selects an unused IP address range for you from the 198.19.\* range. By default in the Amazon FSx console, Amazon FSx chooses the last 64 IP addresses from the VPC’s primary CIDR range to use as the endpoint IP address range for the file system. You can have overlapping endpoint IP addresses for file systems deployed in the same VPC/route tables, as long as they don't overlap with any subnet. |
| `FsxAdminPassword` | string | no | length 8..50; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{8,50}$`; sensitive | The ONTAP administrative password for the `fsxadmin` user with which you administer your file system using the NetApp ONTAP CLI and REST API. |
| `DiskIopsConfiguration` | [DiskIopsConfiguration](shapes-1.md#diskiopsconfiguration) | no |  | The SSD IOPS configuration for the FSx for ONTAP file system. |
| `PreferredSubnetId` | string | no | length 15..24; pattern `^(subnet-[0-9a-f]{8,})$` | Required when `DeploymentType` is set to `MULTI_AZ_1`, `MULTI_AZ_2`, or `MULTI_AZ_3`. This specifies the subnet in which you want the preferred file server to be located. |
| `RouteTableIds` | list<string> | no | length 0..50 | (Multi-AZ only) Specifies the route tables in which Amazon FSx creates the rules for routing traffic to the correct file server. You should specify all virtual private cloud (VPC) route tables associated with the subnets in which your clients are located. By default, Amazon FSx selects your VPC's default route table.<br>Note:<br>Amazon FSx manages these route tables for Multi-AZ file systems using tag-based authentication. These route tables are tagged with `Key: AmazonFSx; Value: ManagedByAmazonFSx`. When creating FSx for ONTAP Multi-AZ file systems using CloudFormation we recommend that you add the `Key: AmazonFSx; Value: ManagedByAmazonFSx` tag manually. |
| `ThroughputCapacity` | integer | no | range 8..2147483647 | Sets the throughput capacity for the file system that you're creating in megabytes per second (MBps). For more information, see [Managing throughput capacity](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/managing-throughput-capacity.html) in the FSx for ONTAP User Guide.<br>Amazon FSx responds with an HTTP status code 400 (Bad Request) for the following conditions:<br>- The value of `ThroughputCapacity` and `ThroughputCapacityPerHAPair` are not the same value.<br>- The value of `ThroughputCapacity` when divided by the value of `HAPairs` is outside of the valid range for `ThroughputCapacity`. |
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `HAPairs` | integer | no | range 1..12 | Specifies how many high-availability (HA) pairs of file servers will power your file system. First-generation file systems are powered by 1 HA pair. Second-generation and third-generation multi-AZ file systems are powered by 1 HA pair. Second-generation and third-generation single-AZ file systems are powered by up to 12 HA pairs. The default value is 1. The value of this property affects the values of `StorageCapacity`, `Iops`, and `ThroughputCapacity`. For more information, see [High-availability (HA) pairs](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/administering-file-systems.html#HA-pairs) in the FSx for ONTAP user guide. Block storage protocol support (iSCSI and NVMe over TCP) is disabled on file systems with more than 6 HA pairs. For more information, see [Using block storage protocols](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/supported-fsx-clients.html#using-block-storage).<br>Amazon FSx responds with an HTTP status code 400 (Bad Request) for the following conditions:<br>- The value of `HAPairs` is less than 1 or greater than 12.<br>- The value of `HAPairs` is greater than 1 and the value of `DeploymentType` is `SINGLE_AZ_1`, `MULTI_AZ_1`, `MULTI_AZ_2`, or `MULTI_AZ_3`. |
| `ThroughputCapacityPerHAPair` | integer | no | range 128..2147483647 | Use to choose the throughput capacity per HA pair, rather than the total throughput for the file system.<br>You can define either the `ThroughputCapacityPerHAPair` or the `ThroughputCapacity` when creating a file system, but not both.<br>This field and `ThroughputCapacity` are the same for file systems powered by one HA pair.<br>- For `SINGLE_AZ_1` and `MULTI_AZ_1` file systems, valid values are 128, 256, 512, 1024, 2048, or 4096 MBps.<br>- For `SINGLE_AZ_2`, valid values are 1536, 3072, or 6144 MBps.<br>- For `MULTI_AZ_2`, valid values are 384, 768, 1536, 3072, or 6144 MBps.<br>- For `SINGLE_AZ_3`, valid values are 1536, 3072, 6144, 12288, or 18432 MBps.<br>- For `MULTI_AZ_3`, valid values are 384, 768, 1536, 3072, 6144, 12288, or 18432 MBps.<br>Amazon FSx responds with an HTTP status code 400 (Bad Request) for the following conditions:<br>- The value of `ThroughputCapacity` and `ThroughputCapacityPerHAPair` are not the same value for file systems with one HA pair.<br>- The value of deployment type is `SINGLE_AZ_2` or `SINGLE_AZ_3` and `ThroughputCapacity` / `ThroughputCapacityPerHAPair` is not a valid HA pair (a value between 1 and 12).<br>- The value of `ThroughputCapacityPerHAPair` is not a valid value. |
| `EndpointIpv6AddressRange` | string | no | length 4..43; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{4,43}$` | (Multi-AZ only) Specifies the IPv6 address range in which the endpoints to access your file system will be created. By default in the Amazon FSx API and Amazon FSx console, Amazon FSx selects an available /118 IP address range for you from one of the VPC's CIDR ranges. You can have overlapping endpoint IP addresses for file systems deployed in the same VPC/route tables, as long as they don't overlap with any subnet. |

### CreateOntapSnapshotConfiguration

- Kind: structure
- Specifies the configuration of the ONTAP snapshot that you are creating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapmirrorLabel` | string | no | length 0..31 | Specifies the SnapMirror label to assign to the snapshot. SnapMirror policies use labels to select which snapshots to replicate to a destination volume. |
| `ExpiryTime` | timestamp | no |  | Specifies the date and time when the snapshot expires. You can't delete the snapshot before this time. |
| `SnaplockExpiryTime` | timestamp | no |  | Specifies the date and time until which the snapshot is locked. This setting takes effect only if snapshot locking is enabled on the volume. Snapshot locking is separate from SnapLock, and enabling SnapLock on a volume doesn't enable snapshot locking. You can't delete the snapshot before this time. |

### CreateOpenZFSOriginSnapshotConfiguration

- Kind: structure
- The snapshot configuration to use when creating an Amazon FSx for OpenZFS volume from a snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotARN` | string | yes | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `CopyStrategy` | [OpenZFSCopyStrategy](shapes-1.md#openzfscopystrategy) | yes |  | Specifies the strategy used when copying data from the snapshot to the new volume.<br>- `CLONE` - The new volume references the data in the origin snapshot. Cloning a snapshot is faster than copying data from the snapshot to a new volume and doesn't consume disk throughput. However, the origin snapshot can't be deleted if there is a volume using its copied data.<br>- `FULL_COPY` - Copies all data from the snapshot to the new volume.<br>Specify this option to create the volume from a snapshot on another FSx for OpenZFS file system.<br>Note:<br>The `INCREMENTAL_COPY` option is only for updating an existing volume by using a snapshot from another FSx for OpenZFS file system. For more information, see [CopySnapshotAndUpdateVolume](https://docs.aws.amazon.com/fsx/latest/APIReference/API_CopySnapshotAndUpdateVolume.html). |

### CreateSnapmirrorDestination

- Kind: structure
- Specifies the destination endpoint of the Amazon FSx for NetApp ONTAP SnapMirror relationship that you are creating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeId` | string | yes | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | Specifies the ID of the destination volume. |

### CreateSnapmirrorSource

- Kind: structure
- Specifies the source endpoint of the Amazon FSx for NetApp ONTAP SnapMirror relationship that you are creating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | yes | length 1..512; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,512}$` | Specifies the path of the source volume, in the format `svm_name:volume_name`. |

### DataCompressionType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `LZ4` |  |

### DataRepositoryAssociationNotFound

- Kind: structure (error, client)
- No data repository associations were found based upon the supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### DataRepositoryConfiguration

- Kind: structure
- The data repository configuration object for Lustre file systems returned in the response of the `CreateFileSystem` operation.<br>This data type is not supported on file systems with a data repository association. For file systems with a data repository association, see .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Lifecycle` | [DataRepositoryLifecycle](shapes-1.md#datarepositorylifecycle) | no |  | Describes the state of the file system's S3 durable data repository, if it is configured with an S3 repository. The lifecycle can have the following values:<br>- `CREATING` - The data repository configuration between the FSx file system and the linked S3 data repository is being created. The data repository is unavailable.<br>- `AVAILABLE` - The data repository is available for use.<br>- `MISCONFIGURED` - Amazon FSx cannot automatically import updates from the S3 bucket until the data repository configuration is corrected. For more information, see [Troubleshooting a Misconfigured linked S3 bucket](https://docs.aws.amazon.com/fsx/latest/LustreGuide/troubleshooting.html#troubleshooting-misconfigured-data-repository).<br>- `UPDATING` - The data repository is undergoing a customer initiated update and availability may be impacted.<br>- `FAILED` - The data repository is in a terminal state that cannot be recovered. |
| `ImportPath` | string | no | length 3..4357; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{3,4357}$` | The import path to the Amazon S3 bucket (and optional prefix) that you're using as the data repository for your FSx for Lustre file system, for example `s3://import-bucket/optional-prefix`. If a prefix is specified after the Amazon S3 bucket name, only object keys with that prefix are loaded into the file system. |
| `ExportPath` | string | no | length 3..4357; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{3,4357}$` | The export path to the Amazon S3 bucket (and prefix) that you are using to store new and changed Lustre file system files in S3. |
| `ImportedFileChunkSize` | integer | no | range 1..512000 | For files imported from a data repository, this value determines the stripe count and maximum amount of data per file (in MiB) stored on a single physical disk. The maximum number of disks that a single file can be striped across is limited by the total number of disks that make up the file system.<br>The default chunk size is 1,024 MiB (1 GiB) and can go as high as 512,000 MiB (500 GiB). Amazon S3 objects have a maximum size of 5 TB. |
| `AutoImportPolicy` | [AutoImportPolicyType](shapes-1.md#autoimportpolicytype) | no |  | Describes the file system's linked S3 data repository's `AutoImportPolicy`. The AutoImportPolicy configures how Amazon FSx keeps your file and directory listings up to date as you add or modify objects in your linked S3 bucket. `AutoImportPolicy` can have the following values:<br>- `NONE` - (Default) AutoImport is off. Amazon FSx only updates file and directory listings from the linked S3 bucket when the file system is created. FSx does not update file and directory listings for any new or changed objects after choosing this option.<br>- `NEW` - AutoImport is on. Amazon FSx automatically imports directory listings of any new objects added to the linked S3 bucket that do not currently exist in the FSx file system.<br>- `NEW_CHANGED` - AutoImport is on. Amazon FSx automatically imports file and directory listings of any new objects added to the S3 bucket and any existing objects that are changed in the S3 bucket after you choose this option.<br>- `NEW_CHANGED_DELETED` - AutoImport is on. Amazon FSx automatically imports file and directory listings of any new objects added to the S3 bucket, any existing objects that are changed in the S3 bucket, and any objects that were deleted in the S3 bucket. |
| `FailureDetails` | [DataRepositoryFailureDetails](shapes-1.md#datarepositoryfailuredetails) | no |  |  |

### DataRepositoryFailureDetails

- Kind: structure
- Provides detailed information about the data repository if its `Lifecycle` is set to `MISCONFIGURED` or `FAILED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### DataRepositoryLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `AVAILABLE` |  |
| `MISCONFIGURED` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `FAILED` |  |

### DataRepositoryTaskEnded

- Kind: structure (error, client)
- The data repository task could not be canceled because the task has already ended.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### DataRepositoryTaskExecuting

- Kind: structure (error, client)
- An existing data repository task is currently executing on the file system. Wait until the existing task has completed, then create the new task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### DataRepositoryTaskFailureDetails

- Kind: structure
- Provides information about why a data repository task failed. Only populated when the task `Lifecycle` is set to `FAILED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### DataRepositoryTaskFilter

- Kind: structure
- (Optional) An array of filter objects you can use to filter the response of data repository tasks you will see in the response. You can filter the tasks returned in the response by one or more file system IDs, task lifecycles, and by task type. A filter object consists of a filter `Name`, and one or more `Values` for the filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [DataRepositoryTaskFilterName](shapes-1.md#datarepositorytaskfiltername) | no |  | Name of the task property to use in filtering the tasks returned in the response.<br>- Use `file-system-id` to retrieve data repository tasks for specific file systems.<br>- Use `task-lifecycle` to retrieve data repository tasks with one or more specific lifecycle states, as follows: CANCELED, EXECUTING, FAILED, PENDING, and SUCCEEDED. |
| `Values` | list<string> | no | length 0..20 | Use Values to include the specific file system IDs and task lifecycle states for the filters you are using. |

### DataRepositoryTaskFilterName

- Kind: enum

| Value | Description |
|---|---|
| `file-system-id` |  |
| `task-lifecycle` |  |
| `data-repository-association-id` |  |
| `file-cache-id` |  |

### DataRepositoryTaskLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `EXECUTING` |  |
| `FAILED` |  |
| `SUCCEEDED` |  |
| `CANCELED` |  |
| `CANCELING` |  |

### DataRepositoryTaskNotFound

- Kind: structure (error, client)
- The data repository task or tasks you specified could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### DataRepositoryTaskStatus

- Kind: structure
- Provides the task status showing a running total of the total number of files to be processed, the number successfully processed, and the number of files the task failed to process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalCount` | long | no |  | The total number of files that the task will process. While a task is executing, the sum of `SucceededCount` plus `FailedCount` may not equal `TotalCount`. When the task is complete, `TotalCount` equals the sum of `SucceededCount` plus `FailedCount`. |
| `SucceededCount` | long | no |  | A running total of the number of files that the task has successfully processed. |
| `FailedCount` | long | no |  | A running total of the number of files that the task failed to process. |
| `LastUpdatedTime` | timestamp | no |  | The time at which the task status was last updated. |
| `ReleasedCapacity` | long | no |  | The total amount of data, in GiB, released by an Amazon File Cache AUTO_RELEASE_DATA task that automatically releases files from the cache. |

### DataRepositoryTaskType

- Kind: enum

| Value | Description |
|---|---|
| `EXPORT_TO_REPOSITORY` |  |
| `IMPORT_METADATA_FROM_REPOSITORY` |  |
| `RELEASE_DATA_FROM_FILESYSTEM` |  |
| `AUTO_RELEASE_DATA` |  |

### DeleteFileSystemOpenZFSOption

- Kind: enum

| Value | Description |
|---|---|
| `DELETE_CHILD_VOLUMES_AND_SNAPSHOTS` |  |

### DeleteOpenZFSVolumeOption

- Kind: enum

| Value | Description |
|---|---|
| `DELETE_CHILD_VOLUMES_AND_SNAPSHOTS` |  |

### DeleteVolumeOpenZFSConfiguration

- Kind: structure
- A value that specifies whether to delete all child volumes and snapshots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | list<[DeleteOpenZFSVolumeOption](shapes-1.md#deleteopenzfsvolumeoption)> | no | length 0..1 | To delete the volume's child volumes, snapshots, and clones, use the string `DELETE_CHILD_VOLUMES_AND_SNAPSHOTS`. |

### DiskIopsConfiguration

- Kind: structure
- The SSD IOPS (input/output operations per second) configuration for an Amazon FSx for NetApp ONTAP, Amazon FSx for Windows File Server, or FSx for OpenZFS file system. By default, Amazon FSx automatically provisions 3 IOPS per GB of storage capacity. You can provision additional IOPS per GB of storage. The configuration consists of the total number of provisioned SSD IOPS and how it is was provisioned, or the mode (by the customer or by Amazon FSx).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [DiskIopsConfigurationMode](shapes-1.md#diskiopsconfigurationmode) | no |  | Specifies whether the file system is using the `AUTOMATIC` setting of SSD IOPS of 3 IOPS per GB of storage capacity, or if it using a `USER_PROVISIONED` value. |
| `Iops` | long | no | range 0..2147483647 | The total number of SSD IOPS provisioned for the file system.<br>The minimum and maximum values for this property depend on the value of `HAPairs` and `StorageCapacity`. The minimum value is calculated as `StorageCapacity` \* 3 \* `HAPairs` (3 IOPS per GB of `StorageCapacity`). The maximum value is calculated as 200,000 \* `HAPairs`.<br>Amazon FSx responds with an HTTP status code 400 (Bad Request) if the value of `Iops` is outside of the minimum or maximum values. |

### DiskIopsConfigurationMode

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `USER_PROVISIONED` |  |

### DriveCacheType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `READ` |  |

### EventType

- Kind: enum

| Value | Description |
|---|---|
| `NEW` |  |
| `CHANGED` |  |
| `DELETED` |  |

### FileCache

- Kind: structure
- A description of a specific Amazon File Cache resource, which is a response object from the `DescribeFileCaches` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no | length 12..12; pattern `^\d{12}$` |  |
| `CreationTime` | timestamp | no |  |  |
| `FileCacheId` | string | no | length 11..21; pattern `^(fc-[0-9a-f]{8,})$` | The system-generated, unique ID of the cache. |
| `FileCacheType` | [FileCacheType](shapes-1.md#filecachetype) | no |  | The type of cache, which must be `LUSTRE`. |
| `FileCacheTypeVersion` | string | no | length 1..20; pattern `^[0-9](.[0-9]*)*$` | The Lustre version of the cache, which must be `2.12`. |
| `Lifecycle` | [FileCacheLifecycle](shapes-1.md#filecachelifecycle) | no |  | The lifecycle status of the cache. The following are the possible values and what they mean:<br>- `AVAILABLE` - The cache is in a healthy state, and is reachable and available for use.<br>- `CREATING` - The new cache is being created.<br>- `DELETING` - An existing cache is being deleted.<br>- `UPDATING` - The cache is undergoing a customer-initiated update.<br>- `FAILED` - An existing cache has experienced an unrecoverable failure. When creating a new cache, the cache was unable to be created. |
| `FailureDetails` | [FileCacheFailureDetails](shapes-1.md#filecachefailuredetails) | no |  | A structure providing details of any failures that occurred. |
| `StorageCapacity` | integer | no | range 0..2147483647 | The storage capacity of the cache in gibibytes (GiB). |
| `VpcId` | string | no | length 12..21; pattern `^(vpc-[0-9a-f]{8,})$` |  |
| `SubnetIds` | list<string> | no | length 0..50 |  |
| `NetworkInterfaceIds` | list<string> | no | length 0..50 |  |
| `DNSName` | string | no | length 16..275; pattern `^((fs\|fc)i?-[0-9a-f]{8,}\..{4,253})$` | The Domain Name System (DNS) name for the cache. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^.{1,2048}$` | Specifies the ID of the Key Management Service (KMS) key to use for encrypting data on an Amazon File Cache. If a `KmsKeyId` isn't specified, the Amazon FSx-managed KMS key for your account is used. For more information, see [Encrypt](https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html) in the Key Management Service API Reference. |
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `LustreConfiguration` | [FileCacheLustreConfiguration](shapes-1.md#filecachelustreconfiguration) | no |  | The configuration for the Amazon File Cache resource. |
| `DataRepositoryAssociationIds` | list<string> | no | length 0..50 | A list of IDs of data repository associations that are associated with this cache. |

### FileCacheDataRepositoryAssociation

- Kind: structure
- The configuration for a data repository association (DRA) to be created during the Amazon File Cache resource creation. The DRA links the cache to either an Amazon S3 bucket or prefix, or a Network File System (NFS) data repository that supports the NFSv3 protocol.<br>The DRA does not support automatic import or automatic export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileCachePath` | string | yes | length 1..4096; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,4096}$` | A path on the cache that points to a high-level directory (such as `/ns1/`) or subdirectory (such as `/ns1/subdir/`) that will be mapped 1-1 with `DataRepositoryPath`. The leading forward slash in the name is required. Two data repository associations cannot have overlapping cache paths. For example, if a data repository is associated with cache path `/ns1/`, then you cannot link another data repository with cache path `/ns1/ns2`.<br>This path specifies where in your cache files will be exported from. This cache directory can be linked to only one data repository, and no data repository other can be linked to the directory.<br>Note:<br>The cache path can only be set to root (/) on an NFS DRA when `DataRepositorySubdirectories` is specified. If you specify root (/) as the cache path, you can create only one DRA on the cache.<br>The cache path cannot be set to root (/) for an S3 DRA. |
| `DataRepositoryPath` | string | yes | length 3..4357; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{3,4357}$` | The path to the S3 or NFS data repository that links to the cache. You must provide one of the following paths:<br>- The path can be an NFS data repository that links to the cache. The path can be in one of two formats:<br>- If you are not using the `DataRepositorySubdirectories` parameter, the path is to an NFS Export directory (or one of its subdirectories) in the format `nfs://nfs-domain-name/exportpath`. You can therefore link a single NFS Export to a single data repository association.<br>- If you are using the `DataRepositorySubdirectories` parameter, the path is the domain name of the NFS file system in the format `nfs://filer-domain-name`, which indicates the root of the subdirectories specified with the `DataRepositorySubdirectories` parameter.<br>- The path can be an S3 bucket or prefix in the format `s3://bucket-name/prefix/` (where `prefix` is optional). |
| `DataRepositorySubdirectories` | list<string> | no | length 0..500 | A list of NFS Exports that will be linked with this data repository association. The Export paths are in the format `/exportpath1`. To use this parameter, you must configure `DataRepositoryPath` as the domain name of the NFS file system. The NFS file system domain name in effect is the root of the subdirectories. Note that `DataRepositorySubdirectories` is not supported for S3 data repositories. |
| `NFS` | [FileCacheNFSConfiguration](shapes-1.md#filecachenfsconfiguration) | no |  | The configuration for a data repository association that links an Amazon File Cache resource to an NFS data repository. |

### FileCacheFailureDetails

- Kind: structure
- A structure providing details of any failures that occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 | A message describing any failures that occurred. |

### FileCacheLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `CREATING` |  |
| `DELETING` |  |
| `UPDATING` |  |
| `FAILED` |  |

### FileCacheLustreConfiguration

- Kind: structure
- The configuration for the Amazon File Cache resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PerUnitStorageThroughput` | integer | no | range 12..1000 | Per unit storage throughput represents the megabytes per second of read or write throughput per 1 tebibyte of storage provisioned. Cache throughput capacity is equal to Storage capacity (TiB) \* PerUnitStorageThroughput (MB/s/TiB). The only supported value is `1000`. |
| `DeploymentType` | [FileCacheLustreDeploymentType](shapes-1.md#filecachelustredeploymenttype) | no |  | The deployment type of the Amazon File Cache resource, which must be `CACHE_1`. |
| `MountName` | string | no | length 1..8; pattern `^([A-Za-z0-9_-]{1,8})$` | You use the `MountName` value when mounting the cache. If you pass a cache ID to the `DescribeFileCaches` operation, it returns the the `MountName` value as part of the cache's description. |
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `MetadataConfiguration` | [FileCacheLustreMetadataConfiguration](shapes-1.md#filecachelustremetadataconfiguration) | no |  | The configuration for a Lustre MDT (Metadata Target) storage volume. |
| `LogConfiguration` | [LustreLogConfiguration](shapes-1.md#lustrelogconfiguration) | no |  | The configuration for Lustre logging used to write the enabled logging events for your Amazon File Cache resource to Amazon CloudWatch Logs. |

### FileCacheLustreDeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `CACHE_1` |  |

### FileCacheLustreMetadataConfiguration

- Kind: structure
- The configuration for a Lustre MDT (Metadata Target) storage volume. The metadata on Amazon File Cache is managed by a Lustre Metadata Server (MDS) while the actual metadata is persisted on an MDT.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageCapacity` | integer | yes | range 0..2147483647 | The storage capacity of the Lustre MDT (Metadata Target) storage volume in gibibytes (GiB). The only supported value is `2400` GiB. |

### FileCacheNFSConfiguration

- Kind: structure
- The configuration for an NFS data repository association (DRA) created during the creation of the Amazon File Cache resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | [NfsVersion](shapes-1.md#nfsversion) | yes |  | The version of the NFS (Network File System) protocol of the NFS data repository. The only supported value is `NFS3`, which indicates that the data repository must support the NFSv3 protocol. |
| `DnsIps` | list<string> | no | length 0..10 | A list of up to 2 IP addresses of DNS servers used to resolve the NFS file system domain name. The provided IP addresses can either be the IP addresses of a DNS forwarder or resolver that the customer manages and runs inside the customer VPC, or the IP addresses of the on-premises DNS servers. |

### FileCacheNotFound

- Kind: structure (error, client)
- No caches were found based upon supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### FileCacheType

- Kind: enum

| Value | Description |
|---|---|
| `LUSTRE` |  |

### FileSystemEndpoint

- Kind: structure
- An Amazon FSx for NetApp ONTAP file system has two endpoints that are used to access data or to manage the file system using the NetApp ONTAP CLI, REST API, or NetApp SnapMirror. They are the `Management` and `Intercluster` endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DNSName` | string | no | length 16..275; pattern `^((fs\|fc)i?-[0-9a-f]{8,}\..{4,253})$` |  |
| `IpAddresses` | list<string> | no | length 1..24 | The IPv4 addresses of the file system endpoint. |
| `Ipv6Addresses` | list<string> | no | length 1..24 | The IPv6 addresses of the file system endpoint. |

### FileSystemEndpoints

- Kind: structure
- An Amazon FSx for NetApp ONTAP file system has the following endpoints that are used to access data or to manage the file system using the NetApp ONTAP CLI, REST API, or NetApp SnapMirror.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Intercluster` | [FileSystemEndpoint](shapes-1.md#filesystemendpoint) | no |  | An endpoint for managing your file system by setting up NetApp SnapMirror with other ONTAP systems. |
| `Management` | [FileSystemEndpoint](shapes-1.md#filesystemendpoint) | no |  | An endpoint for managing your file system using the NetApp ONTAP CLI and NetApp ONTAP API. |

### FileSystemFailureDetails

- Kind: structure
- A structure providing details of any failures that occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 | A message describing any failures that occurred. |

### FileSystemLifecycle

- Kind: enum
- The lifecycle status of the file system.

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `CREATING` |  |
| `FAILED` |  |
| `DELETING` |  |
| `MISCONFIGURED` |  |
| `UPDATING` |  |
| `MISCONFIGURED_UNAVAILABLE` |  |

### FileSystemLustreMetadataConfiguration

- Kind: structure
- The Lustre metadata performance configuration of an Amazon FSx for Lustre file system using a `PERSISTENT_2` deployment type. The configuration enables the file system to support increasing metadata performance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Iops` | integer | no | range 1500..192000 | The number of Metadata IOPS provisioned for the file system.<br>- For SSD file systems, valid values are `1500`, `3000`, `6000`, `12000`, and multiples of `12000` up to a maximum of `192000`.<br>- For Intelligent-Tiering file systems, valid values are `1500`, `3000`, `6000`, `12000`, and multiples of `12000` up to a maximum of `192000`. |
| `Mode` | [MetadataConfigurationMode](shapes-1.md#metadataconfigurationmode) | yes |  | The metadata configuration mode for provisioning Metadata IOPS for the file system.<br>- In AUTOMATIC mode, FSx for Lustre provisions and scales Metadata IOPS for you. For SSD file systems, the number is based on storage capacity. For Intelligent-Tiering file systems, it is based on throughput capacity.<br>- In USER_PROVISIONED mode, you can choose to specify the number of Metadata IOPS to provision for your file system. |

### FileSystemMaintenanceOperation

- Kind: enum
- An enumeration specifying the currently ongoing maintenance operation.

| Value | Description |
|---|---|
| `PATCHING` |  |
| `BACKING_UP` |  |

### FileSystemNotFound

- Kind: structure (error, client)
- No Amazon FSx file systems were found based upon supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### FileSystemType

- Kind: enum
- The type of Amazon FSx file system.

| Value | Description |
|---|---|
| `WINDOWS` |  |
| `LUSTRE` |  |
| `ONTAP` |  |
| `OPENZFS` |  |

### Filter

- Kind: structure
- A filter used to restrict the results of describe calls. You can use multiple filters to return results that meet all applied filter requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [FilterName](shapes-1.md#filtername) | no |  | The name for this filter. |
| `Values` | list<string> | no | length 0..20 | The values of the filter. These are all the values for any of the applied filters. |

### FilterName

- Kind: enum
- The name for a filter.

| Value | Description |
|---|---|
| `file-system-id` |  |
| `backup-type` |  |
| `file-system-type` |  |
| `volume-id` |  |
| `data-repository-type` |  |
| `file-cache-id` |  |
| `file-cache-type` |  |

### FlexCacheEndpointType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `ORIGIN` |  |
| `CACHE` |  |

### IncompatibleParameterError

- Kind: structure (error, client)
- The error returned when a second request is received with the same client request token but different parameters settings. A client request token should always uniquely identify a single request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Parameter` | string | yes | length 1.. | A parameter that is incompatible with the earlier request. |
| `Message` | string | no | length 1..256 |  |

### IncompatibleRegionForMultiAZ

- Kind: structure (error, client)
- Amazon FSx doesn't support Multi-AZ Windows File Server copy backup in the destination Region, so the copied backup can't be restored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### InputOntapVolumeType

- Kind: enum

| Value | Description |
|---|---|
| `RW` |  |
| `DP` |  |

### InternalServerError

- Kind: structure (error, server)
- A generic error indicating a server-side failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### InvalidAccessPoint

- Kind: structure (error, client, HTTP 400)
- The access point specified doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1..128 | An error code indicating that the access point specified doesn't exist. |
| `Message` | string | no | length 1..256 |  |

### InvalidDataRepositoryType

- Kind: structure (error, client)
- You have filtered the response to a data repository type that is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### InvalidDestinationKmsKey

- Kind: structure (error, client)
- The Key Management Service (KMS) key of the destination backup is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### InvalidExportPath

- Kind: structure (error, client)
- The path provided for data repository export isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### InvalidImportPath

- Kind: structure (error, client)
- The path provided for data repository import isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### InvalidNetworkSettings

- Kind: structure (error, client)
- One or more network settings specified in the request are invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 | Error message explaining what's wrong with network settings. |
| `InvalidSubnetId` | string | no | length 15..24; pattern `^(subnet-[0-9a-f]{8,})$` | The subnet ID that is either invalid or not part of the VPC specified. |
| `InvalidSecurityGroupId` | string | no | length 11..20; pattern `^(sg-[0-9a-f]{8,})$` | The security group ID is either invalid or not part of the VPC specified. |
| `InvalidRouteTableId` | string | no | length 12..21; pattern `^(rtb-[0-9a-f]{8,})$` | The route table ID is either invalid or not part of the VPC specified. |

### InvalidPerUnitStorageThroughput

- Kind: structure (error, client)
- An invalid value for `PerUnitStorageThroughput` was provided. Please create your file system again, using a valid value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### InvalidRegion

- Kind: structure (error, client)
- The Region provided for `SourceRegion` is not valid or is in a different Amazon Web Services partition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### InvalidRequest

- Kind: structure (error, client, HTTP 400)
- The action or operation requested is invalid. Verify that the action is typed correctly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1..128 | An error code indicating that the action or operation requested is invalid. |
| `Message` | string | no | length 1..256 |  |

### InvalidSourceKmsKey

- Kind: structure (error, client)
- The Key Management Service (KMS) key of the source backup is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### LifecycleTransitionReason

- Kind: structure
- Describes why a resource lifecycle state changed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |
| `OntapError` | [OntapError](shapes-1.md#ontaperror) | no |  | The error returned by ONTAP when an operation on the resource fails. Returned only for certain FSx for ONTAP resources. |

### LustreAccessAuditLogLevel

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `WARN_ONLY` |  |
| `ERROR_ONLY` |  |
| `WARN_ERROR` |  |

### LustreDeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `SCRATCH_1` |  |
| `SCRATCH_2` |  |
| `PERSISTENT_1` |  |
| `PERSISTENT_2` |  |

### LustreFileSystemConfiguration

- Kind: structure
- The configuration for the Amazon FSx for Lustre file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` | The preferred start time to perform weekly maintenance, formatted d:HH:MM in the UTC time zone. Here, `d` is the weekday number, from 1 through 7, beginning with Monday and ending with Sunday. |
| `DataRepositoryConfiguration` | [DataRepositoryConfiguration](shapes-1.md#datarepositoryconfiguration) | no |  |  |
| `DeploymentType` | [LustreDeploymentType](shapes-1.md#lustredeploymenttype) | no |  | The deployment type of the FSx for Lustre file system. Scratch deployment type is designed for temporary storage and shorter-term processing of data.<br>`SCRATCH_1` and `SCRATCH_2` deployment types are best suited for when you need temporary storage and shorter-term processing of data. The `SCRATCH_2` deployment type provides in-transit encryption of data and higher burst throughput capacity than `SCRATCH_1`.<br>The `PERSISTENT_1` and `PERSISTENT_2` deployment type is used for longer-term storage and workloads and encryption of data in transit. `PERSISTENT_2` offers higher `PerUnitStorageThroughput` (up to 1000 MB/s/TiB) along with a lower minimum storage capacity requirement (600 GiB). To learn more about FSx for Lustre deployment types, see [Deployment and storage class options for FSx for Lustre file systems](https://docs.aws.amazon.com/fsx/latest/LustreGuide/using-fsx-lustre.html).<br>The default is `SCRATCH_1`. |
| `PerUnitStorageThroughput` | integer | no | range 12..1000 | Per unit storage throughput represents the megabytes per second of read or write throughput per 1 tebibyte of storage provisioned. File system throughput capacity is equal to Storage capacity (TiB) \* PerUnitStorageThroughput (MB/s/TiB). This option is only valid for `PERSISTENT_1` and `PERSISTENT_2` deployment types.<br>Valid values:<br>- For `PERSISTENT_1` SSD storage: 50, 100, 200.<br>- For `PERSISTENT_1` HDD storage: 12, 40.<br>- For `PERSISTENT_2` SSD storage: 125, 250, 500, 1000. |
| `MountName` | string | no | length 1..8; pattern `^([A-Za-z0-9_-]{1,8})$` | You use the `MountName` value when mounting the file system.<br>For the `SCRATCH_1` deployment type, this value is always "`fsx`". For `SCRATCH_2`, `PERSISTENT_1`, and `PERSISTENT_2` deployment types, this value is a string that is unique within an Amazon Web Services Region. |
| `DailyAutomaticBackupStartTime` | string | no | length 5..5; pattern `^([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `AutomaticBackupRetentionDays` | integer | no | range 0..90 |  |
| `CopyTagsToBackups` | boolean | no |  | A boolean flag indicating whether tags on the file system are copied to backups. If it's set to true, all tags on the file system are copied to all automatic backups and any user-initiated backups where the user doesn't specify any tags. If this value is true, and you specify one or more tags, only the specified tags are copied to backups. If you specify one or more tags when creating a user-initiated backup, no tags are copied from the file system, regardless of this value. (Default = false) |
| `DriveCacheType` | [DriveCacheType](shapes-1.md#drivecachetype) | no |  | The type of drive cache used by `PERSISTENT_1` file systems that are provisioned with HDD storage devices. This parameter is required when `StorageType` is HDD. When set to `READ` the file system has an SSD storage cache that is sized to 20% of the file system's storage capacity. This improves the performance for frequently accessed files by caching up to 20% of the total storage capacity.<br>This parameter is required when `StorageType` is set to HDD. |
| `DataCompressionType` | [DataCompressionType](shapes-1.md#datacompressiontype) | no |  | The data compression configuration for the file system. `DataCompressionType` can have the following values:<br>- `NONE` - Data compression is turned off for the file system.<br>- `LZ4` - Data compression is turned on with the LZ4 algorithm.<br>For more information, see [Lustre data compression](https://docs.aws.amazon.com/fsx/latest/LustreGuide/data-compression.html). |
| `LogConfiguration` | [LustreLogConfiguration](shapes-1.md#lustrelogconfiguration) | no |  | The Lustre logging configuration. Lustre logging writes the enabled log events for your file system to Amazon CloudWatch Logs. |
| `RootSquashConfiguration` | [LustreRootSquashConfiguration](shapes-1.md#lustrerootsquashconfiguration) | no |  | The Lustre root squash configuration for an Amazon FSx for Lustre file system. When enabled, root squash restricts root-level access from clients that try to access your file system as a root user. |
| `MetadataConfiguration` | [FileSystemLustreMetadataConfiguration](shapes-1.md#filesystemlustremetadataconfiguration) | no |  | The Lustre metadata performance configuration for an Amazon FSx for Lustre file system using a `PERSISTENT_2` deployment type. |
| `EfaEnabled` | boolean | no |  | Specifies whether Elastic Fabric Adapter (EFA) and GPUDirect Storage (GDS) support is enabled for the Amazon FSx for Lustre file system. |
| `ThroughputCapacity` | integer | no | range 4000..2000000 | The throughput of an Amazon FSx for Lustre file system using the Intelligent-Tiering storage class, measured in megabytes per second (MBps). |
| `DataReadCacheConfiguration` | [LustreReadCacheConfiguration](shapes-1.md#lustrereadcacheconfiguration) | no |  | Required when `StorageType` is set to `INTELLIGENT_TIERING`. Specifies the optional provisioned SSD read cache. |

### LustreLogConfiguration

- Kind: structure
- The configuration for Lustre logging used to write the enabled logging events for your Amazon FSx for Lustre file system or Amazon File Cache resource to Amazon CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Level` | [LustreAccessAuditLogLevel](shapes-1.md#lustreaccessauditloglevel) | yes |  | The data repository events that are logged by Amazon FSx.<br>- `WARN_ONLY` - only warning events are logged.<br>- `ERROR_ONLY` - only error events are logged.<br>- `WARN_ERROR` - both warning events and error events are logged.<br>- `DISABLED` - logging of data repository events is turned off.<br>Note that Amazon File Cache uses a default setting of `WARN_ERROR`, which can't be changed. |
| `Destination` | string | no | length 8..1024; pattern `^arn:[^:]{1,63}:[^:]{0,63}:[^:]{0,63}:(?:\|\d{12}):[^/].{0,1023}$` | The Amazon Resource Name (ARN) that specifies the destination of the logs. The destination can be any Amazon CloudWatch Logs log group ARN. The destination ARN must be in the same Amazon Web Services partition, Amazon Web Services Region, and Amazon Web Services account as your Amazon FSx file system. |

### LustreLogCreateConfiguration

- Kind: structure
- The Lustre logging configuration used when creating or updating an Amazon FSx for Lustre file system. An Amazon File Cache is created with Lustre logging enabled by default, with a setting of `WARN_ERROR` for the logging events. which can't be changed.<br>Lustre logging writes the enabled logging events for your file system or cache to Amazon CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Level` | [LustreAccessAuditLogLevel](shapes-1.md#lustreaccessauditloglevel) | yes |  | Sets which data repository events are logged by Amazon FSx.<br>- `WARN_ONLY` - only warning events are logged.<br>- `ERROR_ONLY` - only error events are logged.<br>- `WARN_ERROR` - both warning events and error events are logged.<br>- `DISABLED` - logging of data repository events is turned off. |
| `Destination` | string | no | length 8..1024; pattern `^arn:[^:]{1,63}:[^:]{0,63}:[^:]{0,63}:(?:\|\d{12}):[^/].{0,1023}$` | The Amazon Resource Name (ARN) that specifies the destination of the logs.<br>The destination can be any Amazon CloudWatch Logs log group ARN, with the following requirements:<br>- The destination ARN that you provide must be in the same Amazon Web Services partition, Amazon Web Services Region, and Amazon Web Services account as your Amazon FSx file system.<br>- The name of the Amazon CloudWatch Logs log group must begin with the `/aws/fsx` prefix.<br>- If you do not provide a destination, Amazon FSx will create and use a log stream in the CloudWatch Logs `/aws/fsx/lustre` log group (for Amazon FSx for Lustre) or `/aws/fsx/filecache` (for Amazon File Cache).<br>- If `Destination` is provided and the resource does not exist, the request will fail with a `BadRequest` error.<br>- If `Level` is set to `DISABLED`, you cannot specify a destination in `Destination`. |

### LustreReadCacheConfiguration

- Kind: structure
- The configuration for the optional provisioned SSD read cache on Amazon FSx for Lustre file systems that use the Intelligent-Tiering storage class.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizingMode` | [LustreReadCacheSizingMode](shapes-1.md#lustrereadcachesizingmode) | no |  | Specifies how the provisioned SSD read cache is sized, as follows:<br>- Set to `NO_CACHE` if you do not want to use an SSD read cache with your Intelligent-Tiering file system.<br>- Set to `USER_PROVISIONED` to specify the exact size of your SSD read cache.<br>- Set to `PROPORTIONAL_TO_THROUGHPUT_CAPACITY` to have your SSD read cache automatically sized based on your throughput capacity. |
| `SizeGiB` | integer | no | range 0..2147483647 | Required if `SizingMode` is set to `USER_PROVISIONED`. Specifies the size of the file system's SSD read cache, in gibibytes (GiB).<br>The SSD read cache size is distributed across provisioned file servers in your file system. Intelligent-Tiering file systems support a minimum of 8 GiB and maximum of 32768 GiB for SSD read cache size for every 1000 MBps of throughput capacity provisioned. |

### LustreReadCacheSizingMode

- Kind: enum

| Value | Description |
|---|---|
| `NO_CACHE` |  |
| `USER_PROVISIONED` |  |
| `PROPORTIONAL_TO_THROUGHPUT_CAPACITY` |  |

### LustreRootSquashConfiguration

- Kind: structure
- The configuration for Lustre root squash used to restrict root-level access from clients that try to access your FSx for Lustre file system as root. Use the `RootSquash` parameter to enable root squash. To learn more about Lustre root squash, see [Lustre root squash](https://docs.aws.amazon.com/fsx/latest/LustreGuide/root-squash.html).<br>You can also use the `NoSquashNids` parameter to provide an array of clients who are not affected by the root squash setting. These clients will access the file system as root, with unrestricted privileges.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RootSquash` | string | no | length 3..21; pattern `^([0-9]{1,10}):([0-9]{1,10})$` | You enable root squash by setting a user ID (UID) and group ID (GID) for the file system in the format `UID:GID` (for example, `365534:65534`). The UID and GID values can range from `0` to `4294967294`:<br>- A non-zero value for UID and GID enables root squash. The UID and GID values can be different, but each must be a non-zero value.<br>- A value of `0` (zero) for UID and GID indicates root, and therefore disables root squash.<br>When root squash is enabled, the user ID and group ID of a root user accessing the file system are re-mapped to the UID and GID you provide. |
| `NoSquashNids` | list<string> | no | length 0..64 | When root squash is enabled, you can optionally specify an array of NIDs of clients for which root squash does not apply. A client NID is a Lustre Network Identifier used to uniquely identify a client. You can specify the NID as either a single address or a range of addresses:<br>- A single address is described in standard Lustre NID format by specifying the client’s IP address followed by the Lustre network ID (for example, `10.0.1.6@tcp`).<br>- An address range is described using a dash to separate the range (for example, `10.0.[2-10].[1-255]@tcp`). |

### MetadataConfigurationMode

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `USER_PROVISIONED` |  |

### MissingFileCacheConfiguration

- Kind: structure (error, client)
- A cache configuration is required for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### MissingFileSystemConfiguration

- Kind: structure (error, client)
- A file system configuration is required for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### MissingVolumeConfiguration

- Kind: structure (error, client)
- A volume configuration is required for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### NFSDataRepositoryConfiguration

- Kind: structure
- The configuration for a data repository association that links an Amazon File Cache resource to an NFS data repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | [NfsVersion](shapes-1.md#nfsversion) | yes |  | The version of the NFS (Network File System) protocol of the NFS data repository. Currently, the only supported value is `NFS3`, which indicates that the data repository must support the NFSv3 protocol. |
| `DnsIps` | list<string> | no | length 0..10 | A list of up to 2 IP addresses of DNS servers used to resolve the NFS file system domain name. The provided IP addresses can either be the IP addresses of a DNS forwarder or resolver that the customer manages and runs inside the customer VPC, or the IP addresses of the on-premises DNS servers. |
| `AutoExportPolicy` | [AutoExportPolicy](shapes-1.md#autoexportpolicy) | no |  | This parameter is not supported for Amazon File Cache. |

### NetworkType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUAL` |  |

### NfsVersion

- Kind: enum

| Value | Description |
|---|---|
| `NFS3` |  |

### NotServiceResourceError

- Kind: structure (error, client)
- The resource specified for the tagging operation is not a resource type owned by Amazon FSx. Use the API of the relevant service to perform the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` | The Amazon Resource Name (ARN) of the non-Amazon FSx resource. |
| `Message` | string | no | length 1..256 |  |

### OntapDeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `MULTI_AZ_1` |  |
| `SINGLE_AZ_1` |  |
| `SINGLE_AZ_2` |  |
| `MULTI_AZ_2` |  |
| `SINGLE_AZ_3` |  |
| `MULTI_AZ_3` |  |

### OntapError

- Kind: structure
- An error returned by ONTAP for an operation on an Amazon FSx for NetApp ONTAP resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 | The error message returned by ONTAP. |
| `Code` | string | no | length 1..128 | The error code returned by ONTAP. |

### OntapFileSystemConfiguration

- Kind: structure
- Configuration for the FSx for NetApp ONTAP file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomaticBackupRetentionDays` | integer | no | range 0..90 | The number of days to retain automatic backups. Setting this property to `0` disables automatic backups and deletes all existing automatic backups for the file system's volumes. You can retain automatic backups for a maximum of 90 days. The default is `30`. |
| `DailyAutomaticBackupStartTime` | string | no | length 5..5; pattern `^([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `DeploymentType` | [OntapDeploymentType](shapes-1.md#ontapdeploymenttype) | no |  | Specifies the FSx for ONTAP file system deployment type in use in the file system.<br>- `MULTI_AZ_1` - A high availability file system configured for Multi-AZ redundancy to tolerate temporary Availability Zone (AZ) unavailability. This is a first-generation FSx for ONTAP file system.<br>- `MULTI_AZ_2` - A high availability file system configured for Multi-AZ redundancy to tolerate temporary AZ unavailability. This is a second-generation FSx for ONTAP file system.<br>- `SINGLE_AZ_1` - A file system configured for Single-AZ redundancy. This is a first-generation FSx for ONTAP file system.<br>- `SINGLE_AZ_2` - A file system configured with multiple high-availability (HA) pairs for Single-AZ redundancy. This is a second-generation FSx for ONTAP file system.<br>- `MULTI_AZ_3` - A high availability file system configured for Multi-AZ redundancy to tolerate temporary AZ unavailability. This is a third-generation FSx for ONTAP file system.<br>- `SINGLE_AZ_3` - A file system configured with multiple high-availability (HA) pairs for Single-AZ redundancy. This is a third-generation FSx for ONTAP file system.<br>For information about the use cases for Multi-AZ and Single-AZ deployments, refer to [Choosing Multi-AZ or Single-AZ file system deployment](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/high-availability-multiAZ.html). |
| `EndpointIpAddressRange` | string | no | length 9..17; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{9,17}$` | (Multi-AZ only) Specifies the IPv4 address range in which the endpoints to access your file system will be created. By default in the Amazon FSx API, Amazon FSx selects an unused IP address range for you from the 198.19.\* range. By default in the Amazon FSx console, Amazon FSx chooses the last 64 IP addresses from the VPC’s primary CIDR range to use as the endpoint IP address range for the file system. You can have overlapping endpoint IP addresses for file systems deployed in the same VPC/route tables. |
| `Endpoints` | [FileSystemEndpoints](shapes-1.md#filesystemendpoints) | no |  | The `Management` and `Intercluster` endpoints that are used to access data or to manage the file system using the NetApp ONTAP CLI, REST API, or NetApp SnapMirror. |
| `DiskIopsConfiguration` | [DiskIopsConfiguration](shapes-1.md#diskiopsconfiguration) | no |  | The SSD IOPS configuration for the ONTAP file system, specifying the number of provisioned IOPS and the provision mode. |
| `PreferredSubnetId` | string | no | length 15..24; pattern `^(subnet-[0-9a-f]{8,})$` |  |
| `RouteTableIds` | list<string> | no | length 0..50 | (Multi-AZ only) The VPC route tables in which your file system's endpoints are created. |
| `ThroughputCapacity` | integer | no | range 8..2147483647 |  |
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `FsxAdminPassword` | string | no | length 8..50; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{8,50}$`; sensitive | You can use the `fsxadmin` user account to access the NetApp ONTAP CLI and REST API. The password value is always redacted in the response. |
| `HAPairs` | integer | no | range 1..12 | Specifies how many high-availability (HA) file server pairs the file system will have. The default value is 1. The value of this property affects the values of `StorageCapacity`, `Iops`, and `ThroughputCapacity`. For more information, see [High-availability (HA) pairs](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/HA-pairs.html) in the FSx for ONTAP user guide.<br>Amazon FSx responds with an HTTP status code 400 (Bad Request) for the following conditions:<br>- The value of `HAPairs` is less than 1 or greater than 12.<br>- The value of `HAPairs` is greater than 1 and the value of `DeploymentType` is `SINGLE_AZ_1`, `MULTI_AZ_1`, `MULTI_AZ_2`, or `MULTI_AZ_3`. |
| `ThroughputCapacityPerHAPair` | integer | no | range 128..2147483647 | Use to choose the throughput capacity per HA pair. When the value of `HAPairs` is equal to 1, the value of `ThroughputCapacityPerHAPair` is the total throughput for the file system.<br>This field and `ThroughputCapacity` cannot be defined in the same API call, but one is required.<br>This field and `ThroughputCapacity` are the same for file systems with one HA pair.<br>- For `SINGLE_AZ_1` and `MULTI_AZ_1` file systems, valid values are 128, 256, 512, 1024, 2048, or 4096 MBps.<br>- For `SINGLE_AZ_2`, valid values are 1536, 3072, or 6144 MBps.<br>- For `MULTI_AZ_2`, valid values are 384, 768, 1536, 3072, or 6144 MBps.<br>- For `SINGLE_AZ_3`, valid values are 1536, 3072, 6144, 12288, or 18432 MBps.<br>- For `MULTI_AZ_3`, valid values are 384, 768, 1536, 3072, 6144, 12288, or 18432 MBps.<br>Amazon FSx responds with an HTTP status code 400 (Bad Request) for the following conditions:<br>- The value of `ThroughputCapacity` and `ThroughputCapacityPerHAPair` are not the same value.<br>- The value of deployment type is `SINGLE_AZ_2` or `SINGLE_AZ_3` and `ThroughputCapacity` / `ThroughputCapacityPerHAPair` is not a valid HA pair (a value between 1 and 12).<br>- The value of `ThroughputCapacityPerHAPair` is not a valid value. |
| `EndpointIpv6AddressRange` | string | no | length 4..43; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{4,43}$` | (Multi-AZ only) Specifies the IPv6 address range in which the endpoints to access your file system will be created. By default in the Amazon FSx API and Amazon FSx console, Amazon FSx selects an available /118 IP address range for you from one of the VPC's CIDR ranges. You can have overlapping endpoint IP addresses for file systems deployed in the same VPC/route tables, as long as they don't overlap with any subnet. |

### OntapFileSystemIdentity

- Kind: structure
- Specifies the file system user identity that will be used for authorizing all file access requests that are made using the S3 access point. The identity can be either a UNIX user or a Windows user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [OntapFileSystemUserType](shapes-1.md#ontapfilesystemusertype) | yes |  | Specifies the FSx for ONTAP user identity type. Valid values are `UNIX` and `WINDOWS`. |
| `UnixUser` | [OntapUnixFileSystemUser](shapes-1.md#ontapunixfilesystemuser) | no |  | Specifies the UNIX user identity for file system operations. |
| `WindowsUser` | [OntapWindowsFileSystemUser](shapes-1.md#ontapwindowsfilesystemuser) | no |  | Specifies the Windows user identity for file system operations. |

### OntapFileSystemUserType

- Kind: enum

| Value | Description |
|---|---|
| `UNIX` |  |
| `WINDOWS` |  |

### OntapSnapshotConfiguration

- Kind: structure
- The configuration of an Amazon FSx for NetApp ONTAP snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeInMegabytes` | long | no | range 0.. | The configured size of the snapshot, in megabytes (MBs). |
| `SnapmirrorLabel` | string | no | length 0..31 | The SnapMirror label of the snapshot. SnapMirror policies use labels to select which snapshots to replicate to a destination volume. |
| `ExpiryTime` | timestamp | no |  | The date and time when the snapshot expires. You can't delete the snapshot before this time. |
| `SnaplockExpiryTime` | timestamp | no |  | The date and time until which the snapshot is locked. This setting takes effect only if snapshot locking is enabled on the volume. Snapshot locking is separate from SnapLock, and enabling SnapLock on a volume doesn't enable snapshot locking. You can't delete the snapshot before this time. |
| `UUID` | string | no | length 0..36; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,36}$` | The snapshot's universally unique identifier (UUID). |

### OntapUnixFileSystemUser

- Kind: structure
- The FSx for ONTAP UNIX file system user that is used for authorizing all file access requests that are made using the S3 access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,256}$` | The name of the UNIX user. The name can be up to 256 characters long. |

### OntapVolumeType

- Kind: enum

| Value | Description |
|---|---|
| `RW` |  |
| `DP` |  |
| `LS` |  |

### OntapWindowsFileSystemUser

- Kind: structure
- The FSx for ONTAP Windows file system user that is used for authorizing all file access requests that are made using the S3 access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,256}$` | The name of the Windows user. The name can be up to 256 characters long and supports Active Directory users. |

### OpenZFSClientConfiguration

- Kind: structure
- Specifies who can mount an OpenZFS file system and the options available while mounting the file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Clients` | string | yes | length 1..128; pattern `^[ -~]{1,128}$` | A value that specifies who can mount the file system. You can provide a wildcard character (`*`), an IP address (`0.0.0.0`), or a CIDR address (`192.0.2.0/24`). By default, Amazon FSx uses the wildcard character when specifying the client. |
| `Options` | list<string> | yes | length 1..20 | The options to use when mounting the file system. For a list of options that you can use with Network File System (NFS), see the [exports(5) - Linux man page](https://linux.die.net/man/5/exports). When choosing your options, consider the following:<br>- `crossmnt` is used by default. If you don't specify `crossmnt` when changing the client configuration, you won't be able to see or access snapshots in your file system's snapshot directory.<br>- `sync` is used by default. If you instead specify `async`, the system acknowledges writes before writing to disk. If the system crashes before the writes are finished, you lose the unwritten data. |

### OpenZFSCopyStrategy

- Kind: enum

| Value | Description |
|---|---|
| `CLONE` |  |
| `FULL_COPY` |  |
| `INCREMENTAL_COPY` |  |

### OpenZFSDataCompressionType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `ZSTD` |  |
| `LZ4` |  |

### OpenZFSDeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `SINGLE_AZ_1` |  |
| `SINGLE_AZ_2` |  |
| `SINGLE_AZ_HA_1` |  |
| `SINGLE_AZ_HA_2` |  |
| `MULTI_AZ_1` |  |

### OpenZFSFileSystemIdentity

- Kind: structure
- Specifies the file system user identity that will be used for authorizing all file access requests that are made using the S3 access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [OpenZFSFileSystemUserType](shapes-1.md#openzfsfilesystemusertype) | yes |  | Specifies the FSx for OpenZFS user identity type, accepts only `POSIX`. |
| `PosixUser` | [OpenZFSPosixFileSystemUser](shapes-1.md#openzfsposixfilesystemuser) | no |  | Specifies the UID and GIDs of the file system POSIX user. |

### OpenZFSFileSystemUserType

- Kind: enum

| Value | Description |
|---|---|
| `POSIX` |  |

### OpenZFSNfsExport

- Kind: structure
- The Network File System (NFS) configurations for mounting an Amazon FSx for OpenZFS file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientConfigurations` | list<[OpenZFSClientConfiguration](shapes-1.md#openzfsclientconfiguration)> | yes | length 0..25 | A list of configuration objects that contain the client and options for mounting the OpenZFS file system. |

### OpenZFSOriginSnapshotConfiguration

- Kind: structure
- The snapshot configuration used when creating an Amazon FSx for OpenZFS volume from a snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `CopyStrategy` | [OpenZFSCopyStrategy](shapes-1.md#openzfscopystrategy) | no |  | The strategy used when copying data from the snapshot to the new volume.<br>- `CLONE` - The new volume references the data in the origin snapshot. Cloning a snapshot is faster than copying the data from a snapshot to a new volume and doesn't consume disk throughput. However, the origin snapshot can't be deleted if there is a volume using its copied data.<br>- `FULL_COPY` - Copies all data from the snapshot to the new volume.<br>Note:<br>The `INCREMENTAL_COPY` option is only for updating an existing volume by using a snapshot from another FSx for OpenZFS file system. For more information, see [CopySnapshotAndUpdateVolume](https://docs.aws.amazon.com/fsx/latest/APIReference/API_CopySnapshotAndUpdateVolume.html). |

### OpenZFSPosixFileSystemUser

- Kind: structure
- The FSx for OpenZFS file system user that is used for authorizing all file access requests that are made using the S3 access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | long | yes | range 0..4294967295 | The UID of the file system user. |
| `Gid` | long | yes | range 0..4294967295 | The GID of the file system user. |
| `SecondaryGids` | list<long> | no | length 0..15 | The list of secondary GIDs for the file system user. |

### OpenZFSQuotaType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `GROUP` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json
---

# Amazon FSx data types (fsx) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `fsx`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json#L17741-L17752 (shape `VolumeNotFound`, lines 17741-17752 of the model file, verbatim):

```json
    "com.amazonaws.fsx#VolumeNotFound": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.fsx#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>No Amazon FSx volumes were found based upon the supplied parameters.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### AdministrativeAction

- Kind: structure
- Describes a specific Amazon FSx administrative action for the current Windows, Lustre, OpenZFS, or ONTAP file system or volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdministrativeActionType` | [AdministrativeActionType](shapes-1.md#administrativeactiontype) | no |  |  |
| `ProgressPercent` | integer | no | range 0..100 | The percentage-complete status of a `STORAGE_OPTIMIZATION`, `DOWNLOAD_DATA_FROM_BACKUP`, or `VOLUME_CLONE_SPLIT` administrative action. Does not apply to any other administrative action type. |
| `RequestTime` | timestamp | no |  | The time that the administrative action request was received. |
| `Status` | [Status](shapes-2.md#status) | no |  | The status of the administrative action, as follows:<br>- `FAILED` - Amazon FSx failed to process the administrative action successfully.<br>- `IN_PROGRESS` - Amazon FSx is processing the administrative action.<br>- `PENDING` - Amazon FSx is waiting to process the administrative action.<br>- `COMPLETED` - Amazon FSx has finished processing the administrative task.<br>For a backup restore to a second-generation or third-generation FSx for ONTAP file system, indicates that all data has been downloaded to the volume, and clients now have read-write access to volume.<br>- `UPDATED_OPTIMIZING` - For a storage-capacity increase update, Amazon FSx has updated the file system with the new storage capacity, and is now performing the storage-optimization process.<br>- `PENDING` - For a backup restore to a second-generation or third-generation FSx for ONTAP file system, indicates that the file metadata is being downloaded onto the volume. The volume's Lifecycle state is CREATING.<br>- `IN_PROGRESS` - For a backup restore to a second-generation or third-generation FSx for ONTAP file system, indicates that all metadata has been downloaded to the new volume and client can access data with read-only access while Amazon FSx downloads the file data to the volume. Track the progress of this process with the `ProgressPercent` element. |
| `TargetFileSystemValues` | [FileSystem](shapes-3.md#filesystem) | no |  | The target value for the administration action, provided in the `UpdateFileSystem` operation. Returned for `FILE_SYSTEM_UPDATE` administrative actions. |
| `FailureDetails` | [AdministrativeActionFailureDetails](shapes-1.md#administrativeactionfailuredetails) | no |  |  |
| `TargetVolumeValues` | [Volume](shapes-3.md#volume) | no |  |  |
| `TargetSnapshotValues` | [Snapshot](shapes-3.md#snapshot) | no |  |  |
| `TotalTransferBytes` | long | no | range 0.. | The number of bytes that have transferred for the FSx for OpenZFS snapshot that you're copying. |
| `RemainingTransferBytes` | long | no | range 0.. | The remaining bytes to transfer for the FSx for OpenZFS snapshot that you're copying. |
| `Message` | string | no | length 1..256 |  |

### Backup

- Kind: structure
- A backup of an Amazon FSx for Windows File Server, Amazon FSx for Lustre file system, Amazon FSx for NetApp ONTAP volume, or Amazon FSx for OpenZFS file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupId` | string | yes | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` | The ID of the backup. |
| `Lifecycle` | [BackupLifecycle](shapes-1.md#backuplifecycle) | yes |  | The lifecycle status of the backup.<br>- `AVAILABLE` - The backup is fully available.<br>- `PENDING` - For user-initiated backups on Lustre file systems only; Amazon FSx hasn't started creating the backup.<br>- `CREATING` - Amazon FSx is creating the backup.<br>- `TRANSFERRING` - For user-initiated backups on Lustre file systems only; Amazon FSx is transferring the backup to Amazon S3.<br>- `COPYING` - Amazon FSx is copying the backup.<br>- `DELETED` - Amazon FSx deleted the backup and it's no longer available.<br>- `FAILED` - Amazon FSx couldn't finish the backup. |
| `FailureDetails` | [BackupFailureDetails](shapes-1.md#backupfailuredetails) | no |  | Details explaining any failures that occurred when creating a backup. |
| `Type` | [BackupType](shapes-1.md#backuptype) | yes |  | The type of the file-system backup. |
| `ProgressPercent` | integer | no | range 0..100 |  |
| `CreationTime` | timestamp | yes |  | The time when a particular backup was created. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^.{1,2048}$` | The ID of the Key Management Service (KMS) key used to encrypt the backup of the Amazon FSx file system's data at rest. |
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` | The Amazon Resource Name (ARN) for the backup resource. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | The tags associated with a particular file system. |
| `FileSystem` | [FileSystem](shapes-3.md#filesystem) | yes |  | The metadata of the file system associated with the backup. This metadata is persisted even if the file system is deleted. |
| `DirectoryInformation` | [ActiveDirectoryBackupAttributes](shapes-1.md#activedirectorybackupattributes) | no |  | The configuration of the self-managed Microsoft Active Directory directory to which the Windows File Server instance is joined. |
| `OwnerId` | string | no | length 12..12; pattern `^\d{12}$` |  |
| `SourceBackupId` | string | no | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` |  |
| `SourceBackupRegion` | string | no | length 1..20; pattern `^[a-z0-9-]{1,20}$` | The source Region of the backup. Specifies the Region from where this backup is copied. |
| `ResourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | Specifies the resource type that's backed up. |
| `Volume` | [Volume](shapes-3.md#volume) | no |  |  |
| `SizeInBytes` | long | no | range 0.. | The size of the backup in bytes. This represents the amount of data that the file system would contain if you restore this backup. |

### CreateFileSystemWindowsConfiguration

- Kind: structure
- The configuration object for the Microsoft Windows file system used in `CreateFileSystem` and `CreateFileSystemFromBackup` operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActiveDirectoryId` | string | no | length 12..12; pattern `^d-[0-9a-f]{10}$` | The ID for an existing Amazon Web Services Managed Microsoft Active Directory (AD) instance that the file system should join when it's created. |
| `SelfManagedActiveDirectoryConfiguration` | [SelfManagedActiveDirectoryConfiguration](shapes-2.md#selfmanagedactivedirectoryconfiguration) | no |  |  |
| `DeploymentType` | [WindowsDeploymentType](shapes-3.md#windowsdeploymenttype) | no |  | Specifies the file system deployment type, valid values are the following:<br>- `MULTI_AZ_1` - Deploys a high availability file system that is configured for Multi-AZ redundancy to tolerate temporary Availability Zone (AZ) unavailability. You can only deploy a Multi-AZ file system in Amazon Web Services Regions that have a minimum of three Availability Zones. Also supports HDD storage type<br>- `SINGLE_AZ_1` - (Default) Choose to deploy a file system that is configured for single AZ redundancy.<br>- `SINGLE_AZ_2` - The latest generation Single AZ file system. Specifies a file system that is configured for single AZ redundancy and supports HDD storage type.<br>For more information, see [Availability and Durability: Single-AZ and Multi-AZ File Systems](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/high-availability-multiAZ.html). |
| `PreferredSubnetId` | string | no | length 15..24; pattern `^(subnet-[0-9a-f]{8,})$` | Required when `DeploymentType` is set to `MULTI_AZ_1`. This specifies the subnet in which you want the preferred file server to be located. For in-Amazon Web Services applications, we recommend that you launch your clients in the same Availability Zone (AZ) as your preferred file server to reduce cross-AZ data transfer costs and minimize latency. |
| `ThroughputCapacity` | integer | yes | range 8..2147483647 | Sets the throughput capacity of an Amazon FSx file system, measured in megabytes per second (MB/s), in 2 to the nth increments, between 2^3 (8) and 2^11 (2048). |
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` | The preferred start time to perform weekly maintenance, formatted d:HH:MM in the UTC time zone, where d is the weekday number, from 1 through 7, beginning with Monday and ending with Sunday. |
| `DailyAutomaticBackupStartTime` | string | no | length 5..5; pattern `^([01]\d\|2[0-3]):?([0-5]\d)$` | The preferred time to take daily automatic backups, formatted HH:MM in the UTC time zone. |
| `AutomaticBackupRetentionDays` | integer | no | range 0..90 | The number of days to retain automatic backups. Setting this property to `0` disables automatic backups. You can retain automatic backups for a maximum of 90 days. The default is `30`. |
| `CopyTagsToBackups` | boolean | no |  | A boolean flag indicating whether tags for the file system should be copied to backups. This value defaults to false. If it's set to true, all tags for the file system are copied to all automatic and user-initiated backups where the user doesn't specify tags. If this value is true, and you specify one or more tags, only the specified tags are copied to backups. If you specify one or more tags when creating a user-initiated backup, no tags are copied from the file system, regardless of this value. |
| `Aliases` | list<string> | no | length 0..50 | An array of one or more DNS alias names that you want to associate with the Amazon FSx file system. Aliases allow you to use existing DNS names to access the data in your Amazon FSx file system. You can associate up to 50 aliases with a file system at any time. You can associate additional DNS aliases after you create the file system using the AssociateFileSystemAliases operation. You can remove DNS aliases from the file system after it is created using the DisassociateFileSystemAliases operation. You only need to specify the alias name in the request payload. For more information, see [Managing DNS aliases](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/managing-dns-aliases.html) and [Accessing data using DNS aliases](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/dns-aliases.html).<br>An alias name has to meet the following requirements:<br>- Formatted as a fully-qualified domain name (FQDN), `hostname.domain`, for example, `accounting.example.com`.<br>- Can contain alphanumeric characters, the underscore (\_), and the hyphen (-).<br>- Cannot start or end with a hyphen.<br>- Can start with a numeric.<br>For DNS alias names, Amazon FSx stores alphabetic characters as lowercase letters (a-z), regardless of how you specify them: as uppercase letters, lowercase letters, or the corresponding letters in escape codes. |
| `AuditLogConfiguration` | [WindowsAuditLogCreateConfiguration](shapes-3.md#windowsauditlogcreateconfiguration) | no |  | The configuration that Amazon FSx for Windows File Server uses to audit and log user accesses of files, folders, and file shares on the Amazon FSx for Windows File Server file system. |
| `DiskIopsConfiguration` | [DiskIopsConfiguration](shapes-1.md#diskiopsconfiguration) | no |  | The SSD IOPS (input/output operations per second) configuration for an Amazon FSx for Windows file system. By default, Amazon FSx automatically provisions 3 IOPS per GiB of storage capacity. You can provision additional IOPS per GiB of storage, up to the maximum limit associated with your chosen throughput capacity. |
| `FsrmConfiguration` | [WindowsFsrmConfiguration](shapes-3.md#windowsfsrmconfiguration) | no |  | The File Server Resource Manager (FSRM) configuration that Amazon FSx for Windows File Server uses for the file system. FSRM is disabled by default. |

### CreateOntapVolumeConfiguration

- Kind: structure
- Specifies the configuration of the ONTAP volume that you are creating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JunctionPath` | string | no | length 1..255; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,255}$` | Specifies the location in the SVM's namespace where the volume is mounted. This parameter is required. The `JunctionPath` must have a leading forward slash, such as `/vol3`. |
| `SecurityStyle` | [SecurityStyle](shapes-2.md#securitystyle) | no |  | Specifies the security style for the volume. If a volume's security style is not specified, it is automatically set to the root volume's security style. The security style determines the type of permissions that FSx for ONTAP uses to control data access. Specify one of the following values:<br>- `UNIX` if the file system is managed by a UNIX administrator, the majority of users are NFS clients, and an application accessing the data uses a UNIX user as the service account.<br>- `NTFS` if the file system is managed by a Windows administrator, the majority of users are SMB clients, and an application accessing the data uses a Windows user as the service account.<br>- `MIXED` This is an advanced setting. For more information, see the topic [What the security styles and their effects are](https://docs.netapp.com/us-en/ontap/nfs-admin/security-styles-their-effects-concept.html) in the NetApp Documentation Center.<br>For more information, see [Volume security style](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/managing-volumes.html#volume-security-style) in the FSx for ONTAP User Guide. |
| `SizeInMegabytes` | integer | no | range 0..2147483647; deprecated: This property is deprecated, use SizeInBytes instead | Use `SizeInBytes` instead. Specifies the size of the volume, in megabytes (MB), that you are creating. |
| `StorageEfficiencyEnabled` | boolean | no |  | Set to true to enable deduplication, compression, and compaction storage efficiency features on the volume, or set to false to disable them.<br>`StorageEfficiencyEnabled` is required when creating a `RW` volume (`OntapVolumeType` set to `RW`). |
| `StorageVirtualMachineId` | string | yes | length 21..21; pattern `^(svm-[0-9a-f]{17,})$` | Specifies the ONTAP SVM in which to create the volume. |
| `TieringPolicy` | [TieringPolicy](shapes-2.md#tieringpolicy) | no |  |  |
| `OntapVolumeType` | [InputOntapVolumeType](shapes-1.md#inputontapvolumetype) | no |  | Specifies the type of volume you are creating. Valid values are the following:<br>- `RW` specifies a read/write volume. `RW` is the default.<br>- `DP` specifies a data-protection volume. A `DP` volume is read-only and can be used as the destination of a NetApp SnapMirror relationship.<br>For more information, see [Volume types](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/managing-volumes.html#volume-types) in the Amazon FSx for NetApp ONTAP User Guide. |
| `SnapshotPolicy` | string | no | length 1..255 | Specifies the snapshot policy for the volume. There are three built-in snapshot policies:<br>- `default`: This is the default policy. A maximum of six hourly snapshots taken five minutes past the hour. A maximum of two daily snapshots taken Monday through Saturday at 10 minutes after midnight. A maximum of two weekly snapshots taken every Sunday at 15 minutes after midnight.<br>- `default-1weekly`: This policy is the same as the `default` policy except that it only retains one snapshot from the weekly schedule.<br>- `none`: This policy does not take any snapshots. This policy can be assigned to volumes to prevent automatic snapshots from being taken.<br>You can also provide the name of a custom policy that you created with the ONTAP CLI or REST API.<br>For more information, see [Snapshot policies](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snapshots-ontap.html#snapshot-policies) in the Amazon FSx for NetApp ONTAP User Guide. |
| `CopyTagsToBackups` | boolean | no |  | A boolean flag indicating whether tags for the volume should be copied to backups. This value defaults to false. If it's set to true, all tags for the volume are copied to all automatic and user-initiated backups where the user doesn't specify tags. If this value is true, and you specify one or more tags, only the specified tags are copied to backups. If you specify one or more tags when creating a user-initiated backup, no tags are copied from the volume, regardless of this value. |
| `SnaplockConfiguration` | [CreateSnaplockConfiguration](shapes-2.md#createsnaplockconfiguration) | no |  | Specifies the SnapLock configuration for an FSx for ONTAP volume. |
| `VolumeStyle` | [VolumeStyle](shapes-3.md#volumestyle) | no |  | Use to specify the style of an ONTAP volume. FSx for ONTAP offers two styles of volumes that you can use for different purposes, FlexVol and FlexGroup volumes. For more information, see [Volume styles](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/managing-volumes.html#volume-styles) in the Amazon FSx for NetApp ONTAP User Guide. |
| `AggregateConfiguration` | [CreateAggregateConfiguration](shapes-1.md#createaggregateconfiguration) | no |  | Use to specify configuration options for a volume’s storage aggregate or aggregates. |
| `SizeInBytes` | long | no | range 0..22517998000000000 | Specifies the configured size of the volume, in bytes. |
| `CloneConfiguration` | [CreateCloneConfiguration](shapes-1.md#createcloneconfiguration) | no |  | Specifies the configuration to use when creating the volume as a clone of another FSx for ONTAP volume. A clone is a writable, point-in-time copy of its parent volume. |

### FileSystem

- Kind: structure
- A description of a specific Amazon FSx file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account that created the file system. If the file system was created by a user in IAM Identity Center, the Amazon Web Services account to which the IAM user belongs is the owner. |
| `CreationTime` | timestamp | no |  | The time that the file system was created, in seconds (since 1970-01-01T00:00:00Z), also known as Unix time. |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The system-generated, unique 17-digit ID of the file system. |
| `FileSystemType` | [FileSystemType](shapes-1.md#filesystemtype) | no |  | The type of Amazon FSx file system, which can be `LUSTRE`, `WINDOWS`, `ONTAP`, or `OPENZFS`. |
| `Lifecycle` | [FileSystemLifecycle](shapes-1.md#filesystemlifecycle) | no |  | The lifecycle status of the file system. The following are the possible values and what they mean:<br>- `AVAILABLE` - The file system is in a healthy state, and is reachable and available for use.<br>- `CREATING` - Amazon FSx is creating the new file system.<br>- `DELETING` - Amazon FSx is deleting an existing file system.<br>- `FAILED` - An existing file system has experienced an unrecoverable failure. When creating a new file system, Amazon FSx was unable to create the file system.<br>- `MISCONFIGURED` - The file system is in a failed but recoverable state.<br>- `MISCONFIGURED_UNAVAILABLE` - (Amazon FSx for Windows File Server only) The file system is currently unavailable due to a change in your Active Directory configuration.<br>- `UPDATING` - The file system is undergoing a customer-initiated update. |
| `FailureDetails` | [FileSystemFailureDetails](shapes-1.md#filesystemfailuredetails) | no |  |  |
| `StorageCapacity` | integer | no | range 0..2147483647 | The storage capacity of the file system in gibibytes (GiB).<br>Amazon FSx responds with an HTTP status code 400 (Bad Request) if the value of `StorageCapacity` is outside of the minimum or maximum values. |
| `StorageType` | [StorageType](shapes-2.md#storagetype) | no |  | The type of storage the file system is using.<br>- If set to `SSD`, the file system uses solid state drive storage.<br>- If set to `HDD`, the file system uses hard disk drive storage.<br>- If set to `INTELLIGENT_TIERING`, the file system uses fully elastic, intelligently-tiered storage. |
| `VpcId` | string | no | length 12..21; pattern `^(vpc-[0-9a-f]{8,})$` | The ID of the primary virtual private cloud (VPC) for the file system. |
| `SubnetIds` | list<string> | no | length 0..50 | Specifies the IDs of the subnets that the file system is accessible from. For the Amazon FSx Windows and ONTAP `MULTI_AZ_1` file system deployment type, there are two subnet IDs, one for the preferred file server and one for the standby file server. The preferred file server subnet identified in the `PreferredSubnetID` property. All other file systems have only one subnet ID.<br>For FSx for Lustre file systems, and Single-AZ Windows file systems, this is the ID of the subnet that contains the file system's endpoint. For `MULTI_AZ_1` Windows and ONTAP file systems, the file system endpoint is available in the `PreferredSubnetID`. |
| `NetworkInterfaceIds` | list<string> | no | length 0..50 | The IDs of the elastic network interfaces from which a specific file system is accessible. The elastic network interface is automatically created in the same virtual private cloud (VPC) that the Amazon FSx file system was created in. For more information, see [Elastic Network Interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html) in the Amazon EC2 User Guide.<br>For an Amazon FSx for Windows File Server file system, you can have one network interface ID. For an Amazon FSx for Lustre file system, you can have more than one. |
| `DNSName` | string | no | length 16..275; pattern `^((fs\|fc)i?-[0-9a-f]{8,}\..{4,253})$` | The Domain Name System (DNS) name for the file system. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^.{1,2048}$` | The ID of the Key Management Service (KMS) key used to encrypt Amazon FSx file system data. Used as follows with Amazon FSx file system types:<br>- Amazon FSx for Lustre `PERSISTENT_1` and `PERSISTENT_2` deployment types only.<br>`SCRATCH_1` and `SCRATCH_2` types are encrypted using the Amazon FSx service KMS key for your account.<br>- Amazon FSx for NetApp ONTAP<br>- Amazon FSx for OpenZFS<br>- Amazon FSx for Windows File Server |
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` | The Amazon Resource Name (ARN) of the file system resource. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | The tags to associate with the file system. For more information, see [Tagging your Amazon FSx resources](https://docs.aws.amazon.com/fsx/latest/LustreGuide/tag-resources.html) in the Amazon FSx for Lustre User Guide. |
| `WindowsConfiguration` | [WindowsFileSystemConfiguration](shapes-3.md#windowsfilesystemconfiguration) | no |  | The configuration for this Amazon FSx for Windows File Server file system. |
| `LustreConfiguration` | [LustreFileSystemConfiguration](shapes-1.md#lustrefilesystemconfiguration) | no |  |  |
| `AdministrativeActions` | list<[AdministrativeAction](shapes-3.md#administrativeaction)> | no | length 0..50 | A list of administrative actions for the file system that are in process or waiting to be processed. Administrative actions describe changes to the Amazon FSx system that you have initiated using the `UpdateFileSystem` operation. |
| `OntapConfiguration` | [OntapFileSystemConfiguration](shapes-1.md#ontapfilesystemconfiguration) | no |  | The configuration for this Amazon FSx for NetApp ONTAP file system. |
| `FileSystemTypeVersion` | string | no | length 1..20; pattern `^[0-9](.[0-9]*)*$` | The Lustre version of the Amazon FSx for Lustre file system, which can be `2.10`, `2.12`, or `2.15`. |
| `OpenZFSConfiguration` | [OpenZFSFileSystemConfiguration](shapes-2.md#openzfsfilesystemconfiguration) | no |  | The configuration for this Amazon FSx for OpenZFS file system. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The network type of the file system. |

### OntapVolumeConfiguration

- Kind: structure
- The configuration of an Amazon FSx for NetApp ONTAP volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlexCacheEndpointType` | [FlexCacheEndpointType](shapes-1.md#flexcacheendpointtype) | no |  | Specifies the FlexCache endpoint type of the volume. Valid values are the following:<br>- `NONE` specifies that the volume doesn't have a FlexCache configuration. `NONE` is the default.<br>- `ORIGIN` specifies that the volume is the origin volume for a FlexCache volume.<br>- `CACHE` specifies that the volume is a FlexCache volume. |
| `JunctionPath` | string | no | length 1..255; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,255}$` | Specifies the directory that network-attached storage (NAS) clients use to mount the volume, along with the storage virtual machine (SVM) Domain Name System (DNS) name or IP address. You can create a `JunctionPath` directly below a parent volume junction or on a directory within a volume. A `JunctionPath` for a volume named `vol3` might be `/vol1/vol2/vol3`, or `/vol1/dir2/vol3`, or even `/dir1/dir2/vol3`. |
| `SecurityStyle` | [SecurityStyle](shapes-2.md#securitystyle) | no |  | The security style for the volume, which can be `UNIX`, `NTFS`, or `MIXED`. |
| `SizeInMegabytes` | integer | no | range 0..2147483647 | The configured size of the volume, in megabytes (MBs). |
| `StorageEfficiencyEnabled` | boolean | no |  | The volume's storage efficiency setting. |
| `StorageVirtualMachineId` | string | no | length 21..21; pattern `^(svm-[0-9a-f]{17,})$` | The ID of the volume's storage virtual machine. |
| `StorageVirtualMachineRoot` | boolean | no |  | A Boolean flag indicating whether this volume is the root volume for its storage virtual machine (SVM). Only one volume on an SVM can be the root volume. This value defaults to `false`. If this value is `true`, then this is the SVM root volume.<br>This flag is useful when you're deleting an SVM, because you must first delete all non-root volumes. This flag, when set to `false`, helps you identify which volumes to delete before you can delete the SVM. |
| `TieringPolicy` | [TieringPolicy](shapes-2.md#tieringpolicy) | no |  | The volume's `TieringPolicy` setting. |
| `UUID` | string | no | length 0..36; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,36}$` | The volume's universally unique identifier (UUID). |
| `OntapVolumeType` | [OntapVolumeType](shapes-1.md#ontapvolumetype) | no |  | Specifies the type of volume. Valid values are the following:<br>- `RW` specifies a read/write volume. `RW` is the default.<br>- `DP` specifies a data-protection volume. You can protect data by replicating it to data-protection mirror copies. If a disaster occurs, you can use these data-protection mirror copies to recover data.<br>- `LS` specifies a load-sharing mirror volume. A load-sharing mirror reduces the network traffic to a FlexVol volume by providing additional read-only access to clients. |
| `SnapshotPolicy` | string | no | length 1..255 | Specifies the snapshot policy for the volume. There are three built-in snapshot policies:<br>- `default`: This is the default policy. A maximum of six hourly snapshots taken five minutes past the hour. A maximum of two daily snapshots taken Monday through Saturday at 10 minutes after midnight. A maximum of two weekly snapshots taken every Sunday at 15 minutes after midnight.<br>- `default-1weekly`: This policy is the same as the `default` policy except that it only retains one snapshot from the weekly schedule.<br>- `none`: This policy does not take any snapshots. This policy can be assigned to volumes to prevent automatic snapshots from being taken.<br>You can also provide the name of a custom policy that you created with the ONTAP CLI or REST API.<br>For more information, see [Snapshot policies](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snapshots-ontap.html#snapshot-policies) in the Amazon FSx for NetApp ONTAP User Guide. |
| `CopyTagsToBackups` | boolean | no |  | A boolean flag indicating whether tags for the volume should be copied to backups. This value defaults to false. If it's set to true, all tags for the volume are copied to all automatic and user-initiated backups where the user doesn't specify tags. If this value is true, and you specify one or more tags, only the specified tags are copied to backups. If you specify one or more tags when creating a user-initiated backup, no tags are copied from the volume, regardless of this value. |
| `SnaplockConfiguration` | [SnaplockConfiguration](shapes-2.md#snaplockconfiguration) | no |  | The SnapLock configuration object for an FSx for ONTAP SnapLock volume. |
| `VolumeStyle` | [VolumeStyle](shapes-3.md#volumestyle) | no |  | Use to specify the style of an ONTAP volume. For more information about FlexVols and FlexGroups, see [Volume types](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/volume-types.html) in Amazon FSx for NetApp ONTAP User Guide. |
| `AggregateConfiguration` | [AggregateConfiguration](shapes-1.md#aggregateconfiguration) | no |  | This structure specifies configuration options for a volume’s storage aggregate or aggregates. |
| `SizeInBytes` | long | no | range 0..22517998000000000 | The configured size of the volume, in bytes. |
| `CloneConfiguration` | [CloneConfiguration](shapes-1.md#cloneconfiguration) | no |  | The clone configuration of the volume, if the volume is a clone. This property doesn't appear for a volume that isn't a clone, or for a clone that has been split from its parent volume. |

### Snapshot

- Kind: structure
- A snapshot of an Amazon FSx for OpenZFS or Amazon FSx for NetApp ONTAP volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `SnapshotId` | string | no | length 11..28; pattern `^((fs)?volsnap-[0-9a-f]{8,})$` | The ID of the snapshot. |
| `Name` | string | no | length 1..203; pattern `^[a-zA-Z0-9_:.-]{1,203}$` | The name of the snapshot. |
| `VolumeId` | string | no | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the volume that the snapshot is of. |
| `CreationTime` | timestamp | no |  |  |
| `Lifecycle` | [SnapshotLifecycle](shapes-2.md#snapshotlifecycle) | no |  | The lifecycle status of the snapshot.<br>- `PENDING` - Amazon FSx hasn't started creating the snapshot.<br>- `CREATING` - Amazon FSx is creating the snapshot.<br>- `DELETING` - Amazon FSx is deleting the snapshot.<br>- `AVAILABLE` - The snapshot is fully available.<br>- `FAILED` - Amazon FSx was unable to create the snapshot. |
| `SnapshotType` | [SnapshotType](shapes-2.md#snapshottype) | no |  | The type of the snapshot. |
| `LifecycleTransitionReason` | [LifecycleTransitionReason](shapes-1.md#lifecycletransitionreason) | no |  | The reason why the snapshot lifecycle status changed. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `AdministrativeActions` | list<[AdministrativeAction](shapes-3.md#administrativeaction)> | no | length 0..50 | A list of administrative actions for the file system that are in process or waiting to be processed. Administrative actions describe changes to the Amazon FSx system. |
| `OntapConfiguration` | [OntapSnapshotConfiguration](shapes-1.md#ontapsnapshotconfiguration) | no |  | The configuration of an Amazon FSx for NetApp ONTAP snapshot. |

### UpdateFileSystemOntapConfiguration

- Kind: structure
- The configuration updates for an Amazon FSx for NetApp ONTAP file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomaticBackupRetentionDays` | integer | no | range 0..90 | The number of days to retain automatic backups. Setting this property to `0` disables automatic backups and deletes all existing automatic backups for the file system's volumes. You can retain automatic backups for a maximum of 90 days. The default is `30`. |
| `DailyAutomaticBackupStartTime` | string | no | length 5..5; pattern `^([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `FsxAdminPassword` | string | no | length 8..50; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{8,50}$`; sensitive | Update the password for the `fsxadmin` user by entering a new password. You use the `fsxadmin` user to access the NetApp ONTAP CLI and REST API to manage your file system resources. For more information, see [Managing resources using NetApp Application](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/managing-resources-ontap-apps.html). |
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `DiskIopsConfiguration` | [DiskIopsConfiguration](shapes-1.md#diskiopsconfiguration) | no |  | The SSD IOPS (input output operations per second) configuration for an Amazon FSx for NetApp ONTAP file system. The default is 3 IOPS per GB of storage capacity, but you can provision additional IOPS per GB of storage. The configuration consists of an IOPS mode (`AUTOMATIC` or `USER_PROVISIONED`), and in the case of `USER_PROVISIONED` IOPS, the total number of SSD IOPS provisioned. For more information, see [File system storage capacity and IOPS](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/storage-capacity-and-IOPS.html). |
| `ThroughputCapacity` | integer | no | range 8..2147483647 | Enter a new value to change the amount of throughput capacity for the file system in megabytes per second (MBps). For more information, see [Managing throughput capacity](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/managing-throughput-capacity.html) in the FSx for ONTAP User Guide.<br>Amazon FSx responds with an HTTP status code 400 (Bad Request) for the following conditions:<br>- The value of `ThroughputCapacity` and `ThroughputCapacityPerHAPair` are not the same value.<br>- The value of `ThroughputCapacity` when divided by the value of `HAPairs` is outside of the valid range for `ThroughputCapacity`. |
| `AddRouteTableIds` | list<string> | no | length 0..50 | (Multi-AZ only) A list of IDs of new virtual private cloud (VPC) route tables to associate (add) with your Amazon FSx for NetApp ONTAP file system. |
| `RemoveRouteTableIds` | list<string> | no | length 0..50 | (Multi-AZ only) A list of IDs of existing virtual private cloud (VPC) route tables to disassociate (remove) from your Amazon FSx for NetApp ONTAP file system. You can use the API operation to retrieve the list of VPC route table IDs for a file system. |
| `ThroughputCapacityPerHAPair` | integer | no | range 128..2147483647 | Use to choose the throughput capacity per HA pair, rather than the total throughput for the file system.<br>This field and `ThroughputCapacity` cannot be defined in the same API call, but one is required.<br>This field and `ThroughputCapacity` are the same for file systems with one HA pair.<br>- For `SINGLE_AZ_1` and `MULTI_AZ_1` file systems, valid values are 128, 256, 512, 1024, 2048, or 4096 MBps.<br>- For `SINGLE_AZ_2`, valid values are 1536, 3072, or 6144 MBps.<br>- For `MULTI_AZ_2`, valid values are 384, 768, 1536, 3072, or 6144 MBps.<br>- For `SINGLE_AZ_3`, valid values are 1536, 3072, 6144, 12288, or 18432 MBps.<br>- For `MULTI_AZ_3`, valid values are 384, 768, 1536, 3072, 6144, 12288, or 18432 MBps.<br>Amazon FSx responds with an HTTP status code 400 (Bad Request) for the following conditions:<br>- The value of `ThroughputCapacity` and `ThroughputCapacityPerHAPair` are not the same value for file systems with one HA pair.<br>- The value of deployment type is `SINGLE_AZ_2` or `SINGLE_AZ_3` and `ThroughputCapacity` / `ThroughputCapacityPerHAPair` is not a valid HA pair (a value between 1 and 12).<br>- The value of `ThroughputCapacityPerHAPair` is not a valid value. |
| `HAPairs` | integer | no | range 1..12 | Use to update the number of high-availability (HA) pairs for a second-generation or third-generation single-AZ file system. If you increase the number of HA pairs for your file system, you must specify proportional increases for `StorageCapacity`, `Iops`, and `ThroughputCapacity`. For more information, see [High-availability (HA) pairs](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/administering-file-systems.html#HA-pairs) in the FSx for ONTAP user guide. Block storage protocol support (iSCSI and NVMe over TCP) is disabled on file systems with more than 6 HA pairs. For more information, see [Using block storage protocols](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/supported-fsx-clients.html#using-block-storage). |
| `EndpointIpv6AddressRange` | string | no | length 4..43; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{4,43}$` | (Multi-AZ only) Specifies the IPv6 address range in which the endpoints to access your file system will be created. By default in the Amazon FSx API and Amazon FSx console, Amazon FSx selects an available /118 IP address range for you from one of the VPC's CIDR ranges. You can have overlapping endpoint IP addresses for file systems deployed in the same VPC/route tables, as long as they don't overlap with any subnet. |

### UpdateFileSystemOpenZFSConfiguration

- Kind: structure
- The configuration updates for an Amazon FSx for OpenZFS file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomaticBackupRetentionDays` | integer | no | range 0..90 |  |
| `CopyTagsToBackups` | boolean | no |  | A Boolean value indicating whether tags for the file system should be copied to backups. This value defaults to `false`. If it's set to `true`, all tags for the file system are copied to all automatic and user-initiated backups where the user doesn't specify tags. If this value is `true` and you specify one or more tags, only the specified tags are copied to backups. If you specify one or more tags when creating a user-initiated backup, no tags are copied from the file system, regardless of this value. |
| `CopyTagsToVolumes` | boolean | no |  | A Boolean value indicating whether tags for the volume should be copied to snapshots. This value defaults to `false`. If it's set to `true`, all tags for the volume are copied to snapshots where the user doesn't specify tags. If this value is `true` and you specify one or more tags, only the specified tags are copied to snapshots. If you specify one or more tags when creating the snapshot, no tags are copied from the volume, regardless of this value. |
| `DailyAutomaticBackupStartTime` | string | no | length 5..5; pattern `^([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `ThroughputCapacity` | integer | no | range 8..2147483647 | The throughput of an Amazon FSx for OpenZFS file system, measured in megabytes per second (MB/s). Valid values depend on the DeploymentType you choose, as follows:<br>- For `MULTI_AZ_1` and `SINGLE_AZ_2`, valid values are 160, 320, 640, 1280, 2560, 3840, 5120, 7680, or 10240 MB/s.<br>- For `SINGLE_AZ_1`, valid values are 64, 128, 256, 512, 1024, 2048, 3072, or 4096 MB/s. |
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `DiskIopsConfiguration` | [DiskIopsConfiguration](shapes-1.md#diskiopsconfiguration) | no |  |  |
| `AddRouteTableIds` | list<string> | no | length 0..50 | (Multi-AZ only) A list of IDs of new virtual private cloud (VPC) route tables to associate (add) with your Amazon FSx for OpenZFS file system. |
| `RemoveRouteTableIds` | list<string> | no | length 0..50 | (Multi-AZ only) A list of IDs of existing virtual private cloud (VPC) route tables to disassociate (remove) from your Amazon FSx for OpenZFS file system. You can use the API operation to retrieve the list of VPC route table IDs for a file system. |
| `ReadCacheConfiguration` | [OpenZFSReadCacheConfiguration](shapes-2.md#openzfsreadcacheconfiguration) | no |  | The configuration for the optional provisioned SSD read cache on file systems that use the Intelligent-Tiering storage class. |
| `EndpointIpv6AddressRange` | string | no | length 4..43; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{4,43}$` | (Multi-AZ only) Specifies the IPv6 address range in which the endpoints to access your file system will be created. By default in the Amazon FSx API and Amazon FSx console, Amazon FSx selects an available /118 IP address range for you from one of the VPC's CIDR ranges. You can have overlapping endpoint IP addresses for file systems deployed in the same VPC/route tables, as long as they don't overlap with any subnet. |

### UpdateFileSystemWindowsConfiguration

- Kind: structure
- Updates the configuration for an existing Amazon FSx for Windows File Server file system. Amazon FSx only overwrites existing properties with non-null values provided in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` | The preferred start time to perform weekly maintenance, formatted d:HH:MM in the UTC time zone. Where d is the weekday number, from 1 through 7, with 1 = Monday and 7 = Sunday. |
| `DailyAutomaticBackupStartTime` | string | no | length 5..5; pattern `^([01]\d\|2[0-3]):?([0-5]\d)$` | The preferred time to start the daily automatic backup, in the UTC time zone, for example, `02:00` |
| `AutomaticBackupRetentionDays` | integer | no | range 0..90 | The number of days to retain automatic backups. Setting this property to `0` disables automatic backups. You can retain automatic backups for a maximum of 90 days. The default is `30`. For more information, see [Working with Automatic Daily Backups](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/using-backups.html#automatic-backups). |
| `ThroughputCapacity` | integer | no | range 8..2147483647 | Sets the target value for a file system's throughput capacity, in MB/s, that you are updating the file system to. Valid values are 8, 16, 32, 64, 128, 256, 512, 1024, 2048. You cannot make a throughput capacity update request if there is an existing throughput capacity update request in progress. For more information, see [Managing Throughput Capacity](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/managing-throughput-capacity.html). |
| `SelfManagedActiveDirectoryConfiguration` | [SelfManagedActiveDirectoryConfigurationUpdates](shapes-2.md#selfmanagedactivedirectoryconfigurationupdates) | no |  | The configuration Amazon FSx uses to join the Windows File Server instance to the self-managed Microsoft AD directory. You cannot make a self-managed Microsoft AD update request if there is an existing self-managed Microsoft AD update request in progress. |
| `AuditLogConfiguration` | [WindowsAuditLogCreateConfiguration](shapes-3.md#windowsauditlogcreateconfiguration) | no |  | The configuration that Amazon FSx for Windows File Server uses to audit and log user accesses of files, folders, and file shares on the Amazon FSx for Windows File Server file system.. |
| `DiskIopsConfiguration` | [DiskIopsConfiguration](shapes-1.md#diskiopsconfiguration) | no |  | The SSD IOPS (input/output operations per second) configuration for an Amazon FSx for Windows file system. By default, Amazon FSx automatically provisions 3 IOPS per GiB of storage capacity. You can provision additional IOPS per GiB of storage, up to the maximum limit associated with your chosen throughput capacity. |
| `FsrmConfiguration` | [WindowsFsrmConfiguration](shapes-3.md#windowsfsrmconfiguration) | no |  | The File Server Resource Manager (FSRM) configuration that Amazon FSx for Windows File Server uses for the file system. FSRM is disabled by default. |

### UpdateOntapSnapshotConfiguration

- Kind: structure
- Used to specify changes to the ONTAP configuration for the snapshot you are updating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapmirrorLabel` | string | no | length 0..31 | Specifies the SnapMirror label for the snapshot. SnapMirror policies use labels to select which snapshots to replicate to a destination volume. |
| `ExpiryTime` | timestamp | no |  | Specifies the date and time when the snapshot expires. You can't delete the snapshot before this time. |
| `SnaplockExpiryTime` | timestamp | no |  | Specifies the date and time until which the snapshot is locked. This setting takes effect only if snapshot locking is enabled on the volume. Snapshot locking is separate from SnapLock, and enabling SnapLock on a volume doesn't enable snapshot locking. You can't delete the snapshot before this time. |

### UpdateOntapVolumeConfiguration

- Kind: structure
- Used to specify changes to the ONTAP configuration for the volume you are updating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JunctionPath` | string | no | length 1..255; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,255}$` | Specifies the location in the SVM's namespace where the volume is mounted. The `JunctionPath` must have a leading forward slash, such as `/vol3`. |
| `SecurityStyle` | [SecurityStyle](shapes-2.md#securitystyle) | no |  | The security style for the volume, which can be `UNIX`, `NTFS`, or `MIXED`. |
| `SizeInMegabytes` | integer | no | range 0..2147483647 | Specifies the size of the volume in megabytes. |
| `StorageEfficiencyEnabled` | boolean | no |  | Default is `false`. Set to true to enable the deduplication, compression, and compaction storage efficiency features on the volume. |
| `TieringPolicy` | [TieringPolicy](shapes-2.md#tieringpolicy) | no |  | Update the volume's data tiering policy. |
| `SnapshotPolicy` | string | no | length 1..255 | Specifies the snapshot policy for the volume. There are three built-in snapshot policies:<br>- `default`: This is the default policy. A maximum of six hourly snapshots taken five minutes past the hour. A maximum of two daily snapshots taken Monday through Saturday at 10 minutes after midnight. A maximum of two weekly snapshots taken every Sunday at 15 minutes after midnight.<br>- `default-1weekly`: This policy is the same as the `default` policy except that it only retains one snapshot from the weekly schedule.<br>- `none`: This policy does not take any snapshots. This policy can be assigned to volumes to prevent automatic snapshots from being taken.<br>You can also provide the name of a custom policy that you created with the ONTAP CLI or REST API.<br>For more information, see [Snapshot policies](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snapshots-ontap.html#snapshot-policies) in the Amazon FSx for NetApp ONTAP User Guide. |
| `CopyTagsToBackups` | boolean | no |  | A boolean flag indicating whether tags for the volume should be copied to backups. This value defaults to false. If it's set to true, all tags for the volume are copied to all automatic and user-initiated backups where the user doesn't specify tags. If this value is true, and you specify one or more tags, only the specified tags are copied to backups. If you specify one or more tags when creating a user-initiated backup, no tags are copied from the volume, regardless of this value. |
| `SnaplockConfiguration` | [UpdateSnaplockConfiguration](shapes-3.md#updatesnaplockconfiguration) | no |  | The configuration object for updating the SnapLock configuration of an FSx for ONTAP SnapLock volume. |
| `SizeInBytes` | long | no | range 0..22517998000000000 | The configured size of the volume, in bytes. |
| `CloneConfiguration` | [UpdateCloneConfiguration](shapes-2.md#updatecloneconfiguration) | no |  | Specifies the clone configuration changes to make to the volume. Use this property to split a clone from its parent volume. |

### UpdateOpenZFSVolumeConfiguration

- Kind: structure
- Used to specify changes to the OpenZFS configuration for the volume that you are updating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageCapacityReservationGiB` | integer | no | range -1..2147483647 | The amount of storage in gibibytes (GiB) to reserve from the parent volume. You can't reserve more storage than the parent volume has reserved. You can specify a value of `-1` to unset a volume's storage capacity reservation. |
| `StorageCapacityQuotaGiB` | integer | no | range -1..2147483647 | The maximum amount of storage in gibibytes (GiB) that the volume can use from its parent. You can specify a quota larger than the storage on the parent volume. You can specify a value of `-1` to unset a volume's storage capacity quota. |
| `RecordSizeKiB` | integer | no | range 4..4096 | Specifies the record size of an OpenZFS volume, in kibibytes (KiB). Valid values are 4, 8, 16, 32, 64, 128, 256, 512, or 1024 KiB. The default is 128 KiB. Most workloads should use the default record size. Database workflows can benefit from a smaller record size, while streaming workflows can benefit from a larger record size. For additional guidance on when to set a custom record size, see [Tips for maximizing performance](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/performance.html#performance-tips-zfs) in the Amazon FSx for OpenZFS User Guide. |
| `DataCompressionType` | [OpenZFSDataCompressionType](shapes-1.md#openzfsdatacompressiontype) | no |  | Specifies the method used to compress the data on the volume. The compression type is `NONE` by default.<br>- `NONE` - Doesn't compress the data on the volume. `NONE` is the default.<br>- `ZSTD` - Compresses the data in the volume using the Zstandard (ZSTD) compression algorithm. Compared to LZ4, Z-Standard provides a better compression ratio to minimize on-disk storage utilization.<br>- `LZ4` - Compresses the data in the volume using the LZ4 compression algorithm. Compared to Z-Standard, LZ4 is less compute-intensive and delivers higher write throughput speeds. |
| `NfsExports` | list<[OpenZFSNfsExport](shapes-1.md#openzfsnfsexport)> | no | length 0..1 | The configuration object for mounting a Network File System (NFS) file system. |
| `UserAndGroupQuotas` | list<[OpenZFSUserOrGroupQuota](shapes-2.md#openzfsuserorgroupquota)> | no | length 0..500 | An object specifying how much storage users or groups can use on the volume. |
| `ReadOnly` | boolean | no |  | A Boolean value indicating whether the volume is read-only. |

### UpdateOpenZFSVolumeOption

- Kind: enum

| Value | Description |
|---|---|
| `DELETE_INTERMEDIATE_SNAPSHOTS` |  |
| `DELETE_CLONED_VOLUMES` |  |
| `DELETE_INTERMEDIATE_DATA` |  |

### UpdateSnaplockConfiguration

- Kind: structure
- Updates the SnapLock configuration for an existing FSx for ONTAP volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuditLogVolume` | boolean | no |  | Enables or disables the audit log volume for an FSx for ONTAP SnapLock volume. The default value is `false`. If you set `AuditLogVolume` to `true`, the SnapLock volume is created as an audit log volume. The minimum retention period for an audit log volume is six months.<br>For more information, see [SnapLock audit log volumes](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/how-snaplock-works.html#snaplock-audit-log-volume). |
| `AutocommitPeriod` | [AutocommitPeriod](shapes-1.md#autocommitperiod) | no |  | The configuration object for setting the autocommit period of files in an FSx for ONTAP SnapLock volume. |
| `PrivilegedDelete` | [PrivilegedDelete](shapes-2.md#privilegeddelete) | no |  | Enables, disables, or permanently disables privileged delete on an FSx for ONTAP SnapLock Enterprise volume. Enabling privileged delete allows SnapLock administrators to delete write once, read many (WORM) files even if they have active retention periods. `PERMANENTLY_DISABLED` is a terminal state. If privileged delete is permanently disabled on a SnapLock volume, you can't re-enable it. The default value is `DISABLED`.<br>For more information, see [Privileged delete](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snaplock-enterprise.html#privileged-delete). |
| `RetentionPeriod` | [SnaplockRetentionPeriod](shapes-2.md#snaplockretentionperiod) | no |  | Specifies the retention period of an FSx for ONTAP SnapLock volume. |
| `VolumeAppendModeEnabled` | boolean | no |  | Enables or disables volume-append mode on an FSx for ONTAP SnapLock volume. Volume-append mode allows you to create WORM-appendable files and write data to them incrementally. The default value is `false`.<br>For more information, see [Volume-append mode](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/worm-state.html#worm-state-append). |

### UpdateSvmActiveDirectoryConfiguration

- Kind: structure
- Specifies updates to an FSx for ONTAP storage virtual machine's (SVM) Microsoft Active Directory (AD) configuration. Note that account credentials are not returned in the response payload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelfManagedActiveDirectoryConfiguration` | [SelfManagedActiveDirectoryConfigurationUpdates](shapes-2.md#selfmanagedactivedirectoryconfigurationupdates) | no |  |  |
| `NetBiosName` | string | no | length 1..15; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,255}$` | Specifies an updated NetBIOS name of the AD computer object `NetBiosName` to which an SVM is joined. |

### Volume

- Kind: structure
- Describes an Amazon FSx volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | no |  |  |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` |  |
| `Lifecycle` | [VolumeLifecycle](shapes-3.md#volumelifecycle) | no |  | The lifecycle status of the volume.<br>- `AVAILABLE` - The volume is fully available for use.<br>- `CREATED` - The volume has been created.<br>- `CREATING` - Amazon FSx is creating the new volume.<br>- `DELETING` - Amazon FSx is deleting an existing volume.<br>- `FAILED` - Amazon FSx was unable to create the volume.<br>- `MISCONFIGURED` - The volume is in a failed but recoverable state.<br>- `PENDING` - Amazon FSx hasn't started creating the volume. |
| `Name` | string | no | length 1..203; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,203}$` | The name of the volume. |
| `OntapConfiguration` | [OntapVolumeConfiguration](shapes-3.md#ontapvolumeconfiguration) | no |  |  |
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `VolumeId` | string | no | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The system-generated, unique ID of the volume. |
| `VolumeType` | [VolumeType](shapes-3.md#volumetype) | no |  | The type of the volume. |
| `LifecycleTransitionReason` | [LifecycleTransitionReason](shapes-1.md#lifecycletransitionreason) | no |  | The reason why the volume lifecycle status changed. |
| `AdministrativeActions` | list<[AdministrativeAction](shapes-3.md#administrativeaction)> | no | length 0..50 | A list of administrative actions for the volume that are in process or waiting to be processed. Administrative actions describe changes to the volume that you have initiated using the `UpdateVolume` action. |
| `OpenZFSConfiguration` | [OpenZFSVolumeConfiguration](shapes-2.md#openzfsvolumeconfiguration) | no |  | The configuration of an Amazon FSx for OpenZFS volume. |

### VolumeFilter

- Kind: structure
- A filter used to restrict the results of describe calls for Amazon FSx for NetApp ONTAP or Amazon FSx for OpenZFS volumes. You can use multiple filters to return results that meet all applied filter requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [VolumeFilterName](shapes-3.md#volumefiltername) | no |  | The name for this filter. |
| `Values` | list<string> | no | length 0..20 | The values of the filter. These are all the values for any of the applied filters. |

### VolumeFilterName

- Kind: enum

| Value | Description |
|---|---|
| `file-system-id` |  |
| `storage-virtual-machine-id` |  |

### VolumeLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `DELETING` |  |
| `FAILED` |  |
| `MISCONFIGURED` |  |
| `PENDING` |  |
| `AVAILABLE` |  |

### VolumeNotFound

- Kind: structure (error, client)
- No Amazon FSx volumes were found based upon the supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### VolumeStyle

- Kind: enum

| Value | Description |
|---|---|
| `FLEXVOL` |  |
| `FLEXGROUP` |  |

### VolumeType

- Kind: enum

| Value | Description |
|---|---|
| `ONTAP` |  |
| `OPENZFS` |  |

### WindowsAccessAuditLogLevel

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `SUCCESS_ONLY` |  |
| `FAILURE_ONLY` |  |
| `SUCCESS_AND_FAILURE` |  |

### WindowsAuditLogConfiguration

- Kind: structure
- The configuration that Amazon FSx for Windows File Server uses to audit and log user accesses of files, folders, and file shares on the Amazon FSx for Windows File Server file system. For more information, see [File access auditing](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/file-access-auditing.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileAccessAuditLogLevel` | [WindowsAccessAuditLogLevel](shapes-3.md#windowsaccessauditloglevel) | yes |  | Sets which attempt type is logged by Amazon FSx for file and folder accesses.<br>- `SUCCESS_ONLY` - only successful attempts to access files or folders are logged.<br>- `FAILURE_ONLY` - only failed attempts to access files or folders are logged.<br>- `SUCCESS_AND_FAILURE` - both successful attempts and failed attempts to access files or folders are logged.<br>- `DISABLED` - access auditing of files and folders is turned off. |
| `FileShareAccessAuditLogLevel` | [WindowsAccessAuditLogLevel](shapes-3.md#windowsaccessauditloglevel) | yes |  | Sets which attempt type is logged by Amazon FSx for file share accesses.<br>- `SUCCESS_ONLY` - only successful attempts to access file shares are logged.<br>- `FAILURE_ONLY` - only failed attempts to access file shares are logged.<br>- `SUCCESS_AND_FAILURE` - both successful attempts and failed attempts to access file shares are logged.<br>- `DISABLED` - access auditing of file shares is turned off. |
| `AuditLogDestination` | string | no | length 8..1024; pattern `^arn:[^:]{1,63}:[^:]{0,63}:[^:]{0,63}:(?:\|\d{12}):[^/].{0,1023}$` | The Amazon Resource Name (ARN) for the destination of the audit logs. The destination can be any Amazon CloudWatch Logs log group ARN or Amazon Kinesis Data Firehose delivery stream ARN.<br>The name of the Amazon CloudWatch Logs log group must begin with the `/aws/fsx` prefix. The name of the Amazon Kinesis Data Firehose delivery stream must begin with the `aws-fsx` prefix.<br>The destination ARN (either CloudWatch Logs log group or Kinesis Data Firehose delivery stream) must be in the same Amazon Web Services partition, Amazon Web Services Region, and Amazon Web Services account as your Amazon FSx file system. |

### WindowsAuditLogCreateConfiguration

- Kind: structure
- The Windows file access auditing configuration used when creating or updating an Amazon FSx for Windows File Server file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileAccessAuditLogLevel` | [WindowsAccessAuditLogLevel](shapes-3.md#windowsaccessauditloglevel) | yes |  | Sets which attempt type is logged by Amazon FSx for file and folder accesses.<br>- `SUCCESS_ONLY` - only successful attempts to access files or folders are logged.<br>- `FAILURE_ONLY` - only failed attempts to access files or folders are logged.<br>- `SUCCESS_AND_FAILURE` - both successful attempts and failed attempts to access files or folders are logged.<br>- `DISABLED` - access auditing of files and folders is turned off. |
| `FileShareAccessAuditLogLevel` | [WindowsAccessAuditLogLevel](shapes-3.md#windowsaccessauditloglevel) | yes |  | Sets which attempt type is logged by Amazon FSx for file share accesses.<br>- `SUCCESS_ONLY` - only successful attempts to access file shares are logged.<br>- `FAILURE_ONLY` - only failed attempts to access file shares are logged.<br>- `SUCCESS_AND_FAILURE` - both successful attempts and failed attempts to access file shares are logged.<br>- `DISABLED` - access auditing of file shares is turned off. |
| `AuditLogDestination` | string | no | length 8..1024; pattern `^arn:[^:]{1,63}:[^:]{0,63}:[^:]{0,63}:(?:\|\d{12}):[^/].{0,1023}$` | The Amazon Resource Name (ARN) that specifies the destination of the audit logs.<br>The destination can be any Amazon CloudWatch Logs log group ARN or Amazon Kinesis Data Firehose delivery stream ARN, with the following requirements:<br>- The destination ARN that you provide (either CloudWatch Logs log group or Kinesis Data Firehose delivery stream) must be in the same Amazon Web Services partition, Amazon Web Services Region, and Amazon Web Services account as your Amazon FSx file system.<br>- The name of the Amazon CloudWatch Logs log group must begin with the `/aws/fsx` prefix. The name of the Amazon Kinesis Data Firehose delivery stream must begin with the `aws-fsx` prefix.<br>- If you do not provide a destination in `AuditLogDestination`, Amazon FSx will create and use a log stream in the CloudWatch Logs `/aws/fsx/windows` log group.<br>- If `AuditLogDestination` is provided and the resource does not exist, the request will fail with a `BadRequest` error.<br>- If `FileAccessAuditLogLevel` and `FileShareAccessAuditLogLevel` are both set to `DISABLED`, you cannot specify a destination in `AuditLogDestination`. |

### WindowsDeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `MULTI_AZ_1` |  |
| `SINGLE_AZ_1` |  |
| `SINGLE_AZ_2` |  |

### WindowsFileSystemConfiguration

- Kind: structure
- The configuration for this Microsoft Windows file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActiveDirectoryId` | string | no | length 12..12; pattern `^d-[0-9a-f]{10}$` | The ID for an existing Amazon Web Services Managed Microsoft Active Directory instance that the file system is joined to. |
| `SelfManagedActiveDirectoryConfiguration` | [SelfManagedActiveDirectoryAttributes](shapes-2.md#selfmanagedactivedirectoryattributes) | no |  |  |
| `DeploymentType` | [WindowsDeploymentType](shapes-3.md#windowsdeploymenttype) | no |  | Specifies the file system deployment type, valid values are the following:<br>- `MULTI_AZ_1` - Specifies a high availability file system that is configured for Multi-AZ redundancy to tolerate temporary Availability Zone (AZ) unavailability, and supports SSD and HDD storage.<br>- `SINGLE_AZ_1` - (Default) Specifies a file system that is configured for single AZ redundancy, only supports SSD storage.<br>- `SINGLE_AZ_2` - Latest generation Single AZ file system. Specifies a file system that is configured for single AZ redundancy and supports SSD and HDD storage.<br>For more information, see [Single-AZ and Multi-AZ File Systems](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/high-availability-multiAZ.html). |
| `RemoteAdministrationEndpoint` | string | no | length 16..275; pattern `^((fs\|fc)i?-[0-9a-f]{8,}\..{4,253})$` | For `MULTI_AZ_1` deployment types, use this endpoint when performing administrative tasks on the file system using Amazon FSx Remote PowerShell.<br>For `SINGLE_AZ_1` and `SINGLE_AZ_2` deployment types, this is the DNS name of the file system.<br>This endpoint is temporarily unavailable when the file system is undergoing maintenance. |
| `PreferredSubnetId` | string | no | length 15..24; pattern `^(subnet-[0-9a-f]{8,})$` | For `MULTI_AZ_1` deployment types, it specifies the ID of the subnet where the preferred file server is located. Must be one of the two subnet IDs specified in `SubnetIds` property. Amazon FSx serves traffic from this subnet except in the event of a failover to the secondary file server.<br>For `SINGLE_AZ_1` and `SINGLE_AZ_2` deployment types, this value is the same as that for `SubnetIDs`. For more information, see [Availability and durability: Single-AZ and Multi-AZ file systems](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/high-availability-multiAZ.html#single-multi-az-resources). |
| `PreferredFileServerIp` | string | no | length 1..45; pattern `^(^((([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5]))$\|^(([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,7}:\|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}\|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}\|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}\|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}\|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})\|:((:[0-9a-fA-F]{1,4}){1,7}\|:)\|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}\|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]))$)$` | For `MULTI_AZ_1` deployment types, the IPv4 address of the primary, or preferred, file server.<br>Use this IP address when mounting the file system on Linux SMB clients or Windows SMB clients that are not joined to a Microsoft Active Directory. Applicable for all Windows file system deployment types. This IPv4 address is temporarily unavailable when the file system is undergoing maintenance. For Linux and Windows SMB clients that are joined to an Active Directory, use the file system's DNSName instead. For more information on mapping and mounting file shares, see [Accessing data using file shares](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/using-file-shares.html). |
| `ThroughputCapacity` | integer | no | range 8..2147483647 | The throughput of the Amazon FSx file system, measured in megabytes per second. |
| `MaintenanceOperationsInProgress` | list<[FileSystemMaintenanceOperation](shapes-1.md#filesystemmaintenanceoperation)> | no | length 0..20 | The list of maintenance operations in progress for this file system. |
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` | The preferred start time to perform weekly maintenance, formatted d:HH:MM in the UTC time zone. d is the weekday number, from 1 through 7, beginning with Monday and ending with Sunday. |
| `DailyAutomaticBackupStartTime` | string | no | length 5..5; pattern `^([01]\d\|2[0-3]):?([0-5]\d)$` | The preferred time to take daily automatic backups, in the UTC time zone. |
| `AutomaticBackupRetentionDays` | integer | no | range 0..90 | The number of days to retain automatic backups. Setting this to 0 disables automatic backups. You can retain automatic backups for a maximum of 90 days. |
| `CopyTagsToBackups` | boolean | no |  | A boolean flag indicating whether tags on the file system should be copied to backups. This value defaults to false. If it's set to true, all tags on the file system are copied to all automatic backups and any user-initiated backups where the user doesn't specify any tags. If this value is true, and you specify one or more tags, only the specified tags are copied to backups. If you specify one or more tags when creating a user-initiated backup, no tags are copied from the file system, regardless of this value. |
| `Aliases` | list<[Alias](shapes-1.md#alias)> | no | length 0..50 |  |
| `AuditLogConfiguration` | [WindowsAuditLogConfiguration](shapes-3.md#windowsauditlogconfiguration) | no |  | The configuration that Amazon FSx for Windows File Server uses to audit and log user accesses of files, folders, and file shares on the Amazon FSx for Windows File Server file system. |
| `DiskIopsConfiguration` | [DiskIopsConfiguration](shapes-1.md#diskiopsconfiguration) | no |  | The SSD IOPS (input/output operations per second) configuration for an Amazon FSx for Windows file system. By default, Amazon FSx automatically provisions 3 IOPS per GiB of storage capacity. You can provision additional IOPS per GiB of storage, up to the maximum limit associated with your chosen throughput capacity. |
| `PreferredFileServerIpv6` | string | no | length 1..45; pattern `^(^((([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5]))$\|^(([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,7}:\|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}\|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}\|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}\|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}\|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})\|:((:[0-9a-fA-F]{1,4}){1,7}\|:)\|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}\|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]))$)$` | For MULTI_AZ_1 deployment types, the IPv6 address of the primary, or preferred, file server. Use this IP address when mounting the file system on Linux SMB clients or Windows SMB clients that are not joined to a Microsoft Active Directory. Applicable for all Windows file system deployment types. This IPv6 address is temporarily unavailable when the file system is undergoing maintenance. For Linux and Windows SMB clients that are joined to an Active Directory, use the file system's DNSName instead. |
| `FsrmConfiguration` | [WindowsFsrmConfiguration](shapes-3.md#windowsfsrmconfiguration) | no |  | The File Server Resource Manager (FSRM) configuration that Amazon FSx for Windows File Server uses for the file system. FSRM is disabled by default. |

### WindowsFsrmConfiguration

- Kind: structure
- The File Server Resource Manager (FSRM) configuration that Amazon FSx for Windows File Server uses for the file system. When FSRM is enabled, you can manage and monitor storage quotas, file screening, storage reports, and file classification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FsrmServiceEnabled` | boolean | yes |  | Specifies whether FSRM is enabled or disabled on the file system. When `TRUE`, the FSRM service is enabled and monitor file operations according to configured policies. When `FALSE` or omitted, FSRM is disabled. The default value is `FALSE`. |
| `EventLogDestination` | string | no | length 8..1024; pattern `^arn:[^:]{1,63}:[^:]{0,63}:[^:]{0,63}:(?:\|\d{12}):[^/].{0,1023}$` | The Amazon Resource Name (ARN) for the destination of the FSRM event logs. The destination can be any Amazon CloudWatch Logs log group ARN or Amazon Kinesis Data Firehose delivery stream ARN.<br>The name of the Amazon CloudWatch Logs log group must begin with the `/aws/fsx` prefix. The name of the Amazon Kinesis Data Firehose delivery stream must begin with the `aws-fsx` prefix.<br>The destination ARN (either CloudWatch Logs log group or Kinesis Data Firehose delivery stream) must be in the same Amazon Web Services partition, Amazon Web Services Region, and Amazon Web Services account as your Amazon FSx file system. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `CreateOntapVolumeConfiguration`: `SizeInMegabytes` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated, use SizeInBytes instead").

## Related

- [README](README.md)

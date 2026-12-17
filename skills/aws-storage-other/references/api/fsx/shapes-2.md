---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json
---

# Amazon FSx data types (fsx) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `fsx`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json#L12145-L12155 (shape `ReportFormat`, lines 12145-12155 of the model file, verbatim):

```json
    "com.amazonaws.fsx#ReportFormat": {
      "type": "enum",
      "members": {
        "REPORT_CSV_20191124": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "REPORT_CSV_20191124"
          }
        }
      }
    },
```

## Options / Props

### ClusterPeer

- Kind: structure
- Describes an Amazon FSx for NetApp ONTAP cluster peer relationship.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `ClusterPeerId` | string | no | pattern `^(clusterpeer-[0-9a-f]{17})$` | The system-generated, unique ID of the cluster peer. |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The globally unique ID of the file system, assigned by Amazon FSx. |
| `Lifecycle` | [ClusterPeerLifecycle](shapes-1.md#clusterpeerlifecycle) | no |  | The lifecycle status of the cluster peer can be one of the following:<br>- `CREATED` – The cluster peer is fully available for use.<br>- `CREATING` – Amazon FSx is creating the cluster peer.<br>- `DELETING` – Amazon FSx is deleting the cluster peer.<br>- `FAILED` – Amazon FSx was unable to create the cluster peer. |
| `LifecycleTransitionReason` | [LifecycleTransitionReason](shapes-1.md#lifecycletransitionreason) | no |  | The reason why the cluster peer lifecycle status changed. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `PeerAddresses` | list<string> | no | length 1..288 | The IP addresses of the intercluster logical interfaces (LIFs) on the peer cluster. |
| `PeerClusterName` | string | no | length 1..44; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,44}$` | The name that the file system uses to identify the peer cluster. |
| `PassphraseSecretArn` | string | no | length 64..1024; pattern `^arn:[^:]{1,63}:secretsmanager:[a-z0-9-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]+-[a-zA-Z0-9]{6}$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret containing the cluster peering passphrase. |
| `AllowedSvmMode` | [AllowedSvmMode](shapes-1.md#allowedsvmmode) | no |  | Indicates which SVMs on the file system are preauthorized for SVM peering with the peer cluster. |
| `AllowedSvmIds` | list<string> | no | length 0..24 | The IDs of the SVMs on the file system that are preauthorized for SVM peering with the peer cluster, if `AllowedSvmMode` is `SPECIFIED`. |
| `Status` | string | no | length 1..64 | The status of the connection to the peer cluster. |
| `UUID` | string | no | length 0..36; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,36}$` | The cluster peer's universally unique identifier (UUID). |
| `AuthenticationStatus` | [ClusterPeerAuthenticationStatus](shapes-1.md#clusterpeerauthenticationstatus) | no |  | The authentication status of the cluster peer relationship. |

### CompletionReport

- Kind: structure
- Provides a report detailing the data repository task results of the files processed that match the criteria specified in the report `Scope` parameter. FSx delivers the report to the file system's linked data repository in Amazon S3, using the path specified in the report `Path` parameter. You can specify whether or not a report gets generated for a task using the `Enabled` parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Set `Enabled` to `True` to generate a `CompletionReport` when the task completes. If set to `true`, then you need to provide a report `Scope`, `Path`, and `Format`. Set `Enabled` to `False` if you do not want a `CompletionReport` generated when the task completes. |
| `Path` | string | no | length 3..4357; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{3,4357}$` | Required if `Enabled` is set to `true`. Specifies the location of the report on the file system's linked S3 data repository. An absolute path that defines where the completion report will be stored in the destination location. The `Path` you provide must be within the Amazon S3 location that the file system is linked to. That location depends on how the file system is configured:<br>- The `DataRepositoryPath` of one of the associations, if the file system has data repository associations<br>- The `ExportPath`, if the file system was created with an `ImportPath` and an `ExportPath`<br>For example, if an association links to `s3://amzn-s3-demo-bucket/myPrefix`, then `s3://amzn-s3-demo-bucket/myPrefix/reports` is valid. The path `s3://amzn-s3-demo-bucket/reports` is not.<br>The report provides the following information for each file in the report: FilePath, FileStatus, and ErrorCode. |
| `Format` | [ReportFormat](shapes-2.md#reportformat) | no |  | Required if `Enabled` is set to `true`. Specifies the format of the `CompletionReport`. `REPORT_CSV_20191124` is the only format currently supported. When `Format` is set to `REPORT_CSV_20191124`, the `CompletionReport` is provided in CSV format, and is delivered to `{path}/task-{id}/failures.csv`. |
| `Scope` | [ReportScope](shapes-2.md#reportscope) | no |  | Required if `Enabled` is set to `true`. Specifies the scope of the `CompletionReport`; `FAILED_FILES_ONLY` is the only scope currently supported. When `Scope` is set to `FAILED_FILES_ONLY`, the `CompletionReport` only contains information about files that the data repository task failed to process. |

### CreateAndAttachS3AccessPointS3Configuration

- Kind: structure
- Used to create an S3 access point that accepts requests only from a virtual private cloud (VPC) to restrict data access to a private network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConfiguration` | [S3AccessPointVpcConfiguration](shapes-2.md#s3accesspointvpcconfiguration) | no |  | If included, Amazon S3 restricts access to this S3 access point to requests made from the specified virtual private cloud (VPC). |
| `Policy` | string | no | length 1..200000 | Specifies an access policy to associate with the S3 access point configuration. For more information, see [Configuring IAM policies for using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-policies.html) in the Amazon Simple Storage Service User Guide. |

### CreateFileSystemOpenZFSConfiguration

- Kind: structure
- The Amazon FSx for OpenZFS configuration properties for the file system that you are creating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomaticBackupRetentionDays` | integer | no | range 0..90 |  |
| `CopyTagsToBackups` | boolean | no |  | A Boolean value indicating whether tags for the file system should be copied to backups. This value defaults to `false`. If it's set to `true`, all tags for the file system are copied to all automatic and user-initiated backups where the user doesn't specify tags. If this value is `true`, and you specify one or more tags, only the specified tags are copied to backups. If you specify one or more tags when creating a user-initiated backup, no tags are copied from the file system, regardless of this value. |
| `CopyTagsToVolumes` | boolean | no |  | A Boolean value indicating whether tags for the file system should be copied to volumes. This value defaults to `false`. If it's set to `true`, all tags for the file system are copied to volumes where the user doesn't specify tags. If this value is `true`, and you specify one or more tags, only the specified tags are copied to volumes. If you specify one or more tags when creating the volume, no tags are copied from the file system, regardless of this value. |
| `DailyAutomaticBackupStartTime` | string | no | length 5..5; pattern `^([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `DeploymentType` | [OpenZFSDeploymentType](shapes-1.md#openzfsdeploymenttype) | yes |  | Specifies the file system deployment type. Valid values are the following:<br>- `MULTI_AZ_1`- Creates file systems with high availability and durability by replicating your data and supporting failover across multiple Availability Zones in the same Amazon Web Services Region.<br>- `SINGLE_AZ_HA_2`- Creates file systems with high availability and throughput capacities of 160 - 10,240 MB/s using an NVMe L2ARC cache by deploying a primary and standby file system within the same Availability Zone.<br>- `SINGLE_AZ_HA_1`- Creates file systems with high availability and throughput capacities of 64 - 4,096 MB/s by deploying a primary and standby file system within the same Availability Zone.<br>- `SINGLE_AZ_2`- Creates file systems with throughput capacities of 160 - 10,240 MB/s using an NVMe L2ARC cache that automatically recover within a single Availability Zone.<br>- `SINGLE_AZ_1`- Creates file systems with throughput capacities of 64 - 4,096 MBs that automatically recover within a single Availability Zone.<br>For a list of which Amazon Web Services Regions each deployment type is available in, see [Deployment type availability](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/availability-durability.html#available-aws-regions). For more information on the differences in performance between deployment types, see [File system performance](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/performance.html#zfs-fs-performance) in the Amazon FSx for OpenZFS User Guide. |
| `ThroughputCapacity` | integer | yes | range 8..2147483647 | Specifies the throughput of an Amazon FSx for OpenZFS file system, measured in megabytes per second (MBps). Valid values depend on the `DeploymentType` that you choose, as follows:<br>- For `MULTI_AZ_1` and `SINGLE_AZ_2`, valid values are 160, 320, 640, 1280, 2560, 3840, 5120, 7680, or 10240 MBps.<br>- For `SINGLE_AZ_1`, valid values are 64, 128, 256, 512, 1024, 2048, 3072, or 4096 MBps.<br>You pay for additional throughput capacity that you provision. |
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `DiskIopsConfiguration` | [DiskIopsConfiguration](shapes-1.md#diskiopsconfiguration) | no |  |  |
| `RootVolumeConfiguration` | [OpenZFSCreateRootVolumeConfiguration](shapes-2.md#openzfscreaterootvolumeconfiguration) | no |  | The configuration Amazon FSx uses when creating the root value of the Amazon FSx for OpenZFS file system. All volumes are children of the root volume. |
| `PreferredSubnetId` | string | no | length 15..24; pattern `^(subnet-[0-9a-f]{8,})$` | Required when `DeploymentType` is set to `MULTI_AZ_1`. This specifies the subnet in which you want the preferred file server to be located. |
| `EndpointIpAddressRange` | string | no | length 9..17; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{9,17}$` | (Multi-AZ only) Specifies the IPv4 address range in which the endpoints to access your file system will be created. By default in the Amazon FSx API and Amazon FSx console, Amazon FSx selects an available /28 IP address range for you from one of the VPC's CIDR ranges. You can have overlapping endpoint IP addresses for file systems deployed in the same VPC/route tables, as long as they don't overlap with any subnet. |
| `EndpointIpv6AddressRange` | string | no | length 4..43; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{4,43}$` | (Multi-AZ only) Specifies the IPv6 address range in which the endpoints to access your file system will be created. By default in the Amazon FSx API and Amazon FSx console, Amazon FSx selects an available /118 IP address range for you from one of the VPC's CIDR ranges. You can have overlapping endpoint IP addresses for file systems deployed in the same VPC/route tables, as long as they don't overlap with any subnet. |
| `RouteTableIds` | list<string> | no | length 0..50 | (Multi-AZ only) Specifies the route tables in which Amazon FSx creates the rules for routing traffic to the correct file server. You should specify all virtual private cloud (VPC) route tables associated with the subnets in which your clients are located. By default, Amazon FSx selects your VPC's default route table. |
| `ReadCacheConfiguration` | [OpenZFSReadCacheConfiguration](shapes-2.md#openzfsreadcacheconfiguration) | no |  | Specifies the optional provisioned SSD read cache on file systems that use the Intelligent-Tiering storage class. |

### CreateOpenZFSVolumeConfiguration

- Kind: structure
- Specifies the configuration of the Amazon FSx for OpenZFS volume that you are creating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentVolumeId` | string | yes | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the volume to use as the parent volume of the volume that you are creating. |
| `StorageCapacityReservationGiB` | integer | no | range -1..2147483647 | Specifies the amount of storage in gibibytes (GiB) to reserve from the parent volume. Setting `StorageCapacityReservationGiB` guarantees that the specified amount of storage space on the parent volume will always be available for the volume. You can't reserve more storage than the parent volume has. To not specify a storage capacity reservation, set this to `0` or `-1`. For more information, see [Volume properties](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/managing-volumes.html#volume-properties) in the Amazon FSx for OpenZFS User Guide. |
| `StorageCapacityQuotaGiB` | integer | no | range -1..2147483647 | Sets the maximum storage size in gibibytes (GiB) for the volume. You can specify a quota that is larger than the storage on the parent volume. A volume quota limits the amount of storage that the volume can consume to the configured amount, but does not guarantee the space will be available on the parent volume. To guarantee quota space, you must also set `StorageCapacityReservationGiB`. To not specify a storage capacity quota, set this to `-1`.<br>For more information, see [Volume properties](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/managing-volumes.html#volume-properties) in the Amazon FSx for OpenZFS User Guide. |
| `RecordSizeKiB` | integer | no | range 4..4096 | Specifies the suggested block size for a volume in a ZFS dataset, in kibibytes (KiB). For file systems using the Intelligent-Tiering storage class, valid values are 128, 256, 512, 1024, 2048, or 4096 KiB, with a default of 1024 KiB. For all other file systems, valid values are 4, 8, 16, 32, 64, 128, 256, 512, or 1024 KiB, with a default of 128 KiB. We recommend using the default setting for the majority of use cases. Generally, workloads that write in fixed small or large record sizes may benefit from setting a custom record size, like database workloads (small record size) or media streaming workloads (large record size). For additional guidance on when to set a custom record size, see [ZFS Record size](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/performance.html#record-size-performance) in the Amazon FSx for OpenZFS User Guide. |
| `DataCompressionType` | [OpenZFSDataCompressionType](shapes-1.md#openzfsdatacompressiontype) | no |  | Specifies the method used to compress the data on the volume. The compression type is `NONE` by default.<br>- `NONE` - Doesn't compress the data on the volume. `NONE` is the default.<br>- `ZSTD` - Compresses the data in the volume using the Zstandard (ZSTD) compression algorithm. ZSTD compression provides a higher level of data compression and higher read throughput performance than LZ4 compression.<br>- `LZ4` - Compresses the data in the volume using the LZ4 compression algorithm. LZ4 compression provides a lower level of compression and higher write throughput performance than ZSTD compression.<br>For more information about volume compression types and the performance of your Amazon FSx for OpenZFS file system, see [Tips for maximizing performance](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/performance.html#performance-tips-zfs) File system and volume settings in the Amazon FSx for OpenZFS User Guide. |
| `CopyTagsToSnapshots` | boolean | no |  | A Boolean value indicating whether tags for the volume should be copied to snapshots. This value defaults to `false`. If this value is set to `true`, and you do not specify any tags, all tags for the original volume are copied over to snapshots. If this value is set to `true`, and you do specify one or more tags, only the specified tags for the original volume are copied over to snapshots. If you specify one or more tags when creating a new snapshot, no tags are copied over from the original volume, regardless of this value. |
| `OriginSnapshot` | [CreateOpenZFSOriginSnapshotConfiguration](shapes-1.md#createopenzfsoriginsnapshotconfiguration) | no |  | The configuration object that specifies the snapshot to use as the origin of the data for the volume. |
| `ReadOnly` | boolean | no |  | A Boolean value indicating whether the volume is read-only. |
| `NfsExports` | list<[OpenZFSNfsExport](shapes-1.md#openzfsnfsexport)> | no | length 0..1 | The configuration object for mounting a Network File System (NFS) file system. |
| `UserAndGroupQuotas` | list<[OpenZFSUserOrGroupQuota](shapes-2.md#openzfsuserorgroupquota)> | no | length 0..500 | Configures how much storage users and groups can use on the volume. |

### CreateSnaplockConfiguration

- Kind: structure
- Defines the SnapLock configuration when creating an FSx for ONTAP SnapLock volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuditLogVolume` | boolean | no |  | Enables or disables the audit log volume for an FSx for ONTAP SnapLock volume. The default value is `false`. If you set `AuditLogVolume` to `true`, the SnapLock volume is created as an audit log volume. The minimum retention period for an audit log volume is six months.<br>For more information, see [SnapLock audit log volumes](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/how-snaplock-works.html#snaplock-audit-log-volume). |
| `AutocommitPeriod` | [AutocommitPeriod](shapes-1.md#autocommitperiod) | no |  | The configuration object for setting the autocommit period of files in an FSx for ONTAP SnapLock volume. |
| `PrivilegedDelete` | [PrivilegedDelete](shapes-2.md#privilegeddelete) | no |  | Enables, disables, or permanently disables privileged delete on an FSx for ONTAP SnapLock Enterprise volume. Enabling privileged delete allows SnapLock administrators to delete WORM files even if they have active retention periods. `PERMANENTLY_DISABLED` is a terminal state. If privileged delete is permanently disabled on a SnapLock volume, you can't re-enable it. The default value is `DISABLED`.<br>For more information, see [Privileged delete](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snaplock-enterprise.html#privileged-delete). |
| `RetentionPeriod` | [SnaplockRetentionPeriod](shapes-2.md#snaplockretentionperiod) | no |  | Specifies the retention period of an FSx for ONTAP SnapLock volume. |
| `SnaplockType` | [SnaplockType](shapes-2.md#snaplocktype) | yes |  | Specifies the retention mode of an FSx for ONTAP SnapLock volume. After it is set, it can't be changed. You can choose one of the following retention modes:<br>- `COMPLIANCE`: Files transitioned to write once, read many (WORM) on a Compliance volume can't be deleted until their retention periods expire. This retention mode is used to address government or industry-specific mandates or to protect against ransomware attacks. For more information, see [SnapLock Compliance](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snaplock-compliance.html).<br>- `ENTERPRISE`: Files transitioned to WORM on an Enterprise volume can be deleted by authorized users before their retention periods expire using privileged delete. This retention mode is used to advance an organization's data integrity and internal compliance or to test retention settings before using SnapLock Compliance. For more information, see [SnapLock Enterprise](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snaplock-enterprise.html). |
| `VolumeAppendModeEnabled` | boolean | no |  | Enables or disables volume-append mode on an FSx for ONTAP SnapLock volume. Volume-append mode allows you to create WORM-appendable files and write data to them incrementally. The default value is `false`.<br>For more information, see [Volume-append mode](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/worm-state.html#worm-state-append). |

### CreateSvmActiveDirectoryConfiguration

- Kind: structure
- The configuration that Amazon FSx uses to join the ONTAP storage virtual machine (SVM) to your self-managed (including on-premises) Microsoft Active Directory directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetBiosName` | string | yes | length 1..15; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,255}$` | The NetBIOS name of the Active Directory computer object that will be created for your SVM. |
| `SelfManagedActiveDirectoryConfiguration` | [SelfManagedActiveDirectoryConfiguration](shapes-2.md#selfmanagedactivedirectoryconfiguration) | no |  |  |

### DataRepositoryAssociation

- Kind: structure
- The configuration of a data repository association that links an Amazon FSx for Lustre file system to an Amazon S3 bucket or an Amazon File Cache resource to an Amazon S3 bucket or an NFS file system. The data repository association configuration object is returned in the response of the following operations:<br>- `CreateDataRepositoryAssociation`<br>- `UpdateDataRepositoryAssociation`<br>- `DescribeDataRepositoryAssociations`<br>Data repository associations are supported on Amazon File Cache resources and all FSx for Lustre 2.12 and 2.15 file systems, excluding Intelligent-Tiering and `scratch_1` file systems.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no | length 13..23; pattern `^(dra-[0-9a-f]{8,})$` | The system-generated, unique ID of the data repository association. |
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` |  |
| `Lifecycle` | [DataRepositoryLifecycle](shapes-1.md#datarepositorylifecycle) | no |  | Describes the state of a data repository association. The lifecycle can have the following values:<br>- `CREATING` - The data repository association between the file system or cache and the data repository is being created. The data repository is unavailable.<br>- `AVAILABLE` - The data repository association is available for use.<br>- `MISCONFIGURED` - The data repository association is misconfigured. Until the configuration is corrected, automatic import and automatic export will not work (only for Amazon FSx for Lustre).<br>- `UPDATING` - The data repository association is undergoing a customer initiated update that might affect its availability.<br>- `DELETING` - The data repository association is undergoing a customer initiated deletion.<br>- `FAILED` - The data repository association is in a terminal state that cannot be recovered. |
| `FailureDetails` | [DataRepositoryFailureDetails](shapes-1.md#datarepositoryfailuredetails) | no |  |  |
| `FileSystemPath` | string | no | length 1..4096; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,4096}$` | A path on the Amazon FSx for Lustre file system that points to a high-level directory (such as `/ns1/`) or subdirectory (such as `/ns1/subdir/`) that will be mapped 1-1 with `DataRepositoryPath`. The leading forward slash in the name is required. Two data repository associations cannot have overlapping file system paths. For example, if a data repository is associated with file system path `/ns1/`, then you cannot link another data repository with file system path `/ns1/ns2`.<br>This path specifies where in your file system files will be exported from or imported to. This file system directory can be linked to only one Amazon S3 bucket, and no other S3 bucket can be linked to the directory.<br>Note:<br>If you specify only a forward slash (`/`) as the file system path, you can link only one data repository to the file system. You can only specify "/" as the file system path for the first data repository associated with a file system. |
| `DataRepositoryPath` | string | no | length 3..4357; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{3,4357}$` | The path to the data repository that will be linked to the cache or file system.<br>- For Amazon File Cache, the path can be an NFS data repository that will be linked to the cache. The path can be in one of two formats:<br>- If you are not using the `DataRepositorySubdirectories` parameter, the path is to an NFS Export directory (or one of its subdirectories) in the format `nsf://nfs-domain-name/exportpath`. You can therefore link a single NFS Export to a single data repository association.<br>- If you are using the `DataRepositorySubdirectories` parameter, the path is the domain name of the NFS file system in the format `nfs://filer-domain-name`, which indicates the root of the subdirectories specified with the `DataRepositorySubdirectories` parameter.<br>- For Amazon File Cache, the path can be an S3 bucket or prefix in the format `s3://bucket-name/prefix/` (where `prefix` is optional).<br>- For Amazon FSx for Lustre, the path can be an S3 bucket or prefix in the format `s3://bucket-name/prefix/` (where `prefix` is optional). |
| `BatchImportMetaDataOnCreate` | boolean | no |  | A boolean flag indicating whether an import data repository task to import metadata should run after the data repository association is created. The task runs if this flag is set to `true`.<br>Note:<br>`BatchImportMetaDataOnCreate` is not supported for data repositories linked to an Amazon File Cache resource. |
| `ImportedFileChunkSize` | integer | no | range 1..512000 | For files imported from a data repository, this value determines the stripe count and maximum amount of data per file (in MiB) stored on a single physical disk. The maximum number of disks that a single file can be striped across is limited by the total number of disks that make up the file system or cache.<br>The default chunk size is 1,024 MiB (1 GiB) and can go as high as 512,000 MiB (500 GiB). Amazon S3 objects have a maximum size of 5 TB. |
| `S3` | [S3DataRepositoryConfiguration](shapes-2.md#s3datarepositoryconfiguration) | no |  | The configuration for an Amazon S3 data repository linked to an Amazon FSx for Lustre file system with a data repository association. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `CreationTime` | timestamp | no |  |  |
| `FileCacheId` | string | no | length 11..21; pattern `^(fc-[0-9a-f]{8,})$` | The globally unique ID of the Amazon File Cache resource. |
| `FileCachePath` | string | no | length 1..4096; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,4096}$` | A path on the Amazon File Cache that points to a high-level directory (such as `/ns1/`) or subdirectory (such as `/ns1/subdir/`) that will be mapped 1-1 with `DataRepositoryPath`. The leading forward slash in the path is required. Two data repository associations cannot have overlapping cache paths. For example, if a data repository is associated with cache path `/ns1/`, then you cannot link another data repository with cache path `/ns1/ns2`.<br>This path specifies the directory in your cache where files will be exported from. This cache directory can be linked to only one data repository (S3 or NFS) and no other data repository can be linked to the directory.<br>Note:<br>The cache path can only be set to root (/) on an NFS DRA when `DataRepositorySubdirectories` is specified. If you specify root (/) as the cache path, you can create only one DRA on the cache.<br>The cache path cannot be set to root (/) for an S3 DRA. |
| `DataRepositorySubdirectories` | list<string> | no | length 0..500 | For Amazon File Cache, a list of NFS Exports that will be linked with an NFS data repository association. All the subdirectories must be on a single NFS file system. The Export paths are in the format `/exportpath1`. To use this parameter, you must configure `DataRepositoryPath` as the domain name of the NFS file system. The NFS file system domain name in effect is the root of the subdirectories. Note that `DataRepositorySubdirectories` is not supported for S3 data repositories. |
| `NFS` | [NFSDataRepositoryConfiguration](shapes-1.md#nfsdatarepositoryconfiguration) | no |  | The configuration for an NFS data repository linked to an Amazon File Cache resource with a data repository association. |

### DataRepositoryTask

- Kind: structure
- A description of the data repository task.<br>- You use import and export data repository tasks to perform bulk transfer operations between an Amazon FSx for Lustre file system and a linked data repository.<br>- You use release data repository tasks to release files that have been exported to a linked S3 bucket from your Amazon FSx for Lustre file system.<br>- An Amazon File Cache resource uses a task to automatically release files from the cache.<br>To learn more about data repository tasks, see [Data Repository Tasks](https://docs.aws.amazon.com/fsx/latest/LustreGuide/data-repository-tasks.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskId` | string | yes | length 12..128; pattern `^(task-[0-9a-f]{17,})$` | The system-generated, unique 17-digit ID of the data repository task. |
| `Lifecycle` | [DataRepositoryTaskLifecycle](shapes-1.md#datarepositorytasklifecycle) | yes |  | The lifecycle status of the data repository task, as follows:<br>- `PENDING` - The task has not started.<br>- `EXECUTING` - The task is in process.<br>- `FAILED` - The task was not able to be completed. For example, there may be files the task failed to process. The DataRepositoryTaskFailureDetails property provides more information about task failures.<br>- `SUCCEEDED` - The task has completed successfully.<br>- `CANCELED` - The task was canceled and it did not complete.<br>- `CANCELING` - The task is in process of being canceled.<br>Note:<br>You cannot delete an FSx for Lustre file system if there are data repository tasks for the file system in the `PENDING` or `EXECUTING` states. Please retry when the data repository task is finished (with a status of `CANCELED`, `SUCCEEDED`, or `FAILED`). You can use the DescribeDataRepositoryTask action to monitor the task status. Contact the FSx team if you need to delete your file system immediately. |
| `Type` | [DataRepositoryTaskType](shapes-1.md#datarepositorytasktype) | yes |  | The type of data repository task.<br>- `EXPORT_TO_REPOSITORY` tasks export from your Amazon FSx for Lustre file system to a linked data repository.<br>- `IMPORT_METADATA_FROM_REPOSITORY` tasks import metadata changes from a linked S3 bucket to your Amazon FSx for Lustre file system.<br>- `RELEASE_DATA_FROM_FILESYSTEM` tasks release files in your Amazon FSx for Lustre file system that have been exported to a linked S3 bucket and that meet your specified release criteria.<br>- `AUTO_RELEASE_DATA` tasks automatically release files from an Amazon File Cache resource. |
| `CreationTime` | timestamp | yes |  |  |
| `StartTime` | timestamp | no |  | The time the system began processing the task. |
| `EndTime` | timestamp | no |  | The time the system completed processing the task, populated after the task is complete. |
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The globally unique ID of the file system. |
| `Paths` | list<string> | no | length 0..100 | An array of paths that specify the data for the data repository task to process. For example, in an EXPORT_TO_REPOSITORY task, the paths specify which data to export to the linked data repository.<br>(Default) If `Paths` is not specified, Amazon FSx uses the file system root directory. |
| `FailureDetails` | [DataRepositoryTaskFailureDetails](shapes-1.md#datarepositorytaskfailuredetails) | no |  | Failure message describing why the task failed, it is populated only when `Lifecycle` is set to `FAILED`. |
| `Status` | [DataRepositoryTaskStatus](shapes-1.md#datarepositorytaskstatus) | no |  | Provides the status of the number of files that the task has processed successfully and failed to process. |
| `Report` | [CompletionReport](shapes-2.md#completionreport) | no |  |  |
| `CapacityToRelease` | long | no | range 1..2147483647 | Specifies the amount of data to release, in GiB, by an Amazon File Cache AUTO_RELEASE_DATA task that automatically releases files from the cache. |
| `FileCacheId` | string | no | length 11..21; pattern `^(fc-[0-9a-f]{8,})$` | The system-generated, unique ID of the cache. |
| `ReleaseConfiguration` | [ReleaseConfiguration](shapes-2.md#releaseconfiguration) | no |  | The configuration that specifies the last accessed time criteria for files that will be released from an Amazon FSx for Lustre file system. |

### DeleteFileSystemLustreConfiguration

- Kind: structure
- The configuration object for the Amazon FSx for Lustre file system being deleted in the `DeleteFileSystem` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SkipFinalBackup` | boolean | no |  | Set `SkipFinalBackup` to false if you want to take a final backup of the file system you are deleting. By default, Amazon FSx will not take a final backup on your behalf when the `DeleteFileSystem` operation is invoked. (Default = true)<br>Note:<br>The `fsx:CreateBackup` permission is required if you set `SkipFinalBackup` to `false` in order to delete the file system and take a final backup. |
| `FinalBackupTags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | Use if `SkipFinalBackup` is set to `false`, and you want to apply an array of tags to the final backup. If you have set the file system property `CopyTagsToBackups` to true, and you specify one or more `FinalBackupTags` when deleting a file system, Amazon FSx will not copy any existing file system tags to the backup. |

### DeleteFileSystemLustreResponse

- Kind: structure
- The response object for the Amazon FSx for Lustre file system being deleted in the `DeleteFileSystem` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FinalBackupId` | string | no | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` | The ID of the final backup for this file system. |
| `FinalBackupTags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | The set of tags applied to the final backup. |

### DeleteFileSystemOpenZFSConfiguration

- Kind: structure
- The configuration object for the Amazon FSx for OpenZFS file system used in the `DeleteFileSystem` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SkipFinalBackup` | boolean | no |  | By default, Amazon FSx for OpenZFS takes a final backup on your behalf when the `DeleteFileSystem` operation is invoked. Doing this helps protect you from data loss, and we highly recommend taking the final backup. If you want to skip taking a final backup, set this value to `true`. |
| `FinalBackupTags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | A list of tags to apply to the file system's final backup. |
| `Options` | list<[DeleteFileSystemOpenZFSOption](shapes-1.md#deletefilesystemopenzfsoption)> | no | length 0..1 | To delete a file system if there are child volumes present below the root volume, use the string `DELETE_CHILD_VOLUMES_AND_SNAPSHOTS`. If your file system has child volumes and you don't use this option, the delete request will fail. |

### DeleteFileSystemOpenZFSResponse

- Kind: structure
- The response object for the Amazon FSx for OpenZFS file system that's being deleted in the `DeleteFileSystem` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FinalBackupId` | string | no | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` |  |
| `FinalBackupTags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |

### DeleteFileSystemWindowsConfiguration

- Kind: structure
- The configuration object for the Microsoft Windows file system used in the `DeleteFileSystem` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SkipFinalBackup` | boolean | no |  | By default, Amazon FSx for Windows takes a final backup on your behalf when the `DeleteFileSystem` operation is invoked. Doing this helps protect you from data loss, and we highly recommend taking the final backup. If you want to skip this backup, use this flag to do so. |
| `FinalBackupTags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | A set of tags for your final backup. |

### DeleteFileSystemWindowsResponse

- Kind: structure
- The response object for the Microsoft Windows file system used in the `DeleteFileSystem` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FinalBackupId` | string | no | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` | The ID of the final backup for this file system. |
| `FinalBackupTags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | The set of tags applied to the final backup. |

### DeleteVolumeOntapConfiguration

- Kind: structure
- Use to specify skipping a final backup, adding tags to a final backup, or bypassing the retention period of an FSx for ONTAP SnapLock Enterprise volume when deleting an FSx for ONTAP volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SkipFinalBackup` | boolean | no |  | Set to true if you want to skip taking a final backup of the volume you are deleting. |
| `FinalBackupTags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `BypassSnaplockEnterpriseRetention` | boolean | no |  | Setting this to `true` allows a SnapLock administrator to delete an FSx for ONTAP SnapLock Enterprise volume with unexpired write once, read many (WORM) files. The IAM permission `fsx:BypassSnaplockEnterpriseRetention` is also required to delete SnapLock Enterprise volumes with unexpired WORM files. The default value is `false`.<br>For more information, see [Deleting a SnapLock volume](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snaplock-delete-volume.html). |

### DeleteVolumeOntapResponse

- Kind: structure
- The response object for the Amazon FSx for NetApp ONTAP volume being deleted in the `DeleteVolume` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FinalBackupId` | string | no | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` |  |
| `FinalBackupTags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |

### DurationSinceLastAccess

- Kind: structure
- Defines the minimum amount of time since last access for a file to be eligible for release. Only files that have been exported to S3 and that were last accessed or modified before this point-in-time are eligible to be released from the Amazon FSx for Lustre file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Unit` | [Unit](shapes-2.md#unit) | no |  | The unit of time used by the `Value` parameter to determine if a file can be released, based on when it was last accessed. `DAYS` is the only supported value. This is a required parameter. |
| `Value` | long | no | range 0.. | An integer that represents the minimum amount of time (in days) since a file was last accessed in the file system. Only exported files with a `MAX(atime, ctime, mtime)` timestamp that is more than this amount of time in the past (relative to the task create time) will be released. The default of `Value` is `0`. This is a required parameter.<br>Note:<br>If an exported file meets the last accessed time criteria, its file or directory path must also be specified in the `Paths` parameter of the operation in order for the file to be released. |

### FileCacheCreating

- Kind: structure
- The response object for the Amazon File Cache resource being created in the `CreateFileCache` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no | length 12..12; pattern `^\d{12}$` |  |
| `CreationTime` | timestamp | no |  |  |
| `FileCacheId` | string | no | length 11..21; pattern `^(fc-[0-9a-f]{8,})$` | The system-generated, unique ID of the cache. |
| `FileCacheType` | [FileCacheType](shapes-1.md#filecachetype) | no |  | The type of cache, which must be `LUSTRE`. |
| `FileCacheTypeVersion` | string | no | length 1..20; pattern `^[0-9](.[0-9]*)*$` | The Lustre version of the cache, which must be `2.12`. |
| `Lifecycle` | [FileCacheLifecycle](shapes-1.md#filecachelifecycle) | no |  | The lifecycle status of the cache. The following are the possible values and what they mean:<br>- `AVAILABLE` - The cache is in a healthy state, and is reachable and available for use.<br>- `CREATING` - The new cache is being created.<br>- `DELETING` - An existing cache is being deleted.<br>- `UPDATING` - The cache is undergoing a customer-initiated update.<br>- `FAILED` - An existing cache has experienced an unrecoverable failure. When creating a new cache, the cache was unable to be created. |
| `FailureDetails` | [FileCacheFailureDetails](shapes-1.md#filecachefailuredetails) | no |  | A structure providing details of any failures that occurred in creating a cache. |
| `StorageCapacity` | integer | no | range 0..2147483647 | The storage capacity of the cache in gibibytes (GiB). |
| `VpcId` | string | no | length 12..21; pattern `^(vpc-[0-9a-f]{8,})$` |  |
| `SubnetIds` | list<string> | no | length 0..50 |  |
| `NetworkInterfaceIds` | list<string> | no | length 0..50 |  |
| `DNSName` | string | no | length 16..275; pattern `^((fs\|fc)i?-[0-9a-f]{8,}\..{4,253})$` | The Domain Name System (DNS) name for the cache. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^.{1,2048}$` | Specifies the ID of the Key Management Service (KMS) key to use for encrypting data on an Amazon File Cache. If a `KmsKeyId` isn't specified, the Amazon FSx-managed KMS key for your account is used. For more information, see [Encrypt](https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html) in the Key Management Service API Reference. |
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `CopyTagsToDataRepositoryAssociations` | boolean | no |  | A boolean flag indicating whether tags for the cache should be copied to data repository associations. |
| `LustreConfiguration` | [FileCacheLustreConfiguration](shapes-1.md#filecachelustreconfiguration) | no |  | The configuration for the Amazon File Cache resource. |
| `DataRepositoryAssociationIds` | list<string> | no | length 0..50 | A list of IDs of data repository associations that are associated with this cache. |

### OpenZFSCreateRootVolumeConfiguration

- Kind: structure
- The configuration of an Amazon FSx for OpenZFS root volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordSizeKiB` | integer | no | range 4..4096 | Specifies the record size of an OpenZFS root volume, in kibibytes (KiB). Valid values are 4, 8, 16, 32, 64, 128, 256, 512, or 1024 KiB. The default is 128 KiB. Most workloads should use the default record size. Database workflows can benefit from a smaller record size, while streaming workflows can benefit from a larger record size. For additional guidance on setting a custom record size, see [Tips for maximizing performance](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/performance.html#performance-tips-zfs) in the Amazon FSx for OpenZFS User Guide. |
| `DataCompressionType` | [OpenZFSDataCompressionType](shapes-1.md#openzfsdatacompressiontype) | no |  | Specifies the method used to compress the data on the volume. The compression type is `NONE` by default.<br>- `NONE` - Doesn't compress the data on the volume. `NONE` is the default.<br>- `ZSTD` - Compresses the data in the volume using the Zstandard (ZSTD) compression algorithm. Compared to LZ4, Z-Standard provides a better compression ratio to minimize on-disk storage utilization.<br>- `LZ4` - Compresses the data in the volume using the LZ4 compression algorithm. Compared to Z-Standard, LZ4 is less compute-intensive and delivers higher write throughput speeds. |
| `NfsExports` | list<[OpenZFSNfsExport](shapes-1.md#openzfsnfsexport)> | no | length 0..1 | The configuration object for mounting a file system. |
| `UserAndGroupQuotas` | list<[OpenZFSUserOrGroupQuota](shapes-2.md#openzfsuserorgroupquota)> | no | length 0..500 | An object specifying how much storage users or groups can use on the volume. |
| `CopyTagsToSnapshots` | boolean | no |  | A Boolean value indicating whether tags for the volume should be copied to snapshots of the volume. This value defaults to `false`. If it's set to `true`, all tags for the volume are copied to snapshots where the user doesn't specify tags. If this value is `true` and you specify one or more tags, only the specified tags are copied to snapshots. If you specify one or more tags when creating the snapshot, no tags are copied from the volume, regardless of this value. |
| `ReadOnly` | boolean | no |  | A Boolean value indicating whether the volume is read-only. Setting this value to `true` can be useful after you have completed changes to a volume and no longer want changes to occur. |

### OpenZFSFileSystemConfiguration

- Kind: structure
- The configuration for the Amazon FSx for OpenZFS file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomaticBackupRetentionDays` | integer | no | range 0..90 |  |
| `CopyTagsToBackups` | boolean | no |  | A Boolean value indicating whether tags on the file system should be copied to backups. If it's set to `true`, all tags on the file system are copied to all automatic backups and any user-initiated backups where the user doesn't specify any tags. If this value is `true` and you specify one or more tags, only the specified tags are copied to backups. If you specify one or more tags when creating a user-initiated backup, no tags are copied from the file system, regardless of this value. |
| `CopyTagsToVolumes` | boolean | no |  | A Boolean value indicating whether tags for the volume should be copied to snapshots. This value defaults to `false`. If it's set to `true`, all tags for the volume are copied to snapshots where the user doesn't specify tags. If this value is `true` and you specify one or more tags, only the specified tags are copied to snapshots. If you specify one or more tags when creating the snapshot, no tags are copied from the volume, regardless of this value. |
| `DailyAutomaticBackupStartTime` | string | no | length 5..5; pattern `^([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `DeploymentType` | [OpenZFSDeploymentType](shapes-1.md#openzfsdeploymenttype) | no |  | Specifies the file-system deployment type. Amazon FSx for OpenZFS supports `MULTI_AZ_1`, `SINGLE_AZ_HA_2`, `SINGLE_AZ_HA_1`, `SINGLE_AZ_2`, and `SINGLE_AZ_1`. |
| `ThroughputCapacity` | integer | no | range 8..2147483647 | The throughput of an Amazon FSx file system, measured in megabytes per second (MBps). |
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `DiskIopsConfiguration` | [DiskIopsConfiguration](shapes-1.md#diskiopsconfiguration) | no |  |  |
| `RootVolumeId` | string | no | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the root volume of the OpenZFS file system. |
| `PreferredSubnetId` | string | no | length 15..24; pattern `^(subnet-[0-9a-f]{8,})$` | Required when `DeploymentType` is set to `MULTI_AZ_1`. This specifies the subnet in which you want the preferred file server to be located. |
| `EndpointIpAddressRange` | string | no | length 9..17; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{9,17}$` | (Multi-AZ only) Specifies the IPv4 address range in which the endpoints to access your file system will be created. By default in the Amazon FSx API and Amazon FSx console, Amazon FSx selects an available /28 IP address range for you from one of the VPC's CIDR ranges. You can have overlapping endpoint IP addresses for file systems deployed in the same VPC/route tables. |
| `EndpointIpv6AddressRange` | string | no | length 4..43; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{4,43}$` | (Multi-AZ only) Specifies the IPv6 address range in which the endpoints to access your file system will be created. By default in the Amazon FSx API and Amazon FSx console, Amazon FSx selects an available /118 IP address range for you from one of the VPC's CIDR ranges. You can have overlapping endpoint IP addresses for file systems deployed in the same VPC/route tables, as long as they don't overlap with any subnet. |
| `RouteTableIds` | list<string> | no | length 0..50 | (Multi-AZ only) The VPC route tables in which your file system's endpoints are created. |
| `EndpointIpAddress` | string | no | length 1..45; pattern `^(^((([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5]))$\|^(([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,7}:\|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}\|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}\|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}\|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}\|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})\|:((:[0-9a-fA-F]{1,4}){1,7}\|:)\|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}\|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]))$)$` | The IPv4 address of the endpoint that is used to access data or to manage the file system. |
| `EndpointIpv6Address` | string | no | length 1..45; pattern `^(^((([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5]))$\|^(([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,7}:\|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}\|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}\|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}\|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}\|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})\|:((:[0-9a-fA-F]{1,4}){1,7}\|:)\|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}\|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]))$)$` | The IPv6 address of the endpoint that is used to access data or to manage the file system. |
| `ReadCacheConfiguration` | [OpenZFSReadCacheConfiguration](shapes-2.md#openzfsreadcacheconfiguration) | no |  | Required when `StorageType` is set to `INTELLIGENT_TIERING`. Specifies the optional provisioned SSD read cache. |

### OpenZFSReadCacheConfiguration

- Kind: structure
- The configuration for the optional provisioned SSD read cache on Amazon FSx for OpenZFS file systems that use the Intelligent-Tiering storage class.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizingMode` | [OpenZFSReadCacheSizingMode](shapes-2.md#openzfsreadcachesizingmode) | no |  | Specifies how the provisioned SSD read cache is sized, as follows:<br>- Set to `NO_CACHE` if you do not want to use an SSD read cache with your Intelligent-Tiering file system.<br>- Set to `USER_PROVISIONED` to specify the exact size of your SSD read cache.<br>- Set to `PROPORTIONAL_TO_THROUGHPUT_CAPACITY` to have your SSD read cache automatically sized based on your throughput capacity. |
| `SizeGiB` | integer | no | range 0..2147483647 | Required if `SizingMode` is set to `USER_PROVISIONED`. Specifies the size of the file system's SSD read cache, in gibibytes (GiB). |

### OpenZFSReadCacheSizingMode

- Kind: enum

| Value | Description |
|---|---|
| `NO_CACHE` |  |
| `USER_PROVISIONED` |  |
| `PROPORTIONAL_TO_THROUGHPUT_CAPACITY` |  |

### OpenZFSUserOrGroupQuota

- Kind: structure
- Used to configure quotas that define how much storage a user or group can use on an FSx for OpenZFS volume. For more information, see [Volume properties](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/managing-volumes.html#volume-properties) in the FSx for OpenZFS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [OpenZFSQuotaType](shapes-1.md#openzfsquotatype) | yes |  | Specifies whether the quota applies to a user or group. |
| `Id` | integer | yes | range 0..2147483647 | The ID of the user or group that the quota applies to. |
| `StorageCapacityQuotaGiB` | integer | yes | range 0..2147483647 | The user or group's storage quota, in gibibytes (GiB). |

### OpenZFSVolumeConfiguration

- Kind: structure
- The configuration of an Amazon FSx for OpenZFS volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentVolumeId` | string | no | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the parent volume. |
| `VolumePath` | string | no | length 1..2048; pattern `^[A-za-z0-9\_\.\:\-\/]*$` | The path to the volume from the root volume. For example, `fsx/parentVolume/volume1`. |
| `StorageCapacityReservationGiB` | integer | no | range 0..2147483647 | The amount of storage in gibibytes (GiB) to reserve from the parent volume. You can't reserve more storage than the parent volume has reserved. |
| `StorageCapacityQuotaGiB` | integer | no | range 0..2147483647 | The maximum amount of storage in gibibytes (GiB) that the volume can use from its parent. You can specify a quota larger than the storage on the parent volume. |
| `RecordSizeKiB` | integer | no | range 4..4096 | The record size of an OpenZFS volume, in kibibytes (KiB). Valid values are 4, 8, 16, 32, 64, 128, 256, 512, or 1024 KiB. The default is 128 KiB. Most workloads should use the default record size. For guidance on when to set a custom record size, see the Amazon FSx for OpenZFS User Guide. |
| `DataCompressionType` | [OpenZFSDataCompressionType](shapes-1.md#openzfsdatacompressiontype) | no |  | Specifies the method used to compress the data on the volume. The compression type is `NONE` by default.<br>- `NONE` - Doesn't compress the data on the volume. `NONE` is the default.<br>- `ZSTD` - Compresses the data in the volume using the Zstandard (ZSTD) compression algorithm. Compared to LZ4, Z-Standard provides a better compression ratio to minimize on-disk storage utilization.<br>- `LZ4` - Compresses the data in the volume using the LZ4 compression algorithm. Compared to Z-Standard, LZ4 is less compute-intensive and delivers higher write throughput speeds. |
| `CopyTagsToSnapshots` | boolean | no |  | A Boolean value indicating whether tags for the volume should be copied to snapshots. This value defaults to `false`. If it's set to `true`, all tags for the volume are copied to snapshots where the user doesn't specify tags. If this value is `true` and you specify one or more tags, only the specified tags are copied to snapshots. If you specify one or more tags when creating the snapshot, no tags are copied from the volume, regardless of this value. |
| `OriginSnapshot` | [OpenZFSOriginSnapshotConfiguration](shapes-1.md#openzfsoriginsnapshotconfiguration) | no |  | The configuration object that specifies the snapshot to use as the origin of the data for the volume. |
| `ReadOnly` | boolean | no |  | A Boolean value indicating whether the volume is read-only. |
| `NfsExports` | list<[OpenZFSNfsExport](shapes-1.md#openzfsnfsexport)> | no | length 0..1 | The configuration object for mounting a Network File System (NFS) file system. |
| `UserAndGroupQuotas` | list<[OpenZFSUserOrGroupQuota](shapes-2.md#openzfsuserorgroupquota)> | no | length 0..500 | An object specifying how much storage users or groups can use on the volume. |
| `RestoreToSnapshot` | string | no | length 11..28; pattern `^((fs)?volsnap-[0-9a-f]{8,})$` | Specifies the ID of the snapshot to which the volume was restored. |
| `DeleteIntermediateSnaphots` | boolean | no |  | A Boolean value indicating whether snapshots between the current state and the specified snapshot should be deleted when a volume is restored from snapshot. |
| `DeleteClonedVolumes` | boolean | no |  | A Boolean value indicating whether dependent clone volumes created from intermediate snapshots should be deleted when a volume is restored from snapshot. |
| `DeleteIntermediateData` | boolean | no |  | A Boolean value indicating whether snapshot data that differs between the current state and the specified snapshot should be overwritten when a volume is restored from a snapshot. |
| `SourceSnapshotARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `DestinationSnapshot` | string | no | length 11..28; pattern `^((fs)?volsnap-[0-9a-f]{8,})$` | The ID of the snapshot that's being copied or was most recently copied to the destination volume. |
| `CopyStrategy` | [OpenZFSCopyStrategy](shapes-1.md#openzfscopystrategy) | no |  | Specifies the strategy used when copying data from the snapshot to the new volume.<br>- `CLONE` - The new volume references the data in the origin snapshot. Cloning a snapshot is faster than copying data from the snapshot to a new volume and doesn't consume disk throughput. However, the origin snapshot can't be deleted if there is a volume using its copied data.<br>- `FULL_COPY` - Copies all data from the snapshot to the new volume.<br>Specify this option to create the volume from a snapshot on another FSx for OpenZFS file system.<br>Note:<br>The `INCREMENTAL_COPY` option is only for updating an existing volume by using a snapshot from another FSx for OpenZFS file system. For more information, see [CopySnapshotAndUpdateVolume](https://docs.aws.amazon.com/fsx/latest/APIReference/API_CopySnapshotAndUpdateVolume.html). |

### PrivilegedDelete

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `ENABLED` |  |
| `PERMANENTLY_DISABLED` |  |

### ReleaseConfiguration

- Kind: structure
- The configuration that specifies a minimum amount of time since last access for an exported file to be eligible for release from an Amazon FSx for Lustre file system. Only files that were last accessed before this point-in-time can be released. For example, if you specify a last accessed time criteria of 9 days, only files that were last accessed 9.00001 or more days ago can be released.<br>Only file data that has been exported to S3 can be released. Files that have not yet been exported to S3, such as new or changed files that have not been exported, are not eligible for release. When files are released, their metadata stays on the file system, so they can still be accessed later. Users and applications can access a released file by reading the file again, which restores data from Amazon S3 to the FSx for Lustre file system.<br>Note:<br>If a file meets the last accessed time criteria, its file or directory path must also be specified with the `Paths` parameter of the operation in order for the file to be released.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationSinceLastAccess` | [DurationSinceLastAccess](shapes-2.md#durationsincelastaccess) | no |  | Defines the point-in-time since an exported file was last accessed, in order for that file to be eligible for release. Only files that were last accessed before this point-in-time are eligible to be released from the file system. |

### ReportFormat

- Kind: enum

| Value | Description |
|---|---|
| `REPORT_CSV_20191124` |  |

### ReportScope

- Kind: enum

| Value | Description |
|---|---|
| `FAILED_FILES_ONLY` |  |

### ResourceDoesNotSupportTagging

- Kind: structure (error, client)
- The resource specified does not support tagging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` | The Amazon Resource Name (ARN) of the resource that doesn't support tagging. |
| `Message` | string | no | length 1..256 |  |

### ResourceNotFound

- Kind: structure (error, client)
- The resource specified by the Amazon Resource Name (ARN) can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` | The resource ARN of the resource that can't be found. |
| `Message` | string | no | length 1..256 |  |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `FILE_SYSTEM` |  |
| `VOLUME` |  |

### RestoreOpenZFSVolumeOption

- Kind: enum

| Value | Description |
|---|---|
| `DELETE_INTERMEDIATE_SNAPSHOTS` |  |
| `DELETE_CLONED_VOLUMES` |  |

### RetentionPeriod

- Kind: structure
- Specifies the retention period of an FSx for ONTAP SnapLock volume. After it is set, it can't be changed. Files can't be deleted or modified during the retention period.<br>For more information, see [Working with the retention period in SnapLock](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snaplock-retention.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RetentionPeriodType](shapes-2.md#retentionperiodtype) | yes |  | Defines the type of time for the retention period of an FSx for ONTAP SnapLock volume. Set it to one of the valid types. If you set it to `INFINITE`, the files are retained forever. If you set it to `UNSPECIFIED`, the files are retained until you set an explicit retention period. |
| `Value` | integer | no | range 0..65535 | Defines the amount of time for the retention period of an FSx for ONTAP SnapLock volume. You can't set a value for `INFINITE` or `UNSPECIFIED`. For all other options, the following ranges are valid:<br>- `Seconds`: 0 - 65,535<br>- `Minutes`: 0 - 65,535<br>- `Hours`: 0 - 24<br>- `Days`: 0 - 365<br>- `Months`: 0 - 12<br>- `Years`: 0 - 100 |

### RetentionPeriodType

- Kind: enum

| Value | Description |
|---|---|
| `SECONDS` |  |
| `MINUTES` |  |
| `HOURS` |  |
| `DAYS` |  |
| `MONTHS` |  |
| `YEARS` |  |
| `INFINITE` |  |
| `UNSPECIFIED` |  |

### S3AccessPoint

- Kind: structure
- Describes the S3 access point configuration of the S3 access point attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 8..1024; pattern `^arn:[^:]{1,63}:[^:]{0,63}:[^:]{0,63}:(?:\|\d{12}):[^/].{0,1023}$` | he S3 access point's ARN. |
| `Alias` | string | no | length 1..63; pattern `^[0-9a-z\\-]{1,63}$` | The S3 access point's alias. |
| `VpcConfiguration` | [S3AccessPointVpcConfiguration](shapes-2.md#s3accesspointvpcconfiguration) | no |  | The S3 access point's virtual private cloud (VPC) configuration. |

### S3AccessPointAttachment

- Kind: structure
- An S3 access point attached to an Amazon FSx volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Lifecycle` | [S3AccessPointAttachmentLifecycle](shapes-2.md#s3accesspointattachmentlifecycle) | no |  | The lifecycle status of the S3 access point attachment. The lifecycle can have the following values:<br>- AVAILABLE - the S3 access point attachment is available for use<br>- CREATING - Amazon FSx is creating the S3 access point and attachment<br>- DELETING - Amazon FSx is deleting the S3 access point and attachment<br>- FAILED - The S3 access point attachment is in a failed state. Delete and detach the S3 access point attachment, and create a new one.<br>- MISCONFIGURED - The S3 access point attachment has a configuration issue that prevents it from serving requests. Amazon FSx periodically checks for this condition and automatically returns the access point to AVAILABLE when the issue is resolved.<br>- UPDATING - Amazon FSx is updating the S3 access point attachment |
| `LifecycleTransitionReason` | [LifecycleTransitionReason](shapes-1.md#lifecycletransitionreason) | no |  |  |
| `CreationTime` | timestamp | no |  |  |
| `Name` | string | no | length 3..50; pattern `^(?=[a-z0-9])[a-z0-9-]{1,48}[a-z0-9]$` | The name of the S3 access point attachment; also used for the name of the S3 access point. |
| `Type` | [S3AccessPointAttachmentType](shapes-2.md#s3accesspointattachmenttype) | no |  | The type of Amazon FSx volume that the S3 access point is attached to. |
| `OpenZFSConfiguration` | [S3AccessPointOpenZFSConfiguration](shapes-2.md#s3accesspointopenzfsconfiguration) | no |  | The OpenZFSConfiguration of the S3 access point attachment. |
| `OntapConfiguration` | [S3AccessPointOntapConfiguration](shapes-2.md#s3accesspointontapconfiguration) | no |  | The ONTAP configuration of the S3 access point attachment. |
| `S3AccessPoint` | [S3AccessPoint](shapes-2.md#s3accesspoint) | no |  | The S3 access point configuration of the S3 access point attachment. |

### S3AccessPointAttachmentLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `CREATING` |  |
| `DELETING` |  |
| `UPDATING` |  |
| `FAILED` |  |
| `MISCONFIGURED` |  |

### S3AccessPointAttachmentNotFound

- Kind: structure (error, client)
- The access point specified was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### S3AccessPointAttachmentType

- Kind: enum

| Value | Description |
|---|---|
| `OPENZFS` |  |
| `ONTAP` |  |

### S3AccessPointAttachmentsFilter

- Kind: structure
- A set of Name and Values pairs used to view a select set of S3 access point attachments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [S3AccessPointAttachmentsFilterName](shapes-2.md#s3accesspointattachmentsfiltername) | no |  | The name of the filter. |
| `Values` | list<string> | no | length 0..20 | The values of the filter. |

### S3AccessPointAttachmentsFilterName

- Kind: enum

| Value | Description |
|---|---|
| `file-system-id` |  |
| `volume-id` |  |
| `type` |  |

### S3AccessPointOntapConfiguration

- Kind: structure
- Describes the FSx for ONTAP attachment configuration of an S3 access point attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeId` | string | no | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the FSx for ONTAP volume that the S3 access point is attached to. |
| `FileSystemIdentity` | [OntapFileSystemIdentity](shapes-1.md#ontapfilesystemidentity) | no |  | The file system identity used to authorize file access requests made using the S3 access point. |

### S3AccessPointOpenZFSConfiguration

- Kind: structure
- Describes the FSx for OpenZFS attachment configuration of an S3 access point attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeId` | string | no | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the FSx for OpenZFS volume that the S3 access point is attached to. |
| `FileSystemIdentity` | [OpenZFSFileSystemIdentity](shapes-1.md#openzfsfilesystemidentity) | no |  | The file system identity used to authorize file access requests made using the S3 access point. |

### S3AccessPointVpcConfiguration

- Kind: structure
- If included, Amazon S3 restricts access to this access point to requests from the specified virtual private cloud (VPC).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | no | length 12..21; pattern `^(vpc-[0-9a-f]{8,})$` | Specifies the virtual private cloud (VPC) for the S3 access point VPC configuration, if one exists. |

### S3DataRepositoryConfiguration

- Kind: structure
- The configuration for an Amazon S3 data repository linked to an Amazon FSx for Lustre file system with a data repository association. The configuration consists of an `AutoImportPolicy` that defines which file events on the data repository are automatically imported to the file system and an `AutoExportPolicy` that defines which file events on the file system are automatically exported to the data repository. File events are when files or directories are added, changed, or deleted on the file system or the data repository.<br>Note:<br>Data repository associations on Amazon File Cache don't use `S3DataRepositoryConfiguration` because they don't support automatic import or automatic export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoImportPolicy` | [AutoImportPolicy](shapes-1.md#autoimportpolicy) | no |  | Specifies the type of updated objects (new, changed, deleted) that will be automatically imported from the linked S3 bucket to your file system. |
| `AutoExportPolicy` | [AutoExportPolicy](shapes-1.md#autoexportpolicy) | no |  | Specifies the type of updated objects (new, changed, deleted) that will be automatically exported from your file system to the linked S3 bucket. |

### SecurityStyle

- Kind: enum

| Value | Description |
|---|---|
| `UNIX` |  |
| `NTFS` |  |
| `MIXED` |  |

### SelfManagedActiveDirectoryAttributes

- Kind: structure
- The configuration of the self-managed Microsoft Active Directory (AD) directory to which the Windows File Server or ONTAP storage virtual machine (SVM) instance is joined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no | length 1..255; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,255}$` | The fully qualified domain name of the self-managed AD directory. |
| `OrganizationalUnitDistinguishedName` | string | no | length 1..2000; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,2000}$` | The fully qualified distinguished name of the organizational unit within the self-managed AD directory to which the Windows File Server or ONTAP storage virtual machine (SVM) instance is joined. |
| `FileSystemAdministratorsGroup` | string | no | length 1..256; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,256}$` | The name of the domain group whose members have administrative privileges for the FSx file system. |
| `UserName` | string | no | length 1..256; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,256}$` | The user name for the service account on your self-managed AD domain that FSx uses to join to your AD domain. |
| `DnsIps` | list<string> | no | length 1..3 | A list of IP addresses of DNS servers or domain controllers in the self-managed AD directory. FSx for ONTAP SVMs support up to three IP addresses, FSx for Windows supports up to two. |
| `DomainJoinServiceAccountSecret` | string | no | length 64..1024; pattern `^arn:[^:]{1,63}:secretsmanager:[a-z0-9-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]+-[a-zA-Z0-9]{6}$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret containing the service account credentials used to join the file system to your self-managed Active Directory domain. |

### SelfManagedActiveDirectoryConfiguration

- Kind: structure
- The configuration that Amazon FSx uses to join a FSx for Windows File Server file system or an FSx for ONTAP storage virtual machine (SVM) to a self-managed (including on-premises) Microsoft Active Directory (AD) directory. For more information, see [Using Amazon FSx for Windows with your self-managed Microsoft Active Directory](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/self-managed-AD.html) or [Managing FSx for ONTAP SVMs](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/managing-svms.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 1..255; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,255}$` | The fully qualified domain name of the self-managed AD directory, such as `corp.example.com`. |
| `OrganizationalUnitDistinguishedName` | string | no | length 1..2000; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,2000}$` | (Optional) The fully qualified distinguished name of the organizational unit within your self-managed AD directory. Amazon FSx only accepts OU as the direct parent of the file system. An example is `OU=FSx,DC=yourdomain,DC=corp,DC=com`. To learn more, see [RFC 2253](https://tools.ietf.org/html/rfc2253). If none is provided, the FSx file system is created in the default location of your self-managed AD directory.<br>Important:<br>Only Organizational Unit (OU) objects can be the direct parent of the file system that you're creating. |
| `FileSystemAdministratorsGroup` | string | no | length 1..256; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,256}$` | (Optional) The name of the domain group whose members are granted administrative privileges for the file system. Administrative privileges include taking ownership of files and folders, setting audit controls (audit ACLs) on files and folders, and administering the file system remotely by using the FSx Remote PowerShell. The group that you specify must already exist in your domain. If you don't provide one, your AD domain's Domain Admins group is used. |
| `UserName` | string | no | length 1..256; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,256}$` | The user name for the service account on your self-managed AD domain that Amazon FSx will use to join to your AD domain. This account must have the permission to join computers to the domain in the organizational unit provided in `OrganizationalUnitDistinguishedName`, or in the default location of your AD domain. |
| `Password` | string | no | length 1..256; pattern `^.{1,256}$`; sensitive | The password for the service account on your self-managed AD domain that Amazon FSx will use to join to your AD domain. |
| `DnsIps` | list<string> | yes | length 1..3 | A list of IP addresses of DNS servers or domain controllers in the self-managed AD directory. FSx for ONTAP SVMs support up to three IP addresses, FSx for Windows supports up to two. |
| `DomainJoinServiceAccountSecret` | string | no | length 64..1024; pattern `^arn:[^:]{1,63}:secretsmanager:[a-z0-9-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]+-[a-zA-Z0-9]{6}$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret containing the self-managed Active Directory domain join service account credentials. When provided, Amazon FSx uses the credentials stored in this secret to join the file system to your self-managed Active Directory domain.<br>The secret must contain two key-value pairs:<br>- `CUSTOMER_MANAGED_ACTIVE_DIRECTORY_USERNAME` - The username for the service account<br>- `CUSTOMER_MANAGED_ACTIVE_DIRECTORY_PASSWORD` - The password for the service account<br>For more information, see [Using Amazon FSx for Windows with your self-managed Microsoft Active Directory](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/self-manage-prereqs.html) or [Using Amazon FSx for ONTAP with your self-managed Microsoft Active Directory](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/self-manage-prereqs.html). |

### SelfManagedActiveDirectoryConfigurationUpdates

- Kind: structure
- Specifies changes you are making to the self-managed Microsoft Active Directory configuration to which an FSx for Windows File Server file system or an FSx for ONTAP SVM is joined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..256; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,256}$` | Specifies the updated user name for the service account on your self-managed Active Directory domain. Amazon FSx uses this account to join to your self-managed Active Directory domain.<br>This account must have the permissions required to join computers to the domain in the organizational unit provided in `OrganizationalUnitDistinguishedName`. |
| `Password` | string | no | length 1..256; pattern `^.{1,256}$`; sensitive | Specifies the updated password for the service account on your self-managed Active Directory domain. Amazon FSx uses this account to join to your self-managed Active Directory domain. |
| `DnsIps` | list<string> | no | length 1..3 | A list of IP addresses of DNS servers or domain controllers in the self-managed AD directory. FSx for ONTAP SVMs support up to three IP addresses, FSx for Windows supports up to two. |
| `DomainName` | string | no | length 1..255; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,255}$` | Specifies an updated fully qualified domain name of your self-managed Active Directory configuration. |
| `OrganizationalUnitDistinguishedName` | string | no | length 1..2000; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,2000}$` | Specifies an updated fully qualified distinguished name of the organization unit within your self-managed Active Directory. |
| `FileSystemAdministratorsGroup` | string | no | length 1..256; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,256}$` | For FSx for ONTAP file systems only - Specifies the updated name of the self-managed Active Directory domain group whose members are granted administrative privileges for the Amazon FSx resource. |
| `DomainJoinServiceAccountSecret` | string | no | length 64..1024; pattern `^arn:[^:]{1,63}:secretsmanager:[a-z0-9-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]+-[a-zA-Z0-9]{6}$` | Specifies the updated Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret containing the self-managed Active Directory domain join service account credentials. Amazon FSx uses this account to join to your self-managed Active Directory domain. |

### ServiceLimit

- Kind: enum
- The types of limits on your service utilization. Limits include file system count, total throughput capacity, total storage, and total user-initiated backups. These limits apply for a specific account in a specific Amazon Web Services Region. You can increase some of them by contacting Amazon Web Services Support.

| Value | Description |
|---|---|
| `FILE_SYSTEM_COUNT` |  |
| `TOTAL_THROUGHPUT_CAPACITY` |  |
| `TOTAL_STORAGE` |  |
| `TOTAL_USER_INITIATED_BACKUPS` |  |
| `TOTAL_USER_TAGS` |  |
| `TOTAL_IN_PROGRESS_COPY_BACKUPS` |  |
| `STORAGE_VIRTUAL_MACHINES_PER_FILE_SYSTEM` |  |
| `VOLUMES_PER_FILE_SYSTEM` |  |
| `TOTAL_SSD_IOPS` |  |
| `FILE_CACHE_COUNT` |  |

### ServiceLimitExceeded

- Kind: structure (error, client)
- An error indicating that a particular service limit was exceeded. You can increase some service limits by contacting Amazon Web Services Support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Limit` | [ServiceLimit](shapes-2.md#servicelimit) | yes |  | Enumeration of the service limit that was exceeded. |
| `Message` | string | no | length 1..256 |  |

### SnaplockConfiguration

- Kind: structure
- Specifies the SnapLock configuration for an FSx for ONTAP SnapLock volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuditLogVolume` | boolean | no |  | Enables or disables the audit log volume for an FSx for ONTAP SnapLock volume. The default value is `false`. If you set `AuditLogVolume` to `true`, the SnapLock volume is created as an audit log volume. The minimum retention period for an audit log volume is six months.<br>For more information, see [SnapLock audit log volumes](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/how-snaplock-works.html#snaplock-audit-log-volume). |
| `AutocommitPeriod` | [AutocommitPeriod](shapes-1.md#autocommitperiod) | no |  | The configuration object for setting the autocommit period of files in an FSx for ONTAP SnapLock volume. |
| `PrivilegedDelete` | [PrivilegedDelete](shapes-2.md#privilegeddelete) | no |  | Enables, disables, or permanently disables privileged delete on an FSx for ONTAP SnapLock Enterprise volume. Enabling privileged delete allows SnapLock administrators to delete write once, read many (WORM) files even if they have active retention periods. `PERMANENTLY_DISABLED` is a terminal state. If privileged delete is permanently disabled on a SnapLock volume, you can't re-enable it. The default value is `DISABLED`.<br>For more information, see [Privileged delete](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snaplock-enterprise.html#privileged-delete). |
| `RetentionPeriod` | [SnaplockRetentionPeriod](shapes-2.md#snaplockretentionperiod) | no |  | Specifies the retention period of an FSx for ONTAP SnapLock volume. |
| `SnaplockType` | [SnaplockType](shapes-2.md#snaplocktype) | no |  | Specifies the retention mode of an FSx for ONTAP SnapLock volume. After it is set, it can't be changed. You can choose one of the following retention modes:<br>- `COMPLIANCE`: Files transitioned to write once, read many (WORM) on a Compliance volume can't be deleted until their retention periods expire. This retention mode is used to address government or industry-specific mandates or to protect against ransomware attacks. For more information, see [SnapLock Compliance](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snaplock-compliance.html).<br>- `ENTERPRISE`: Files transitioned to WORM on an Enterprise volume can be deleted by authorized users before their retention periods expire using privileged delete. This retention mode is used to advance an organization's data integrity and internal compliance or to test retention settings before using SnapLock Compliance. For more information, see [SnapLock Enterprise](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snaplock-enterprise.html). |
| `VolumeAppendModeEnabled` | boolean | no |  | Enables or disables volume-append mode on an FSx for ONTAP SnapLock volume. Volume-append mode allows you to create WORM-appendable files and write data to them incrementally. The default value is `false`.<br>For more information, see [Volume-append mode](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/worm-state.html#worm-state-append). |

### SnaplockRetentionPeriod

- Kind: structure
- The configuration to set the retention period of an FSx for ONTAP SnapLock volume. The retention period includes default, maximum, and minimum settings. For more information, see [Working with the retention period in SnapLock](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/snaplock-retention.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultRetention` | [RetentionPeriod](shapes-2.md#retentionperiod) | yes |  | The retention period assigned to a write once, read many (WORM) file by default if an explicit retention period is not set for an FSx for ONTAP SnapLock volume. The default retention period must be greater than or equal to the minimum retention period and less than or equal to the maximum retention period. |
| `MinimumRetention` | [RetentionPeriod](shapes-2.md#retentionperiod) | yes |  | The shortest retention period that can be assigned to a WORM file on an FSx for ONTAP SnapLock volume. |
| `MaximumRetention` | [RetentionPeriod](shapes-2.md#retentionperiod) | yes |  | The longest retention period that can be assigned to a WORM file on an FSx for ONTAP SnapLock volume. |

### SnaplockType

- Kind: enum

| Value | Description |
|---|---|
| `COMPLIANCE` |  |
| `ENTERPRISE` |  |

### SnapmirrorDestination

- Kind: structure
- Describes the destination endpoint of an Amazon FSx for NetApp ONTAP SnapMirror relationship. The destination volume is always an Amazon FSx for NetApp ONTAP volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | length 1..512; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,512}$` | The path of the destination volume, in the format `svm_name:volume_name`. |
| `VolumeId` | string | no | length 23..23; pattern `^(fsvol-[0-9a-f]{17,})$` | The ID of the destination volume. |

### SnapmirrorExportedSnapshot

- Kind: structure
- Describes the latest snapshot that SnapMirror transferred to the destination volume of an Amazon FSx for NetApp ONTAP SnapMirror relationship.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | no | length 11..28; pattern `^((fs)?volsnap-[0-9a-f]{8,})$` | The ID of the snapshot, if Amazon FSx manages the snapshot. |
| `SnapshotName` | string | no | length 0..255 | The name of the snapshot in ONTAP. |

### SnapmirrorPolicy

- Kind: structure
- Describes an Amazon FSx for NetApp ONTAP SnapMirror policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `SnapmirrorPolicyId` | string | no | pattern `^(snapmirrorpol-[0-9a-f]{17})$` | The system-generated, unique ID of the SnapMirror policy. |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The globally unique ID of the file system, assigned by Amazon FSx. |
| `StorageVirtualMachineId` | string | no | length 21..21; pattern `^(svm-[0-9a-f]{17,})$` | The ID of the SnapMirror policy's storage virtual machine, if you created the SnapMirror policy on a storage virtual machine. |
| `Name` | string | no | length 1..256 | The name of the SnapMirror policy. |
| `SnapshotCopyMode` | [SnapmirrorPolicySnapshotCopyMode](shapes-2.md#snapmirrorpolicysnapshotcopymode) | no |  | The snapshot copy mode of the SnapMirror policy, which determines which snapshots SnapMirror transfers to the destination volume. |
| `RetentionRules` | list<[SnapmirrorPolicyRetentionRule](shapes-2.md#snapmirrorpolicyretentionrule)> | no | length 0..10 | The rules that determine which snapshots SnapMirror retains on the destination volume. |
| `TransferSchedule` | string | no | length 0..256; pattern `^[a-zA-Z0-9_:.-]{0,256}$` | The name of the ONTAP schedule that determines when SnapMirror transfers data. |
| `NetworkCompressionEnabled` | boolean | no |  | Specifies whether SnapMirror compresses data when it transfers the data over the network. This value defaults to `false`. |
| `ThrottleInKbps` | long | no | range 0.. | The maximum bandwidth, in kilobytes per second (KBps), that SnapMirror uses to transfer data. A value of `0` means that the bandwidth is unlimited. |
| `Scope` | [SnapmirrorPolicyScope](shapes-2.md#snapmirrorpolicyscope) | no |  | The scope of the SnapMirror policy can be one of the following:<br>- `FILESYSTEM` – The SnapMirror policy was created on the file system.<br>- `SVM` – The SnapMirror policy was created on an SVM. |
| `Lifecycle` | [SnapmirrorPolicyLifecycle](shapes-2.md#snapmirrorpolicylifecycle) | no |  | The lifecycle status of the SnapMirror policy can be one of the following:<br>- `CREATED` – The SnapMirror policy is fully available for use.<br>- `CREATING` – Amazon FSx is creating the SnapMirror policy.<br>- `DELETING` – Amazon FSx is deleting the SnapMirror policy.<br>- `FAILED` – Amazon FSx was unable to create the SnapMirror policy. |
| `UUID` | string | no | length 0..36; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,36}$` | The SnapMirror policy's universally unique identifier (UUID). |
| `LifecycleTransitionReason` | [LifecycleTransitionReason](shapes-1.md#lifecycletransitionreason) | no |  | The reason why the SnapMirror policy lifecycle status changed. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |

### SnapmirrorPolicyFilter

- Kind: structure
- A filter used to restrict the results of describe calls for Amazon FSx for NetApp ONTAP SnapMirror policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [SnapmirrorPolicyFilterName](shapes-2.md#snapmirrorpolicyfiltername) | no |  | The name for this filter. |
| `Values` | list<string> | no | length 0..20 | The values of the filter. These are all the values for any of the applied filters. |

### SnapmirrorPolicyFilterName

- Kind: enum

| Value | Description |
|---|---|
| `file-system-id` |  |
| `storage-virtual-machine-id` |  |

### SnapmirrorPolicyLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `DELETING` |  |
| `FAILED` |  |

### SnapmirrorPolicyNotFound

- Kind: structure (error, client)
- No Amazon FSx SnapMirror policies were found based on the supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### SnapmirrorPolicyRetentionRule

- Kind: structure
- Specifies a snapshot retention rule for an Amazon FSx for NetApp ONTAP SnapMirror policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Label` | string | yes | length 0..31 | The SnapMirror label of the snapshots that the rule applies to. |
| `Count` | integer | yes | range 1..1019 | The number of snapshots with the label to retain on the destination volume. |
| `CreationSchedule` | string | no | length 1..256; pattern `^[a-zA-Z0-9_:.-]{1,256}$` | The name of the ONTAP schedule on which SnapMirror creates snapshots with the label directly on the destination volume. |

### SnapmirrorPolicyScope

- Kind: enum

| Value | Description |
|---|---|
| `FILESYSTEM` |  |
| `SVM` |  |

### SnapmirrorPolicySnapshotCopyMode

- Kind: enum

| Value | Description |
|---|---|
| `COPY_ALL_SOURCE_SNAPSHOTS` |  |
| `COPY_LATEST_SOURCE_SNAPSHOT` |  |
| `NO_CREATE_SNAPSHOT_ON_SOURCE` |  |

### SnapmirrorRelationship

- Kind: structure
- Describes an Amazon FSx for NetApp ONTAP SnapMirror relationship.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `SnapmirrorRelationshipId` | string | no | pattern `^(snapmirror-[0-9a-f]{17})$` | The system-generated, unique ID of the SnapMirror relationship. |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The globally unique ID of the file system that the destination volume is on, assigned by Amazon FSx. |
| `Lifecycle` | [SnapmirrorRelationshipLifecycle](shapes-2.md#snapmirrorrelationshiplifecycle) | no |  | The lifecycle status of the SnapMirror relationship can be one of the following:<br>- `CREATED` – The SnapMirror relationship is fully available for use.<br>- `CREATING` – Amazon FSx is creating the SnapMirror relationship.<br>- `DELETING` – Amazon FSx is deleting the SnapMirror relationship.<br>- `FAILED` – Amazon FSx was unable to create the SnapMirror relationship. |
| `LifecycleTransitionReason` | [LifecycleTransitionReason](shapes-1.md#lifecycletransitionreason) | no |  | The reason why the SnapMirror relationship lifecycle status changed. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `Source` | [SnapmirrorSource](shapes-2.md#snapmirrorsource) | no |  | The source endpoint of the SnapMirror relationship. |
| `Destination` | [SnapmirrorDestination](shapes-2.md#snapmirrordestination) | no |  | The destination endpoint of the SnapMirror relationship. |
| `SnapmirrorPolicy` | [SnapmirrorRelationshipPolicy](shapes-2.md#snapmirrorrelationshippolicy) | no |  | The SnapMirror policy that the SnapMirror relationship uses. |
| `TransferSchedule` | string | no | length 0..256; pattern `^[a-zA-Z0-9_:.-]{0,256}$` | The name of the ONTAP schedule that determines when SnapMirror transfers data for the relationship. This schedule overrides the transfer schedule of the SnapMirror policy. |
| `ThrottleInKbps` | long | no | range 0.. | The maximum bandwidth, in kilobytes per second (KBps), that SnapMirror uses to transfer data for the relationship. A value of `0` means that the bandwidth is unlimited. This value overrides the throttle of the SnapMirror policy. |
| `State` | [SnapmirrorRelationshipState](shapes-2.md#snapmirrorrelationshipstate) | no |  | The state of the SnapMirror relationship in ONTAP can be one of the following:<br>- `UNINITIALIZED` – SnapMirror hasn't transferred the baseline copy of the source volume to the destination volume.<br>- `TRANSFERRING` – SnapMirror is transferring data to the destination volume.<br>- `SNAPMIRRORED` – SnapMirror transferred the baseline copy, and the destination volume receives updates from the source volume.<br>- `PAUSED` – SnapMirror transfers for the relationship are paused.<br>- `BROKEN_OFF` – The relationship is broken off, and the destination volume is writable. SnapMirror doesn't transfer data to the destination volume. |
| `Healthy` | boolean | no |  | Indicates whether ONTAP reports the SnapMirror relationship as healthy. |
| `UnhealthyReason` | string | no | length 0..1024 | The reason that ONTAP reports for why the SnapMirror relationship is unhealthy, if `Healthy` is `false`. |
| `LagTimeInMinutes` | long | no | range 0.. | The time, in minutes, since ONTAP created the latest snapshot that SnapMirror transferred to the destination volume. |
| `ExportedSnapshot` | [SnapmirrorExportedSnapshot](shapes-2.md#snapmirrorexportedsnapshot) | no |  | The latest snapshot that SnapMirror transferred to the destination volume. |
| `TransferState` | [SnapmirrorTransferState](shapes-2.md#snapmirrortransferstate) | no |  | The latest SnapMirror transfer for the relationship. If a transfer is in progress, this is the in-progress transfer. Otherwise, it's the most recently completed transfer. |
| `UUID` | string | no | length 0..36; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,36}$` | The SnapMirror relationship's universally unique identifier (UUID). |

### SnapmirrorRelationshipFilter

- Kind: structure
- A filter used to restrict the results of describe calls for Amazon FSx for NetApp ONTAP SnapMirror relationships.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [SnapmirrorRelationshipFilterName](shapes-2.md#snapmirrorrelationshipfiltername) | no |  | The name for this filter. |
| `Values` | list<string> | no | length 0..20 | The values of the filter. These are all the values for any of the applied filters. |

### SnapmirrorRelationshipFilterName

- Kind: enum

| Value | Description |
|---|---|
| `file-system-id` |  |
| `destination-volume-id` |  |

### SnapmirrorRelationshipLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `DELETING` |  |
| `FAILED` |  |

### SnapmirrorRelationshipNotFound

- Kind: structure (error, client)
- No Amazon FSx SnapMirror relationships were found based on the supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### SnapmirrorRelationshipPolicy

- Kind: structure
- Describes the SnapMirror policy that an Amazon FSx for NetApp ONTAP SnapMirror relationship uses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | no | pattern `^(snapmirrorpol-[0-9a-f]{17})$` | The ID of the SnapMirror policy. |
| `PolicyName` | string | no | length 1..256 | The name of the SnapMirror policy in ONTAP. |

### SnapmirrorRelationshipState

- Kind: enum

| Value | Description |
|---|---|
| `UNINITIALIZED` |  |
| `TRANSFERRING` |  |
| `SNAPMIRRORED` |  |
| `PAUSED` |  |
| `BROKEN_OFF` |  |

### SnapmirrorSource

- Kind: structure
- Describes the source endpoint of an Amazon FSx for NetApp ONTAP SnapMirror relationship. The source volume can be on an Amazon FSx for NetApp ONTAP file system or on another ONTAP cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | length 1..512; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,512}$` | The path of the source volume, in the format `svm_name:volume_name`. |

### SnapmirrorTransferState

- Kind: structure
- Describes the latest transfer of an Amazon FSx for NetApp ONTAP SnapMirror relationship.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | string | no | length 0..64 | The state of the transfer that ONTAP reports. |
| `Type` | string | no | length 0..64 | The type of the transfer that ONTAP reports. |
| `BytesTransferred` | long | no | range 0.. | The number of bytes that the transfer transferred. |
| `Duration` | string | no | length 0..64 | The duration of the transfer, in ISO 8601 duration format. |
| `EndTime` | timestamp | no |  | The time that the transfer ended. |

### SnapshotFilter

- Kind: structure
- A filter used to restrict the results of `DescribeSnapshots` calls. You can use multiple filters to return results that meet all applied filter requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [SnapshotFilterName](shapes-2.md#snapshotfiltername) | no |  | The name of the filter to use. You can filter by the `file-system-id` or by `volume-id`. |
| `Values` | list<string> | no | length 0..20 | The `file-system-id` or `volume-id` that you are filtering for. |

### SnapshotFilterName

- Kind: enum

| Value | Description |
|---|---|
| `file-system-id` |  |
| `volume-id` |  |

### SnapshotLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `CREATING` |  |
| `DELETING` |  |
| `AVAILABLE` |  |
| `FAILED` |  |

### SnapshotNotFound

- Kind: structure (error, client)
- No Amazon FSx snapshots were found based on the supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### SnapshotPolicy

- Kind: structure
- Describes an Amazon FSx for NetApp ONTAP snapshot policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `SnapshotPolicyId` | string | no | length 29..29; pattern `^snapshotpol-[0-9a-f]{17}$` | The system-generated, unique ID of the snapshot policy. |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The globally unique ID of the file system, assigned by Amazon FSx. |
| `StorageVirtualMachineId` | string | no | length 21..21; pattern `^(svm-[0-9a-f]{17,})$` | The ID of the snapshot policy's storage virtual machine, if you created the snapshot policy on a storage virtual machine. |
| `Name` | string | no | length 1..255 | The name of the snapshot policy. |
| `Enabled` | boolean | no |  | Specifies whether the snapshot policy is enabled. This value defaults to `true`. |
| `Schedules` | list<[SnapshotPolicySchedule](shapes-2.md#snapshotpolicyschedule)> | no | length 1..5 | The schedules on which ONTAP creates snapshots for the snapshot policy. |
| `Scope` | [SnapshotPolicyScope](shapes-2.md#snapshotpolicyscope) | no |  | The scope of the snapshot policy can be one of the following:<br>- `FILESYSTEM` – The snapshot policy was created on the file system.<br>- `SVM` – The snapshot policy was created on an SVM. |
| `Lifecycle` | [SnapshotPolicyLifecycle](shapes-2.md#snapshotpolicylifecycle) | no |  | The lifecycle status of the snapshot policy can be one of the following:<br>- `CREATED` – The snapshot policy is fully available for use.<br>- `CREATING` – Amazon FSx is creating the snapshot policy.<br>- `DELETING` – Amazon FSx is deleting the snapshot policy.<br>- `FAILED` – Amazon FSx was unable to create the snapshot policy. |
| `UUID` | string | no | length 0..36; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,36}$` | The snapshot policy's universally unique identifier (UUID). |
| `LifecycleTransitionReason` | [LifecycleTransitionReason](shapes-1.md#lifecycletransitionreason) | no |  | The reason why the snapshot policy lifecycle status changed. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |

### SnapshotPolicyFilter

- Kind: structure
- A filter used to restrict the results of describe calls for Amazon FSx for NetApp ONTAP snapshot policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [SnapshotPolicyFilterName](shapes-2.md#snapshotpolicyfiltername) | no |  | The name for this filter. |
| `Values` | list<string> | no | length 0..20 | The values of the filter. These are all the values for any of the applied filters. |

### SnapshotPolicyFilterName

- Kind: enum

| Value | Description |
|---|---|
| `file-system-id` |  |
| `storage-virtual-machine-id` |  |

### SnapshotPolicyLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `DELETING` |  |
| `FAILED` |  |

### SnapshotPolicyNotFound

- Kind: structure (error, client)
- No Amazon FSx snapshot policies were found based on the supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### SnapshotPolicyRetentionPeriod

- Kind: structure
- The length of time that snapshots created by this schedule are locked. This setting applies only to volumes that have snapshot locking enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [SnapshotPolicyRetentionPeriodType](shapes-2.md#snapshotpolicyretentionperiodtype) | yes |  | The unit of time for the retention period. If you set it to `INFINITE`, the snapshots are retained forever. |
| `Value` | integer | no | range 0..65535 | Defines the amount of time for the retention period. You can't set a value for `INFINITE`. |

### SnapshotPolicyRetentionPeriodType

- Kind: enum

| Value | Description |
|---|---|
| `SECONDS` |  |
| `MINUTES` |  |
| `HOURS` |  |
| `DAYS` |  |
| `MONTHS` |  |
| `YEARS` |  |
| `INFINITE` |  |

### SnapshotPolicySchedule

- Kind: structure
- Specifies a schedule for an Amazon FSx for NetApp ONTAP snapshot policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | The name of the ONTAP schedule that determines when snapshots are created. |
| `Count` | integer | yes | range 0..1023 | The number of snapshots to retain for the schedule. |
| `Prefix` | string | no | length 1..255 | The prefix for the schedule to use when creating snapshots. |
| `SnapmirrorLabel` | string | no | length 0..31 | The SnapMirror label to assign to the snapshots that the schedule creates. SnapMirror policies use labels to select which snapshots to replicate to a destination volume. |
| `RetentionPeriod` | [SnapshotPolicyRetentionPeriod](shapes-2.md#snapshotpolicyretentionperiod) | no |  | The length of time that the snapshots that the schedule creates are locked. This setting applies only to volumes that have snapshot locking enabled. |

### SnapshotPolicyScope

- Kind: enum

| Value | Description |
|---|---|
| `FILESYSTEM` |  |
| `SVM` |  |

### SnapshotType

- Kind: enum

| Value | Description |
|---|---|
| `ONTAP` |  |
| `OPENZFS` |  |

### SourceBackupUnavailable

- Kind: structure (error, client)
- The request was rejected because the lifecycle status of the source backup isn't `AVAILABLE`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |
| `BackupId` | string | no | length 12..128; pattern `^(backup-[0-9a-f]{8,})$` |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `IN_PROGRESS` |  |
| `PENDING` |  |
| `COMPLETED` |  |
| `UPDATED_OPTIMIZING` |  |
| `OPTIMIZING` |  |
| `PAUSED` |  |
| `CANCELLED` |  |

### StorageType

- Kind: enum
- Specifies the file system's storage type.

| Value | Description |
|---|---|
| `SSD` |  |
| `HDD` |  |
| `INTELLIGENT_TIERING` |  |

### StorageVirtualMachine

- Kind: structure
- Describes the Amazon FSx for NetApp ONTAP storage virtual machine (SVM) configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActiveDirectoryConfiguration` | [SvmActiveDirectoryConfiguration](shapes-2.md#svmactivedirectoryconfiguration) | no |  | Describes the Microsoft Active Directory configuration to which the SVM is joined, if applicable. |
| `CreationTime` | timestamp | no |  |  |
| `Endpoints` | [SvmEndpoints](shapes-2.md#svmendpoints) | no |  | The endpoints that are used to access data or to manage the SVM using the NetApp ONTAP CLI, REST API, or NetApp CloudManager. They are the `Iscsi`, `Management`, `Nfs`, and `Smb` endpoints. |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` |  |
| `Lifecycle` | [StorageVirtualMachineLifecycle](shapes-2.md#storagevirtualmachinelifecycle) | no |  | Describes the SVM's lifecycle status.<br>- `CREATED` - The SVM is fully available for use.<br>- `CREATING` - Amazon FSx is creating the new SVM.<br>- `DELETING` - Amazon FSx is deleting an existing SVM.<br>- `FAILED` - Amazon FSx was unable to create the SVM.<br>- `MISCONFIGURED` - The SVM is in a failed but recoverable state.<br>- `PENDING` - Amazon FSx has not started creating the SVM. |
| `Name` | string | no | length 1..47; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,47}$` | The name of the SVM, if provisioned. |
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `StorageVirtualMachineId` | string | no | length 21..21; pattern `^(svm-[0-9a-f]{17,})$` | The SVM's system generated unique ID. |
| `Subtype` | [StorageVirtualMachineSubtype](shapes-2.md#storagevirtualmachinesubtype) | no |  | Describes the SVM's subtype. |
| `UUID` | string | no | length 0..36; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,36}$` | The SVM's UUID (universally unique identifier). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `LifecycleTransitionReason` | [LifecycleTransitionReason](shapes-1.md#lifecycletransitionreason) | no |  | Describes why the SVM lifecycle state changed. |
| `RootVolumeSecurityStyle` | [StorageVirtualMachineRootVolumeSecurityStyle](shapes-2.md#storagevirtualmachinerootvolumesecuritystyle) | no |  | The security style of the root volume of the SVM. |

### StorageVirtualMachineFilter

- Kind: structure
- A filter used to restrict the results of describe calls for Amazon FSx for NetApp ONTAP storage virtual machines (SVMs). You can use multiple filters to return results that meet all applied filter requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [StorageVirtualMachineFilterName](shapes-2.md#storagevirtualmachinefiltername) | no |  | The name for this filter. |
| `Values` | list<string> | no | length 0..20 | The values of the filter. These are all the values for any of the applied filters. |

### StorageVirtualMachineFilterName

- Kind: enum

| Value | Description |
|---|---|
| `file-system-id` |  |

### StorageVirtualMachineLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `CREATING` |  |
| `DELETING` |  |
| `FAILED` |  |
| `MISCONFIGURED` |  |
| `PENDING` |  |

### StorageVirtualMachineNotFound

- Kind: structure (error, client)
- No FSx for ONTAP SVMs were found based upon the supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### StorageVirtualMachinePeer

- Kind: structure
- Describes an Amazon FSx for NetApp ONTAP storage virtual machine (SVM) peer relationship.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 8..512; pattern `^arn:(?=[^:]+:fsx:[^:]+:\d{12}:)((\|(?=[a-z0-9-.]{1,63})(?!\d{1,3}(\.\d{1,3}){3})(?![^:]*-{2})(?![^:]*-\.)(?![^:]*\.-)[a-z0-9].*(?<!-)):){4}(?!/).{0,1024}$` |  |
| `StorageVirtualMachinePeerId` | string | no | pattern `^(svmpeer-[0-9a-f]{17})$` | The system-generated, unique ID of the SVM peer. |
| `StorageVirtualMachineId` | string | no | length 21..21; pattern `^(svm-[0-9a-f]{17,})$` | The ID of the SVM on the file system that the SVM peer relationship belongs to. |
| `FileSystemId` | string | no | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The globally unique ID of the file system, assigned by Amazon FSx. |
| `Lifecycle` | [StorageVirtualMachinePeerLifecycle](shapes-2.md#storagevirtualmachinepeerlifecycle) | no |  | The lifecycle status of the SVM peer can be one of the following:<br>- `CREATED` – The SVM peer is fully available for use.<br>- `CREATING` – Amazon FSx is creating the SVM peer.<br>- `DELETING` – Amazon FSx is deleting the SVM peer.<br>- `FAILED` – Amazon FSx was unable to create the SVM peer. |
| `LifecycleTransitionReason` | [LifecycleTransitionReason](shapes-1.md#lifecycletransitionreason) | no |  | The reason why the SVM peer lifecycle status changed. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 |  |
| `PeerSvmName` | string | no | length 1..47; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,47}$` | The name of the SVM on the peer cluster. |
| `PeerSvmAlias` | string | no | length 1..41; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,41}$` | The name that the local cluster uses to identify the peer SVM. |
| `PeerClusterName` | string | no | length 1..44; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,44}$` | The name of the peer cluster that the peer SVM is on. |
| `Applications` | list<[StorageVirtualMachinePeerApplication](shapes-2.md#storagevirtualmachinepeerapplication)> | no | length 1..4 | The applications that the SVM peer relationship authorizes. The applications can be one or more of the following:<br>- `SNAPMIRROR` – SnapMirror replication.<br>- `FILE_COPY` – File copy.<br>- `LUN_COPY` – LUN copy.<br>- `FLEXCACHE` – FlexCache. |
| `State` | [StorageVirtualMachinePeerState](shapes-2.md#storagevirtualmachinepeerstate) | no |  | The state of the SVM peer relationship in ONTAP can be one of the following:<br>- `PEERED` – The SVM peer relationship is established.<br>- `INITIATED` – The local cluster sent a peering request to the peer SVM.<br>- `PENDING` – A peering request from the peer SVM is waiting for acceptance.<br>- `INITIALIZING` – ONTAP is setting up the SVM peer relationship.<br>- `SUSPENDED` – The SVM peer relationship is suspended.<br>- `REJECTED` – The peering request was rejected. |
| `UUID` | string | no | length 0..36; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,36}$` | The SVM peer's universally unique identifier (UUID). |

### StorageVirtualMachinePeerApplication

- Kind: enum

| Value | Description |
|---|---|
| `SNAPMIRROR` |  |
| `FILE_COPY` |  |
| `LUN_COPY` |  |
| `FLEXCACHE` |  |

### StorageVirtualMachinePeerFilter

- Kind: structure
- A filter used to restrict the results of describe calls for Amazon FSx for NetApp ONTAP storage virtual machine (SVM) peers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [StorageVirtualMachinePeerFilterName](shapes-2.md#storagevirtualmachinepeerfiltername) | no |  | The name for this filter. |
| `Values` | list<string> | no | length 0..20 | The values of the filter. These are all the values for any of the applied filters. |

### StorageVirtualMachinePeerFilterName

- Kind: enum

| Value | Description |
|---|---|
| `file-system-id` |  |
| `storage-virtual-machine-id` |  |

### StorageVirtualMachinePeerLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `DELETING` |  |
| `FAILED` |  |

### StorageVirtualMachinePeerNotFound

- Kind: structure (error, client)
- No Amazon FSx storage virtual machine (SVM) peers were found based on the supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### StorageVirtualMachinePeerState

- Kind: enum

| Value | Description |
|---|---|
| `PEERED` |  |
| `REJECTED` |  |
| `SUSPENDED` |  |
| `INITIATED` |  |
| `PENDING` |  |
| `INITIALIZING` |  |

### StorageVirtualMachinePeerUpdateState

- Kind: enum

| Value | Description |
|---|---|
| `PEERED` |  |
| `REJECTED` |  |
| `SUSPENDED` |  |

### StorageVirtualMachineRootVolumeSecurityStyle

- Kind: enum

| Value | Description |
|---|---|
| `UNIX` |  |
| `NTFS` |  |
| `MIXED` |  |

### StorageVirtualMachineSubtype

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `DP_DESTINATION` |  |
| `SYNC_DESTINATION` |  |
| `SYNC_SOURCE` |  |

### SvmActiveDirectoryConfiguration

- Kind: structure
- Describes the Microsoft Active Directory (AD) directory configuration to which the FSx for ONTAP storage virtual machine (SVM) is joined. Note that account credentials are not returned in the response payload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetBiosName` | string | no | length 1..15; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,255}$` | The NetBIOS name of the AD computer object to which the SVM is joined. |
| `SelfManagedActiveDirectoryConfiguration` | [SelfManagedActiveDirectoryAttributes](shapes-2.md#selfmanagedactivedirectoryattributes) | no |  |  |

### SvmEndpoint

- Kind: structure
- An Amazon FSx for NetApp ONTAP storage virtual machine (SVM) has four endpoints that are used to access data or to manage the SVM using the NetApp ONTAP CLI, REST API, or NetApp CloudManager. They are the `Iscsi`, `Management`, `Nfs`, and `Smb` endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DNSName` | string | no | length 16..275; pattern `^((fs\|fc)i?-[0-9a-f]{8,}\..{4,253})$` |  |
| `IpAddresses` | list<string> | no | length 1..24 | The SVM endpoint's IPv4 addresses. |
| `Ipv6Addresses` | list<string> | no | length 1..24 | The SVM endpoint's IPv6 addresses. |

### SvmEndpoints

- Kind: structure
- An Amazon FSx for NetApp ONTAP storage virtual machine (SVM) has the following endpoints that are used to access data or to manage the SVM using the NetApp ONTAP CLI, REST API, or NetApp CloudManager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Iscsi` | [SvmEndpoint](shapes-2.md#svmendpoint) | no |  | An endpoint for connecting using the Internet Small Computer Systems Interface (iSCSI) protocol. |
| `Management` | [SvmEndpoint](shapes-2.md#svmendpoint) | no |  | An endpoint for managing SVMs using the NetApp ONTAP CLI, NetApp ONTAP API, or NetApp CloudManager. |
| `Nfs` | [SvmEndpoint](shapes-2.md#svmendpoint) | no |  | An endpoint for connecting using the Network File System (NFS) protocol. |
| `Smb` | [SvmEndpoint](shapes-2.md#svmendpoint) | no |  | An endpoint for connecting using the Server Message Block (SMB) protocol. |

### Tag

- Kind: structure
- Specifies a key-value pair for a resource tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A value that specifies the `TagKey`, the name of the tag. Tag keys must be unique for the resource to which they are attached. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A value that specifies the `TagValue`, the value assigned to the corresponding tag key. Tag values can be null and don't have to be unique in a tag set. For example, you can have a key-value pair in a tag set of `finances : April` and also of `payroll : April`. |

### TieringPolicy

- Kind: structure
- Describes the data tiering policy for an ONTAP volume. When enabled, Amazon FSx for ONTAP's intelligent tiering automatically transitions a volume's data between the file system's primary storage and capacity pool storage based on your access patterns.<br>Valid tiering policies are the following:<br>- `SNAPSHOT_ONLY` - (Default value) moves cold snapshots to the capacity pool storage tier.<br>- `AUTO` - moves cold user data and snapshots to the capacity pool storage tier based on your access patterns.<br>- `ALL` - moves all user data blocks in both the active file system and Snapshot copies to the storage pool tier.<br>- `NONE` - keeps a volume's data in the primary storage tier, preventing it from being moved to the capacity pool tier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoolingPeriod` | integer | no | range 2..183 | Specifies the number of days that user data in a volume must remain inactive before it is considered "cold" and moved to the capacity pool. Used with the `AUTO` and `SNAPSHOT_ONLY` tiering policies. Enter a whole number between 2 and 183. Default values are 31 days for `AUTO` and 2 days for `SNAPSHOT_ONLY`. |
| `Name` | [TieringPolicyName](shapes-2.md#tieringpolicyname) | no |  | Specifies the tiering policy used to transition data. Default value is `SNAPSHOT_ONLY`.<br>- `SNAPSHOT_ONLY` - moves cold snapshots to the capacity pool storage tier.<br>- `AUTO` - moves cold user data and snapshots to the capacity pool storage tier based on your access patterns.<br>- `ALL` - moves all user data blocks in both the active file system and Snapshot copies to the storage pool tier.<br>- `NONE` - keeps a volume's data in the primary storage tier, preventing it from being moved to the capacity pool tier. |

### TieringPolicyName

- Kind: enum

| Value | Description |
|---|---|
| `SNAPSHOT_ONLY` |  |
| `AUTO` |  |
| `ALL` |  |
| `NONE` |  |

### TooManyAccessPoints

- Kind: structure (error, client, HTTP 400)
- You have reached the maximum number of S3 access points attachments allowed for your account in this Amazon Web Services Region, or for the file system. For more information, or to request an increase, see [Service quotas on FSx resources](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/limits.html) in the FSx for OpenZFS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1..128 | An error code indicating that you have reached the maximum number of S3 access points attachments allowed for your account in this Amazon Web Services Region, or for the file system. |
| `Message` | string | no | length 1..256 |  |

### Unit

- Kind: enum

| Value | Description |
|---|---|
| `DAYS` |  |

### UnsupportedOperation

- Kind: structure (error, client)
- The requested operation is not supported for this resource or API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..256 |  |

### UpdatableSnapmirrorRelationshipState

- Kind: enum

| Value | Description |
|---|---|
| `SNAPMIRRORED` |  |
| `PAUSED` |  |
| `BROKEN_OFF` |  |

### UpdateCloneConfiguration

- Kind: structure
- Specifies changes to the clone configuration of an FSx for ONTAP volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SplitAction` | [CloneSplitAction](shapes-1.md#clonesplitaction) | no |  | Set to `START` to split the clone from its parent volume. Splitting copies the data that the clone shares with the parent volume, so that the clone becomes an independent volume that no longer depends on the parent. After the split, the volume uses storage for all of its data.<br>When you split a clone, keep the following in mind:<br>- `SplitAction` must be the only property that you change in the `UpdateVolume` request.<br>- You can't split a data protection (`DP`) clone.<br>- The split fails if the clone has locked snapshots, such as snapshots that a SnapMirror relationship uses or that a retention period protects, or if a backup of the clone is in progress. To allow the split, Amazon FSx deletes the snapshots that it created for backups of the clone, so the next backup transfers more data. Amazon FSx doesn't delete snapshots that you created.<br>The split runs in the background. To monitor its progress, use the `VOLUME_CLONE_SPLIT` administrative action in the volume's `AdministrativeActions`. When the split completes, the volume no longer has a `CloneConfiguration`. |

### UpdateFileCacheLustreConfiguration

- Kind: structure
- The configuration update for an Amazon File Cache resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` |  |

### UpdateFileSystemLustreConfiguration

- Kind: structure
- The configuration object for Amazon FSx for Lustre file systems used in the `UpdateFileSystem` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WeeklyMaintenanceStartTime` | string | no | length 7..7; pattern `^[1-7]:([01]\d\|2[0-3]):?([0-5]\d)$` | (Optional) The preferred start time to perform weekly maintenance, formatted d:HH:MM in the UTC time zone. d is the weekday number, from 1 through 7, beginning with Monday and ending with Sunday. |
| `DailyAutomaticBackupStartTime` | string | no | length 5..5; pattern `^([01]\d\|2[0-3]):?([0-5]\d)$` |  |
| `AutomaticBackupRetentionDays` | integer | no | range 0..90 | The number of days to retain automatic backups. Setting this property to `0` disables automatic backups. You can retain automatic backups for a maximum of 90 days. The default is `0`. |
| `AutoImportPolicy` | [AutoImportPolicyType](shapes-1.md#autoimportpolicytype) | no |  | (Optional) When you create your file system, your existing S3 objects appear as file and directory listings. Use this property to choose how Amazon FSx keeps your file and directory listing up to date as you add or modify objects in your linked S3 bucket. `AutoImportPolicy` can have the following values:<br>- `NONE` - (Default) AutoImport is off. Amazon FSx only updates file and directory listings from the linked S3 bucket when the file system is created. FSx does not update the file and directory listing for any new or changed objects after choosing this option.<br>- `NEW` - AutoImport is on. Amazon FSx automatically imports directory listings of any new objects added to the linked S3 bucket that do not currently exist in the FSx file system.<br>- `NEW_CHANGED` - AutoImport is on. Amazon FSx automatically imports file and directory listings of any new objects added to the S3 bucket and any existing objects that are changed in the S3 bucket after you choose this option.<br>- `NEW_CHANGED_DELETED` - AutoImport is on. Amazon FSx automatically imports file and directory listings of any new objects added to the S3 bucket, any existing objects that are changed in the S3 bucket, and any objects that were deleted in the S3 bucket.<br>This parameter is not supported for file systems with a data repository association. |
| `DataCompressionType` | [DataCompressionType](shapes-1.md#datacompressiontype) | no |  | Sets the data compression configuration for the file system. `DataCompressionType` can have the following values:<br>- `NONE` - Data compression is turned off for the file system.<br>- `LZ4` - Data compression is turned on with the LZ4 algorithm.<br>If you don't use `DataCompressionType`, the file system retains its current data compression configuration.<br>For more information, see [Lustre data compression](https://docs.aws.amazon.com/fsx/latest/LustreGuide/data-compression.html). |
| `LogConfiguration` | [LustreLogCreateConfiguration](shapes-1.md#lustrelogcreateconfiguration) | no |  | The Lustre logging configuration used when updating an Amazon FSx for Lustre file system. When logging is enabled, Lustre logs error and warning events for data repositories associated with your file system to Amazon CloudWatch Logs. |
| `RootSquashConfiguration` | [LustreRootSquashConfiguration](shapes-1.md#lustrerootsquashconfiguration) | no |  | The Lustre root squash configuration used when updating an Amazon FSx for Lustre file system. When enabled, root squash restricts root-level access from clients that try to access your file system as a root user. |
| `PerUnitStorageThroughput` | integer | no | range 12..1000 | The throughput of an Amazon FSx for Lustre Persistent SSD-based file system, measured in megabytes per second per tebibyte (MB/s/TiB). You can increase or decrease your file system's throughput. Valid values depend on the deployment type of the file system, as follows:<br>- For `PERSISTENT_1` SSD-based deployment types, valid values are 50, 100, and 200 MB/s/TiB.<br>- For `PERSISTENT_2` SSD-based deployment types, valid values are 125, 250, 500, and 1000 MB/s/TiB.<br>For more information, see [Managing throughput capacity](https://docs.aws.amazon.com/fsx/latest/LustreGuide/managing-throughput-capacity.html). |
| `MetadataConfiguration` | [UpdateFileSystemLustreMetadataConfiguration](shapes-2.md#updatefilesystemlustremetadataconfiguration) | no |  | The Lustre metadata performance configuration for an Amazon FSx for Lustre file system using a `PERSISTENT_2` deployment type. When this configuration is enabled, the file system supports increasing metadata performance. |
| `ThroughputCapacity` | integer | no | range 4000..2000000 | The throughput of an FSx for Lustre file system using the Intelligent-Tiering storage class, measured in megabytes per second (MBps). You can only increase your file system's throughput capacity. Valid values are 1000 MBps, 2000 MBps, and multiples of 4000 MBps, up to a maximum of 2000000 MBps. |
| `DataReadCacheConfiguration` | [LustreReadCacheConfiguration](shapes-1.md#lustrereadcacheconfiguration) | no |  | Specifies the optional provisioned SSD read cache on Amazon FSx for Lustre file systems that use the Intelligent-Tiering storage class. |

### UpdateFileSystemLustreMetadataConfiguration

- Kind: structure
- The Lustre metadata performance configuration update for an Amazon FSx for Lustre file system using a `PERSISTENT_2` deployment type. You can request an increase in your file system's Metadata IOPS and/or switch your file system's metadata configuration mode. For more information, see [Managing metadata performance](https://docs.aws.amazon.com/fsx/latest/LustreGuide/managing-metadata-performance.html) in the Amazon FSx for Lustre User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Iops` | integer | no | range 1500..192000 | (USER_PROVISIONED mode only) Specifies the number of Metadata IOPS to provision for your file system.<br>- For SSD file systems, valid values are `1500`, `3000`, `6000`, `12000`, and multiples of `12000` up to a maximum of `192000`.<br>- For Intelligent-Tiering file systems, valid values are `1500`, `3000`, `6000`, `12000`, and multiples of `12000` up to a maximum of `192000`.<br>The value you provide must be greater than or equal to the current number of Metadata IOPS provisioned for the file system. You can't provision fewer Metadata IOPS than AUTOMATIC mode provisions for your file system. |
| `Mode` | [MetadataConfigurationMode](shapes-1.md#metadataconfigurationmode) | no |  | The metadata configuration mode for provisioning Metadata IOPS for an FSx for Lustre file system using a `PERSISTENT_2` deployment type.<br>- To increase the Metadata IOPS or to switch from AUTOMATIC mode, specify `USER_PROVISIONED` as the value for this parameter. Then use the Iops parameter to provide a Metadata IOPS value that is greater than or equal to the current number of Metadata IOPS provisioned for the file system.<br>- To switch from USER_PROVISIONED mode, specify `AUTOMATIC` as the value for this parameter, but do not input a value for Iops.<br>Note:<br>- FSx for Lustre rejects a switch to AUTOMATIC mode when your current Metadata IOPS value is greater than what AUTOMATIC mode provisions, because decreasing Metadata IOPS is not supported. To unblock the switch, increase storage capacity for SSD file systems, or throughput capacity for Intelligent-Tiering file systems, until AUTOMATIC mode provisions at least your current Metadata IOPS. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

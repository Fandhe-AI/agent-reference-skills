---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/storage-gateway/service/2013-06-30/storage-gateway-2013-06-30.json
---

# AWS Storage Gateway data types (storage-gateway)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `storage-gateway`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/storage-gateway/service/2013-06-30/storage-gateway-2013-06-30.json#L968-L981 (shape `CacheAttributes`, lines 968-981 of the model file, verbatim):

```json
    "com.amazonaws.storagegateway#CacheAttributes": {
      "type": "structure",
      "members": {
        "CacheStaleTimeoutInSeconds": {
          "target": "com.amazonaws.storagegateway#CacheStaleTimeoutInSeconds",
          "traits": {
            "smithy.api#documentation": "<p>Refreshes a file share's cache by using Time To Live (TTL). TTL is the length of\n         time since the last refresh after which access to the directory would cause the file\n         gateway to first refresh that directory's contents from the Amazon S3 bucket\n         or Amazon FSx file system. The TTL duration is in seconds.</p>\n         <p>Valid Values:0, 300 to 2,592,000 seconds (5 minutes to 30 days)</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The refresh cache information for the file share or FSx file systems.</p>"
      }
    },
```

## Options / Props

### ActiveDirectoryStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACCESS_DENIED` |  |
| `DETACHED` |  |
| `JOINED` |  |
| `JOINING` |  |
| `NETWORK_ERROR` |  |
| `TIMEOUT` |  |
| `UNKNOWN_ERROR` |  |
| `INSUFFICIENT_PERMISSIONS` |  |

### AutomaticTapeCreationPolicyInfo

- Kind: structure
- Information about the gateway's automatic tape creation policies, including the automatic tape creation rules and the gateway that is using the policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomaticTapeCreationRules` | list<[AutomaticTapeCreationRule](shapes-1.md#automatictapecreationrule)> | no | length 1..10 | An automatic tape creation policy consists of a list of automatic tape creation rules. This returns the rules that determine when and how to automatically create new tapes. |
| `GatewayARN` | string | no | length 50..500 |  |

### AutomaticTapeCreationRule

- Kind: structure
- An automatic tape creation policy consists of automatic tape creation rules where each rule defines when and how to create new tapes. For more information about automatic tape creation, see [Creating Tapes Automatically](https://docs.aws.amazon.com/storagegateway/latest/userguide/GettingStartedCreateTapes.html#CreateTapesAutomatically).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TapeBarcodePrefix` | string | yes | length 1..4; pattern `^[A-Z]*$` | A prefix that you append to the barcode of the virtual tape that you are creating. This prefix makes the barcode unique.<br>Note:<br>The prefix must be 1-4 characters in length and must be one of the uppercase letters from A to Z. |
| `PoolId` | string | yes | length 1..100 | The ID of the pool that you want to add your tape to for archiving. The tape in this pool is archived in the Amazon S3 storage class that is associated with the pool. When you use your backup application to eject the tape, the tape is archived directly into the storage class (S3 Glacier or S3 Glacier Deep Archive) that corresponds to the pool. |
| `TapeSizeInBytes` | long | yes |  | The size, in bytes, of the virtual tape capacity. |
| `MinimumNumTapes` | integer | yes | range 1..10 | The minimum number of available virtual tapes that the gateway maintains at all times. If the number of tapes on the gateway goes below this value, the gateway creates as many new tapes as are needed to have `MinimumNumTapes` on the gateway. For more information about automatic tape creation, see [Creating Tapes Automatically](https://docs.aws.amazon.com/storagegateway/latest/userguide/GettingStartedCreateTapes.html#CreateTapesAutomatically). |
| `Worm` | boolean | no | model default `false` | Set to `true` to indicate that tapes are to be archived as write-once-read-many (WORM). Set to `false` when WORM is not enabled for tapes. |

### AutomaticUpdatePolicy

- Kind: enum

| Value | Description |
|---|---|
| `ALL_VERSIONS` |  |
| `EMERGENCY_VERSIONS_ONLY` |  |

### AvailabilityMonitorTestStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `FAILED` |  |
| `PENDING` |  |

### BandwidthRateLimitInterval

- Kind: structure
- Describes a bandwidth rate limit interval for a gateway. A bandwidth rate limit schedule consists of one or more bandwidth rate limit intervals. A bandwidth rate limit interval defines a period of time on one or more days of the week, during which bandwidth rate limits are specified for uploading, downloading, or both.<br>Note:<br>FSx File Gateway does not support this feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartHourOfDay` | integer | yes | range 0..23 | The hour of the day to start the bandwidth rate limit interval. |
| `StartMinuteOfHour` | integer | yes | range 0..59 | The minute of the hour to start the bandwidth rate limit interval. The interval begins at the start of that minute. To begin an interval exactly at the start of the hour, use the value `0`. |
| `EndHourOfDay` | integer | yes | range 0..23 | The hour of the day to end the bandwidth rate limit interval. |
| `EndMinuteOfHour` | integer | yes | range 0..59 | The minute of the hour to end the bandwidth rate limit interval.<br>Important:<br>The bandwidth rate limit interval ends at the end of the minute. To end an interval at the end of an hour, use the value `59`. |
| `DaysOfWeek` | list<integer> | yes | length 1..7 | The days of the week component of the bandwidth rate limit interval, represented as ordinal numbers from 0 to 6, where 0 represents Sunday and 6 represents Saturday. |
| `AverageUploadRateLimitInBitsPerSec` | long | no | range 51200.. | The average upload rate limit component of the bandwidth rate limit interval, in bits per second. This field does not appear in the response if the upload rate limit is not set.<br>Note:<br>For Tape Gateway and Volume Gateway, the minimum value is `51200`.<br>This field is required for S3 File Gateway, and the minimum value is `104857600`. |
| `AverageDownloadRateLimitInBitsPerSec` | long | no | range 102400.. | The average download rate limit component of the bandwidth rate limit interval, in bits per second. This field does not appear in the response if the download rate limit is not set.<br>Note:<br>S3 File Gateway does not support this feature. |

### CacheAttributes

- Kind: structure
- The refresh cache information for the file share or FSx file systems.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheStaleTimeoutInSeconds` | integer | no |  | Refreshes a file share's cache by using Time To Live (TTL). TTL is the length of time since the last refresh after which access to the directory would cause the file gateway to first refresh that directory's contents from the Amazon S3 bucket or Amazon FSx file system. The TTL duration is in seconds.<br>Valid Values:0, 300 to 2,592,000 seconds (5 minutes to 30 days) |

### CacheReportFilter

- Kind: structure
- A list of filter parameters and associated values that determine which files are included or excluded from a cache report created by a `StartCacheReport` request. Multiple instances of the same filter parameter are combined with an OR operation, while different parameters are combined with an AND operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [CacheReportFilterName](shapes-1.md#cachereportfiltername) | yes |  | The parameter name for a filter that determines which files are included or excluded from a cache report.<br>Valid Names:<br>UploadFailureReason \| UploadState |
| `Values` | list<string> | yes |  | The parameter value for a filter that determines which files are included or excluded from a cache report.<br>Valid `UploadFailureReason` Values:<br>`InaccessibleStorageClass` \| `InvalidObjectState` \| `ObjectMissing` \| `S3AccessDenied`<br>Valid `UploadState` Values:<br>`FailingUpload` |

### CacheReportFilterName

- Kind: enum

| Value | Description |
|---|---|
| `UploadState` |  |
| `UploadFailureReason` |  |

### CacheReportInfo

- Kind: structure
- Contains all informational fields associated with a cache report. Includes name, ARN, tags, status, progress, filters, start time, and end time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheReportARN` | string | no | length 50..500 | The Amazon Resource Name (ARN) of the cache report you want to describe. |
| `CacheReportStatus` | [CacheReportStatus](shapes-1.md#cachereportstatus) | no |  | The status of the specified cache report. |
| `ReportCompletionPercent` | integer | no | range 0..100 | The percentage of the report generation process that has been completed at time of inquiry. |
| `EndTime` | timestamp | no |  | The time at which the gateway stopped generating the cache report. |
| `Role` | string | no | length 20..2048; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):iam::([0-9]+):role/(\S+)$` |  |
| `FileShareARN` | string | no | length 50..500 |  |
| `LocationARN` | string | no | length 16..1400 | The ARN of the Amazon S3 bucket location where the cache report is saved. |
| `StartTime` | timestamp | no |  | The time at which the gateway started generating the cache report. |
| `InclusionFilters` | list<[CacheReportFilter](shapes-1.md#cachereportfilter)> | no |  | The list of filters and parameters that determine which files are included in the report. |
| `ExclusionFilters` | list<[CacheReportFilter](shapes-1.md#cachereportfilter)> | no |  | The list of filters and parameters that determine which files are excluded from the report. |
| `ReportName` | string | no | length 1..100 | The file name of the completed cache report object stored in Amazon S3. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The list of key/value tags associated with the report. |

### CacheReportStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `CANCELED` |  |
| `FAILED` |  |
| `ERROR` |  |

### CachediSCSIVolume

- Kind: structure
- Describes an iSCSI cached volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARN` | string | no | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the storage volume. |
| `VolumeId` | string | no | length 12..30 | The unique identifier of the volume, e.g., vol-AE4B946D. |
| `VolumeType` | string | no | length 3..100 | One of the VolumeType enumeration values that describes the type of the volume. |
| `VolumeStatus` | string | no | length 3..50 | One of the VolumeStatus values that indicates the state of the storage volume. |
| `VolumeAttachmentStatus` | string | no | length 3..50 | A value that indicates whether a storage volume is attached to or detached from a gateway. For more information, see [Moving your volumes to a different gateway](https://docs.aws.amazon.com/storagegateway/latest/userguide/managing-volumes.html#attach-detach-volume). |
| `VolumeSizeInBytes` | long | no | model default `0` | The size, in bytes, of the volume capacity. |
| `VolumeProgress` | double | no |  | Represents the percentage complete if the volume is restoring or bootstrapping that represents the percent of data transferred. This field does not appear in the response if the cached volume is not restoring or bootstrapping. |
| `SourceSnapshotId` | string | no | pattern `^\Asnap-([0-9A-Fa-f]{8}\|[0-9A-Fa-f]{17})\z$` | If the cached volume was created from a snapshot, this field contains the snapshot ID used, e.g., snap-78e22663. Otherwise, this field is not included. |
| `VolumeiSCSIAttributes` | [VolumeiSCSIAttributes](shapes-1.md#volumeiscsiattributes) | no |  | An VolumeiSCSIAttributes object that represents a collection of iSCSI attributes for one stored volume. |
| `CreatedDate` | timestamp | no |  | The date the volume was created. Volumes created prior to March 28, 2017 don’t have this timestamp. |
| `VolumeUsedInBytes` | long | no |  | The size of the data stored on the volume in bytes. This value is calculated based on the number of blocks that are touched, instead of the actual amount of data written. This value can be useful for sequential write patterns but less accurate for random write patterns. `VolumeUsedInBytes` is different from the compressed size of the volume, which is the value that is used to calculate your bill.<br>Note:<br>This value is not available for volumes created prior to May 13, 2015, until you store data on the volume.<br>If you use a delete tool that overwrites the data on your volume with random data, your usage will not be reduced. This is because the random data is not compressible. If you want to reduce the amount of billed storage on your volume, we recommend overwriting your files with zeros to compress the data to a negligible amount of actual storage. |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` |  |
| `TargetName` | string | no | length 1..200; pattern `^[-\.;a-z0-9]+$` | The name of the iSCSI target used by an initiator to connect to a volume and used as a suffix for the target ARN. For example, specifying `TargetName` as myvolume results in the target ARN of `arn:aws:storagegateway:us-east-2:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume`. The target name must be unique across all volumes on a gateway.<br>If you don't specify a value, Storage Gateway uses the value that was previously used for this volume as the new target name. |

### CaseSensitivity

- Kind: enum

| Value | Description |
|---|---|
| `ClientSpecified` |  |
| `CaseSensitive` |  |

### ChapInfo

- Kind: structure
- Describes Challenge-Handshake Authentication Protocol (CHAP) information that supports authentication between your gateway and iSCSI initiators.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetARN` | string | no | length 50..800 | The Amazon Resource Name (ARN) of the volume.<br>Valid Values: 50 to 500 lowercase letters, numbers, periods (.), and hyphens (-). |
| `SecretToAuthenticateInitiator` | string | no | length 1..100; sensitive | The secret key that the initiator (for example, the Windows client) must provide to participate in mutual CHAP with the target. |
| `InitiatorName` | string | no | length 1..255; pattern `^[0-9a-z:.-]+$` | The iSCSI initiator that connects to the target. |
| `SecretToAuthenticateTarget` | string | no | length 1..100; sensitive | The secret key that the target must provide to participate in mutual CHAP with the initiator (e.g., Windows client). |

### DeviceiSCSIAttributes

- Kind: structure
- Lists iSCSI information about a VTL device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetARN` | string | no | length 50..800 | Specifies the unique Amazon Resource Name (ARN) that encodes the iSCSI qualified name(iqn) of a tape drive or media changer target. |
| `NetworkInterfaceId` | string | no |  | The network interface identifier of the VTL device. |
| `NetworkInterfacePort` | integer | no | model default `0` | The port used to communicate with iSCSI VTL device targets. |
| `ChapEnabled` | boolean | no | model default `false` | Indicates whether mutual CHAP is enabled for the iSCSI target. |

### Disk

- Kind: structure
- Represents a gateway's local disk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DiskId` | string | no | length 1..300 | The unique device ID or other distinguishing data that identifies a local disk. |
| `DiskPath` | string | no |  | The path of a local disk in the gateway virtual machine (VM). |
| `DiskNode` | string | no |  | The device node of a local disk as assigned by the virtualization environment. |
| `DiskStatus` | string | no |  | A value that represents the status of a local disk. |
| `DiskSizeInBytes` | long | no | model default `0` | The local disk size in bytes. |
| `DiskAllocationType` | string | no | length 3..100 |  |
| `DiskAllocationResource` | string | no |  | The iSCSI qualified name (IQN) that is defined for a disk. This field is not included in the response if the local disk is not defined as an iSCSI target. The format of this field is targetIqn::LUNNumber::region-volumeId. |
| `DiskAttributeList` | list<string> | no | length 0..10 |  |

### EncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `SseS3` |  |
| `SseKms` |  |
| `DsseKms` |  |

### EndpointNetworkConfiguration

- Kind: structure
- Specifies network configuration information for the gateway associated with the Amazon FSx file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddresses` | list<string> | no | length 0..1 | A list of gateway IP addresses on which the associated Amazon FSx file system is available.<br>Note:<br>If multiple file systems are associated with this gateway, this field is required. |

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `ActivationKeyExpired` |  |
| `ActivationKeyInvalid` |  |
| `ActivationKeyNotFound` |  |
| `GatewayInternalError` |  |
| `GatewayNotConnected` |  |
| `GatewayNotFound` |  |
| `GatewayProxyNetworkConnectionBusy` |  |
| `AuthenticationFailure` |  |
| `BandwidthThrottleScheduleNotFound` |  |
| `Blocked` |  |
| `CannotExportSnapshot` |  |
| `ChapCredentialNotFound` |  |
| `DiskAlreadyAllocated` |  |
| `DiskDoesNotExist` |  |
| `DiskSizeGreaterThanVolumeMaxSize` |  |
| `DiskSizeLessThanVolumeSize` |  |
| `DiskSizeNotGigAligned` |  |
| `DuplicateCertificateInfo` |  |
| `DuplicateSchedule` |  |
| `EndpointNotFound` |  |
| `IAMNotSupported` |  |
| `InitiatorInvalid` |  |
| `InitiatorNotFound` |  |
| `InternalError` |  |
| `InvalidGateway` |  |
| `InvalidEndpoint` |  |
| `InvalidParameters` |  |
| `InvalidSchedule` |  |
| `LocalStorageLimitExceeded` |  |
| `LunAlreadyAllocated ` |  |
| `LunInvalid` |  |
| `JoinDomainInProgress` |  |
| `LdapsCertificateExpired` |  |
| `LdapsCertificateInvalid` |  |
| `LdapsCertificateNotFound` |  |
| `MaximumContentLengthExceeded` |  |
| `MaximumTapeCartridgeCountExceeded` |  |
| `MaximumVolumeCountExceeded` |  |
| `NetworkConfigurationChanged` |  |
| `NoDisksAvailable` |  |
| `NotImplemented` |  |
| `NotSupported` |  |
| `OperationAborted` |  |
| `OutdatedGateway` |  |
| `ParametersNotImplemented` |  |
| `RegionInvalid` |  |
| `RequestTimeout` |  |
| `ServiceUnavailable` |  |
| `SnapshotDeleted` |  |
| `SnapshotIdInvalid` |  |
| `SnapshotInProgress` |  |
| `SnapshotNotFound` |  |
| `SnapshotScheduleNotFound` |  |
| `StagingAreaFull` |  |
| `StorageFailure` |  |
| `TapeCartridgeNotFound` |  |
| `TargetAlreadyExists` |  |
| `TargetInvalid` |  |
| `TargetNotFound` |  |
| `UnauthorizedOperation` |  |
| `VolumeAlreadyExists` |  |
| `VolumeIdInvalid` |  |
| `VolumeInUse` |  |
| `VolumeNotFound` |  |
| `VolumeNotReady` |  |

### FileShareInfo

- Kind: structure
- Describes a file share. Only supported S3 File Gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileShareType` | [FileShareType](shapes-1.md#filesharetype) | no |  |  |
| `FileShareARN` | string | no | length 50..500 |  |
| `FileShareId` | string | no | length 12..30 |  |
| `FileShareStatus` | string | no | length 3..50 |  |
| `GatewayARN` | string | no | length 50..500 |  |

### FileShareType

- Kind: enum
- The type of the file share.

| Value | Description |
|---|---|
| `NFS` |  |
| `SMB` |  |

### FileSystemAssociationInfo

- Kind: structure
- Describes the object returned by `DescribeFileSystemAssociations` that describes a created file system association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemAssociationARN` | string | no | length 50..500 | The Amazon Resource Name (ARN) of the file system association. |
| `LocationARN` | string | no | length 8..512 | The ARN of the backend Amazon FSx file system used for storing file data. For information, see [FileSystem](https://docs.aws.amazon.com/fsx/latest/APIReference/API_FileSystem.html) in the Amazon FSx API Reference. |
| `FileSystemAssociationStatus` | string | no | length 3..50 | The status of the file system association. Valid Values: `AVAILABLE` \| `CREATING` \| `DELETING` \| `FORCE_DELETING` \| `UPDATING` \| `ERROR` |
| `AuditDestinationARN` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the storage used for the audit logs. |
| `GatewayARN` | string | no | length 50..500 |  |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags assigned to the SMB file share, sorted alphabetically by key name. Each tag is a key-value pair. |
| `CacheAttributes` | [CacheAttributes](shapes-1.md#cacheattributes) | no |  |  |
| `EndpointNetworkConfiguration` | [EndpointNetworkConfiguration](shapes-1.md#endpointnetworkconfiguration) | no |  | Specifies network configuration information for the gateway associated with the Amazon FSx file system.<br>Note:<br>If multiple file systems are associated with this gateway, this parameter's `IpAddresses` field is required. |
| `FileSystemAssociationStatusDetails` | list<[FileSystemAssociationStatusDetail](shapes-1.md#filesystemassociationstatusdetail)> | no |  | An array containing the FileSystemAssociationStatusDetail data type, which provides detailed information on file system association status. |

### FileSystemAssociationStatusDetail

- Kind: structure
- Detailed information on file system association status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | The error code for a given file system association status. |

### FileSystemAssociationSummary

- Kind: structure
- Gets the summary returned by `ListFileSystemAssociation`, which is a summary of a created file system association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemAssociationId` | string | no | length 10..30 | The ID of the file system association. |
| `FileSystemAssociationARN` | string | no | length 50..500 | The Amazon Resource Name (ARN) of the file system association. |
| `FileSystemAssociationStatus` | string | no | length 3..50 | The status of the file share. Valid Values: `AVAILABLE` \| `CREATING` \| `DELETING` \| `FORCE_DELETING` \| `UPDATING` \| `ERROR` |
| `GatewayARN` | string | no | length 50..500 |  |

### GatewayCapacity

- Kind: enum

| Value | Description |
|---|---|
| `Small` |  |
| `Medium` |  |
| `Large` |  |

### GatewayInfo

- Kind: structure
- Describes a gateway object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayId` | string | no | length 12..30 | The unique identifier assigned to your gateway during activation. This ID becomes part of the gateway Amazon Resource Name (ARN), which you use as input for other operations. |
| `GatewayARN` | string | no | length 50..500 | The Amazon Resource Name (ARN) of the gateway. Use the ListGateways operation to return a list of gateways for your account and Amazon Web Services Region. |
| `GatewayType` | string | no | length 2..20 | The type of the gateway.<br>Important:<br>Amazon FSx File Gateway is no longer available to new customers. Existing customers of FSx File Gateway can continue to use the service normally. For capabilities similar to FSx File Gateway, visit [this blog post](https://aws.amazon.com/blogs/storage/switch-your-file-share-access-from-amazon-fsx-file-gateway-to-amazon-fsx-for-windows-file-server/). |
| `GatewayOperationalState` | string | no | length 2..25 | The state of the gateway.<br>Valid Values: `DISABLED` \| `ACTIVE` |
| `GatewayName` | string | no |  | The name of the gateway. |
| `Ec2InstanceId` | string | no |  | The ID of the Amazon EC2 instance that was used to launch the gateway. |
| `Ec2InstanceRegion` | string | no |  | The Amazon Web Services Region where the Amazon EC2 instance is located. |
| `HostEnvironment` | [HostEnvironment](shapes-1.md#hostenvironment) | no |  | The type of hardware or software platform on which the gateway is running.<br>Note:<br>Tape Gateway is no longer available on Snow Family devices. |
| `HostEnvironmentId` | string | no | length 1..1024 | A unique identifier for the specific instance of the host platform running the gateway. This value is only available for certain host environments, and its format depends on the host environment type. |
| `DeprecationDate` | string | no | length 1..25 | Date after which this gateway will not receive software updates for new features and bug fixes. |
| `SoftwareVersion` | string | no |  | The version number of the software running on the gateway appliance. |

### HostEnvironment

- Kind: enum

| Value | Description |
|---|---|
| `VMWARE` |  |
| `HYPER-V` |  |
| `EC2` |  |
| `KVM` |  |
| `OTHER` |  |
| `SNOWBALL` |  |

### InternalServerError

- Kind: structure (error, server, HTTP 500)
- An internal server error has occurred during the request. For more information, see the error and message fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A human-readable message describing the error that occurred. |
| `error` | [StorageGatewayError](shapes-1.md#storagegatewayerror) | no |  | A StorageGatewayError that provides more information about the cause of the error. |

### InvalidGatewayRequestException

- Kind: structure (error, client, HTTP 400)
- An exception occurred because an invalid gateway request was issued to the service. For more information, see the error and message fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A human-readable message describing the error that occurred. |
| `error` | [StorageGatewayError](shapes-1.md#storagegatewayerror) | no |  | A StorageGatewayError that provides more detail about the cause of the error. |

### LdapTransport

- Kind: enum

| Value | Description |
|---|---|
| `LDAP` |  |
| `LDAPS` |  |

### NFSFileShareDefaults

- Kind: structure
- Describes Network File System (NFS) file share default values. Files and folders stored as Amazon S3 objects in S3 buckets don't, by default, have Unix file permissions assigned to them. Upon discovery in an S3 bucket by Storage Gateway, the S3 objects that represent files and folders are assigned these default Unix permissions. This operation is only supported for S3 File Gateways.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileMode` | string | no | length 1..4; pattern `^[0-7]{4}$` | The Unix file mode in the form "nnnn". For example, `0666` represents the default file mode inside the file share. The default value is `0666`. |
| `DirectoryMode` | string | no | length 1..4; pattern `^[0-7]{4}$` | The Unix directory mode in the form "nnnn". For example, `0666` represents the default access mode for all directories inside the file share. The default value is `0777`. |
| `GroupId` | long | no | range 0..4294967294 | The default group ID for the file share (unless the files have another group ID specified). The default value is `nfsnobody`. |
| `OwnerId` | long | no | range 0..4294967294 | The default owner ID for files in the file share (unless the files have another owner ID specified). The default value is `nfsnobody`. |

### NFSFileShareInfo

- Kind: structure
- The Unix file permissions and ownership information assigned, by default, to native S3 objects when an S3 File Gateway discovers them in S3 buckets. This operation is only supported in S3 File Gateways.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NFSFileShareDefaults` | [NFSFileShareDefaults](shapes-1.md#nfsfilesharedefaults) | no |  |  |
| `FileShareARN` | string | no | length 50..500 |  |
| `FileShareId` | string | no | length 12..30 |  |
| `FileShareStatus` | string | no | length 3..50 |  |
| `GatewayARN` | string | no | length 50..500 |  |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | no |  | A value that specifies the type of server-side encryption that the file share will use for the data that it stores in Amazon S3.<br>Note:<br>We recommend using `EncryptionType` instead of `KMSEncrypted` to set the file share encryption method. You do not need to provide values for both parameters.<br>If values for both parameters exist in the same request, then the specified encryption methods must not conflict. For example, if `EncryptionType` is `SseS3`, then `KMSEncrypted` must be `false`. If `EncryptionType` is `SseKms` or `DsseKms`, then `KMSEncrypted` must be `true`. |
| `KMSEncrypted` | boolean | no | model default `false`; deprecated: KMSEncrypted is deprecated, use EncryptionType instead. | Optional. Set to `true` to use Amazon S3 server-side encryption with your own KMS key (SSE-KMS), or `false` to use a key managed by Amazon S3 (SSE-S3). To use dual-layer encryption (DSSE-KMS), set the `EncryptionType` parameter instead.<br>Note:<br>We recommend using `EncryptionType` instead of `KMSEncrypted` to set the file share encryption method. You do not need to provide values for both parameters.<br>If values for both parameters exist in the same request, then the specified encryption methods must not conflict. For example, if `EncryptionType` is `SseS3`, then `KMSEncrypted` must be `false`. If `EncryptionType` is `SseKms` or `DsseKms`, then `KMSEncrypted` must be `true`.<br>Valid Values: `true` \| `false` |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` |  |
| `Path` | string | no |  |  |
| `Role` | string | no | length 20..2048; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):iam::([0-9]+):role/(\S+)$` |  |
| `LocationARN` | string | no | length 16..1400 |  |
| `DefaultStorageClass` | string | no | length 5..50 | The default storage class for objects put into an Amazon S3 bucket by the S3 File Gateway. The default value is `S3_STANDARD`. Optional.<br>Valid Values: `S3_STANDARD` \| `S3_INTELLIGENT_TIERING` \| `S3_STANDARD_IA` \| `S3_ONEZONE_IA` |
| `ObjectACL` | [ObjectACL](shapes-1.md#objectacl) | no |  |  |
| `ClientList` | list<string> | no | length 1..100 |  |
| `Squash` | string | no | length 5..15 |  |
| `ReadOnly` | boolean | no |  | A value that sets the write status of a file share. Set this value to `true` to set the write status to read-only, otherwise set to `false`.<br>Valid Values: `true` \| `false` |
| `GuessMIMETypeEnabled` | boolean | no |  | A value that enables guessing of the MIME type for uploaded objects based on file extensions. Set this value to `true` to enable MIME type guessing, otherwise set to `false`. The default value is `true`.<br>Valid Values: `true` \| `false` |
| `RequesterPays` | boolean | no |  | A value that sets who pays the cost of the request and the cost associated with data download from the S3 bucket. If this value is set to `true`, the requester pays the costs; otherwise, the S3 bucket owner pays. However, the S3 bucket owner always pays the cost of storing data.<br>Note:<br>`RequesterPays` is a configuration for the S3 bucket that backs the file share, so make sure that the configuration on the file share is the same as the S3 bucket configuration.<br>Valid Values: `true` \| `false` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags assigned to the NFS file share, sorted alphabetically by key name. Each tag is a key-value pair. For a gateway with more than 10 tags assigned, you can view all tags using the `ListTagsForResource` API operation. |
| `FileShareName` | string | no | length 1..255 | The name of the file share. Optional.<br>Note:<br>`FileShareName` must be set if an S3 prefix name is set in `LocationARN`, or if an access point or access point alias is used. |
| `CacheAttributes` | [CacheAttributes](shapes-1.md#cacheattributes) | no |  | Refresh cache information for the file share. |
| `NotificationPolicy` | string | no | length 2..100; pattern `^\{[\w\s:\{\}\[\]"]*}$` | The notification policy of the file share. `SettlingTimeInSeconds` controls the number of seconds to wait after the last point in time a client wrote to a file before generating an `ObjectUploaded` notification. Because clients can make many small writes to files, it's best to set this parameter for as long as possible to avoid generating multiple notifications for the same file in a small time period.<br>Note:<br>`SettlingTimeInSeconds` has no effect on the timing of the object uploading to Amazon S3, only the timing of the notification.<br>This setting is not meant to specify an exact time at which the notification will be sent. In some cases, the gateway might require more than the specified delay time to generate and send notifications.<br>The following example sets `NotificationPolicy` on with `SettlingTimeInSeconds` set to 60.<br>`{\"Upload\": {\"SettlingTimeInSeconds\": 60}}`<br>The following example sets `NotificationPolicy` off.<br>`{}` |
| `VPCEndpointDNSName` | string | no | length 1..255; pattern `^(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-]*[A-Za-z0-9])$` | Specifies the DNS name for the VPC endpoint that the NFS file share uses to connect to Amazon S3.<br>Note:<br>This parameter is required for NFS file shares that connect to Amazon S3 through a VPC endpoint, a VPC access point, or an access point alias that points to a VPC access point. |
| `BucketRegion` | string | no | length 1..25 | Specifies the Region of the S3 bucket where the NFS file share stores files.<br>Note:<br>This parameter is required for NFS file shares that connect to Amazon S3 through a VPC endpoint, a VPC access point, or an access point alias that points to a VPC access point. |
| `AuditDestinationARN` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the storage used for audit logs. |

### NetworkInterface

- Kind: structure
- Describes a gateway's network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4Address` | string | no |  | The Internet Protocol version 4 (IPv4) address of the interface. |
| `MacAddress` | string | no |  | The Media Access Control (MAC) address of the interface.<br>Note:<br>This is currently unsupported and will not be returned in output. |
| `Ipv6Address` | string | no |  | The Internet Protocol version 6 (IPv6) address of the interface.<br>Note:<br>This element returns IPv6 addresses for all gateway types except FSx File Gateway. |

### ObjectACL

- Kind: enum
- A value that sets the access control list (ACL) permission for objects in the S3 bucket that an S3 File Gateway puts objects into. The default value is `private`.

| Value | Description |
|---|---|
| `private` |  |
| `public-read` |  |
| `public-read-write` |  |
| `authenticated-read` |  |
| `bucket-owner-read` |  |
| `bucket-owner-full-control` |  |
| `aws-exec-read` |  |

### PoolInfo

- Kind: structure
- Describes a custom tape pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolARN` | string | no | length 50..500 | The Amazon Resource Name (ARN) of the custom tape pool. Use the ListTapePools operation to return a list of custom tape pools for your account and Amazon Web Services Region. |
| `PoolName` | string | no | length 1..100; pattern `^[ -\.0-\[\]-~]*[!-\.0-\[\]-~][ -\.0-\[\]-~]*$` | The name of the custom tape pool. `PoolName` can use all ASCII characters, except '/' and '\'. |
| `StorageClass` | [TapeStorageClass](shapes-1.md#tapestorageclass) | no |  | The storage class that is associated with the custom pool. When you use your backup application to eject the tape, the tape is archived directly into the storage class (S3 Glacier or S3 Glacier Deep Archive) that corresponds to the pool. |
| `RetentionLockType` | [RetentionLockType](shapes-1.md#retentionlocktype) | no |  | Tape retention lock type, which can be configured in two modes. When configured in governance mode, Amazon Web Services accounts with specific IAM permissions are authorized to remove the tape retention lock from archived virtual tapes. When configured in compliance mode, the tape retention lock cannot be removed by any user, including the root Amazon Web Services account. |
| `RetentionLockTimeInDays` | integer | no | range 0..36500 | Tape retention lock time is set in days. Tape retention lock can be enabled for up to 100 years (36,500 days). |
| `PoolStatus` | [PoolStatus](shapes-1.md#poolstatus) | no |  | Status of the custom tape pool. Pool can be `ACTIVE` or `DELETED`. |

### PoolStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETED` |  |

### RetentionLockType

- Kind: enum

| Value | Description |
|---|---|
| `COMPLIANCE` |  |
| `GOVERNANCE` |  |
| `NONE` |  |

### SMBFileShareInfo

- Kind: structure
- The Windows file permissions and ownership information assigned, by default, to native S3 objects when S3 File Gateway discovers them in S3 buckets. This operation is only supported for S3 File Gateways.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileShareARN` | string | no | length 50..500 |  |
| `FileShareId` | string | no | length 12..30 |  |
| `FileShareStatus` | string | no | length 3..50 |  |
| `GatewayARN` | string | no | length 50..500 |  |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | no |  | A value that specifies the type of server-side encryption that the file share will use for the data that it stores in Amazon S3.<br>Note:<br>We recommend using `EncryptionType` instead of `KMSEncrypted` to set the file share encryption method. You do not need to provide values for both parameters.<br>If values for both parameters exist in the same request, then the specified encryption methods must not conflict. For example, if `EncryptionType` is `SseS3`, then `KMSEncrypted` must be `false`. If `EncryptionType` is `SseKms` or `DsseKms`, then `KMSEncrypted` must be `true`. |
| `KMSEncrypted` | boolean | no | model default `false`; deprecated: KMSEncrypted is deprecated, use EncryptionType instead. | Optional. Set to `true` to use Amazon S3 server-side encryption with your own KMS key (SSE-KMS), or `false` to use a key managed by Amazon S3 (SSE-S3). To use dual-layer encryption (DSSE-KMS), set the `EncryptionType` parameter instead.<br>Note:<br>We recommend using `EncryptionType` instead of `KMSEncrypted` to set the file share encryption method. You do not need to provide values for both parameters.<br>If values for both parameters exist in the same request, then the specified encryption methods must not conflict. For example, if `EncryptionType` is `SseS3`, then `KMSEncrypted` must be `false`. If `EncryptionType` is `SseKms` or `DsseKms`, then `KMSEncrypted` must be `true`.<br>Valid Values: `true` \| `false` |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` |  |
| `Path` | string | no |  | The file share path used by the SMB client to identify the mount point. |
| `Role` | string | no | length 20..2048; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):iam::([0-9]+):role/(\S+)$` |  |
| `LocationARN` | string | no | length 16..1400 |  |
| `DefaultStorageClass` | string | no | length 5..50 | The default storage class for objects put into an Amazon S3 bucket by the S3 File Gateway. The default value is `S3_STANDARD`. Optional.<br>Valid Values: `S3_STANDARD` \| `S3_INTELLIGENT_TIERING` \| `S3_STANDARD_IA` \| `S3_ONEZONE_IA` |
| `ObjectACL` | [ObjectACL](shapes-1.md#objectacl) | no |  |  |
| `ReadOnly` | boolean | no |  | A value that sets the write status of a file share. Set this value to `true` to set the write status to read-only, otherwise set to `false`.<br>Valid Values: `true` \| `false` |
| `GuessMIMETypeEnabled` | boolean | no |  | A value that enables guessing of the MIME type for uploaded objects based on file extensions. Set this value to `true` to enable MIME type guessing, otherwise set to `false`. The default value is `true`.<br>Valid Values: `true` \| `false` |
| `RequesterPays` | boolean | no |  | A value that sets who pays the cost of the request and the cost associated with data download from the S3 bucket. If this value is set to `true`, the requester pays the costs; otherwise, the S3 bucket owner pays. However, the S3 bucket owner always pays the cost of storing data.<br>Note:<br>`RequesterPays` is a configuration for the S3 bucket that backs the file share, so make sure that the configuration on the file share is the same as the S3 bucket configuration.<br>Valid Values: `true` \| `false` |
| `SMBACLEnabled` | boolean | no |  | If this value is set to `true`, it indicates that access control list (ACL) is enabled on the SMB file share. If it is set to `false`, it indicates that file and directory permissions are mapped to the POSIX permission.<br>For more information, see [Using Windows ACLs to limit SMB file share access](https://docs.aws.amazon.com/filegateway/latest/files3/smb-acl.html) in the Amazon S3 File Gateway User Guide. |
| `AccessBasedEnumeration` | boolean | no |  | Indicates whether `AccessBasedEnumeration` is enabled. |
| `AdminUserList` | list<string> | no | length 0..100 | A list of users or groups in the Active Directory that have administrator rights to the file share. A group must be prefixed with the @ character. Acceptable formats include: `DOMAIN\User1`, `user1`, `@group1`, and `@DOMAIN\group1`. Can only be set if Authentication is set to `ActiveDirectory`. |
| `ValidUserList` | list<string> | no | length 0..100 | A list of users or groups in the Active Directory that are allowed to access the file share. A group must be prefixed with the @ character. Acceptable formats include: `DOMAIN\User1`, `user1`, `@group1`, and `@DOMAIN\group1`. Can only be set if Authentication is set to `ActiveDirectory`. |
| `InvalidUserList` | list<string> | no | length 0..100 | A list of users or groups in the Active Directory that are not allowed to access the file share. A group must be prefixed with the @ character. Acceptable formats include: `DOMAIN\User1`, `user1`, `@group1`, and `@DOMAIN\group1`. Can only be set if Authentication is set to `ActiveDirectory`. |
| `AuditDestinationARN` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the storage used for audit logs. |
| `Authentication` | string | no | length 5..15 |  |
| `CaseSensitivity` | [CaseSensitivity](shapes-1.md#casesensitivity) | no |  | The case of an object name in an Amazon S3 bucket. For `ClientSpecified`, the client determines the case sensitivity. For `CaseSensitive`, the gateway determines the case sensitivity. The default value is `ClientSpecified`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags assigned to the SMB file share, sorted alphabetically by key name. Each tag is a key-value pair. For a gateway with more than 10 tags assigned, you can view all tags using the `ListTagsForResource` API operation. |
| `FileShareName` | string | no | length 1..255 | The name of the file share. Optional.<br>Note:<br>`FileShareName` must be set if an S3 prefix name is set in `LocationARN`, or if an access point or access point alias is used. |
| `CacheAttributes` | [CacheAttributes](shapes-1.md#cacheattributes) | no |  | Refresh cache information for the file share. |
| `NotificationPolicy` | string | no | length 2..100; pattern `^\{[\w\s:\{\}\[\]"]*}$` | The notification policy of the file share. `SettlingTimeInSeconds` controls the number of seconds to wait after the last point in time a client wrote to a file before generating an `ObjectUploaded` notification. Because clients can make many small writes to files, it's best to set this parameter for as long as possible to avoid generating multiple notifications for the same file in a small time period.<br>Note:<br>`SettlingTimeInSeconds` has no effect on the timing of the object uploading to Amazon S3, only the timing of the notification.<br>This setting is not meant to specify an exact time at which the notification will be sent. In some cases, the gateway might require more than the specified delay time to generate and send notifications.<br>The following example sets `NotificationPolicy` on with `SettlingTimeInSeconds` set to 60.<br>`{\"Upload\": {\"SettlingTimeInSeconds\": 60}}`<br>The following example sets `NotificationPolicy` off.<br>`{}` |
| `VPCEndpointDNSName` | string | no | length 1..255; pattern `^(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-]*[A-Za-z0-9])$` | Specifies the DNS name for the VPC endpoint that the SMB file share uses to connect to Amazon S3.<br>Note:<br>This parameter is required for SMB file shares that connect to Amazon S3 through a VPC endpoint, a VPC access point, or an access point alias that points to a VPC access point. |
| `BucketRegion` | string | no | length 1..25 | Specifies the Region of the S3 bucket where the SMB file share stores files.<br>Note:<br>This parameter is required for SMB file shares that connect to Amazon S3 through a VPC endpoint, a VPC access point, or an access point alias that points to a VPC access point. |
| `OplocksEnabled` | boolean | no |  | Specifies whether opportunistic locking is enabled for the SMB file share.<br>Note:<br>Enabling opportunistic locking on case-sensitive shares is not recommended for workloads that involve access to files with the same name in different case.<br>Valid Values: `true` \| `false` |

### SMBLdapsCertificateInfo

- Kind: structure
- Contains the common name, issuer, and expiry of one certificate in the bundle that the gateway stores for LDAPS, and when the gateway accepted that bundle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommonName` | string | no | length 1..1024 | The common name (CN) of the certificate subject, or the full subject distinguished name if the subject has no CN. |
| `Issuer` | string | no | length 1..1024 | The common name (CN) of the certificate issuer, or the full issuer distinguished name if the issuer has no CN. |
| `ExpiresAt` | timestamp | no |  | The date and time when the certificate expires. |
| `ImportedAt` | timestamp | no |  | The date and time when the gateway accepted the bundle that contains this certificate. All certificates in one bundle have the same value. |

### SMBLdapsSettings

- Kind: structure
- Describes how an Amazon S3 file gateway communicates with your Active Directory domain controllers, as configured by `UpdateSMBLdapsSettings`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Transport` | [LdapTransport](shapes-1.md#ldaptransport) | no |  | The transport set by your last successful `UpdateSMBLdapsSettings` call: `LDAP` or `LDAPS`. It's `LDAP` if you have never set the transport. |
| `Certificates` | list<[SMBLdapsCertificateInfo](shapes-1.md#smbldapscertificateinfo)> | no | length 0..10 | One entry for each certificate in the bundle that the gateway stores. This field is absent if the gateway has no stored bundle, or if `DescribeSMBSettings` can't reach the gateway. The certificate contents are never returned. |

### SMBLocalGroups

- Kind: structure
- A list of Active Directory users and groups that have special permissions for SMB file shares on the gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayAdmins` | list<string> | no | length 0..100 | A list of Active Directory users and groups that have local Gateway Admin permissions. Acceptable formats include: `DOMAIN\User1`, `user1`, `DOMAIN\group1`, and `group1`.<br>Gateway Admins can use the Shared Folders Microsoft Management Console snap-in to force-close files that are open and locked. |

### SMBSecurityStrategy

- Kind: enum

| Value | Description |
|---|---|
| `ClientSpecified` |  |
| `MandatorySigning` |  |
| `MandatoryEncryption` |  |
| `MandatoryEncryptionNoAes128` |  |

### ServiceUnavailableError

- Kind: structure (error, server, HTTP 503)
- An internal server error has occurred because the service is unavailable. For more information, see the error and message fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A human-readable message describing the error that occurred. |
| `error` | [StorageGatewayError](shapes-1.md#storagegatewayerror) | no |  | A StorageGatewayError that provides more information about the cause of the error. |

### SoftwareUpdatePreferences

- Kind: structure
- A set of variables indicating the software update preferences for the gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomaticUpdatePolicy` | [AutomaticUpdatePolicy](shapes-1.md#automaticupdatepolicy) | no |  | Indicates the automatic update policy for a gateway.<br>`ALL_VERSIONS` - Enables regular gateway maintenance updates.<br>`EMERGENCY_VERSIONS_ONLY` - Disables regular gateway maintenance updates. The gateway will still receive emergency version updates on rare occasions if necessary to remedy highly critical security or durability issues. You will be notified before an emergency version update is applied. These updates are applied during your gateway's scheduled maintenance window. |

### StorageGatewayError

- Kind: structure
- Provides additional information about an error that was returned by the service. See the `errorCode` and `errorDetails` members for more information about the error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | Additional information about the error. |
| `errorDetails` | map<string, string> | no |  | Human-readable text that provides detail about the error that occurred. |

### StorediSCSIVolume

- Kind: structure
- Describes an iSCSI stored volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARN` | string | no | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the storage volume. |
| `VolumeId` | string | no | length 12..30 | The unique identifier of the volume, e.g., vol-AE4B946D. |
| `VolumeType` | string | no | length 3..100 | One of the VolumeType enumeration values describing the type of the volume. |
| `VolumeStatus` | string | no | length 3..50 | One of the VolumeStatus values that indicates the state of the storage volume. |
| `VolumeAttachmentStatus` | string | no | length 3..50 | A value that indicates whether a storage volume is attached to, detached from, or is in the process of detaching from a gateway. For more information, see [Moving your volumes to a different gateway](https://docs.aws.amazon.com/storagegateway/latest/userguide/managing-volumes.html#attach-detach-volume). |
| `VolumeSizeInBytes` | long | no | model default `0` | The size of the volume in bytes. |
| `VolumeProgress` | double | no |  | Represents the percentage complete if the volume is restoring or bootstrapping that represents the percent of data transferred. This field does not appear in the response if the stored volume is not restoring or bootstrapping. |
| `VolumeDiskId` | string | no | length 1..300 | The ID of the local disk that was specified in the CreateStorediSCSIVolume operation. |
| `SourceSnapshotId` | string | no | pattern `^\Asnap-([0-9A-Fa-f]{8}\|[0-9A-Fa-f]{17})\z$` | If the stored volume was created from a snapshot, this field contains the snapshot ID used, e.g. snap-78e22663. Otherwise, this field is not included. |
| `PreservedExistingData` | boolean | no | model default `false` | Indicates if when the stored volume was created, existing data on the underlying local disk was preserved.<br>Valid Values: `true` \| `false` |
| `VolumeiSCSIAttributes` | [VolumeiSCSIAttributes](shapes-1.md#volumeiscsiattributes) | no |  | An VolumeiSCSIAttributes object that represents a collection of iSCSI attributes for one stored volume. |
| `CreatedDate` | timestamp | no |  | The date the volume was created. Volumes created prior to March 28, 2017 don’t have this timestamp. |
| `VolumeUsedInBytes` | long | no |  | The size of the data stored on the volume in bytes. This value is calculated based on the number of blocks that are touched, instead of the actual amount of data written. This value can be useful for sequential write patterns but less accurate for random write patterns. `VolumeUsedInBytes` is different from the compressed size of the volume, which is the value that is used to calculate your bill.<br>Note:<br>This value is not available for volumes created prior to May 13, 2015, until you store data on the volume. |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` |  |
| `TargetName` | string | no | length 1..200; pattern `^[-\.;a-z0-9]+$` | The name of the iSCSI target used by an initiator to connect to a volume and used as a suffix for the target ARN. For example, specifying `TargetName` as myvolume results in the target ARN of `arn:aws:storagegateway:us-east-2:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume`. The target name must be unique across all volumes on a gateway.<br>If you don't specify a value, Storage Gateway uses the value that was previously used for this volume as the new target name. |

### Tag

- Kind: structure
- A key-value pair that helps you manage, filter, and search for your resource. Allowed characters: letters, white space, and numbers, representable in UTF-8, and the following characters: + - = . \_ : /.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Tag key. The key can't start with aws:. |
| `Value` | string | yes | length 0..256 | Value of the tag key. |

### Tape

- Kind: structure
- Describes a virtual tape object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TapeARN` | string | no | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the virtual tape. |
| `TapeBarcode` | string | no | length 5..16; pattern `^[A-Z0-9]*$` | The barcode that identifies a specific virtual tape. |
| `TapeCreatedDate` | timestamp | no |  | The date the virtual tape was created. |
| `TapeSizeInBytes` | long | no |  | The size, in bytes, of the virtual tape capacity. |
| `TapeStatus` | string | no |  | The current state of the virtual tape. |
| `VTLDevice` | string | no | length 50..500 | The virtual tape library (VTL) device that the virtual tape is associated with. |
| `Progress` | double | no |  | For archiving virtual tapes, indicates how much data remains to be uploaded before archiving is complete.<br>Range: 0 (not started) to 100 (complete). |
| `TapeUsedInBytes` | long | no |  | The size, in bytes, of data stored on the virtual tape.<br>Note:<br>This value is not available for tapes created prior to May 13, 2015. |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` |  |
| `PoolId` | string | no | length 1..100 | The ID of the pool that contains tapes that will be archived. The tapes in this pool are archived in the S3 storage class that is associated with the pool. When you use your backup application to eject the tape, the tape is archived directly into the storage class (S3 Glacier or S3 Glacier Deep Archive) that corresponds to the pool. |
| `Worm` | boolean | no | model default `false` | If the tape is archived as write-once-read-many (WORM), this value is `true`. |
| `RetentionStartDate` | timestamp | no |  | The date that the tape is first archived with tape retention lock enabled. |
| `PoolEntryDate` | timestamp | no |  | The date that the tape enters a custom tape pool. |

### TapeArchive

- Kind: structure
- Represents a virtual tape that is archived in the virtual tape shelf (VTS).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TapeARN` | string | no | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of an archived virtual tape. |
| `TapeBarcode` | string | no | length 5..16; pattern `^[A-Z0-9]*$` | The barcode that identifies the archived virtual tape. |
| `TapeCreatedDate` | timestamp | no |  | The date the virtual tape was created. |
| `TapeSizeInBytes` | long | no |  | The size, in bytes, of the archived virtual tape. |
| `CompletionTime` | timestamp | no |  | The time that the archiving of the virtual tape was completed.<br>The default timestamp format is in the ISO8601 extended YYYY-MM-DD'T'HH:MM:SS'Z' format. |
| `RetrievedTo` | string | no | length 50..500 | The Amazon Resource Name (ARN) of the tape gateway that the virtual tape is being retrieved to.<br>The virtual tape is retrieved from the virtual tape shelf (VTS). |
| `TapeStatus` | string | no |  | The current state of the archived virtual tape. |
| `TapeUsedInBytes` | long | no |  | The size, in bytes, of data stored on the virtual tape.<br>Note:<br>This value is not available for tapes created prior to May 13, 2015. |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` |  |
| `PoolId` | string | no | length 1..100 | The ID of the pool that was used to archive the tape. The tapes in this pool are archived in the S3 storage class that is associated with the pool. |
| `Worm` | boolean | no | model default `false` | Set to `true` if the archived tape is stored as write-once-read-many (WORM). |
| `RetentionStartDate` | timestamp | no |  | If the archived tape is subject to tape retention lock, the date that the archived tape started being retained. |
| `PoolEntryDate` | timestamp | no |  | The time that the tape entered the custom tape pool.<br>The default timestamp format is in the ISO8601 extended YYYY-MM-DD'T'HH:MM:SS'Z' format. |

### TapeInfo

- Kind: structure
- Describes a virtual tape.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TapeARN` | string | no | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of a virtual tape. |
| `TapeBarcode` | string | no | length 5..16; pattern `^[A-Z0-9]*$` | The barcode that identifies a specific virtual tape. |
| `TapeSizeInBytes` | long | no |  | The size, in bytes, of a virtual tape. |
| `TapeStatus` | string | no |  | The status of the tape. |
| `GatewayARN` | string | no | length 50..500 | The Amazon Resource Name (ARN) of the gateway. Use the ListGateways operation to return a list of gateways for your account and Amazon Web Services Region. |
| `PoolId` | string | no | length 1..100 | The ID of the pool that you want to add your tape to for archiving. The tape in this pool is archived in the S3 storage class that is associated with the pool. When you use your backup application to eject the tape, the tape is archived directly into the storage class (S3 Glacier or S3 Glacier Deep Archive) that corresponds to the pool. |
| `RetentionStartDate` | timestamp | no |  | The date that the tape became subject to tape retention lock. |
| `PoolEntryDate` | timestamp | no |  | The date that the tape entered the custom tape pool with tape retention lock enabled. |

### TapeRecoveryPointInfo

- Kind: structure
- Describes a recovery point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TapeARN` | string | no | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the virtual tape. |
| `TapeRecoveryPointTime` | timestamp | no |  | The time when the point-in-time view of the virtual tape was replicated for later recovery.<br>The default timestamp format of the tape recovery point time is in the ISO8601 extended YYYY-MM-DD'T'HH:MM:SS'Z' format. |
| `TapeSizeInBytes` | long | no |  | The size, in bytes, of the virtual tapes to recover. |
| `TapeStatus` | string | no |  | The status of the virtual tapes. |

### TapeStorageClass

- Kind: enum

| Value | Description |
|---|---|
| `DEEP_ARCHIVE` |  |
| `GLACIER` |  |

### VTLDevice

- Kind: structure
- Represents a device object associated with a tape gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VTLDeviceARN` | string | no | length 50..500 | Specifies the unique Amazon Resource Name (ARN) of the device (tape drive or media changer). |
| `VTLDeviceType` | string | no |  | Specifies the type of device that the VTL device emulates. |
| `VTLDeviceVendor` | string | no |  | Specifies the vendor of the device that the VTL device object emulates. |
| `VTLDeviceProductIdentifier` | string | no |  | Specifies the model number of device that the VTL device emulates. |
| `DeviceiSCSIAttributes` | [DeviceiSCSIAttributes](shapes-1.md#deviceiscsiattributes) | no |  | A list of iSCSI information about a VTL device. |

### VolumeInfo

- Kind: structure
- Describes a storage volume object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARN` | string | no | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) for the storage volume. For example, the following is a valid ARN:<br>`arn:aws:storagegateway:us-east-2:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB`<br>Valid Values: 50 to 500 lowercase letters, numbers, periods (.), and hyphens (-). |
| `VolumeId` | string | no | length 12..30 | The unique identifier assigned to the volume. This ID becomes part of the volume Amazon Resource Name (ARN), which you use as input for other operations.<br>Valid Values: 50 to 500 lowercase letters, numbers, periods (.), and hyphens (-). |
| `GatewayARN` | string | no | length 50..500 |  |
| `GatewayId` | string | no | length 12..30 | The unique identifier assigned to your gateway during activation. This ID becomes part of the gateway Amazon Resource Name (ARN), which you use as input for other operations.<br>Valid Values: 50 to 500 lowercase letters, numbers, periods (.), and hyphens (-). |
| `VolumeType` | string | no | length 3..100 | One of the VolumeType enumeration values describing the type of the volume. |
| `VolumeSizeInBytes` | long | no | model default `0` | The size of the volume in bytes.<br>Valid Values: 50 to 500 lowercase letters, numbers, periods (.), and hyphens (-). |
| `VolumeAttachmentStatus` | string | no | length 3..50 | One of the VolumeStatus values that indicates the state of the storage volume. |

### VolumeRecoveryPointInfo

- Kind: structure
- Describes a storage volume recovery point object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARN` | string | no | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume target. |
| `VolumeSizeInBytes` | long | no | model default `0` | The size of the volume in bytes. |
| `VolumeUsageInBytes` | long | no | model default `0` | The size of the data stored on the volume in bytes.<br>Note:<br>This value is not available for volumes created prior to May 13, 2015, until you store data on the volume. |
| `VolumeRecoveryPointTime` | string | no |  | The time the recovery point was taken. |

### VolumeiSCSIAttributes

- Kind: structure
- Lists iSCSI information about a volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetARN` | string | no | length 50..800 | The Amazon Resource Name (ARN) of the volume target. |
| `NetworkInterfaceId` | string | no |  | The network interface identifier. |
| `NetworkInterfacePort` | integer | no | model default `0` | The port used to communicate with iSCSI targets. |
| `LunNumber` | integer | no | range 1.. | The logical disk number. |
| `ChapEnabled` | boolean | no | model default `false` | Indicates whether mutual CHAP is enabled for the iSCSI target. |

## Notes

- Availability: the model description of the service `StorageGateway_20130630` says "Amazon FSx File Gateway is no longer available to new customers. Existing customers of FSx File Gateway can continue to use the service normally. For capabilities similar to FSx File Gateway, visit [this blog post](https://aws.amazon.com/blogs/storage/switch-your-file-share-access-from-amazon-fsx-file-gateway-to-amazon-fsx-for-windows-file-server/).".
- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/storage-gateway/service/2013-06-30/storage-gateway-2013-06-30.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `NFSFileShareInfo`: `KMSEncrypted` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "KMSEncrypted is deprecated, use EncryptionType instead.").
- Deprecated: members of the data type `SMBFileShareInfo`: `KMSEncrypted` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "KMSEncrypted is deprecated, use EncryptionType instead.").

## Related

- [README](README.md)

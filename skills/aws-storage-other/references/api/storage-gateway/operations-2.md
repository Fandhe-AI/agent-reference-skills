---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/storage-gateway/service/2013-06-30/storage-gateway-2013-06-30.json
---

# AWS Storage Gateway operations (storage-gateway) (part 2/3)

## Signature / Usage

Operations of `storage-gateway` (sdkId `Storage Gateway`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeGatewayInformation`

- Returns metadata about a gateway such as its name, network interfaces, time zone, status, and software version. To specify which gateway to describe, use the Amazon Resource Name (ARN) of the gateway in your request.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeGatewayInformation`
- CLI: `aws storagegateway describe-gateway-information`
- boto3: `describe_gateway_information` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeGatewayInformation`

Request (`DescribeGatewayInformationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`DescribeGatewayInformationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `GatewayId` | string | length 12..30 | The unique identifier assigned to your gateway during activation. This ID becomes part of the gateway Amazon Resource Name (ARN), which you use as input for other operations. |
| `GatewayName` | string |  | The name you configured for your gateway. |
| `GatewayTimezone` | string | length 3..10 | A value that indicates the time zone configured for the gateway. |
| `GatewayState` | string | length 2..25 | A value that indicates the operating state of the gateway. |
| `GatewayNetworkInterfaces` | list<[NetworkInterface](shapes-1.md#networkinterface)> |  | A NetworkInterface array that contains descriptions of the gateway network interfaces. |
| `GatewayType` | string | length 2..20 | The type of the gateway.<br>Important:<br>Amazon FSx File Gateway is no longer available to new customers. Existing customers of FSx File Gateway can continue to use the service normally. For capabilities similar to FSx File Gateway, visit [this blog post](https://aws.amazon.com/blogs/storage/switch-your-file-share-access-from-amazon-fsx-file-gateway-to-amazon-fsx-for-windows-file-server/). |
| `NextUpdateAvailabilityDate` | string | length 1..25 | The date on which an update to the gateway is available. This date is in the time zone of the gateway. If the gateway is not available for an update this field is not returned in the response. |
| `LastSoftwareUpdate` | string | length 1..25 | The date on which the last software update was applied to the gateway. If the gateway has never been updated, this field does not return a value in the response. This only only exist and returns once it have been chosen and set by the SGW service, based on the OS version of the gateway VM |
| `Ec2InstanceId` | string |  | The ID of the Amazon EC2 instance that was used to launch the gateway. |
| `Ec2InstanceRegion` | string |  | The Amazon Web Services Region where the Amazon EC2 instance is located. |
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | A list of up to 50 tags assigned to the gateway, sorted alphabetically by key name. Each tag is a key-value pair. For a gateway with more than 10 tags assigned, you can view all tags using the `ListTagsForResource` API operation. |
| `VPCEndpoint` | string |  | The configuration settings for the virtual private cloud (VPC) endpoint for your gateway. |
| `CloudWatchLogGroupARN` | string | length 0..562 | The Amazon Resource Name (ARN) of the Amazon CloudWatch log group that is used to monitor events in the gateway. This field only only exist and returns once it have been chosen and set by the SGW service, based on the OS version of the gateway VM |
| `HostEnvironment` | [HostEnvironment](shapes-1.md#hostenvironment) |  | The type of hardware or software platform on which the gateway is running.<br>Note:<br>Tape Gateway is no longer available on Snow Family devices. |
| `EndpointType` | string | length 4..8 | The type of endpoint for your gateway.<br>Valid Values: `STANDARD` \| `FIPS` |
| `SoftwareUpdatesEndDate` | string | length 1..25 | Date after which this gateway will not receive software updates for new features. |
| `DeprecationDate` | string | length 1..25 | Date after which this gateway will not receive software updates for new features and bug fixes. |
| `GatewayCapacity` | [GatewayCapacity](shapes-1.md#gatewaycapacity) |  | Specifies the size of the gateway's metadata cache. |
| `SupportedGatewayCapacities` | list<[GatewayCapacity](shapes-1.md#gatewaycapacity)> |  | A list of the metadata cache sizes that the gateway can support based on its current hardware specifications. |
| `HostEnvironmentId` | string | length 1..1024 | A unique identifier for the specific instance of the host platform running the gateway. This value is only available for certain host environments, and its format depends on the host environment type. |
| `SoftwareVersion` | string |  | The version number of the software running on the gateway appliance. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DescribeGatewayInformation`, lines 3978-3999 of the model file, verbatim): To describe metadata about the gateway

```json
          {
            "title": "To describe metadata about the gateway",
            "documentation": "Returns metadata about a gateway such as its name, network interfaces, configured time zone, and the state (whether the gateway is running or not).",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "GatewayId": "sgw-AABB1122",
              "GatewayName": "My_Gateway",
              "GatewayTimezone": "GMT-8:00",
              "GatewayState": "STATE_RUNNING",
              "GatewayNetworkInterfaces": [
                {
                  "Ipv4Address": "10.35.69.216"
                }
              ],
              "GatewayType": "STORED",
              "NextUpdateAvailabilityDate": "2017-01-02T16:00:00",
              "LastSoftwareUpdate": "2016-01-02T16:00:00"
            }
          }
```

### `DescribeMaintenanceStartTime`

- Returns your gateway's maintenance window schedule information, with values for monthly or weekly cadence, specific day and time to begin maintenance, and which types of updates to apply. Time values returned are for the gateway's time zone.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeMaintenanceStartTime`
- CLI: `aws storagegateway describe-maintenance-start-time`
- boto3: `describe_maintenance_start_time` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeMaintenanceStartTime`

Request (`DescribeMaintenanceStartTimeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`DescribeMaintenanceStartTimeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `HourOfDay` | integer | range 0..23 | The hour component of the maintenance start time represented as hh, where hh is the hour (0 to 23). The hour of the day is in the time zone of the gateway. |
| `MinuteOfHour` | integer | range 0..59 | The minute component of the maintenance start time represented as mm, where mm is the minute (0 to 59). The minute of the hour is in the time zone of the gateway. |
| `DayOfWeek` | integer | range 0..6 | An ordinal number between 0 and 6 that represents the day of the week, where 0 represents Sunday and 6 represents Saturday. The day of week is in the time zone of the gateway. |
| `DayOfMonth` | integer | range 1..28 | The day of the month component of the maintenance start time represented as an ordinal number from 1 to 28, where 1 represents the first day of the month. It is not possible to set the maintenance schedule to start on days 29 through 31. |
| `Timezone` | string | length 3..10 | A value that indicates the time zone that is set for the gateway. The start time and day of week specified should be in the time zone of the gateway. |
| `SoftwareUpdatePreferences` | [SoftwareUpdatePreferences](shapes-1.md#softwareupdatepreferences) |  | A set of variables indicating the software update preferences for the gateway.<br>Includes `AutomaticUpdatePolicy` parameter with the following inputs:<br>`ALL_VERSIONS` - Enables regular gateway maintenance updates.<br>`EMERGENCY_VERSIONS_ONLY` - Disables regular gateway maintenance updates. The gateway will still receive emergency version updates on rare occasions if necessary to remedy highly critical security or durability issues. You will be notified before an emergency version update is applied. These updates are applied during your gateway's scheduled maintenance window. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DescribeMaintenanceStartTime`, lines 4175-4188 of the model file, verbatim): To describe gateway's maintenance start time

```json
          {
            "title": "To describe gateway's maintenance start time",
            "documentation": "Returns your gateway's weekly maintenance start time including the day and time of the week.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "HourOfDay": 15,
              "MinuteOfHour": 35,
              "DayOfWeek": 2,
              "Timezone": "GMT+7:00"
            }
          }
```

### `DescribeNFSFileShares`

- Gets a description for one or more Network File System (NFS) file shares from an S3 File Gateway. This operation is only supported for S3 File Gateways.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeNFSFileShares`
- CLI: `aws storagegateway describe-nfs-file-shares`
- boto3: `describe_nfs_file_shares` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeNFSFileShares`

Request (`DescribeNFSFileSharesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileShareARNList` | list<string> | yes | length 1..10 | An array containing the Amazon Resource Name (ARN) of each file share to be described. |

Response (`DescribeNFSFileSharesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NFSFileShareInfoList` | list<[NFSFileShareInfo](shapes-1.md#nfsfileshareinfo)> |  | An array containing a description for each requested file share. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DescribeSMBFileShares`

- Gets a description for one or more Server Message Block (SMB) file shares from a S3 File Gateway. This operation is only supported for S3 File Gateways.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeSMBFileShares`
- CLI: `aws storagegateway describe-smb-file-shares`
- boto3: `describe_smb_file_shares` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeSMBFileShares`

Request (`DescribeSMBFileSharesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileShareARNList` | list<string> | yes | length 1..10 | An array containing the Amazon Resource Name (ARN) of each file share to be described. |

Response (`DescribeSMBFileSharesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SMBFileShareInfoList` | list<[SMBFileShareInfo](shapes-1.md#smbfileshareinfo)> |  | An array containing a description for each requested file share. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DescribeSMBSettings`

- Gets a description of a Server Message Block (SMB) file share settings from a file gateway. This operation is only supported for file gateways.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeSMBSettings`
- CLI: `aws storagegateway describe-smb-settings`
- boto3: `describe_smb_settings` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeSMBSettings`

Request (`DescribeSMBSettingsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`DescribeSMBSettingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `DomainName` | string | length 1..1024; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+$` | The name of the domain that the gateway is joined to. |
| `ActiveDirectoryStatus` | [ActiveDirectoryStatus](shapes-1.md#activedirectorystatus) |  | Indicates the status of a gateway that is a member of the Active Directory domain.<br>Note:<br>This field is only used as part of a `JoinDomain` request. It is not affected by Active Directory connectivity changes that occur after the `JoinDomain` request succeeds.<br>- `ACCESS_DENIED`: Indicates that the `JoinDomain` operation failed due to an authentication error.<br>- `DETACHED`: Indicates that gateway is not joined to a domain.<br>- `JOINED`: Indicates that the gateway has successfully joined a domain.<br>- `JOINING`: Indicates that a `JoinDomain` operation is in progress.<br>- `NETWORK_ERROR`: Indicates that `JoinDomain` operation failed due to a network or connectivity error.<br>- `TIMEOUT`: Indicates that the `JoinDomain` operation failed because the operation didn't complete within the allotted time.<br>- `UNKNOWN_ERROR`: Indicates that the `JoinDomain` operation failed due to another type of error. |
| `SMBGuestPasswordSet` | boolean |  | This value is `true` if a password for the guest user `smbguest` is set, otherwise `false`. Only supported for S3 File Gateways.<br>Valid Values: `true` \| `false` |
| `SMBSecurityStrategy` | [SMBSecurityStrategy](shapes-1.md#smbsecuritystrategy) |  | The type of security strategy that was specified for file gateway.<br>- `ClientSpecified`: If you choose this option, requests are established based on what is negotiated by the client. This option is recommended when you want to maximize compatibility across different clients in your environment. Supported only for S3 File Gateway.<br>- `MandatorySigning`: If you choose this option, File Gateway only allows connections from SMBv2 or SMBv3 clients that have signing turned on. This option works with SMB clients on Microsoft Windows Vista, Windows Server 2008, or later.<br>- `MandatoryEncryption`: If you choose this option, File Gateway only allows connections from SMBv3 clients that have encryption turned on. Both 256-bit and 128-bit algorithms are allowed. This option is recommended for environments that handle sensitive data. It works with SMB clients on Microsoft Windows 8, Windows Server 2012, or later.<br>- `MandatoryEncryptionNoAes128`: If you choose this option, File Gateway only allows connections from SMBv3 clients that use 256-bit AES encryption algorithms. 128-bit algorithms are not allowed. This option is recommended for environments that handle sensitive data. It works with SMB clients on Microsoft Windows 8, Windows Server 2012, or later. |
| `FileSharesVisible` | boolean |  | The shares on this gateway appear when listing shares. Only supported for S3 File Gateways. |
| `SMBLocalGroups` | [SMBLocalGroups](shapes-1.md#smblocalgroups) |  | A list of Active Directory users and groups that have special permissions for SMB file shares on the gateway. |
| `SMBLdapsSettings` | [SMBLdapsSettings](shapes-1.md#smbldapssettings) |  | The transport that is set for the gateway's communication with your Active Directory domain controllers, and details of the certificates in the certificate authority (CA) certificate bundle that the gateway stores for LDAPS. Only supported for Amazon S3 File Gateways. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DescribeSnapshotSchedule`

- Describes the snapshot schedule for the specified gateway volume. The snapshot schedule information includes intervals at which snapshots are automatically initiated on the volume. This operation is only supported in the cached volume and stored volume types.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeSnapshotSchedule`
- CLI: `aws storagegateway describe-snapshot-schedule`
- boto3: `describe_snapshot_schedule` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeSnapshotSchedule`

Request (`DescribeSnapshotScheduleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume. Use the ListVolumes operation to return a list of gateway volumes. |

Response (`DescribeSnapshotScheduleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume that was specified in the request. |
| `StartAt` | integer | range 0..23 | The hour of the day at which the snapshot schedule begins represented as hh, where hh is the hour (0 to 23). The hour of the day is in the time zone of the gateway. |
| `RecurrenceInHours` | integer | range 1..24 | The number of hours between snapshots. |
| `Description` | string | length 1..255 | The snapshot description. |
| `Timezone` | string | length 3..10 | A value that indicates the time zone of the gateway. |
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | A list of up to 50 tags assigned to the snapshot schedule, sorted alphabetically by key name. Each tag is a key-value pair. For a gateway with more than 10 tags assigned, you can view all tags using the `ListTagsForResource` API operation. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DescribeSnapshotSchedule`, lines 4463-4476 of the model file, verbatim): To describe snapshot schedule for gateway volume

```json
          {
            "title": "To describe snapshot schedule for gateway volume",
            "documentation": "Describes the snapshot schedule for the specified gateway volume including intervals at which snapshots are automatically initiated.",
            "input": {
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB"
            },
            "output": {
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB",
              "StartAt": 6,
              "RecurrenceInHours": 24,
              "Description": "sgw-AABB1122:vol-AABB1122:Schedule",
              "Timezone": "GMT+7:00"
            }
          }
```

### `DescribeStorediSCSIVolumes`

- Returns the description of the gateway volumes specified in the request. The list of gateway volumes in the request must be from one gateway. In the response, Storage Gateway returns volume information sorted by volume ARNs. This operation is only supported in stored volume gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeStorediSCSIVolumes`
- CLI: `aws storagegateway describe-stored-iscsi-volumes`
- boto3: `describe_stored_iscsi_volumes` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeStorediSCSIVolumes`

Request (`DescribeStorediSCSIVolumesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARNs` | list<string> | yes |  | An array of strings where each string represents the Amazon Resource Name (ARN) of a stored volume. All of the specified stored volumes must be from the same gateway. Use ListVolumes to get volume ARNs for a gateway. |

Response (`DescribeStorediSCSIVolumesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StorediSCSIVolumes` | list<[StorediSCSIVolume](shapes-1.md#storediscsivolume)> |  | Describes a single unit of output from DescribeStorediSCSIVolumes. The following fields are returned:<br>- `ChapEnabled`: Indicates whether mutual CHAP is enabled for the iSCSI target.<br>- `LunNumber`: The logical disk number.<br>- `NetworkInterfaceId`: The network interface ID of the stored volume that initiator use to map the stored volume as an iSCSI target.<br>- `NetworkInterfacePort`: The port used to communicate with iSCSI targets.<br>- `PreservedExistingData`: Indicates when the stored volume was created, existing data on the underlying local disk was preserved.<br>- `SourceSnapshotId`: If the stored volume was created from a snapshot, this field contains the snapshot ID used, e.g. `snap-1122aabb`. Otherwise, this field is not included.<br>- `StorediSCSIVolumes`: An array of StorediSCSIVolume objects where each object contains metadata about one stored volume.<br>- `TargetARN`: The Amazon Resource Name (ARN) of the volume target.<br>- `VolumeARN`: The Amazon Resource Name (ARN) of the stored volume.<br>- `VolumeDiskId`: The disk ID of the local disk that was specified in the CreateStorediSCSIVolume operation.<br>- `VolumeId`: The unique identifier of the storage volume, e.g. `vol-1122AABB`.<br>- `VolumeiSCSIAttributes`: An VolumeiSCSIAttributes object that represents a collection of iSCSI attributes for one stored volume.<br>- `VolumeProgress`: Represents the percentage complete if the volume is restoring or bootstrapping that represents the percent of data transferred. This field does not appear in the response if the stored volume is not restoring or bootstrapping.<br>- `VolumeSizeInBytes`: The size of the volume in bytes.<br>- `VolumeStatus`: One of the `VolumeStatus` values that indicates the state of the volume.<br>- `VolumeType`: One of the enumeration values describing the type of the volume. Currently, only `STORED` volumes are supported. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DescribeStorediSCSIVolumes`, lines 4559-4586 of the model file, verbatim): To describe the volumes of a gateway

```json
          {
            "title": "To describe the volumes of a gateway",
            "documentation": "Returns the description of the gateway volumes specified in the request belonging to the same gateway.",
            "input": {
              "VolumeARNs": [
                "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB"
              ]
            },
            "output": {
              "StorediSCSIVolumes": [
                {
                  "VolumeiSCSIAttributes": {
                    "ChapEnabled": true,
                    "NetworkInterfaceId": "10.243.43.207",
                    "NetworkInterfacePort": 3260,
                    "TargetARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume"
                  },
                  "PreservedExistingData": false,
                  "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB",
                  "VolumeDiskId": "pci-0000:03:00.0-scsi-0:0:0:0",
                  "VolumeId": "vol-1122AABB",
                  "VolumeProgress": 23.7,
                  "VolumeSizeInBytes": 1099511627776,
                  "VolumeStatus": "BOOTSTRAPPING"
                }
              ]
            }
          }
```

### `DescribeTapeArchives`

- Returns a description of specified virtual tapes in the virtual tape shelf (VTS). This operation is only supported in the tape gateway type.<br>If a specific `TapeARN` is not specified, Storage Gateway returns a description of all virtual tapes found in the VTS associated with your account.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeTapeArchives`
- CLI: `aws storagegateway describe-tape-archives`
- boto3: `describe_tape_archives` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeTapeArchives`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `TapeArchives`, pageSize `Limit`

Request (`DescribeTapeArchivesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TapeARNs` | list<string> | no |  | Specifies one or more unique Amazon Resource Names (ARNs) that represent the virtual tapes you want to describe. |
| `Marker` | string | no | length 1..2000 | An opaque string that indicates the position at which to begin describing virtual tapes. |
| `Limit` | integer | no | range 1.. | Specifies that the number of virtual tapes described be limited to the specified number. |

Response (`DescribeTapeArchivesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TapeArchives` | list<[TapeArchive](shapes-1.md#tapearchive)> |  | An array of virtual tape objects in the virtual tape shelf (VTS). The description includes of the Amazon Resource Name (ARN) of the virtual tapes. The information returned includes the Amazon Resource Names (ARNs) of the tapes, size of the tapes, status of the tapes, progress of the description, and tape barcode. |
| `Marker` | string | length 1..2000 | An opaque string that indicates the position at which the virtual tapes that were fetched for description ended. Use this marker in your next request to fetch the next set of virtual tapes in the virtual tape shelf (VTS). If there are no more virtual tapes to describe, this field does not appear in the response. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DescribeTapeRecoveryPoints`

- Returns a list of virtual tape recovery points that are available for the specified tape gateway.<br>A recovery point is a point-in-time view of a virtual tape at which all the data on the virtual tape is consistent. If your gateway crashes, virtual tapes that have recovery points can be recovered to a new gateway. This operation is only supported in the tape gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeTapeRecoveryPoints`
- CLI: `aws storagegateway describe-tape-recovery-points`
- boto3: `describe_tape_recovery_points` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeTapeRecoveryPoints`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `TapeRecoveryPointInfos`, pageSize `Limit`

Request (`DescribeTapeRecoveryPointsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `Marker` | string | no | length 1..2000 | An opaque string that indicates the position at which to begin describing the virtual tape recovery points. |
| `Limit` | integer | no | range 1.. | Specifies that the number of virtual tape recovery points that are described be limited to the specified number. |

Response (`DescribeTapeRecoveryPointsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `TapeRecoveryPointInfos` | list<[TapeRecoveryPointInfo](shapes-1.md#taperecoverypointinfo)> |  | An array of TapeRecoveryPointInfos that are available for the specified gateway. |
| `Marker` | string | length 1..2000 | An opaque string that indicates the position at which the virtual tape recovery points that were listed for description ended.<br>Use this marker in your next request to list the next set of virtual tape recovery points in the list. If there are no more recovery points to describe, this field does not appear in the response. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DescribeTapes`

- Returns a description of virtual tapes that correspond to the specified Amazon Resource Names (ARNs). If `TapeARN` is not specified, returns a description of the virtual tapes associated with the specified gateway. This operation is only supported for the tape gateway type.<br>The operation supports pagination. By default, the operation returns a maximum of up to 100 tapes. You can optionally specify the `Limit` field in the body to limit the number of tapes in the response. If the number of tapes returned in the response is truncated, the response includes a `Marker` field. You can use this `Marker` value in your subsequent request to retrieve the next set of tapes.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeTapes`
- CLI: `aws storagegateway describe-tapes`
- boto3: `describe_tapes` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeTapes`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Tapes`, pageSize `Limit`

Request (`DescribeTapesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `TapeARNs` | list<string> | no |  | Specifies one or more unique Amazon Resource Names (ARNs) that represent the virtual tapes you want to describe. If this parameter is not specified, Tape gateway returns a description of all virtual tapes associated with the specified gateway. |
| `Marker` | string | no | length 1..2000 | A marker value, obtained in a previous call to `DescribeTapes`. This marker indicates which page of results to retrieve.<br>If not specified, the first page of results is retrieved. |
| `Limit` | integer | no | range 1.. | Specifies that the number of virtual tapes described be limited to the specified number.<br>Note:<br>Amazon Web Services may impose its own limit, if this field is not set. |

Response (`DescribeTapesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tapes` | list<[Tape](shapes-1.md#tape)> |  | An array of virtual tape descriptions. |
| `Marker` | string | length 1..2000 | An opaque string that can be used as part of a subsequent `DescribeTapes` call to retrieve the next page of results.<br>If a response does not contain a marker, then there are no more results to be retrieved. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DescribeTapes`, lines 4790-4819 of the model file, verbatim): To describe virtual tape(s) associated with gateway

```json
          {
            "title": "To describe virtual tape(s) associated with gateway",
            "documentation": "Returns a description of the specified Amazon Resource Name (ARN) of virtual tapes. If a TapeARN is not specified, returns a description of all virtual tapes.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B",
              "TapeARNs": [
                "arn:aws:storagegateway:us-east-1:999999999999:tape/TEST04A2A1",
                "arn:aws:storagegateway:us-east-1:999999999999:tape/TEST05A2A0"
              ],
              "Marker": "1",
              "Limit": 2
            },
            "output": {
              "Tapes": [
                {
                  "TapeARN": "arn:aws:storagegateway:us-east-1:999999999999:tape/TEST04A2A1",
                  "TapeBarcode": "TEST04A2A1",
                  "TapeSizeInBytes": 107374182400,
                  "TapeStatus": "AVAILABLE"
                },
                {
                  "TapeARN": "arn:aws:storagegateway:us-east-1:999999999999:tape/TEST05A2A0",
                  "TapeBarcode": "TEST05A2A0",
                  "TapeSizeInBytes": 107374182400,
                  "TapeStatus": "AVAILABLE"
                }
              ],
              "Marker": "1"
            }
          }
```

### `DescribeUploadBuffer`

- Returns information about the upload buffer of a gateway. This operation is supported for the stored volume, cached volume, and tape gateway types.<br>The response includes disk IDs that are configured as upload buffer space, and it includes the amount of upload buffer space allocated and used.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeUploadBuffer`
- CLI: `aws storagegateway describe-upload-buffer`
- boto3: `describe_upload_buffer` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeUploadBuffer`

Request (`DescribeUploadBufferInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`DescribeUploadBufferOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `DiskIds` | list<string> |  | An array of the gateway's local disk IDs that are configured as working storage. Each local disk ID is specified as a string (minimum length of 1 and maximum length of 300). If no local disks are configured as working storage, then the DiskIds array is empty. |
| `UploadBufferUsedInBytes` | long | model default `0` | The total number of bytes being used in the gateway's upload buffer. |
| `UploadBufferAllocatedInBytes` | long | model default `0` | The total number of bytes allocated in the gateway's as upload buffer. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DescribeUploadBuffer`, lines 4902-4917 of the model file, verbatim): To describe upload buffer of a gateway

```json
          {
            "title": "To describe upload buffer of a gateway",
            "documentation": "Returns information about the upload buffer of a gateway including disk IDs and the amount of upload buffer space allocated and used.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "DiskIds": [
                "pci-0000:03:00.0-scsi-0:0:0:0",
                "pci-0000:04:00.0-scsi-0:1:0:0"
              ],
              "UploadBufferUsedInBytes": 0,
              "UploadBufferAllocatedInBytes": 161061273600
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeUploadBuffer`, lines 4918-4933 of the model file, verbatim): To describe upload buffer of gateway

```json
          {
            "title": "To describe upload buffer of gateway",
            "documentation": "Returns information about the upload buffer of a gateway including disk IDs and the amount of upload buffer space allocated/used.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "DiskIds": [
                "pci-0000:03:00.0-scsi-0:0:0:0",
                "pci-0000:04:00.0-scsi-0:1:0:0"
              ],
              "UploadBufferUsedInBytes": 161061273600,
              "UploadBufferAllocatedInBytes": 0
            }
          }
```

### `DescribeVTLDevices`

- Returns a description of virtual tape library (VTL) devices for the specified tape gateway. In the response, Storage Gateway returns VTL device information.<br>This operation is only supported in the tape gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeVTLDevices`
- CLI: `aws storagegateway describe-vtl-devices`
- boto3: `describe_vtl_devices` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeVTLDevices`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `VTLDevices`, pageSize `Limit`

Request (`DescribeVTLDevicesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `VTLDeviceARNs` | list<string> | no |  | An array of strings, where each string represents the Amazon Resource Name (ARN) of a VTL device.<br>Note:<br>All of the specified VTL devices must be from the same gateway. If no VTL devices are specified, the result will contain all devices on the specified gateway. |
| `Marker` | string | no | length 1..2000 | An opaque string that indicates the position at which to begin describing the VTL devices. |
| `Limit` | integer | no | range 1.. | Specifies that the number of VTL devices described be limited to the specified number. |

Response (`DescribeVTLDevicesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `VTLDevices` | list<[VTLDevice](shapes-1.md#vtldevice)> |  | An array of VTL device objects composed of the Amazon Resource Name (ARN) of the VTL devices. |
| `Marker` | string | length 1..2000 | An opaque string that indicates the position at which the VTL devices that were fetched for description ended. Use the marker in your next request to fetch the next set of VTL devices in the list. If there are no more VTL devices to describe, this field does not appear in the response. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DescribeVTLDevices`, lines 5001-5052 of the model file, verbatim): To describe virtual tape library (VTL) devices of a single gateway

```json
          {
            "title": "To describe virtual tape library (VTL) devices of a single gateway",
            "documentation": "Returns a description of virtual tape library (VTL) devices for the specified gateway.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B",
              "VTLDeviceARNs": [],
              "Marker": "1",
              "Limit": 123
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B",
              "VTLDevices": [
                {
                  "DeviceiSCSIAttributes": {
                    "ChapEnabled": false,
                    "NetworkInterfaceId": "10.243.43.207",
                    "NetworkInterfacePort": 3260,
                    "TargetARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:sgw-1fad4876-mediachanger"
                  },
                  "VTLDeviceARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B/device/AMZN_SGW-1FAD4876_MEDIACHANGER_00001",
                  "VTLDeviceProductIdentifier": "L700",
                  "VTLDeviceType": "Medium Changer",
                  "VTLDeviceVendor": "STK"
                },
                {
                  "DeviceiSCSIAttributes": {
                    "ChapEnabled": false,
                    "NetworkInterfaceId": "10.243.43.209",
                    "NetworkInterfacePort": 3260,
                    "TargetARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:sgw-1fad4876-tapedrive-01"
                  },
                  "VTLDeviceARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B/device/AMZN_SGW-1FAD4876_TAPEDRIVE_00001",
                  "VTLDeviceProductIdentifier": "ULT3580-TD5",
                  "VTLDeviceType": "Tape Drive",
                  "VTLDeviceVendor": "IBM"
                },
                {
                  "DeviceiSCSIAttributes": {
                    "ChapEnabled": false,
                    "NetworkInterfaceId": "10.243.43.209",
                    "NetworkInterfacePort": 3260,
                    "TargetARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:sgw-1fad4876-tapedrive-02"
                  },
                  "VTLDeviceARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B/device/AMZN_SGW-1FAD4876_TAPEDRIVE_00002",
                  "VTLDeviceProductIdentifier": "ULT3580-TD5",
                  "VTLDeviceType": "Tape Drive",
                  "VTLDeviceVendor": "IBM"
                }
              ],
              "Marker": "1"
            }
          }
```

### `DescribeWorkingStorage`

- Returns information about the working storage of a gateway. This operation is only supported in the stored volumes gateway type. This operation is deprecated in cached volumes API version (20120630). Use DescribeUploadBuffer instead.<br>Note:<br>Working storage is also referred to as upload buffer. You can also use the DescribeUploadBuffer operation to add upload buffer to a stored volume gateway.<br>The response includes disk IDs that are configured as working storage, and it includes the amount of working storage allocated and used.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeWorkingStorage`
- CLI: `aws storagegateway describe-working-storage`
- boto3: `describe_working_storage` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeWorkingStorage`

Request (`DescribeWorkingStorageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`DescribeWorkingStorageOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `DiskIds` | list<string> |  | An array of the gateway's local disk IDs that are configured as working storage. Each local disk ID is specified as a string (minimum length of 1 and maximum length of 300). If no local disks are configured as working storage, then the DiskIds array is empty. |
| `WorkingStorageUsedInBytes` | long | model default `0` | The total working storage in bytes in use by the gateway. If no working storage is configured for the gateway, this field returns 0. |
| `WorkingStorageAllocatedInBytes` | long | model default `0` | The total working storage in bytes allocated for the gateway. If no working storage is configured for the gateway, this field returns 0. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DescribeWorkingStorage`, lines 5138-5153 of the model file, verbatim): To describe the working storage of a gateway [Depreciated]

```json
          {
            "title": "To describe the working storage of a gateway [Depreciated]",
            "documentation": "This operation is supported only for the gateway-stored volume architecture. This operation is deprecated in cached-volumes API version (20120630). Use DescribeUploadBuffer instead.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "DiskIds": [
                "pci-0000:03:00.0-scsi-0:0:0:0",
                "pci-0000:03:00.0-scsi-0:0:1:0"
              ],
              "WorkingStorageUsedInBytes": 789207040,
              "WorkingStorageAllocatedInBytes": 2199023255552
            }
          }
```

### `DetachVolume`

- Disconnects a volume from an iSCSI connection and then detaches the volume from the specified gateway. Detaching and attaching a volume enables you to recover your data from one gateway to a different gateway without creating a snapshot. It also makes it easier to move your volumes from an on-premises gateway to a gateway hosted on an Amazon EC2 instance. This operation is only supported in the volume gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DetachVolume`
- CLI: `aws storagegateway detach-volume`
- boto3: `detach_volume` (client `storagegateway`)
- IAM actions: `storagegateway:DetachVolume`

Request (`DetachVolumeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume to detach from the gateway. |
| `ForceDetach` | boolean | no |  | Set to `true` to forcibly remove the iSCSI connection of the target volume and detach the volume. The default is `false`. If this value is set to `false`, you must manually disconnect the iSCSI connection from the target volume.<br>Valid Values: `true` \| `false` |

Response (`DetachVolumeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume that was detached. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DisableGateway`

- Disables a tape gateway when the gateway is no longer functioning. For example, if your gateway VM is damaged, you can disable the gateway so you can recover virtual tapes.<br>Use this operation for a tape gateway that is not reachable or not functioning. This operation is only supported in the tape gateway type.<br>Important:<br>After a gateway is disabled, it cannot be enabled.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DisableGateway`
- CLI: `aws storagegateway disable-gateway`
- boto3: `disable_gateway` (client `storagegateway`)
- IAM actions: `storagegateway:DisableGateway`

Request (`DisableGatewayInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`DisableGatewayOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 | The unique Amazon Resource Name (ARN) of the disabled gateway. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DisableGateway`, lines 5332-5341 of the model file, verbatim): To disable a gateway when it is no longer functioning

```json
          {
            "title": "To disable a gateway when it is no longer functioning",
            "documentation": "Disables a gateway when the gateway is no longer functioning. Use this operation for a gateway-VTL that is not reachable or not functioning.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            }
          }
```

### `DisassociateFileSystem`

- Disassociates an Amazon FSx file system from the specified gateway. After the disassociation process finishes, the gateway can no longer access the Amazon FSx file system. This operation is only supported in the FSx File Gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DisassociateFileSystem`
- CLI: `aws storagegateway disassociate-file-system`
- boto3: `disassociate_file_system` (client `storagegateway`)
- IAM actions: `storagegateway:DisassociateFileSystem`

Request (`DisassociateFileSystemInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemAssociationARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the file system association to be deleted. |
| `ForceDelete` | boolean | no | model default `false` | If this value is set to true, the operation disassociates an Amazon FSx file system immediately. It ends all data uploads to the file system, and the file system association enters the `FORCE_DELETING` status. If this value is set to false, the Amazon FSx file system does not disassociate until all data is uploaded. |

Response (`DisassociateFileSystemOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileSystemAssociationARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the deleted file system association. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `EvictFilesFailingUpload`

- Starts a process that cleans the specified file share's cache of file entries that are failing upload to Amazon S3. This API operation reports success if the request is received with valid arguments, and there are no other cache clean operations currently in-progress for the specified file share. After a successful request, the cache clean operation occurs asynchronously and reports progress using CloudWatch logs and notifications.<br>Important:<br>If `ForceRemove` is set to `True`, the cache clean operation will delete file data from the gateway which might otherwise be recoverable. We recommend using this operation only after all other methods to clear files failing upload have been exhausted, and if your business need outweighs the potential data loss.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.EvictFilesFailingUpload`
- CLI: `aws storagegateway evict-files-failing-upload`
- boto3: `evict_files_failing_upload` (client `storagegateway`)
- IAM actions: `storagegateway:EvictFilesFailingUpload`

Request (`EvictFilesFailingUploadInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileShareARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the file share for which you want to start the cache clean operation. |
| `ForceRemove` | boolean | no | model default `false` | Specifies whether cache entries with full or partial file data currently stored on the gateway will be forcibly removed by the cache clean operation.<br>Valid arguments:<br>- `False` - The cache clean operation skips cache entries failing upload if they are associated with data currently stored on the gateway. This preserves the cached data.<br>- `True` - The cache clean operation removes cache entries failing upload even if they are associated with data currently stored on the gateway. This deletes the cached data.<br>Important:<br>If `ForceRemove` is set to `True`, the cache clean operation will delete file data from the gateway which might otherwise be recoverable. |

Response (`EvictFilesFailingUploadOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NotificationId` | string |  | The randomly generated ID of the CloudWatch notification associated with the cache clean operation. This ID is in UUID format. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `JoinDomain`

- Adds a file gateway to an Active Directory domain. This operation is only supported for file gateways that support the SMB file protocol.<br>Note:<br>Joining a domain creates an Active Directory computer account in the default organizational unit, using the gateway's Gateway ID as the account name (for example, SGW-1234ADE). If your Active Directory environment requires that you pre-stage accounts to facilitate the join domain process, you will need to create this account ahead of time.<br>To create the gateway's computer account in an organizational unit other than the default, you must specify the organizational unit when joining the domain.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.JoinDomain`
- CLI: `aws storagegateway join-domain`
- boto3: `join_domain` (client `storagegateway`)
- IAM actions: `storagegateway:JoinDomain`

Request (`JoinDomainInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the gateway. Use the `ListGateways` operation to return a list of gateways for your account and Amazon Web Services Region. |
| `DomainName` | string | yes | length 1..1024; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+$` | The name of the domain that you want the gateway to join. |
| `OrganizationalUnit` | string | no | length 1..1024 | The organizational unit (OU) is a container in an Active Directory that can hold users, groups, computers, and other OUs and this parameter specifies the OU that the gateway will join within the AD domain. |
| `DomainControllers` | list<string> | no |  | List of IP addresses, NetBIOS names, or host names of your domain server. If you need to specify the port number include it after the colon (“:”). For example, `mydc.mydomain.com:389`.<br>Note:<br>S3 File Gateway supports IPv6 addresses in addition to IPv4 and other existing formats.<br>FSx File Gateway does not support IPv6. |
| `TimeoutInSeconds` | integer | no | range 0..3600 | Specifies the time in seconds, in which the `JoinDomain` operation must complete. The default is 20 seconds. |
| `UserName` | string | yes | length 1..1024; pattern `^\w[\w\.\- ]*$` | Sets the user name of user who has permission to add the gateway to the Active Directory domain. The domain user account should be enabled to join computers to the domain. For example, you can use the domain administrator account or an account with delegated permissions to join computers to the domain. |
| `Password` | string | yes | length 1..1024; pattern `^[ -~]+$`; sensitive | Sets the password of the user who has permission to add the gateway to the Active Directory domain. |

Response (`JoinDomainOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 | The unique Amazon Resource Name (ARN) of the gateway that joined the domain. |
| `ActiveDirectoryStatus` | [ActiveDirectoryStatus](shapes-1.md#activedirectorystatus) |  | Indicates the status of the gateway as a member of the Active Directory domain.<br>Note:<br>This field is only used as part of a `JoinDomain` request. It is not affected by Active Directory connectivity changes that occur after the `JoinDomain` request succeeds.<br>- `ACCESS_DENIED`: Indicates that the `JoinDomain` operation failed due to an authentication error.<br>- `DETACHED`: Indicates that gateway is not joined to a domain.<br>- `JOINED`: Indicates that the gateway has successfully joined a domain.<br>- `JOINING`: Indicates that a `JoinDomain` operation is in progress.<br>- `INSUFFICIENT_PERMISSIONS`: Indicates that the `JoinDomain` operation failed because the specified user lacks the necessary permissions to join the domain.<br>- `NETWORK_ERROR`: Indicates that `JoinDomain` operation failed due to a network or connectivity error.<br>- `TIMEOUT`: Indicates that the `JoinDomain` operation failed because the operation didn't complete within the allotted time.<br>- `UNKNOWN_ERROR`: Indicates that the `JoinDomain` operation failed due to another type of error. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `ListAutomaticTapeCreationPolicies`

- Lists the automatic tape creation policies for a gateway. If there are no automatic tape creation policies for the gateway, it returns an empty list.<br>This operation is only supported for tape gateways.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ListAutomaticTapeCreationPolicies`
- CLI: `aws storagegateway list-automatic-tape-creation-policies`
- boto3: `list_automatic_tape_creation_policies` (client `storagegateway`)
- IAM actions: `storagegateway:ListAutomaticTapeCreationPolicies`

Request (`ListAutomaticTapeCreationPoliciesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | no | length 50..500 |  |

Response (`ListAutomaticTapeCreationPoliciesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutomaticTapeCreationPolicyInfos` | list<[AutomaticTapeCreationPolicyInfo](shapes-1.md#automatictapecreationpolicyinfo)> |  | Gets a listing of information about the gateway's automatic tape creation policies, including the automatic tape creation rules and the gateway that is using the policies. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `ListCacheReports`

- Returns a list of existing cache reports for all file shares associated with your Amazon Web Services account. This list includes all information provided by the `DescribeCacheReport` action, such as report name, status, completion progress, start time, end time, filters, and tags.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ListCacheReports`
- CLI: `aws storagegateway list-cache-reports`
- boto3: `list_cache_reports` (client `storagegateway`)
- IAM actions: `storagegateway:ListCacheReports`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `CacheReportList`

Request (`ListCacheReportsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | no | length 1..2000 | Opaque pagination token returned from a previous `ListCacheReports` operation. If present, `Marker` specifies where to continue the list from after a previous call to `ListCacheReports`. Optional. |

Response (`ListCacheReportsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheReportList` | list<[CacheReportInfo](shapes-1.md#cachereportinfo)> |  | A list of existing cache reports for all file shares associated with your Amazon Web Services account. This list includes all information provided by the `DescribeCacheReport` action, such as report status, completion progress, start time, end time, filters, and tags. |
| `Marker` | string | length 1..2000 | If the request includes `Marker`, the response returns that value in this field. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `ListFileShares`

- Gets a list of the file shares for a specific S3 File Gateway, or the list of file shares that belong to the calling Amazon Web Services account. This operation is only supported for S3 File Gateways.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ListFileShares`
- CLI: `aws storagegateway list-file-shares`
- boto3: `list_file_shares` (client `storagegateway`)
- IAM actions: `storagegateway:ListFileShares`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `FileShareInfoList`, pageSize `Limit`

Request (`ListFileSharesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | no | length 50..500 | The Amazon Resource Name (ARN) of the gateway whose file shares you want to list. If this field is not present, all file shares under your account are listed. |
| `Limit` | integer | no | range 1.. | The maximum number of file shares to return in the response. The value must be an integer with a value greater than zero. Optional. |
| `Marker` | string | no | length 1..2000 | Opaque pagination token returned from a previous ListFileShares operation. If present, `Marker` specifies where to continue the list from after a previous call to ListFileShares. Optional. |

Response (`ListFileSharesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 1..2000 | If the request includes `Marker`, the response returns that value in this field. |
| `NextMarker` | string | length 1..2000 | If a value is present, there are more file shares to return. In a subsequent request, use `NextMarker` as the value for `Marker` to retrieve the next set of file shares. |
| `FileShareInfoList` | list<[FileShareInfo](shapes-1.md#fileshareinfo)> |  | An array of information about the S3 File Gateway's file shares. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `ListFileSystemAssociations`

- Gets a list of `FileSystemAssociationSummary` objects. Each object contains a summary of a file system association. This operation is only supported for FSx File Gateways.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ListFileSystemAssociations`
- CLI: `aws storagegateway list-file-system-associations`
- boto3: `list_file_system_associations` (client `storagegateway`)
- IAM actions: `storagegateway:ListFileSystemAssociations`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `FileSystemAssociationSummaryList`, pageSize `Limit`

Request (`ListFileSystemAssociationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | no | length 50..500 |  |
| `Limit` | integer | no | range 1.. | The maximum number of file system associations to return in the response. If present, `Limit` must be an integer with a value greater than zero. Optional. |
| `Marker` | string | no | length 1..2000 | Opaque pagination token returned from a previous `ListFileSystemAssociations` operation. If present, `Marker` specifies where to continue the list from after a previous call to `ListFileSystemAssociations`. Optional. |

Response (`ListFileSystemAssociationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 1..2000 | If the request includes `Marker`, the response returns that value in this field. |
| `NextMarker` | string | length 1..2000 | If a value is present, there are more file system associations to return. In a subsequent request, use `NextMarker` as the value for `Marker` to retrieve the next set of file system associations. |
| `FileSystemAssociationSummaryList` | list<[FileSystemAssociationSummary](shapes-1.md#filesystemassociationsummary)> |  | An array of information about the Amazon FSx gateway's file system associations. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `ListGateways`

- Lists gateways owned by an Amazon Web Services account in an Amazon Web Services Region specified in the request. The returned list is ordered by gateway Amazon Resource Name (ARN).<br>By default, the operation returns a maximum of 100 gateways. This operation supports pagination that allows you to optionally reduce the number of gateways returned in a response.<br>If you have more gateways than are returned in a response (that is, the response returns only a truncated list of your gateways), the response contains a marker that you can specify in your next request to fetch the next page of gateways.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ListGateways`
- CLI: `aws storagegateway list-gateways`
- boto3: `list_gateways` (client `storagegateway`)
- IAM actions: `storagegateway:ListGateways`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Gateways`, pageSize `Limit`

Request (`ListGatewaysInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | no | length 1..2000 | An opaque string that indicates the position at which to begin the returned list of gateways. |
| `Limit` | integer | no | range 1.. | Specifies that the list of gateways returned be limited to the specified number of items. |

Response (`ListGatewaysOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Gateways` | list<[GatewayInfo](shapes-1.md#gatewayinfo)> |  | An array of GatewayInfo objects. |
| `Marker` | string | length 1..2000 | Use the marker in your next request to fetch the next set of gateways in the list. If there are no more gateways to list, this field does not appear in the response. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `ListGateways`, lines 7142-7160 of the model file, verbatim): To lists region specific gateways per AWS account

```json
          {
            "title": "To lists region specific gateways per AWS account",
            "documentation": "Lists gateways owned by an AWS account in a specified region as requested. Results are sorted by gateway ARN up to a maximum of 100 gateways.",
            "input": {
              "Marker": "1",
              "Limit": 2
            },
            "output": {
              "Gateways": [
                {
                  "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
                },
                {
                  "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-23A4567C"
                }
              ],
              "Marker": "1"
            }
          }
```

### `ListLocalDisks`

- Returns a list of the gateway's local disks. To specify which gateway to describe, you use the Amazon Resource Name (ARN) of the gateway in the body of the request.<br>The request returns a list of all disks, specifying which are configured as working storage, cache storage, or stored volume or not configured at all. The response includes a `DiskStatus` field. This field can have a value of present (the disk is available to use), missing (the disk is no longer connected to the gateway), or mismatch (the disk node is occupied by a disk that has incorrect metadata or the disk content is corrupted).
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ListLocalDisks`
- CLI: `aws storagegateway list-local-disks`
- boto3: `list_local_disks` (client `storagegateway`)
- IAM actions: `storagegateway:ListLocalDisks`

Request (`ListLocalDisksInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`ListLocalDisksOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `Disks` | list<[Disk](shapes-1.md#disk)> |  | A JSON object containing the following fields:<br>- ListLocalDisksOutput$Disks |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `ListLocalDisks`, lines 7230-7258 of the model file, verbatim): To list the gateway's local disks

```json
          {
            "title": "To list the gateway's local disks",
            "documentation": "The request returns a list of all disks, specifying which are configured as working storage, cache storage, or stored volume or not configured at all.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "Disks": [
                {
                  "DiskAllocationType": "CACHE_STORAGE",
                  "DiskId": "pci-0000:03:00.0-scsi-0:0:0:0",
                  "DiskNode": "SCSI(0:0)",
                  "DiskPath": "/dev/sda",
                  "DiskSizeInBytes": 1099511627776,
                  "DiskStatus": "missing"
                },
                {
                  "DiskAllocationType": "UPLOAD_BUFFER",
                  "DiskAllocationResource": "",
                  "DiskId": "pci-0000:03:00.0-scsi-0:0:1:0",
                  "DiskNode": "SCSI(0:1)",
                  "DiskPath": "/dev/sdb",
                  "DiskSizeInBytes": 1099511627776,
                  "DiskStatus": "present"
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Lists the tags that have been added to the specified resource. This operation is supported in storage gateways of all types.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ListTagsForResource`
- CLI: `aws storagegateway list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `storagegateway`)
- IAM actions: `storagegateway:ListTagsForResource`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Tags`, pageSize `Limit`

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the resource for which you want to list tags. |
| `Marker` | string | no | length 1..2000 | An opaque string that indicates the position at which to begin returning the list of tags. |
| `Limit` | integer | no | range 1.. | Specifies that the list of tags returned be limited to the specified number of items. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the resource for which you want to list tags. |
| `Marker` | string | length 1..2000 | An opaque string that indicates the position at which to stop returning the list of tags. |
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | An array that contains the tags for the specified resource. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 7313-7331 of the model file, verbatim): To list tags that have been added to a resource

```json
          {
            "title": "To list tags that have been added to a resource",
            "documentation": "Lists the tags that have been added to the specified resource.",
            "input": {
              "ResourceARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-11A2222B",
              "Marker": "1",
              "Limit": 1
            },
            "output": {
              "ResourceARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-11A2222B",
              "Marker": "1",
              "Tags": [
                {
                  "Key": "Dev Gatgeway Region",
                  "Value": "East Coast"
                }
              ]
            }
          }
```

### `ListTapePools`

- Lists custom tape pools. You specify custom tape pools to list by specifying one or more custom tape pool Amazon Resource Names (ARNs). If you don't specify a custom tape pool ARN, the operation lists all custom tape pools.<br>This operation supports pagination. You can optionally specify the `Limit` parameter in the body to limit the number of tape pools in the response. If the number of tape pools returned in the response is truncated, the response includes a `Marker` element that you can use in your subsequent request to retrieve the next set of tape pools.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ListTapePools`
- CLI: `aws storagegateway list-tape-pools`
- boto3: `list_tape_pools` (client `storagegateway`)
- IAM actions: `storagegateway:ListTapePools`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `PoolInfos`, pageSize `Limit`

Request (`ListTapePoolsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolARNs` | list<string> | no |  | The Amazon Resource Name (ARN) of each of the custom tape pools you want to list. If you don't specify a custom tape pool ARN, the response lists all custom tape pools. |
| `Marker` | string | no | length 1..2000 | A string that indicates the position at which to begin the returned list of tape pools. |
| `Limit` | integer | no | range 1.. | An optional number limit for the tape pools in the list returned by this call. |

Response (`ListTapePoolsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PoolInfos` | list<[PoolInfo](shapes-1.md#poolinfo)> |  | An array of `PoolInfo` objects, where each object describes a single custom tape pool. If there are no custom tape pools, the `PoolInfos` is an empty array. |
| `Marker` | string | length 1..2000 | A string that indicates the position at which to begin the returned list of tape pools. Use the marker in your next request to continue pagination of tape pools. If there are no more tape pools to list, this element does not appear in the response body. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `ListTapes`

- Lists virtual tapes in your virtual tape library (VTL) and your virtual tape shelf (VTS). You specify the tapes to list by specifying one or more tape Amazon Resource Names (ARNs). If you don't specify a tape ARN, the operation lists all virtual tapes in both your VTL and VTS.<br>This operation supports pagination. By default, the operation returns a maximum of up to 100 tapes. You can optionally specify the `Limit` parameter in the body to limit the number of tapes in the response. If the number of tapes returned in the response is truncated, the response includes a `Marker` element that you can use in your subsequent request to retrieve the next set of tapes. This operation is only supported in the tape gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ListTapes`
- CLI: `aws storagegateway list-tapes`
- boto3: `list_tapes` (client `storagegateway`)
- IAM actions: `storagegateway:ListTapes`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `TapeInfos`, pageSize `Limit`

Request (`ListTapesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TapeARNs` | list<string> | no |  |  |
| `Marker` | string | no | length 1..2000 | A string that indicates the position at which to begin the returned list of tapes. |
| `Limit` | integer | no | range 1.. | An optional number limit for the tapes in the list returned by this call. |

Response (`ListTapesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TapeInfos` | list<[TapeInfo](shapes-1.md#tapeinfo)> |  |  |
| `Marker` | string | length 1..2000 | A string that indicates the position at which to begin returning the next list of tapes. Use the marker in your next request to continue pagination of tapes. If there are no more tapes to list, this element does not appear in the response body. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `ListVolumeInitiators`

- Lists iSCSI initiators that are connected to a volume. You can use this operation to determine whether a volume is being used or not. This operation is only supported in the cached volume and stored volume gateway types.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ListVolumeInitiators`
- CLI: `aws storagegateway list-volume-initiators`
- boto3: `list_volume_initiators` (client `storagegateway`)
- IAM actions: `storagegateway:ListVolumeInitiators`

Request (`ListVolumeInitiatorsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume. Use the ListVolumes operation to return a list of gateway volumes for the gateway. |

Response (`ListVolumeInitiatorsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Initiators` | list<string> |  | The host names and port numbers of all iSCSI initiators that are connected to the gateway. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `ListVolumeRecoveryPoints`

- Lists the recovery points for a specified gateway. This operation is only supported in the cached volume gateway type.<br>Each cache volume has one recovery point. A volume recovery point is a point in time at which all data of the volume is consistent and from which you can create a snapshot or clone a new cached volume from a source volume. To create a snapshot from a volume recovery point use the CreateSnapshotFromVolumeRecoveryPoint operation.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ListVolumeRecoveryPoints`
- CLI: `aws storagegateway list-volume-recovery-points`
- boto3: `list_volume_recovery_points` (client `storagegateway`)
- IAM actions: `storagegateway:ListVolumeRecoveryPoints`

Request (`ListVolumeRecoveryPointsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`ListVolumeRecoveryPointsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `VolumeRecoveryPointInfos` | list<[VolumeRecoveryPointInfo](shapes-1.md#volumerecoverypointinfo)> |  | An array of VolumeRecoveryPointInfo objects. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `ListVolumeRecoveryPoints`, lines 7606-7622 of the model file, verbatim): To list recovery points for a gateway

```json
          {
            "title": "To list recovery points for a gateway",
            "documentation": "Lists the recovery points for a specified gateway in which all data of the volume is consistent and can be used to create a snapshot.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "VolumeRecoveryPointInfos": [
                {
                  "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB",
                  "VolumeRecoveryPointTime": "2012-09-04T21:08:44.627Z",
                  "VolumeSizeInBytes": 536870912000
                }
              ]
            }
          }
```

### `ListVolumes`

- Lists the iSCSI stored volumes of a gateway. Results are sorted by volume ARN. The response includes only the volume ARNs. If you want additional volume information, use the DescribeStorediSCSIVolumes or the DescribeCachediSCSIVolumes API.<br>The operation supports pagination. By default, the operation returns a maximum of up to 100 volumes. You can optionally specify the `Limit` field in the body to limit the number of volumes in the response. If the number of volumes returned in the response is truncated, the response includes a Marker field. You can use this Marker value in your subsequent request to retrieve the next set of volumes. This operation is only supported in the cached volume and stored volume gateway types.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ListVolumes`
- CLI: `aws storagegateway list-volumes`
- boto3: `list_volumes` (client `storagegateway`)
- IAM actions: `storagegateway:ListVolumes`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `VolumeInfos`, pageSize `Limit`

Request (`ListVolumesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | no | length 50..500 |  |
| `Marker` | string | no | length 1..2000 | A string that indicates the position at which to begin the returned list of volumes. Obtain the marker from the response of a previous List iSCSI Volumes request. |
| `Limit` | integer | no | range 1.. | Specifies that the list of volumes returned be limited to the specified number of items. |

Response (`ListVolumesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `Marker` | string | length 1..2000 | Use the marker in your next request to continue pagination of iSCSI volumes. If there are no more volumes to list, this field does not appear in the response body. |
| `VolumeInfos` | list<[VolumeInfo](shapes-1.md#volumeinfo)> |  | An array of VolumeInfo objects, where each object describes an iSCSI volume. If no volumes are defined for the gateway, then `VolumeInfos` is an empty array "[]". |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `ListVolumes`, lines 7676-7706 of the model file, verbatim): To list the iSCSI stored volumes of a gateway

```json
          {
            "title": "To list the iSCSI stored volumes of a gateway",
            "documentation": "Lists the iSCSI stored volumes of a gateway. Results are sorted by volume ARN up to a maximum of 100 volumes.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "Marker": "1",
              "Limit": 2
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "Marker": "1",
              "VolumeInfos": [
                {
                  "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
                  "GatewayId": "sgw-12A3456B",
                  "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB",
                  "VolumeId": "vol-1122AABB",
                  "VolumeSizeInBytes": 107374182400,
                  "VolumeType": "STORED"
                },
                {
                  "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-13B4567C",
                  "GatewayId": "sgw-gw-13B4567C",
                  "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-13B4567C/volume/vol-3344CCDD",
                  "VolumeId": "vol-1122AABB",
                  "VolumeSizeInBytes": 107374182400,
                  "VolumeType": "STORED"
                }
              ]
            }
          }
```

### `NotifyWhenUploaded`

- Sends you notification through Amazon EventBridge when all files written to your file share have been uploaded to Amazon S3.<br>Storage Gateway can send a notification through Amazon EventBridge when all files written to your file share up to that point in time have been uploaded to Amazon S3. These files include files written to the file share up to the time that you make a request for notification. When the upload is done, Storage Gateway sends you notification through EventBridge. You can configure EventBridge to send the notification through event targets such as Amazon SNS or Lambda function. This operation is only supported for S3 File Gateways.<br>For more information, see [Getting file upload notification](https://docs.aws.amazon.com/filegateway/latest/files3/monitoring-file-gateway.html#get-notification) in the Amazon S3 File Gateway User Guide.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.NotifyWhenUploaded`
- CLI: `aws storagegateway notify-when-uploaded`
- boto3: `notify_when_uploaded` (client `storagegateway`)
- IAM actions: `storagegateway:NotifyWhenUploaded`

Request (`NotifyWhenUploadedInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileShareARN` | string | yes | length 50..500 |  |

Response (`NotifyWhenUploadedOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileShareARN` | string | length 50..500 |  |
| `NotificationId` | string | length 1..2048 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `RefreshCache`

- Refreshes the cached inventory of objects for the specified file share. This operation finds objects in the Amazon S3 bucket that were added, removed, or replaced since the gateway last listed the bucket's contents and cached the results. This operation does not import files into the S3 File Gateway cache storage. It only updates the cached inventory to reflect changes in the inventory of the objects in the S3 bucket. This operation is only supported in the S3 File Gateway types.<br>You can subscribe to be notified through an Amazon CloudWatch event when your `RefreshCache` operation completes. For more information, see [Getting notified about file operations](https://docs.aws.amazon.com/filegateway/latest/files3/monitoring-file-gateway.html#get-notification) in the Amazon S3 File Gateway User Guide. This operation is Only supported for S3 File Gateways.<br>When this API is called, it only initiates the refresh operation. When the API call completes and returns a success code, it doesn't necessarily mean that the file refresh has completed. You should use the refresh-complete notification to determine that the operation has completed before you check for new files on the gateway file share. You can subscribe to be notified through a CloudWatch event when your `RefreshCache` operation completes.<br>Throttle limit: This API is asynchronous, so the gateway will accept no more than two refreshes at any time. We recommend using the refresh-complete CloudWatch event notification before issuing additional requests. For more information, see [Getting notified about file operations](https://docs.aws.amazon.com/filegateway/latest/files3/monitoring-file-gateway.html#get-notification) in the Amazon S3 File Gateway User Guide.<br>Important:<br>- Wait at least 60 seconds between consecutive RefreshCache API requests.<br>- If you invoke the RefreshCache API when two requests are already being processed, any new request will cause an `InvalidGatewayRequestException` error because too many requests were sent to the server.<br>Note:<br>The S3 bucket name does not need to be included when entering the list of folders in the FolderList parameter.<br>For more information, see [Getting notified about file operations](https://docs.aws.amazon.com/filegateway/latest/files3/monitoring-file-gateway.html#get-notification) in the Amazon S3 File Gateway User Guide.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.RefreshCache`
- CLI: `aws storagegateway refresh-cache`
- boto3: `refresh_cache` (client `storagegateway`)
- IAM actions: `storagegateway:RefreshCache`

Request (`RefreshCacheInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileShareARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the file share you want to refresh. |
| `FolderList` | list<string> | no | length 1..50 | A comma-separated list of the paths of folders to refresh in the cache. The default is [`"/"`]. The default refreshes objects and folders at the root of the Amazon S3 bucket. If `Recursive` is set to `true`, the entire S3 bucket that the file share has access to is refreshed.<br>Do not include `/` when specifying folder names. For example, you would specify `samplefolder` rather than `samplefolder/`. |
| `Recursive` | boolean | no |  | A value that specifies whether to recursively refresh folders in the cache. The refresh includes folders that were in the cache the last time the gateway listed the folder's contents. If this value set to `true`, each folder that is listed in `FolderList` is recursively updated. Otherwise, subfolders listed in `FolderList` are not refreshed. Only objects that are in folders listed directly under `FolderList` are found and used for the update. The default is `true`.<br>Valid Values: `true` \| `false` |

Response (`RefreshCacheOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileShareARN` | string | length 50..500 |  |
| `NotificationId` | string | length 1..2048 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `RemoveTagsFromResource`

- Removes one or more tags from the specified resource. This operation is supported in storage gateways of all types.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.RemoveTagsFromResource`
- CLI: `aws storagegateway remove-tags-from-resource`
- boto3: `remove_tags_from_resource` (client `storagegateway`)
- IAM actions: `storagegateway:RemoveTagsFromResource`

Request (`RemoveTagsFromResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the resource you want to remove the tags from. |
| `TagKeys` | list<string> | yes |  | The keys of the tags you want to remove from the specified resource. A tag is composed of a key-value pair. |

Response (`RemoveTagsFromResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the resource that the tags were removed from. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `RemoveTagsFromResource`, lines 8394-8407 of the model file, verbatim): To remove tags from a resource

```json
          {
            "title": "To remove tags from a resource",
            "documentation": "Lists the iSCSI stored volumes of a gateway. Removes one or more tags from the specified resource.",
            "input": {
              "ResourceARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-11A2222B",
              "TagKeys": [
                "Dev Gatgeway Region",
                "East Coast"
              ]
            },
            "output": {
              "ResourceARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-11A2222B"
            }
          }
```

### `ResetCache`

- Resets all cache disks that have encountered an error and makes the disks available for reconfiguration as cache storage. If your cache disk encounters an error, the gateway prevents read and write operations on virtual tapes in the gateway. For example, an error can occur when a disk is corrupted or removed from the gateway. When a cache is reset, the gateway loses its cache storage. At this point, you can reconfigure the disks as cache disks. This operation is only supported in the cached volume and tape types.<br>Important:<br>If the cache disk you are resetting contains data that has not been uploaded to Amazon S3 yet, that data can be lost. After you reset cache disks, there will be no configured cache disks left in the gateway, so you must configure at least one new cache disk for your gateway to function properly.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ResetCache`
- CLI: `aws storagegateway reset-cache`
- boto3: `reset_cache` (client `storagegateway`)
- IAM actions: `storagegateway:ResetCache`

Request (`ResetCacheInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`ResetCacheOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `ResetCache`, lines 8477-8486 of the model file, verbatim): To reset cache disks in error status

```json
          {
            "title": "To reset cache disks in error status",
            "documentation": "Resets all cache disks that have encountered a error and makes the disks available for reconfiguration as cache storage.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-13B4567C"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-13B4567C"
            }
          }
```

### `RetrieveTapeArchive`

- Retrieves an archived virtual tape from the virtual tape shelf (VTS) to a tape gateway. Virtual tapes archived in the VTS are not associated with any gateway. However after a tape is retrieved, it is associated with a gateway, even though it is also listed in the VTS, that is, archive. This operation is only supported in the tape gateway type.<br>Once a tape is successfully retrieved to a gateway, it cannot be retrieved again to another gateway. You must archive the tape again before you can retrieve it to another gateway. This operation is only supported in the tape gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.RetrieveTapeArchive`
- CLI: `aws storagegateway retrieve-tape-archive`
- boto3: `retrieve_tape_archive` (client `storagegateway`)
- IAM actions: `storagegateway:RetrieveTapeArchive`

Request (`RetrieveTapeArchiveInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TapeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the virtual tape you want to retrieve from the virtual tape shelf (VTS). |
| `GatewayARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the gateway you want to retrieve the virtual tape to. Use the ListGateways operation to return a list of gateways for your account and Amazon Web Services Region.<br>You retrieve archived virtual tapes to only one gateway and the gateway must be a tape gateway. |

Response (`RetrieveTapeArchiveOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TapeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the retrieved virtual tape. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `RetrieveTapeArchive`, lines 8575-8585 of the model file, verbatim): To retrieve an archived tape from the VTS

```json
          {
            "title": "To retrieve an archived tape from the VTS",
            "documentation": "Retrieves an archived virtual tape from the virtual tape shelf (VTS) to a gateway-VTL. Virtual tapes archived in the VTS are not associated with any gateway.",
            "input": {
              "TapeARN": "arn:aws:storagegateway:us-east-1:999999999999:tape/TEST0AA2AF",
              "GatewayARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B"
            },
            "output": {
              "TapeARN": "arn:aws:storagegateway:us-east-1:999999999999:tape/TEST0AA2AF"
            }
          }
```

### `RetrieveTapeRecoveryPoint`

- Retrieves the recovery point for the specified virtual tape. This operation is only supported in the tape gateway type.<br>A recovery point is a point in time view of a virtual tape at which all the data on the tape is consistent. If your gateway crashes, virtual tapes that have recovery points can be recovered to a new gateway.<br>Note:<br>The virtual tape can be retrieved to only one gateway. The retrieved tape is read-only. The virtual tape can be retrieved to only a tape gateway. There is no charge for retrieving recovery points.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.RetrieveTapeRecoveryPoint`
- CLI: `aws storagegateway retrieve-tape-recovery-point`
- boto3: `retrieve_tape_recovery_point` (client `storagegateway`)
- IAM actions: `storagegateway:RetrieveTapeRecoveryPoint`

Request (`RetrieveTapeRecoveryPointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TapeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the virtual tape for which you want to retrieve the recovery point. |
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`RetrieveTapeRecoveryPointOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TapeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the virtual tape for which the recovery point was retrieved. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `RetrieveTapeRecoveryPoint`, lines 8646-8656 of the model file, verbatim): To retrieve the recovery point of a virtual tape

```json
          {
            "title": "To retrieve the recovery point of a virtual tape",
            "documentation": "Retrieves the recovery point for the specified virtual tape.",
            "input": {
              "TapeARN": "arn:aws:storagegateway:us-east-1:999999999999:tape/TEST0AA2AF",
              "GatewayARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B"
            },
            "output": {
              "TapeARN": "arn:aws:storagegateway:us-east-1:999999999999:tape/TEST0AA2AF"
            }
          }
```

### `SetLocalConsolePassword`

- Sets the password for your VM local console. When you log in to the local console for the first time, you log in to the VM with the default credentials. We recommend that you set a new password. You don't need to know the default password to set a new password.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.SetLocalConsolePassword`
- CLI: `aws storagegateway set-local-console-password`
- boto3: `set_local_console_password` (client `storagegateway`)
- IAM actions: `storagegateway:SetLocalConsolePassword`

Request (`SetLocalConsolePasswordInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `LocalConsolePassword` | string | yes | length 6..512; pattern `^[ -~]+$`; sensitive | The password you want to set for your VM local console. |

Response (`SetLocalConsolePasswordOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `SetSMBGuestPassword`

- Sets the password for the guest user `smbguest`. The `smbguest` user is the user when the authentication method for the file share is set to `GuestAccess`. This operation only supported for S3 File Gateways
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.SetSMBGuestPassword`
- CLI: `aws storagegateway set-smb-guest-password`
- boto3: `set_smb_guest_password` (client `storagegateway`)
- IAM actions: `storagegateway:SetSMBGuestPassword`

Request (`SetSMBGuestPasswordInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the S3 File Gateway the SMB file share is associated with. |
| `Password` | string | yes | length 6..512; pattern `^[ -~]+$`; sensitive | The password that you want to set for your SMB server. |

Response (`SetSMBGuestPasswordOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

## Notes

- Availability: the model description of the service `StorageGateway_20130630` says "Amazon FSx File Gateway is no longer available to new customers. Existing customers of FSx File Gateway can continue to use the service normally. For capabilities similar to FSx File Gateway, visit [this blog post](https://aws.amazon.com/blogs/storage/switch-your-file-share-access-from-amazon-fsx-file-gateway-to-amazon-fsx-for-windows-file-server/).".
- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/storage-gateway/service/2013-06-30/storage-gateway-2013-06-30.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the model description of the operation `DescribeWorkingStorage` says "Returns information about the working storage of a gateway. This operation is only supported in the stored volumes gateway type. This operation is deprecated in cached volumes API version (20120630). Use DescribeUploadBuffer instead.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_storagegateway.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/storagegateway/2013-06-30/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/storagegateway/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

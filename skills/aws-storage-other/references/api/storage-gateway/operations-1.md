---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/storage-gateway/service/2013-06-30/storage-gateway-2013-06-30.json
---

# AWS Storage Gateway operations (storage-gateway) (part 1/3)

## Signature / Usage

Operations of `storage-gateway` (sdkId `Storage Gateway`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ActivateGateway`

- Activates the gateway you previously deployed on your host. In the activation process, you specify information such as the Amazon Web Services Region that you want to use for storing snapshots or tapes, the time zone for scheduled snapshots the gateway snapshot schedule window, an activation key, and a name for your gateway. The activation process also associates your gateway with your account. For more information, see UpdateGatewayInformation.<br>Note:<br>You must turn on the gateway VM before you can activate your gateway.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ActivateGateway`
- CLI: `aws storagegateway activate-gateway`
- boto3: `activate_gateway` (client `storagegateway`)
- IAM actions: `storagegateway:ActivateGateway`, `storagegateway:AddTagsToResource`

Request (`ActivateGatewayInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivationKey` | string | yes | length 1..50 | Your gateway activation key. You can obtain the activation key by sending an HTTP GET request with redirects enabled to the gateway IP address (port 80). The redirect URL returned in the response provides you the activation key for your gateway in the query string parameter `activationKey`. It may also include other activation-related parameters, however, these are merely defaults -- the arguments you pass to the `ActivateGateway` API call determine the actual configuration of your gateway.<br>For more information, see [Getting activation key](https://docs.aws.amazon.com/storagegateway/latest/userguide/get-activation-key.html) in the Storage Gateway User Guide. |
| `GatewayName` | string | yes | length 2..255; pattern `^[ -\.0-\[\]-~]*[!-\.0-\[\]-~][ -\.0-\[\]-~]*$` | The name you configured for your gateway. |
| `GatewayTimezone` | string | yes | length 3..10 | A value that indicates the time zone you want to set for the gateway. The time zone is of the format "GMT", "GMT-hr:mm", or "GMT+hr:mm". For example, GMT indicates Greenwich Mean Time without any offset. GMT-4:00 indicates the time is 4 hours behind GMT. GMT+2:00 indicates the time is 2 hours ahead of GMT. The time zone is used, for example, for scheduling snapshots and your gateway's maintenance schedule. |
| `GatewayRegion` | string | yes | length 1..25 | A value that indicates the Amazon Web Services Region where you want to store your data. The gateway Amazon Web Services Region specified must be the same Amazon Web Services Region as the Amazon Web Services Region in your `Host` header in the request. For more information about available Amazon Web Services Regions and endpoints for Storage Gateway, see [Storage Gateway endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/sg.html) in the Amazon Web Services General Reference.<br>Valid Values: See [Storage Gateway endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/sg.html) in the Amazon Web Services General Reference. |
| `GatewayType` | string | no | length 2..20 | A value that defines the type of gateway to activate. The type specified is critical to all later functions of the gateway and cannot be changed after activation. The default value is `CACHED`.<br>Important:<br>Amazon FSx File Gateway is no longer available to new customers. Existing customers of FSx File Gateway can continue to use the service normally. For capabilities similar to FSx File Gateway, visit [this blog post](https://aws.amazon.com/blogs/storage/switch-your-file-share-access-from-amazon-fsx-file-gateway-to-amazon-fsx-for-windows-file-server/).<br>Valid Values: `STORED` \| `CACHED` \| `VTL` \| `FILE_S3` \| `FILE_FSX_SMB` |
| `TapeDriveType` | string | no | length 2..50 | The value that indicates the type of tape drive to use for tape gateway. This field is optional.<br>Valid Values: `IBM-ULT3580-TD5` |
| `MediumChangerType` | string | no | length 2..50 | The value that indicates the type of medium changer to use for tape gateway. This field is optional.<br>Valid Values: `STK-L700` \| `AWS-Gateway-VTL` \| `IBM-03584L32-0402` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags that you can assign to the gateway. Each tag is a key-value pair.<br>Note:<br>Valid characters for key and value are letters, spaces, and numbers that can be represented in UTF-8 format, and the following special characters: + - = . \_ : / @. The maximum length of a tag's key is 128 characters, and the maximum length for a tag's value is 256 characters. |

Response (`ActivateGatewayOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `ActivateGateway`, lines 51-66 of the model file, verbatim): To activate the gateway

```json
          {
            "title": "To activate the gateway",
            "documentation": "Activates the gateway you previously deployed on your host.",
            "input": {
              "ActivationKey": "29AV1-3OFV9-VVIUB-NKT0I-LRO6V",
              "GatewayName": "My_Gateway",
              "GatewayTimezone": "GMT-12:00",
              "GatewayRegion": "us-east-1",
              "GatewayType": "STORED",
              "TapeDriveType": "IBM-ULT3580-TD5",
              "MediumChangerType": "AWS-Gateway-VTL"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-11A2222B"
            }
          }
```

### `AddCache`

- Configures one or more gateway local disks as cache for a gateway. This operation is only supported in the cached volume, tape, and file gateway type (see [How Storage Gateway works (architecture)](https://docs.aws.amazon.com/storagegateway/latest/userguide/StorageGatewayConcepts.html).<br>In the request, you specify the gateway Amazon Resource Name (ARN) to which you want to add cache, and one or more disk IDs that you want to configure as cache.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.AddCache`
- CLI: `aws storagegateway add-cache`
- boto3: `add_cache` (client `storagegateway`)
- IAM actions: `storagegateway:AddCache`

Request (`AddCacheInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `DiskIds` | list<string> | yes |  | An array of strings that identify disks that are to be configured as working storage. Each string has a minimum length of 1 and maximum length of 300. You can get the disk IDs from the ListLocalDisks API. |

Response (`AddCacheOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `AddCache`, lines 224-237 of the model file, verbatim): To add a cache

```json
          {
            "title": "To add a cache",
            "documentation": "The following example shows a request that activates a gateway-stored volume.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "DiskIds": [
                "pci-0000:03:00.0-scsi-0:0:0:0",
                "pci-0000:03:00.0-scsi-0:0:1:0"
              ]
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            }
          }
```

### `AddTagsToResource`

- Adds one or more tags to the specified resource. You use tags to add metadata to resources, which you can use to categorize these resources. For example, you can categorize resources by purpose, owner, environment, or team. Each tag consists of a key and a value, which you define. You can add tags to the following Storage Gateway resources:<br>- Storage gateways of all types<br>- Storage volumes<br>- Virtual tapes<br>- NFS and SMB file shares<br>- File System associations<br>You can create a maximum of 50 tags for each resource. Virtual tapes and storage volumes that are recovered to a new gateway maintain their tags.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.AddTagsToResource`
- CLI: `aws storagegateway add-tags-to-resource`
- boto3: `add_tags_to_resource` (client `storagegateway`)
- IAM actions: `storagegateway:AddTagsToResource`

Request (`AddTagsToResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the resource you want to add tags to. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The key-value pair that represents the tag you want to add to the resource. The value can be an empty string.<br>Note:<br>Valid characters for key and value are letters, spaces, and numbers representable in UTF-8 format, and the following special characters: + - = . \_ : / @. The maximum length of a tag's key is 128 characters, and the maximum length for a tag's value is 256. |

Response (`AddTagsToResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the resource you want to add tags to. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `AddTagsToResource`, lines 292-307 of the model file, verbatim): To add tags to resource

```json
          {
            "title": "To add tags to resource",
            "documentation": "Adds one or more tags to the specified resource.",
            "input": {
              "ResourceARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-11A2222B",
              "Tags": [
                {
                  "Key": "Dev Gatgeway Region",
                  "Value": "East Coast"
                }
              ]
            },
            "output": {
              "ResourceARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-11A2222B"
            }
          }
```

### `AddUploadBuffer`

- Configures one or more gateway local disks as upload buffer for a specified gateway. This operation is supported for the stored volume, cached volume, and tape gateway types.<br>In the request, you specify the gateway Amazon Resource Name (ARN) to which you want to add upload buffer, and one or more disk IDs that you want to configure as upload buffer.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.AddUploadBuffer`
- CLI: `aws storagegateway add-upload-buffer`
- boto3: `add_upload_buffer` (client `storagegateway`)
- IAM actions: `storagegateway:AddUploadBuffer`

Request (`AddUploadBufferInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `DiskIds` | list<string> | yes |  | An array of strings that identify disks that are to be configured as working storage. Each string has a minimum length of 1 and maximum length of 300. You can get the disk IDs from the ListLocalDisks API. |

Response (`AddUploadBufferOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `AddUploadBuffer`, lines 368-381 of the model file, verbatim): To add upload buffer on local disk

```json
          {
            "title": "To add upload buffer on local disk",
            "documentation": "Configures one or more gateway local disks as upload buffer for a specified gateway.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "DiskIds": [
                "pci-0000:03:00.0-scsi-0:0:0:0",
                "pci-0000:03:00.0-scsi-0:0:1:0"
              ]
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            }
          }
```

### `AddWorkingStorage`

- Configures one or more gateway local disks as working storage for a gateway. This operation is only supported in the stored volume gateway type. This operation is deprecated in cached volume API version 20120630. Use AddUploadBuffer instead.<br>Note:<br>Working storage is also referred to as upload buffer. You can also use the AddUploadBuffer operation to add upload buffer to a stored volume gateway.<br>In the request, you specify the gateway Amazon Resource Name (ARN) to which you want to add working storage, and one or more disk IDs that you want to configure as working storage.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.AddWorkingStorage`
- CLI: `aws storagegateway add-working-storage`
- boto3: `add_working_storage` (client `storagegateway`)
- IAM actions: `storagegateway:AddWorkingStorage`

Request (`AddWorkingStorageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `DiskIds` | list<string> | yes |  | An array of strings that identify disks that are to be configured as working storage. Each string has a minimum length of 1 and maximum length of 300. You can get the disk IDs from the ListLocalDisks API. |

Response (`AddWorkingStorageOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `AddWorkingStorage`, lines 436-449 of the model file, verbatim): To add storage on local disk

```json
          {
            "title": "To add storage on local disk",
            "documentation": "Configures one or more gateway local disks as working storage for a gateway. (Working storage is also referred to as upload buffer.)",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "DiskIds": [
                "pci-0000:03:00.0-scsi-0:0:0:0",
                "pci-0000:03:00.0-scsi-0:0:1:0"
              ]
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            }
          }
```

### `AssignTapePool`

- Assigns a tape to a tape pool for archiving. The tape assigned to a pool is archived in the S3 storage class that is associated with the pool. When you use your backup application to eject the tape, the tape is archived directly into the S3 storage class (S3 Glacier or S3 Glacier Deep Archive) that corresponds to the pool.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.AssignTapePool`
- CLI: `aws storagegateway assign-tape-pool`
- boto3: `assign_tape_pool` (client `storagegateway`)
- IAM actions: `storagegateway:AssignTapePool`, `storagegateway:BypassGovernanceRetention`

Request (`AssignTapePoolInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TapeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The unique Amazon Resource Name (ARN) of the virtual tape that you want to add to the tape pool. |
| `PoolId` | string | yes | length 1..100 | The ID of the pool that you want to add your tape to for archiving. The tape in this pool is archived in the S3 storage class that is associated with the pool. When you use your backup application to eject the tape, the tape is archived directly into the storage class (S3 Glacier or S3 Glacier Deep Archive) that corresponds to the pool. |
| `BypassGovernanceRetention` | boolean | no | model default `false` | Set permissions to bypass governance retention. If the lock type of the archived tape is `Governance`, the tape's archived age is not older than `RetentionLockInDays`, and the user does not already have `BypassGovernanceRetention`, setting this to TRUE enables the user to bypass the retention lock. This parameter is set to true by default for calls from the console.<br>Valid values: `TRUE` \| `FALSE` |

Response (`AssignTapePoolOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TapeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The unique Amazon Resource Names (ARN) of the virtual tape that was added to the tape pool. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `AssociateFileSystem`

- Associate an Amazon FSx file system with the FSx File Gateway. After the association process is complete, the file shares on the Amazon FSx file system are available for access through the gateway. This operation only supports the FSx File Gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.AssociateFileSystem`
- CLI: `aws storagegateway associate-file-system`
- boto3: `associate_file_system` (client `storagegateway`)
- IAM actions: `storagegateway:AddTagsToResource`, `storagegateway:AssociateFileSystem`

Request (`AssociateFileSystemInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..1024; pattern `^\w[\w\.\- ]*$` | The user name of the user credential that has permission to access the root share D$ of the Amazon FSx file system. The user account must belong to the Amazon FSx delegated admin user group. |
| `Password` | string | yes | length 1..1024; pattern `^[ -~]+$`; sensitive | The password of the user credential. |
| `ClientToken` | string | yes | length 5..100 | A unique string value that you supply that is used by the FSx File Gateway to ensure idempotent file system association creation. |
| `GatewayARN` | string | yes | length 50..500 |  |
| `LocationARN` | string | yes | length 8..512 | The Amazon Resource Name (ARN) of the Amazon FSx file system to associate with the FSx File Gateway. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags that can be assigned to the file system association. Each tag is a key-value pair. |
| `AuditDestinationARN` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the storage used for the audit logs. |
| `CacheAttributes` | [CacheAttributes](shapes-1.md#cacheattributes) | no |  |  |
| `EndpointNetworkConfiguration` | [EndpointNetworkConfiguration](shapes-1.md#endpointnetworkconfiguration) | no |  | Specifies the network configuration information for the gateway associated with the Amazon FSx file system.<br>Note:<br>If multiple file systems are associated with this gateway, this parameter's `IpAddresses` field is required. |

Response (`AssociateFileSystemOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileSystemAssociationARN` | string | length 50..500 | The ARN of the newly created file system association. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `AttachVolume`

- Connects a volume to an iSCSI connection and then attaches the volume to the specified gateway. Detaching and attaching a volume enables you to recover your data from one gateway to a different gateway without creating a snapshot. It also makes it easier to move your volumes from an on-premises gateway to a gateway hosted on an Amazon EC2 instance.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.AttachVolume`
- CLI: `aws storagegateway attach-volume`
- boto3: `attach_volume` (client `storagegateway`)
- IAM actions: `storagegateway:AttachVolume`

Request (`AttachVolumeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the gateway that you want to attach the volume to. |
| `TargetName` | string | no | length 1..200; pattern `^[-\.;a-z0-9]+$` | The name of the iSCSI target used by an initiator to connect to a volume and used as a suffix for the target ARN. For example, specifying `TargetName` as myvolume results in the target ARN of `arn:aws:storagegateway:us-east-2:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume`. The target name must be unique across all volumes on a gateway.<br>If you don't specify a value, Storage Gateway uses the value that was previously used for this volume as the new target name. |
| `VolumeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume to attach to the specified gateway. |
| `NetworkInterfaceId` | string | yes |  | The network interface of the gateway on which to expose the iSCSI target. Accepts IPv4 and IPv6 addresses. Use DescribeGatewayInformation to get a list of the network interfaces available on a gateway.<br>Valid Values: A valid IP address. |
| `DiskId` | string | no | length 1..300 | The unique device ID or other distinguishing data that identifies the local disk used to create the volume. This value is only required when you are attaching a stored volume. |

Response (`AttachVolumeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume that was attached to the gateway. |
| `TargetARN` | string | length 50..800 | The Amazon Resource Name (ARN) of the volume target, which includes the iSCSI name for the initiator that was used to connect to the target. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `CancelArchival`

- Cancels archiving of a virtual tape to the virtual tape shelf (VTS) after the archiving process is initiated. This operation is only supported in the tape gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.CancelArchival`
- CLI: `aws storagegateway cancel-archival`
- boto3: `cancel_archival` (client `storagegateway`)
- IAM actions: `storagegateway:CancelArchival`

Request (`CancelArchivalInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `TapeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the virtual tape you want to cancel archiving for. |

Response (`CancelArchivalOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TapeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the virtual tape for which archiving was canceled. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `CancelArchival`, lines 1287-1297 of the model file, verbatim): To cancel virtual tape archiving

```json
          {
            "title": "To cancel virtual tape archiving",
            "documentation": "Cancels archiving of a virtual tape to the virtual tape shelf (VTS) after the archiving process is initiated.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "TapeARN": "arn:aws:storagegateway:us-east-1:999999999999:tape/AMZN01A2A4"
            },
            "output": {
              "TapeARN": "arn:aws:storagegateway:us-east-1:999999999999:tape/AMZN01A2A4"
            }
          }
```

### `CancelCacheReport`

- Cancels generation of a specified cache report. You can use this operation to manually cancel an IN-PROGRESS report for any reason. This action changes the report status from IN-PROGRESS to CANCELLED. You can only cancel in-progress reports. If the the report you attempt to cancel is in FAILED, ERROR, or COMPLETED state, the cancel operation returns an error.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.CancelCacheReport`
- CLI: `aws storagegateway cancel-cache-report`
- boto3: `cancel_cache_report` (client `storagegateway`)
- IAM actions: `storagegateway:CancelCacheReport`

Request (`CancelCacheReportInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheReportARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the cache report you want to cancel. |

Response (`CancelCacheReportOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheReportARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the cache report you want to cancel. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `CancelRetrieval`

- Cancels retrieval of a virtual tape from the virtual tape shelf (VTS) to a gateway after the retrieval process is initiated. The virtual tape is returned to the VTS. This operation is only supported in the tape gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.CancelRetrieval`
- CLI: `aws storagegateway cancel-retrieval`
- boto3: `cancel_retrieval` (client `storagegateway`)
- IAM actions: `storagegateway:CancelRetrieval`

Request (`CancelRetrievalInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `TapeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the virtual tape you want to cancel retrieval for. |

Response (`CancelRetrievalOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TapeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the virtual tape for which retrieval was canceled. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `CancelRetrieval`, lines 1406-1416 of the model file, verbatim): To cancel virtual tape retrieval

```json
          {
            "title": "To cancel virtual tape retrieval",
            "documentation": "Cancels retrieval of a virtual tape from the virtual tape shelf (VTS) to a gateway after the retrieval process is initiated.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "TapeARN": "arn:aws:storagegateway:us-east-1:999999999999:tape/AMZN01A2A4"
            },
            "output": {
              "TapeARN": "arn:aws:storagegateway:us-east-1:999999999999:tape/AMZN01A2A4"
            }
          }
```

### `CreateCachediSCSIVolume`

- Creates a cached volume on a specified cached volume gateway. This operation is only supported in the cached volume gateway type.<br>Note:<br>Cache storage must be allocated to the gateway before you can create a cached volume. Use the AddCache operation to add cache storage to a gateway.<br>In the request, you must specify the gateway, size of the volume in bytes, the iSCSI target name, an IP address on which to expose the target, and a unique client token. In response, the gateway creates the volume and returns information about it. This information includes the volume Amazon Resource Name (ARN), its size, and the iSCSI target ARN that initiators can use to connect to the volume target.<br>Optionally, you can provide the ARN for an existing volume as the `SourceVolumeARN` for this cached volume, which creates an exact copy of the existing volume’s latest recovery point. The `VolumeSizeInBytes` value must be equal to or larger than the size of the copied volume, in bytes.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.CreateCachediSCSIVolume`
- CLI: `aws storagegateway create-cached-iscsi-volume`
- boto3: `create_cached_iscsi_volume` (client `storagegateway`)
- IAM actions: `storagegateway:AddTagsToResource`, `storagegateway:CreateCachediSCSIVolume`

Request (`CreateCachediSCSIVolumeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `VolumeSizeInBytes` | long | yes | model default `0` | The size of the volume in bytes. |
| `SnapshotId` | string | no | pattern `^\Asnap-([0-9A-Fa-f]{8}\|[0-9A-Fa-f]{17})\z$` | The snapshot ID (e.g. "snap-1122aabb") of the snapshot to restore as the new cached volume. Specify this field if you want to create the iSCSI storage volume from a snapshot; otherwise, do not include this field. To list snapshots for your account use [DescribeSnapshots](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeSnapshots.html) in the Amazon Elastic Compute Cloud API Reference. |
| `TargetName` | string | yes | length 1..200; pattern `^[-\.;a-z0-9]+$` | The name of the iSCSI target used by an initiator to connect to a volume and used as a suffix for the target ARN. For example, specifying `TargetName` as myvolume results in the target ARN of `arn:aws:storagegateway:us-east-2:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume`. The target name must be unique across all volumes on a gateway.<br>If you don't specify a value, Storage Gateway uses the value that was previously used for this volume as the new target name. |
| `SourceVolumeARN` | string | no | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The ARN for an existing volume. Specifying this ARN makes the new volume into an exact copy of the specified existing volume's latest recovery point. The `VolumeSizeInBytes` value for this new volume must be equal to or larger than the size of the existing volume, in bytes. |
| `NetworkInterfaceId` | string | yes |  | The network interface of the gateway on which to expose the iSCSI target. Accepts IPv4 and IPv6 addresses. Use DescribeGatewayInformation to get a list of the network interfaces available on a gateway.<br>Valid Values: A valid IP address. |
| `ClientToken` | string | yes | length 5..100 | A unique identifier that you use to retry a request. If you retry a request, use the same `ClientToken` you specified in the initial request. |
| `KMSEncrypted` | boolean | no |  | Set to `true` to use Amazon S3 server-side encryption with your own KMS key, or `false` to use a key managed by Amazon S3. Optional.<br>Valid Values: `true` \| `false` |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` | The Amazon Resource Name (ARN) of a symmetric customer master key (CMK) used for Amazon S3 server-side encryption. Storage Gateway does not support asymmetric CMKs. This value can only be set when `KMSEncrypted` is `true`. Optional. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags that you can assign to a cached volume. Each tag is a key-value pair.<br>Note:<br>Valid characters for key and value are letters, spaces, and numbers that you can represent in UTF-8 format, and the following special characters: + - = . \_ : / @. The maximum length of a tag's key is 128 characters, and the maximum length for a tag's value is 256 characters. |

Response (`CreateCachediSCSIVolumeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the configured volume. |
| `TargetARN` | string | length 50..800 | The Amazon Resource Name (ARN) of the volume target, which includes the iSCSI name that initiators can use to connect to the target. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `CreateNFSFileShare`

- Creates a Network File System (NFS) file share on an existing S3 File Gateway. In Storage Gateway, a file share is a file system mount point backed by Amazon S3 cloud storage. Storage Gateway exposes file shares using an NFS interface. This operation is only supported for S3 File Gateways.<br>Important:<br>S3 File gateway requires Security Token Service (Amazon Web Services STS) to be activated to enable you to create a file share. Make sure Amazon Web Services STS is activated in the Amazon Web Services Region you are creating your S3 File Gateway in. If Amazon Web Services STS is not activated in the Amazon Web Services Region, activate it. For information about how to activate Amazon Web Services STS, see [Activating and deactivating Amazon Web Services STS in an Amazon Web Services Region](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_enable-regions.html) in the Identity and Access Management User Guide.<br>S3 File Gateways do not support creating hard or symbolic links on a file share.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.CreateNFSFileShare`
- CLI: `aws storagegateway create-nfs-file-share`
- boto3: `create_nfs_file_share` (client `storagegateway`)
- IAM actions: `storagegateway:AddTagsToResource`, `storagegateway:CreateNFSFileShare`, `iam:PassRole`

Request (`CreateNFSFileShareInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | yes | length 5..100 | A unique string value that you supply that is used by S3 File Gateway to ensure idempotent file share creation. |
| `NFSFileShareDefaults` | [NFSFileShareDefaults](shapes-1.md#nfsfilesharedefaults) | no |  | File share default values. Optional. |
| `GatewayARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the S3 File Gateway on which you want to create a file share. |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | no |  | A value that specifies the type of server-side encryption that the file share will use for the data that it stores in Amazon S3.<br>Note:<br>We recommend using `EncryptionType` instead of `KMSEncrypted` to set the file share encryption method. You do not need to provide values for both parameters.<br>If values for both parameters exist in the same request, then the specified encryption methods must not conflict. For example, if `EncryptionType` is `SseS3`, then `KMSEncrypted` must be `false`. If `EncryptionType` is `SseKms` or `DsseKms`, then `KMSEncrypted` must be `true`. |
| `KMSEncrypted` | boolean | no | deprecated: KMSEncrypted is deprecated, use EncryptionType instead. | Optional. Set to `true` to use Amazon S3 server-side encryption with your own KMS key (SSE-KMS), or `false` to use a key managed by Amazon S3 (SSE-S3). To use dual-layer encryption (DSSE-KMS), set the `EncryptionType` parameter instead.<br>Note:<br>We recommend using `EncryptionType` instead of `KMSEncrypted` to set the file share encryption method. You do not need to provide values for both parameters.<br>If values for both parameters exist in the same request, then the specified encryption methods must not conflict. For example, if `EncryptionType` is `SseS3`, then `KMSEncrypted` must be `false`. If `EncryptionType` is `SseKms` or `DsseKms`, then `KMSEncrypted` must be `true`.<br>Valid Values: `true` \| `false` |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` | Optional. The Amazon Resource Name (ARN) of a symmetric customer master key (CMK) used for Amazon S3 server-side encryption. Storage Gateway does not support asymmetric CMKs. This value must be set if `KMSEncrypted` is `true`, or if `EncryptionType` is `SseKms` or `DsseKms`. |
| `Role` | string | yes | length 20..2048; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):iam::([0-9]+):role/(\S+)$` | The ARN of the Identity and Access Management (IAM) role that an S3 File Gateway assumes when it accesses the underlying storage. |
| `LocationARN` | string | yes | length 16..1400 | A custom ARN for the backend storage used for storing data for file shares. It includes a resource ARN with an optional prefix concatenation. The prefix must end with a forward slash (/).<br>Note:<br>You can specify LocationARN as a bucket ARN, access point ARN or access point alias, as shown in the following examples.<br>Bucket ARN:<br>`arn:aws:s3:::amzn-s3-demo-bucket/prefix/`<br>Access point ARN:<br>`arn:aws:s3:region:account-id:accesspoint/access-point-name/prefix/`<br>If you specify an access point, the bucket policy must be configured to delegate access control to the access point. For information, see [Delegating access control to access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-policies.html#access-points-delegating-control) in the Amazon S3 User Guide.<br>Access point alias:<br>`test-ap-ab123cdef4gehijklmn5opqrstuvuse1a-s3alias` |
| `DefaultStorageClass` | string | no | length 5..50 | The default storage class for objects put into an Amazon S3 bucket by the S3 File Gateway. The default value is `S3_STANDARD`. Optional.<br>Valid Values: `S3_STANDARD` \| `S3_INTELLIGENT_TIERING` \| `S3_STANDARD_IA` \| `S3_ONEZONE_IA` |
| `ObjectACL` | [ObjectACL](shapes-1.md#objectacl) | no |  | A value that sets the access control list (ACL) permission for objects in the S3 bucket that a S3 File Gateway puts objects into. The default value is `private`. |
| `ClientList` | list<string> | no | length 1..100 | The list of clients that are allowed to access the S3 File Gateway. The list must contain either valid IPv4/IPv6 addresses or valid CIDR blocks. |
| `Squash` | string | no | length 5..15 | A value that maps a user to anonymous user.<br>Valid values are the following:<br>- `RootSquash`: Only root is mapped to anonymous user.<br>- `NoSquash`: No one is mapped to anonymous user.<br>- `AllSquash`: Everyone is mapped to anonymous user. |
| `ReadOnly` | boolean | no |  | A value that sets the write status of a file share. Set this value to `true` to set the write status to read-only, otherwise set to `false`.<br>Valid Values: `true` \| `false` |
| `GuessMIMETypeEnabled` | boolean | no |  | A value that enables guessing of the MIME type for uploaded objects based on file extensions. Set this value to `true` to enable MIME type guessing, otherwise set to `false`. The default value is `true`.<br>Valid Values: `true` \| `false` |
| `RequesterPays` | boolean | no |  | A value that sets who pays the cost of the request and the cost associated with data download from the S3 bucket. If this value is set to `true`, the requester pays the costs; otherwise, the S3 bucket owner pays. However, the S3 bucket owner always pays the cost of storing data.<br>Note:<br>`RequesterPays` is a configuration for the S3 bucket that backs the file share, so make sure that the configuration on the file share is the same as the S3 bucket configuration.<br>Valid Values: `true` \| `false` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags that can be assigned to the NFS file share. Each tag is a key-value pair.<br>Note:<br>Valid characters for key and value are letters, spaces, and numbers representable in UTF-8 format, and the following special characters: + - = . \_ : / @. The maximum length of a tag's key is 128 characters, and the maximum length for a tag's value is 256. |
| `FileShareName` | string | no | length 1..255 | The name of the file share. Optional.<br>Note:<br>`FileShareName` must be set if an S3 prefix name is set in `LocationARN`, or if an access point or access point alias is used.<br>A valid NFS file share name can only contain the following characters: `a`-`z`, `A`-`Z`, `0`-`9`, `-`, `.`, and `_`. |
| `CacheAttributes` | [CacheAttributes](shapes-1.md#cacheattributes) | no |  | Specifies refresh cache information for the file share. |
| `NotificationPolicy` | string | no | length 2..100; pattern `^\{[\w\s:\{\}\[\]"]*}$` | The notification policy of the file share. `SettlingTimeInSeconds` controls the number of seconds to wait after the last point in time a client wrote to a file before generating an `ObjectUploaded` notification. Because clients can make many small writes to files, it's best to set this parameter for as long as possible to avoid generating multiple notifications for the same file in a small time period.<br>Note:<br>`SettlingTimeInSeconds` has no effect on the timing of the object uploading to Amazon S3, only the timing of the notification.<br>This setting is not meant to specify an exact time at which the notification will be sent. In some cases, the gateway might require more than the specified delay time to generate and send notifications.<br>The following example sets `NotificationPolicy` on with `SettlingTimeInSeconds` set to 60.<br>`{\"Upload\": {\"SettlingTimeInSeconds\": 60}}`<br>The following example sets `NotificationPolicy` off.<br>`{}` |
| `VPCEndpointDNSName` | string | no | length 1..255; pattern `^(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-]*[A-Za-z0-9])$` | Specifies the DNS name for the VPC endpoint that the NFS file share uses to connect to Amazon S3.<br>Note:<br>This parameter is required for NFS file shares that connect to Amazon S3 through a VPC endpoint, a VPC access point, or an access point alias that points to a VPC access point. |
| `BucketRegion` | string | no | length 1..25 | Specifies the Region of the S3 bucket where the NFS file share stores files.<br>Note:<br>This parameter is required for NFS file shares that connect to Amazon S3 through a VPC endpoint, a VPC access point, or an access point alias that points to a VPC access point. |
| `AuditDestinationARN` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the storage used for audit logs. |

Response (`CreateNFSFileShareOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileShareARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the newly created file share. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `CreateSMBFileShare`

- Creates a Server Message Block (SMB) file share on an existing S3 File Gateway. In Storage Gateway, a file share is a file system mount point backed by Amazon S3 cloud storage. Storage Gateway exposes file shares using an SMB interface. This operation is only supported for S3 File Gateways.<br>Important:<br>S3 File Gateways require Security Token Service (Amazon Web Services STS) to be activated to enable you to create a file share. Make sure that Amazon Web Services STS is activated in the Amazon Web Services Region you are creating your S3 File Gateway in. If Amazon Web Services STS is not activated in this Amazon Web Services Region, activate it. For information about how to activate Amazon Web Services STS, see [Activating and deactivating Amazon Web Services STS in an Amazon Web Services Region](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_enable-regions.html) in the Identity and Access Management User Guide.<br>File gateways don't support creating hard or symbolic links on a file share.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.CreateSMBFileShare`
- CLI: `aws storagegateway create-smb-file-share`
- boto3: `create_smb_file_share` (client `storagegateway`)
- IAM actions: `storagegateway:AddTagsToResource`, `storagegateway:CreateSMBFileShare`, `iam:PassRole`

Request (`CreateSMBFileShareInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | yes | length 5..100 | A unique string value that you supply that is used by S3 File Gateway to ensure idempotent file share creation. |
| `GatewayARN` | string | yes | length 50..500 | The ARN of the S3 File Gateway on which you want to create a file share. |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | no |  | A value that specifies the type of server-side encryption that the file share will use for the data that it stores in Amazon S3.<br>Note:<br>We recommend using `EncryptionType` instead of `KMSEncrypted` to set the file share encryption method. You do not need to provide values for both parameters.<br>If values for both parameters exist in the same request, then the specified encryption methods must not conflict. For example, if `EncryptionType` is `SseS3`, then `KMSEncrypted` must be `false`. If `EncryptionType` is `SseKms` or `DsseKms`, then `KMSEncrypted` must be `true`. |
| `KMSEncrypted` | boolean | no | deprecated: KMSEncrypted is deprecated, use EncryptionType instead. | Optional. Set to `true` to use Amazon S3 server-side encryption with your own KMS key (SSE-KMS), or `false` to use a key managed by Amazon S3 (SSE-S3). To use dual-layer encryption (DSSE-KMS), set the `EncryptionType` parameter instead.<br>Note:<br>We recommend using `EncryptionType` instead of `KMSEncrypted` to set the file share encryption method. You do not need to provide values for both parameters.<br>If values for both parameters exist in the same request, then the specified encryption methods must not conflict. For example, if `EncryptionType` is `SseS3`, then `KMSEncrypted` must be `false`. If `EncryptionType` is `SseKms` or `DsseKms`, then `KMSEncrypted` must be `true`.<br>Valid Values: `true` \| `false` |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` | Optional. The Amazon Resource Name (ARN) of a symmetric customer master key (CMK) used for Amazon S3 server-side encryption. Storage Gateway does not support asymmetric CMKs. This value must be set if `KMSEncrypted` is `true`, or if `EncryptionType` is `SseKms` or `DsseKms`. |
| `Role` | string | yes | length 20..2048; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):iam::([0-9]+):role/(\S+)$` | The ARN of the Identity and Access Management (IAM) role that an S3 File Gateway assumes when it accesses the underlying storage. |
| `LocationARN` | string | yes | length 16..1400 | A custom ARN for the backend storage used for storing data for file shares. It includes a resource ARN with an optional prefix concatenation. The prefix must end with a forward slash (/).<br>Note:<br>You can specify LocationARN as a bucket ARN, access point ARN or access point alias, as shown in the following examples.<br>Bucket ARN:<br>`arn:aws:s3:::amzn-s3-demo-bucket/prefix/`<br>Access point ARN:<br>`arn:aws:s3:region:account-id:accesspoint/access-point-name/prefix/`<br>If you specify an access point, the bucket policy must be configured to delegate access control to the access point. For information, see [Delegating access control to access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-policies.html#access-points-delegating-control) in the Amazon S3 User Guide.<br>Access point alias:<br>`test-ap-ab123cdef4gehijklmn5opqrstuvuse1a-s3alias` |
| `DefaultStorageClass` | string | no | length 5..50 | The default storage class for objects put into an Amazon S3 bucket by the S3 File Gateway. The default value is `S3_STANDARD`. Optional.<br>Valid Values: `S3_STANDARD` \| `S3_INTELLIGENT_TIERING` \| `S3_STANDARD_IA` \| `S3_ONEZONE_IA` |
| `ObjectACL` | [ObjectACL](shapes-1.md#objectacl) | no |  | A value that sets the access control list (ACL) permission for objects in the S3 bucket that a S3 File Gateway puts objects into. The default value is `private`. |
| `ReadOnly` | boolean | no |  | A value that sets the write status of a file share. Set this value to `true` to set the write status to read-only, otherwise set to `false`.<br>Valid Values: `true` \| `false` |
| `GuessMIMETypeEnabled` | boolean | no |  | A value that enables guessing of the MIME type for uploaded objects based on file extensions. Set this value to `true` to enable MIME type guessing, otherwise set to `false`. The default value is `true`.<br>Valid Values: `true` \| `false` |
| `RequesterPays` | boolean | no |  | A value that sets who pays the cost of the request and the cost associated with data download from the S3 bucket. If this value is set to `true`, the requester pays the costs; otherwise, the S3 bucket owner pays. However, the S3 bucket owner always pays the cost of storing data.<br>Note:<br>`RequesterPays` is a configuration for the S3 bucket that backs the file share, so make sure that the configuration on the file share is the same as the S3 bucket configuration.<br>Valid Values: `true` \| `false` |
| `SMBACLEnabled` | boolean | no |  | Set this value to `true` to enable access control list (ACL) on the SMB file share. Set it to `false` to map file and directory permissions to the POSIX permissions.<br>For more information, see [Using Windows ACLs to limit SMB file share access](https://docs.aws.amazon.com/filegateway/latest/files3/smb-acl.html) in the Amazon S3 File Gateway User Guide.<br>Valid Values: `true` \| `false` |
| `AccessBasedEnumeration` | boolean | no |  | The files and folders on this share will only be visible to users with read access. |
| `AdminUserList` | list<string> | no | length 0..100 | A list of users or groups in the Active Directory that will be granted administrator privileges on the file share. These users can do all file operations as the super-user. Acceptable formats include: `DOMAIN\User1`, `user1`, `@group1`, and `@DOMAIN\group1`.<br>Important:<br>Use this option very carefully, because any user in this list can do anything they like on the file share, regardless of file permissions. |
| `ValidUserList` | list<string> | no | length 0..100 | A list of users or groups in the Active Directory that are allowed to access the file share. A group must be prefixed with the @ character. Acceptable formats include: `DOMAIN\User1`, `user1`, `@group1`, and `@DOMAIN\group1`. Can only be set if Authentication is set to `ActiveDirectory`. |
| `InvalidUserList` | list<string> | no | length 0..100 | A list of users or groups in the Active Directory that are not allowed to access the file share. A group must be prefixed with the @ character. Acceptable formats include: `DOMAIN\User1`, `user1`, `@group1`, and `@DOMAIN\group1`. Can only be set if Authentication is set to `ActiveDirectory`. |
| `AuditDestinationARN` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the storage used for audit logs. |
| `Authentication` | string | no | length 5..15 | The authentication method that users use to access the file share. The default is `ActiveDirectory`.<br>Valid Values: `ActiveDirectory` \| `GuestAccess` |
| `CaseSensitivity` | [CaseSensitivity](shapes-1.md#casesensitivity) | no |  | The case of an object name in an Amazon S3 bucket. For `ClientSpecified`, the client determines the case sensitivity. For `CaseSensitive`, the gateway determines the case sensitivity. The default value is `ClientSpecified`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags that can be assigned to the NFS file share. Each tag is a key-value pair.<br>Note:<br>Valid characters for key and value are letters, spaces, and numbers representable in UTF-8 format, and the following special characters: + - = . \_ : / @. The maximum length of a tag's key is 128 characters, and the maximum length for a tag's value is 256. |
| `FileShareName` | string | no | length 1..255 | The name of the file share. Optional.<br>Note:<br>`FileShareName` must be set if an S3 prefix name is set in `LocationARN`, or if an access point or access point alias is used.<br>A valid SMB file share name cannot contain the following characters: `[`,`]`,`#`,`;`,`<`,`>`,`:`,`"`,`\`,`/`,`\|`,`?`,`*`,`+`, or ASCII control characters `1-31`. |
| `CacheAttributes` | [CacheAttributes](shapes-1.md#cacheattributes) | no |  | Specifies refresh cache information for the file share. |
| `NotificationPolicy` | string | no | length 2..100; pattern `^\{[\w\s:\{\}\[\]"]*}$` | The notification policy of the file share. `SettlingTimeInSeconds` controls the number of seconds to wait after the last point in time a client wrote to a file before generating an `ObjectUploaded` notification. Because clients can make many small writes to files, it's best to set this parameter for as long as possible to avoid generating multiple notifications for the same file in a small time period.<br>Note:<br>`SettlingTimeInSeconds` has no effect on the timing of the object uploading to Amazon S3, only the timing of the notification.<br>This setting is not meant to specify an exact time at which the notification will be sent. In some cases, the gateway might require more than the specified delay time to generate and send notifications.<br>The following example sets `NotificationPolicy` on with `SettlingTimeInSeconds` set to 60.<br>`{\"Upload\": {\"SettlingTimeInSeconds\": 60}}`<br>The following example sets `NotificationPolicy` off.<br>`{}` |
| `VPCEndpointDNSName` | string | no | length 1..255; pattern `^(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-]*[A-Za-z0-9])$` | Specifies the DNS name for the VPC endpoint that the SMB file share uses to connect to Amazon S3.<br>Note:<br>This parameter is required for SMB file shares that connect to Amazon S3 through a VPC endpoint, a VPC access point, or an access point alias that points to a VPC access point. |
| `BucketRegion` | string | no | length 1..25 | Specifies the Region of the S3 bucket where the SMB file share stores files.<br>Note:<br>This parameter is required for SMB file shares that connect to Amazon S3 through a VPC endpoint, a VPC access point, or an access point alias that points to a VPC access point. |
| `OplocksEnabled` | boolean | no |  | Specifies whether opportunistic locking is enabled for the SMB file share.<br>Note:<br>Enabling opportunistic locking on case-sensitive shares is not recommended for workloads that involve access to files with the same name in different case.<br>Valid Values: `true` \| `false` |

Response (`CreateSMBFileShareOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileShareARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the newly created file share. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `CreateSnapshot`

- Initiates a snapshot of a volume.<br>Storage Gateway provides the ability to back up point-in-time snapshots of your data to Amazon Simple Storage (Amazon S3) for durable off-site recovery, and also import the data to an Amazon Elastic Block Store (EBS) volume in Amazon Elastic Compute Cloud (EC2). You can take snapshots of your gateway volume on a scheduled or ad hoc basis. This API enables you to take an ad hoc snapshot. For more information, see [Editing a snapshot schedule](https://docs.aws.amazon.com/storagegateway/latest/userguide/managing-volumes.html#SchedulingSnapshot).<br>In the `CreateSnapshot` request, you identify the volume by providing its Amazon Resource Name (ARN). You must also provide description for the snapshot. When Storage Gateway takes the snapshot of specified volume, the snapshot and description appears in the Storage Gateway console. In response, Storage Gateway returns you a snapshot ID. You can use this snapshot ID to check the snapshot progress or later use it when you want to create a volume from a snapshot. This operation is only supported in stored and cached volume gateway type.<br>Note:<br>To list or delete a snapshot, you must use the Amazon EC2 API. For more information, see [DescribeSnapshots](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeSnapshots.html) or [DeleteSnapshot](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeleteSnapshot.html) in the Amazon Elastic Compute Cloud API Reference.<br>Important:<br>Volume and snapshot IDs are changing to a longer length ID format. For more information, see the important note on the [Welcome](https://docs.aws.amazon.com/storagegateway/latest/APIReference/Welcome.html) page.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.CreateSnapshot`
- CLI: `aws storagegateway create-snapshot`
- boto3: `create_snapshot` (client `storagegateway`)
- IAM actions: `storagegateway:CreateSnapshot`

Request (`CreateSnapshotInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume. Use the ListVolumes operation to return a list of gateway volumes. |
| `SnapshotDescription` | string | yes | length 1..255 | Textual description of the snapshot that appears in the Amazon EC2 console, Elastic Block Store snapshots panel in the Description field, and in the Storage Gateway snapshot Details pane, Description field. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags that can be assigned to a snapshot. Each tag is a key-value pair.<br>Note:<br>Valid characters for key and value are letters, spaces, and numbers representable in UTF-8 format, and the following special characters: + - = . \_ : / @. The maximum length of a tag's key is 128 characters, and the maximum length for a tag's value is 256. |

Response (`CreateSnapshotOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume of which the snapshot was taken. |
| `SnapshotId` | string | pattern `^\Asnap-([0-9A-Fa-f]{8}\|[0-9A-Fa-f]{17})\z$` | The snapshot ID that is used to refer to the snapshot in future operations such as describing snapshots (Amazon Elastic Compute Cloud API `DescribeSnapshots`) or creating a volume from a snapshot (CreateStorediSCSIVolume). |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception), [`ServiceUnavailableError`](shapes-1.md#serviceunavailableerror)

Example from the model (`smithy.api#examples` of `CreateSnapshot`, lines 2089-2100 of the model file, verbatim): To create a snapshot of a gateway volume

```json
          {
            "title": "To create a snapshot of a gateway volume",
            "documentation": "Initiates an ad-hoc snapshot of a gateway volume.",
            "input": {
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB",
              "SnapshotDescription": "My root volume snapshot as of 10/03/2017"
            },
            "output": {
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB",
              "SnapshotId": "snap-78e22663"
            }
          }
```

### `CreateSnapshotFromVolumeRecoveryPoint`

- Initiates a snapshot of a gateway from a volume recovery point. This operation is only supported in the cached volume gateway type.<br>A volume recovery point is a point in time at which all data of the volume is consistent and from which you can create a snapshot. To get a list of volume recovery point for cached volume gateway, use ListVolumeRecoveryPoints.<br>In the `CreateSnapshotFromVolumeRecoveryPoint` request, you identify the volume by providing its Amazon Resource Name (ARN). You must also provide a description for the snapshot. When the gateway takes a snapshot of the specified volume, the snapshot and its description appear in the Storage Gateway console. In response, the gateway returns you a snapshot ID. You can use this snapshot ID to check the snapshot progress or later use it when you want to create a volume from a snapshot.<br>Note:<br>To list or delete a snapshot, you must use the Amazon EC2 API. For more information, see [DescribeSnapshots](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeSnapshots.html) or [DeleteSnapshot](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeleteSnapshot.html) in the Amazon Elastic Compute Cloud API Reference.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.CreateSnapshotFromVolumeRecoveryPoint`
- CLI: `aws storagegateway create-snapshot-from-volume-recovery-point`
- boto3: `create_snapshot_from_volume_recovery_point` (client `storagegateway`)
- IAM actions: `storagegateway:CreateSnapshotFromVolumeRecoveryPoint`

Request (`CreateSnapshotFromVolumeRecoveryPointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the iSCSI volume target. Use the DescribeStorediSCSIVolumes operation to return to retrieve the TargetARN for specified VolumeARN. |
| `SnapshotDescription` | string | yes | length 1..255 | Textual description of the snapshot that appears in the Amazon EC2 console, Elastic Block Store snapshots panel in the Description field, and in the Storage Gateway snapshot Details pane, Description field. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags that can be assigned to a snapshot. Each tag is a key-value pair.<br>Note:<br>Valid characters for key and value are letters, spaces, and numbers representable in UTF-8 format, and the following special characters: + - = . \_ : / @. The maximum length of a tag's key is 128 characters, and the maximum length for a tag's value is 256. |

Response (`CreateSnapshotFromVolumeRecoveryPointOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotId` | string | pattern `^\Asnap-([0-9A-Fa-f]{8}\|[0-9A-Fa-f]{17})\z$` | The ID of the snapshot. |
| `VolumeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the iSCSI volume target. Use the DescribeStorediSCSIVolumes operation to return to retrieve the TargetARN for specified VolumeARN. |
| `VolumeRecoveryPointTime` | string |  | The time the volume was created from the recovery point. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception), [`ServiceUnavailableError`](shapes-1.md#serviceunavailableerror)

Example from the model (`smithy.api#examples` of `CreateSnapshotFromVolumeRecoveryPoint`, lines 2126-2138 of the model file, verbatim): To create a snapshot of a gateway volume

```json
          {
            "title": "To create a snapshot of a gateway volume",
            "documentation": "Initiates a snapshot of a gateway from a volume recovery point.",
            "input": {
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB",
              "SnapshotDescription": "My root volume snapshot as of 2017-06-30T10:10:10.000Z"
            },
            "output": {
              "SnapshotId": "snap-78e22663",
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB",
              "VolumeRecoveryPointTime": "2017-06-30T10:10:10.000Z"
            }
          }
```

### `CreateStorediSCSIVolume`

- Creates a volume on a specified gateway. This operation is only supported in the stored volume gateway type.<br>The size of the volume to create is inferred from the disk size. You can choose to preserve existing data on the disk, create volume from an existing snapshot, or create an empty volume. If you choose to create an empty gateway volume, then any existing data on the disk is erased.<br>In the request, you must specify the gateway and the disk information on which you are creating the volume. In response, the gateway creates the volume and returns volume information such as the volume Amazon Resource Name (ARN), its size, and the iSCSI target ARN that initiators can use to connect to the volume target.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.CreateStorediSCSIVolume`
- CLI: `aws storagegateway create-stored-iscsi-volume`
- boto3: `create_stored_iscsi_volume` (client `storagegateway`)
- IAM actions: `storagegateway:AddTagsToResource`, `storagegateway:CreateStorediSCSIVolume`

Request (`CreateStorediSCSIVolumeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `DiskId` | string | yes | length 1..300 | The unique identifier for the gateway local disk that is configured as a stored volume. Use [ListLocalDisks](https://docs.aws.amazon.com/storagegateway/latest/userguide/API_ListLocalDisks.html) to list disk IDs for a gateway. |
| `SnapshotId` | string | no | pattern `^\Asnap-([0-9A-Fa-f]{8}\|[0-9A-Fa-f]{17})\z$` | The snapshot ID (e.g., "snap-1122aabb") of the snapshot to restore as the new stored volume. Specify this field if you want to create the iSCSI storage volume from a snapshot; otherwise, do not include this field. To list snapshots for your account use [DescribeSnapshots](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeSnapshots.html) in the Amazon Elastic Compute Cloud API Reference. |
| `PreserveExistingData` | boolean | yes | model default `false` | Set to `true` if you want to preserve the data on the local disk. Otherwise, set to `false` to create an empty volume.<br>Valid Values: `true` \| `false` |
| `TargetName` | string | yes | length 1..200; pattern `^[-\.;a-z0-9]+$` | The name of the iSCSI target used by an initiator to connect to a volume and used as a suffix for the target ARN. For example, specifying `TargetName` as myvolume results in the target ARN of `arn:aws:storagegateway:us-east-2:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume`. The target name must be unique across all volumes on a gateway.<br>If you don't specify a value, Storage Gateway uses the value that was previously used for this volume as the new target name. |
| `NetworkInterfaceId` | string | yes |  | The network interface of the gateway on which to expose the iSCSI target. Accepts IPv4 and IPv6 addresses. Use DescribeGatewayInformation to get a list of the network interfaces available on a gateway.<br>Valid Values: A valid IP address. |
| `KMSEncrypted` | boolean | no |  | Set to `true` to use Amazon S3 server-side encryption with your own KMS key, or `false` to use a key managed by Amazon S3. Optional.<br>Valid Values: `true` \| `false` |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` | The Amazon Resource Name (ARN) of a symmetric customer master key (CMK) used for Amazon S3 server-side encryption. Storage Gateway does not support asymmetric CMKs. This value can only be set when `KMSEncrypted` is `true`. Optional. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags that can be assigned to a stored volume. Each tag is a key-value pair.<br>Note:<br>Valid characters for key and value are letters, spaces, and numbers representable in UTF-8 format, and the following special characters: + - = . \_ : / @. The maximum length of a tag's key is 128 characters, and the maximum length for a tag's value is 256. |

Response (`CreateStorediSCSIVolumeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the configured volume. |
| `VolumeSizeInBytes` | long | model default `0` | The size of the volume in bytes. |
| `TargetARN` | string | length 50..800 | The Amazon Resource Name (ARN) of the volume target, which includes the iSCSI name that initiators can use to connect to the target. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `CreateStorediSCSIVolume`, lines 2265-2281 of the model file, verbatim): To create a stored iSCSI volume

```json
          {
            "title": "To create a stored iSCSI volume",
            "documentation": "Creates a stored volume on a specified stored gateway.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "DiskId": "pci-0000:03:00.0-scsi-0:0:0:0",
              "SnapshotId": "snap-f47b7b94",
              "PreserveExistingData": true,
              "TargetName": "my-volume",
              "NetworkInterfaceId": "10.1.1.1"
            },
            "output": {
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB",
              "VolumeSizeInBytes": 1099511627776,
              "TargetARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume"
            }
          }
```

### `CreateTapePool`

- Creates a new custom tape pool. You can use custom tape pool to enable tape retention lock on tapes that are archived in the custom pool.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.CreateTapePool`
- CLI: `aws storagegateway create-tape-pool`
- boto3: `create_tape_pool` (client `storagegateway`)
- IAM actions: `storagegateway:AddTagsToResource`, `storagegateway:CreateTapePool`

Request (`CreateTapePoolInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolName` | string | yes | length 1..100; pattern `^[ -\.0-\[\]-~]*[!-\.0-\[\]-~][ -\.0-\[\]-~]*$` | The name of the new custom tape pool. |
| `StorageClass` | [TapeStorageClass](shapes-1.md#tapestorageclass) | yes |  | The storage class that is associated with the new custom pool. When you use your backup application to eject the tape, the tape is archived directly into the storage class (S3 Glacier or S3 Glacier Deep Archive) that corresponds to the pool. |
| `RetentionLockType` | [RetentionLockType](shapes-1.md#retentionlocktype) | no |  | Tape retention lock can be configured in two modes. When configured in governance mode, Amazon Web Services accounts with specific IAM permissions are authorized to remove the tape retention lock from archived virtual tapes. When configured in compliance mode, the tape retention lock cannot be removed by any user, including the root Amazon Web Services account. |
| `RetentionLockTimeInDays` | integer | no | range 0..36500 | Tape retention lock time is set in days. Tape retention lock can be enabled for up to 100 years (36,500 days). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags that can be assigned to tape pool. Each tag is a key-value pair.<br>Note:<br>Valid characters for key and value are letters, spaces, and numbers representable in UTF-8 format, and the following special characters: + - = . \_ : / @. The maximum length of a tag's key is 128 characters, and the maximum length for a tag's value is 256. |

Response (`CreateTapePoolOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PoolARN` | string | length 50..500 | The unique Amazon Resource Name (ARN) that represents the custom tape pool. Use the ListTapePools operation to return a list of tape pools for your account and Amazon Web Services Region. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `CreateTapeWithBarcode`

- Creates a virtual tape by using your own barcode. You write data to the virtual tape and then archive the tape. A barcode is unique and cannot be reused if it has already been used on a tape. This applies to barcodes used on deleted tapes. This operation is only supported in the tape gateway type.<br>Note:<br>Cache storage must be allocated to the gateway before you can create a virtual tape. Use the AddCache operation to add cache storage to a gateway.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.CreateTapeWithBarcode`
- CLI: `aws storagegateway create-tape-with-barcode`
- boto3: `create_tape_with_barcode` (client `storagegateway`)
- IAM actions: `storagegateway:AddTagsToResource`, `storagegateway:CreateTapeWithBarcode`

Request (`CreateTapeWithBarcodeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 | The unique Amazon Resource Name (ARN) that represents the gateway to associate the virtual tape with. Use the ListGateways operation to return a list of gateways for your account and Amazon Web Services Region. |
| `TapeSizeInBytes` | long | yes |  | The size, in bytes, of the virtual tape that you want to create.<br>Note:<br>The size must be aligned by gigabyte (1024\*1024\*1024 bytes). |
| `TapeBarcode` | string | yes | length 5..16; pattern `^[A-Z0-9]*$` | The barcode that you want to assign to the tape.<br>Note:<br>Barcodes cannot be reused. This includes barcodes used for tapes that have been deleted. |
| `KMSEncrypted` | boolean | no |  | Set to `true` to use Amazon S3 server-side encryption with your own KMS key, or `false` to use a key managed by Amazon S3. Optional.<br>Valid Values: `true` \| `false` |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` | The Amazon Resource Name (ARN) of a symmetric customer master key (CMK) used for Amazon S3 server-side encryption. Storage Gateway does not support asymmetric CMKs. This value can only be set when `KMSEncrypted` is `true`. Optional. |
| `PoolId` | string | no | length 1..100 | The ID of the pool that you want to add your tape to for archiving. The tape in this pool is archived in the S3 storage class that is associated with the pool. When you use your backup application to eject the tape, the tape is archived directly into the storage class (S3 Glacier or S3 Deep Archive) that corresponds to the pool. |
| `Worm` | boolean | no | model default `false` | Set to `TRUE` if the tape you are creating is to be configured as a write-once-read-many (WORM) tape. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags that can be assigned to a virtual tape that has a barcode. Each tag is a key-value pair.<br>Note:<br>Valid characters for key and value are letters, spaces, and numbers representable in UTF-8 format, and the following special characters: + - = . \_ : / @. The maximum length of a tag's key is 128 characters, and the maximum length for a tag's value is 256. |

Response (`CreateTapeWithBarcodeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TapeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | A unique Amazon Resource Name (ARN) that represents the virtual tape that was created. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `CreateTapeWithBarcode`, lines 2474-2485 of the model file, verbatim): To create a virtual tape using a barcode

```json
          {
            "title": "To create a virtual tape using a barcode",
            "documentation": "Creates a virtual tape by using your own barcode.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B",
              "TapeSizeInBytes": 107374182400,
              "TapeBarcode": "TEST12345"
            },
            "output": {
              "TapeARN": "arn:aws:storagegateway:us-east-1:999999999999:tape/TEST12345"
            }
          }
```

### `CreateTapes`

- Creates one or more virtual tapes. You write data to the virtual tapes and then archive the tapes. This operation is only supported in the tape gateway type.<br>Note:<br>Cache storage must be allocated to the gateway before you can create virtual tapes. Use the AddCache operation to add cache storage to a gateway.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.CreateTapes`
- CLI: `aws storagegateway create-tapes`
- boto3: `create_tapes` (client `storagegateway`)
- IAM actions: `storagegateway:AddTagsToResource`, `storagegateway:CreateTapes`

Request (`CreateTapesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 | The unique Amazon Resource Name (ARN) that represents the gateway to associate the virtual tapes with. Use the ListGateways operation to return a list of gateways for your account and Amazon Web Services Region. |
| `TapeSizeInBytes` | long | yes |  | The size, in bytes, of the virtual tapes that you want to create.<br>Note:<br>The size must be aligned by gigabyte (1024\*1024\*1024 bytes). |
| `ClientToken` | string | yes | length 5..100 | A unique identifier that you use to retry a request. If you retry a request, use the same `ClientToken` you specified in the initial request.<br>Note:<br>Using the same `ClientToken` prevents creating the tape multiple times. |
| `NumTapesToCreate` | integer | yes | range 1..10 | The number of virtual tapes that you want to create. |
| `TapeBarcodePrefix` | string | yes | length 1..4; pattern `^[A-Z]*$` | A prefix that you append to the barcode of the virtual tape you are creating. This prefix makes the barcode unique.<br>Note:<br>The prefix must be 1-4 characters in length and must be one of the uppercase letters from A to Z. |
| `KMSEncrypted` | boolean | no |  | Set to `true` to use Amazon S3 server-side encryption with your own KMS key, or `false` to use a key managed by Amazon S3. Optional.<br>Valid Values: `true` \| `false` |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` | The Amazon Resource Name (ARN) of a symmetric customer master key (CMK) used for Amazon S3 server-side encryption. Storage Gateway does not support asymmetric CMKs. This value can only be set when `KMSEncrypted` is `true`. Optional. |
| `PoolId` | string | no | length 1..100 | The ID of the pool that you want to add your tape to for archiving. The tape in this pool is archived in the S3 storage class that is associated with the pool. When you use your backup application to eject the tape, the tape is archived directly into the storage class (S3 Glacier or S3 Glacier Deep Archive) that corresponds to the pool. |
| `Worm` | boolean | no | model default `false` | Set to `TRUE` if the tape you are creating is to be configured as a write-once-read-many (WORM) tape. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags that can be assigned to a virtual tape. Each tag is a key-value pair.<br>Note:<br>Valid characters for key and value are letters, spaces, and numbers representable in UTF-8 format, and the following special characters: + - = . \_ : / @. The maximum length of a tag's key is 128 characters, and the maximum length for a tag's value is 256. |

Response (`CreateTapesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TapeARNs` | list<string> |  | A list of unique Amazon Resource Names (ARNs) that represents the virtual tapes that were created. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `CreateTapes`, lines 2584-2601 of the model file, verbatim): To create a virtual tape

```json
          {
            "title": "To create a virtual tape",
            "documentation": "Creates one or more virtual tapes.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B",
              "TapeSizeInBytes": 107374182400,
              "ClientToken": "77777",
              "NumTapesToCreate": 3,
              "TapeBarcodePrefix": "TEST"
            },
            "output": {
              "TapeARNs": [
                "arn:aws:storagegateway:us-east-1:999999999999:tape/TEST38A29D",
                "arn:aws:storagegateway:us-east-1:204469490176:tape/TEST3AA29F",
                "arn:aws:storagegateway:us-east-1:204469490176:tape/TEST3BA29E"
              ]
            }
          }
```

### `DeleteAutomaticTapeCreationPolicy`

- Deletes the automatic tape creation policy of a gateway. If you delete this policy, new virtual tapes must be created manually. Use the Amazon Resource Name (ARN) of the gateway in your request to remove the policy.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DeleteAutomaticTapeCreationPolicy`
- CLI: `aws storagegateway delete-automatic-tape-creation-policy`
- boto3: `delete_automatic_tape_creation_policy` (client `storagegateway`)
- IAM actions: `storagegateway:DeleteAutomaticTapeCreationPolicy`

Request (`DeleteAutomaticTapeCreationPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`DeleteAutomaticTapeCreationPolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DeleteBandwidthRateLimit`

- Deletes the bandwidth rate limits of a gateway. You can delete either the upload and download bandwidth rate limit, or you can delete both. If you delete only one of the limits, the other limit remains unchanged. To specify which gateway to work with, use the Amazon Resource Name (ARN) of the gateway in your request. This operation is supported only for the stored volume, cached volume, and tape gateway types.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DeleteBandwidthRateLimit`
- CLI: `aws storagegateway delete-bandwidth-rate-limit`
- boto3: `delete_bandwidth_rate_limit` (client `storagegateway`)
- IAM actions: `storagegateway:DeleteBandwidthRateLimit`

Request (`DeleteBandwidthRateLimitInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `BandwidthType` | string | yes | length 3..25 | One of the BandwidthType values that indicates the gateway bandwidth rate limit to delete.<br>Valid Values: `UPLOAD` \| `DOWNLOAD` \| `ALL` |

Response (`DeleteBandwidthRateLimitOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DeleteBandwidthRateLimit`, lines 2802-2812 of the model file, verbatim): To delete bandwidth rate limits of gateway

```json
          {
            "title": "To delete bandwidth rate limits of gateway",
            "documentation": "Deletes the bandwidth rate limits of a gateway; either the upload or download limit, or both.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "BandwidthType": "All"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            }
          }
```

### `DeleteCacheReport`

- Deletes the specified cache report and any associated tags from the Storage Gateway database. You can only delete completed reports. If the status of the report you attempt to delete still IN-PROGRESS, the delete operation returns an error. You can use `CancelCacheReport` to cancel an IN-PROGRESS report.<br>Note:<br>`DeleteCacheReport` does not delete the report object from your Amazon S3 bucket.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DeleteCacheReport`
- CLI: `aws storagegateway delete-cache-report`
- boto3: `delete_cache_report` (client `storagegateway`)
- IAM actions: `storagegateway:DeleteCacheReport`

Request (`DeleteCacheReportInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheReportARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the cache report you want to delete. |

Response (`DeleteCacheReportOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheReportARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the cache report you want to delete. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DeleteChapCredentials`

- Deletes Challenge-Handshake Authentication Protocol (CHAP) credentials for a specified iSCSI target and initiator pair. This operation is supported in volume and tape gateway types.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DeleteChapCredentials`
- CLI: `aws storagegateway delete-chap-credentials`
- boto3: `delete_chap_credentials` (client `storagegateway`)
- IAM actions: `storagegateway:DeleteChapCredentials`

Request (`DeleteChapCredentialsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetARN` | string | yes | length 50..800 | The Amazon Resource Name (ARN) of the iSCSI volume target. Use the DescribeStorediSCSIVolumes operation to return to retrieve the TargetARN for specified VolumeARN. |
| `InitiatorName` | string | yes | length 1..255; pattern `^[0-9a-z:.-]+$` | The iSCSI initiator that connects to the target. |

Response (`DeleteChapCredentialsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetARN` | string | length 50..800 | The Amazon Resource Name (ARN) of the target. |
| `InitiatorName` | string | length 1..255; pattern `^[0-9a-z:.-]+$` | The iSCSI initiator that connects to the target. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DeleteChapCredentials`, lines 2918-2929 of the model file, verbatim): To delete CHAP credentials

```json
          {
            "title": "To delete CHAP credentials",
            "documentation": "Deletes Challenge-Handshake Authentication Protocol (CHAP) credentials for a specified iSCSI target and initiator pair.",
            "input": {
              "TargetARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume",
              "InitiatorName": "iqn.1991-05.com.microsoft:computername.domain.example.com"
            },
            "output": {
              "TargetARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume",
              "InitiatorName": "iqn.1991-05.com.microsoft:computername.domain.example.com"
            }
          }
```

### `DeleteFileShare`

- Deletes a file share from an S3 File Gateway. This operation is only supported for S3 File Gateways.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DeleteFileShare`
- CLI: `aws storagegateway delete-file-share`
- boto3: `delete_file_share` (client `storagegateway`)
- IAM actions: `storagegateway:DeleteFileShare`

Request (`DeleteFileShareInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileShareARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the file share to be deleted. |
| `ForceDelete` | boolean | no | model default `false` | If this value is set to `true`, the operation deletes a file share immediately and aborts all data uploads to Amazon Web Services. Otherwise, the file share is not deleted until all data is uploaded to Amazon Web Services. This process aborts the data upload process, and the file share enters the `FORCE_DELETING` status.<br>Valid Values: `true` \| `false` |

Response (`DeleteFileShareOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileShareARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the deleted file share. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DeleteGateway`

- Deletes a gateway. To specify which gateway to delete, use the Amazon Resource Name (ARN) of the gateway in your request. The operation deletes the gateway; however, it does not delete the gateway virtual machine (VM) from your host computer.<br>After you delete a gateway, you cannot reactivate it. Completed snapshots of the gateway volumes are not deleted upon deleting the gateway, however, pending snapshots will not complete. After you delete a gateway, your next step is to remove it from your environment.<br>Important:<br>You no longer pay software charges after the gateway is deleted; however, your existing Amazon EBS snapshots persist and you will continue to be billed for these snapshots. You can choose to remove all remaining Amazon EBS snapshots by canceling your Amazon EC2 subscription. If you prefer not to cancel your Amazon EC2 subscription, you can delete your snapshots using the Amazon EC2 console. For more information, see the [Storage Gateway detail page](http://aws.amazon.com/storagegateway).
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DeleteGateway`
- CLI: `aws storagegateway delete-gateway`
- boto3: `delete_gateway` (client `storagegateway`)
- IAM actions: `storagegateway:DeleteGateway`

Request (`DeleteGatewayInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`DeleteGatewayOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DeleteGateway`, lines 3054-3063 of the model file, verbatim): To delete a gatgeway

```json
          {
            "title": "To delete a gatgeway",
            "documentation": "This operation deletes the gateway, but not the gateway's VM from the host computer.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            }
          }
```

### `DeleteSnapshotSchedule`

- Deletes a snapshot of a volume.<br>You can take snapshots of your gateway volumes on a scheduled or ad hoc basis. This API action enables you to delete a snapshot schedule for a volume. For more information, see [Backing up your volumes](https://docs.aws.amazon.com/storagegateway/latest/userguide/backing-up-volumes.html). In the `DeleteSnapshotSchedule` request, you identify the volume by providing its Amazon Resource Name (ARN). This operation is only supported for cached volume gateway types.<br>Note:<br>To list or delete a snapshot, you must use the Amazon EC2 API. For more information, go to [DescribeSnapshots](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeSnapshots.html) in the Amazon Elastic Compute Cloud API Reference.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DeleteSnapshotSchedule`
- CLI: `aws storagegateway delete-snapshot-schedule`
- boto3: `delete_snapshot_schedule` (client `storagegateway`)
- IAM actions: `storagegateway:DeleteSnapshotSchedule`

Request (`DeleteSnapshotScheduleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The volume which snapshot schedule to delete. |

Response (`DeleteSnapshotScheduleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The volume which snapshot schedule was deleted. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DeleteSnapshotSchedule`, lines 3113-3122 of the model file, verbatim): To delete a snapshot of a volume

```json
          {
            "title": "To delete a snapshot of a volume",
            "documentation": "This action enables you to delete a snapshot schedule for a volume.",
            "input": {
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB"
            },
            "output": {
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB"
            }
          }
```

### `DeleteTape`

- Deletes the specified virtual tape. This operation is only supported in the tape gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DeleteTape`
- CLI: `aws storagegateway delete-tape`
- boto3: `delete_tape` (client `storagegateway`)
- IAM actions: `storagegateway:DeleteTape`

Request (`DeleteTapeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 | The unique Amazon Resource Name (ARN) of the gateway that the virtual tape to delete is associated with. Use the ListGateways operation to return a list of gateways for your account and Amazon Web Services Region. |
| `TapeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the virtual tape to delete. |
| `BypassGovernanceRetention` | boolean | no | model default `false` | Set to `TRUE` to delete an archived tape that belongs to a custom pool with tape retention lock. Only archived tapes with tape retention lock set to `governance` can be deleted. Archived tapes with tape retention lock set to `compliance` can't be deleted. |

Response (`DeleteTapeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TapeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the deleted virtual tape. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DeleteTape`, lines 3174-3184 of the model file, verbatim): To delete a virtual tape

```json
          {
            "title": "To delete a virtual tape",
            "documentation": "This example deletes the specified virtual tape.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:204469490176:gateway/sgw-12A3456B",
              "TapeARN": "arn:aws:storagegateway:us-east-1:204469490176:tape/TEST05A2A0"
            },
            "output": {
              "TapeARN": "arn:aws:storagegateway:us-east-1:204469490176:tape/TEST05A2A0"
            }
          }
```

### `DeleteTapeArchive`

- Deletes the specified virtual tape from the virtual tape shelf (VTS). This operation is only supported in the tape gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DeleteTapeArchive`
- CLI: `aws storagegateway delete-tape-archive`
- boto3: `delete_tape_archive` (client `storagegateway`)
- IAM actions: `storagegateway:BypassGovernanceRetention`, `storagegateway:DeleteTapeArchive`

Request (`DeleteTapeArchiveInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TapeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the virtual tape to delete from the virtual tape shelf (VTS). |
| `BypassGovernanceRetention` | boolean | no | model default `false` | Set to `TRUE` to delete an archived tape that belongs to a custom pool with tape retention lock. Only archived tapes with tape retention lock set to `governance` can be deleted. Archived tapes with tape retention lock set to `compliance` can't be deleted. |

Response (`DeleteTapeArchiveOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TapeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:tape\/[0-9A-Z]{5,16}$` | The Amazon Resource Name (ARN) of the virtual tape that was deleted from the virtual tape shelf (VTS). |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DeleteTapeArchive`, lines 3207-3216 of the model file, verbatim): To delete a virtual tape from the shelf (VTS)

```json
          {
            "title": "To delete a virtual tape from the shelf (VTS)",
            "documentation": "Deletes the specified virtual tape from the virtual tape shelf (VTS).",
            "input": {
              "TapeARN": "arn:aws:storagegateway:us-east-1:204469490176:tape/TEST05A2A0"
            },
            "output": {
              "TapeARN": "arn:aws:storagegateway:us-east-1:204469490176:tape/TEST05A2A0"
            }
          }
```

### `DeleteTapePool`

- Delete a custom tape pool. A custom tape pool can only be deleted if there are no tapes in the pool and if there are no automatic tape creation policies that reference the custom tape pool.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DeleteTapePool`
- CLI: `aws storagegateway delete-tape-pool`
- boto3: `delete_tape_pool` (client `storagegateway`)
- IAM actions: `storagegateway:DeleteTapePool`

Request (`DeleteTapePoolInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the custom tape pool to delete. |

Response (`DeleteTapePoolOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PoolARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the custom tape pool being deleted. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DeleteVolume`

- Deletes the specified storage volume that you previously created using the CreateCachediSCSIVolume or CreateStorediSCSIVolume API. This operation is only supported in the cached volume and stored volume types. For stored volume gateways, the local disk that was configured as the storage volume is not deleted. You can reuse the local disk to create another storage volume.<br>Before you delete a volume, make sure there are no iSCSI connections to the volume you are deleting. You should also make sure there is no snapshot in progress. You can use the Amazon Elastic Compute Cloud (Amazon EC2) API to query snapshots on the volume you are deleting and check the snapshot status. For more information, go to [DescribeSnapshots](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeSnapshots.html) in the Amazon Elastic Compute Cloud API Reference.<br>In the request, you must provide the Amazon Resource Name (ARN) of the storage volume you want to delete.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DeleteVolume`
- CLI: `aws storagegateway delete-volume`
- boto3: `delete_volume` (client `storagegateway`)
- IAM actions: `storagegateway:DeleteVolume`

Request (`DeleteVolumeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume. Use the ListVolumes operation to return a list of gateway volumes. |

Response (`DeleteVolumeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the storage volume that was deleted. It is the same ARN you provided in the request. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DeleteVolume`, lines 3371-3380 of the model file, verbatim): To delete a gateway volume

```json
          {
            "title": "To delete a gateway volume",
            "documentation": "Deletes the specified gateway volume that you previously created using the CreateCachediSCSIVolume or CreateStorediSCSIVolume API.",
            "input": {
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB"
            },
            "output": {
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB"
            }
          }
```

### `DescribeAvailabilityMonitorTest`

- Returns information about the most recent high availability monitoring test that was performed on the host in a cluster. If a test isn't performed, the status and start time in the response would be null.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeAvailabilityMonitorTest`
- CLI: `aws storagegateway describe-availability-monitor-test`
- boto3: `describe_availability_monitor_test` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeAvailabilityMonitorTest`

Request (`DescribeAvailabilityMonitorTestInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`DescribeAvailabilityMonitorTestOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `Status` | [AvailabilityMonitorTestStatus](shapes-1.md#availabilitymonitorteststatus) |  | The status of the high availability monitoring test. If a test hasn't been performed, the value of this field is null. |
| `StartTime` | timestamp |  | The time the high availability monitoring test was started. If a test hasn't been performed, the value of this field is null. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DescribeBandwidthRateLimit`

- Returns the bandwidth rate limits of a gateway. By default, these limits are not set, which means no bandwidth rate limiting is in effect. This operation is supported only for the stored volume, cached volume, and tape gateway types. To describe bandwidth rate limits for S3 file gateways, use DescribeBandwidthRateLimitSchedule.<br>This operation returns a value for a bandwidth rate limit only if the limit is set. If no limits are set for the gateway, then this operation returns only the gateway ARN in the response body. To specify which gateway to describe, use the Amazon Resource Name (ARN) of the gateway in your request.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeBandwidthRateLimit`
- CLI: `aws storagegateway describe-bandwidth-rate-limit`
- boto3: `describe_bandwidth_rate_limit` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeBandwidthRateLimit`

Request (`DescribeBandwidthRateLimitInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`DescribeBandwidthRateLimitOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `AverageUploadRateLimitInBitsPerSec` | long | range 51200.. | The average upload bandwidth rate limit in bits per second. This field does not appear in the response if the upload rate limit is not set. |
| `AverageDownloadRateLimitInBitsPerSec` | long | range 102400.. | The average download bandwidth rate limit in bits per second. This field does not appear in the response if the download rate limit is not set. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DescribeBandwidthRateLimit`, lines 3500-3511 of the model file, verbatim): To describe the bandwidth rate limits of a gateway

```json
          {
            "title": "To describe the bandwidth rate limits of a gateway",
            "documentation": "Returns a value for a bandwidth rate limit if set. If not set, then only the gateway ARN is returned.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "AverageUploadRateLimitInBitsPerSec": 102400,
              "AverageDownloadRateLimitInBitsPerSec": 204800
            }
          }
```

### `DescribeBandwidthRateLimitSchedule`

- Returns information about the bandwidth rate limit schedule of a gateway. By default, gateways do not have bandwidth rate limit schedules, which means no bandwidth rate limiting is in effect. This operation is supported only for volume, tape and S3 file gateways. FSx file gateways do not support bandwidth rate limits.<br>This operation returns information about a gateway's bandwidth rate limit schedule. A bandwidth rate limit schedule consists of one or more bandwidth rate limit intervals. A bandwidth rate limit interval defines a period of time on one or more days of the week, during which bandwidth rate limits are specified for uploading, downloading, or both.<br>A bandwidth rate limit interval consists of one or more days of the week, a start hour and minute, an ending hour and minute, and bandwidth rate limits for uploading and downloading<br>If no bandwidth rate limit schedule intervals are set for the gateway, this operation returns an empty response. To specify which gateway to describe, use the Amazon Resource Name (ARN) of the gateway in your request.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeBandwidthRateLimitSchedule`
- CLI: `aws storagegateway describe-bandwidth-rate-limit-schedule`
- boto3: `describe_bandwidth_rate_limit_schedule` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeBandwidthRateLimitSchedule`

Request (`DescribeBandwidthRateLimitScheduleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`DescribeBandwidthRateLimitScheduleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `BandwidthRateLimitIntervals` | list<[BandwidthRateLimitInterval](shapes-1.md#bandwidthratelimitinterval)> | length 0..20 | An array that contains the bandwidth rate limit intervals for a tape or volume gateway. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DescribeCache`

- Returns information about the cache of a gateway. This operation is only supported in the cached volume, tape, and file gateway types.<br>The response includes disk IDs that are configured as cache, and it includes the amount of cache allocated and used.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeCache`
- CLI: `aws storagegateway describe-cache`
- boto3: `describe_cache` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeCache`

Request (`DescribeCacheInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`DescribeCacheOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `DiskIds` | list<string> |  | An array of strings that identify disks that are to be configured as working storage. Each string has a minimum length of 1 and maximum length of 300. You can get the disk IDs from the ListLocalDisks API. |
| `CacheAllocatedInBytes` | long | model default `0` | The amount of cache in bytes allocated to a gateway. |
| `CacheUsedPercentage` | double | model default `0` | Percent use of the gateway's cache storage. This metric applies only to the gateway-cached volume setup. The sample is taken at the end of the reporting period. |
| `CacheDirtyPercentage` | double | model default `0` | The file share's contribution to the overall percentage of the gateway's cache that has not been persisted to Amazon Web Services. The sample is taken at the end of the reporting period. |
| `CacheHitPercentage` | double | model default `0` | Percent of application read operations from the file shares that are served from cache. The sample is taken at the end of the reporting period. |
| `CacheMissPercentage` | double | model default `0` | Percent of application read operations from the file shares that are not served from cache. The sample is taken at the end of the reporting period. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DescribeCache`, lines 3624-3642 of the model file, verbatim): To describe cache information

```json
          {
            "title": "To describe cache information",
            "documentation": "Returns information about the cache of a gateway.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "DiskIds": [
                "pci-0000:03:00.0-scsi-0:0:0:0",
                "pci-0000:04:00.0-scsi-0:1:0:0"
              ],
              "CacheAllocatedInBytes": 2199023255552,
              "CacheUsedPercentage": 0.07,
              "CacheDirtyPercentage": 0.07,
              "CacheHitPercentage": 99.68,
              "CacheMissPercentage": 0.32
            }
          }
```

### `DescribeCacheReport`

- Returns information about the specified cache report, including completion status and generation progress.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeCacheReport`
- CLI: `aws storagegateway describe-cache-report`
- boto3: `describe_cache_report` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeCacheReport`

Request (`DescribeCacheReportInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheReportARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the cache report you want to describe. |

Response (`DescribeCacheReportOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheReportInfo` | [CacheReportInfo](shapes-1.md#cachereportinfo) |  | Contains all informational fields associated with a cache report. Includes name, ARN, tags, status, progress, filters, start time, and end time. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `DescribeCachediSCSIVolumes`

- Returns a description of the gateway volumes specified in the request. This operation is only supported in the cached volume gateway types.<br>The list of gateway volumes in the request must be from one gateway. In the response, Storage Gateway returns volume information sorted by volume Amazon Resource Name (ARN).
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeCachediSCSIVolumes`
- CLI: `aws storagegateway describe-cached-iscsi-volumes`
- boto3: `describe_cached_iscsi_volumes` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeCachediSCSIVolumes`

Request (`DescribeCachediSCSIVolumesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARNs` | list<string> | yes |  | An array of strings where each string represents the Amazon Resource Name (ARN) of a cached volume. All of the specified cached volumes must be from the same gateway. Use ListVolumes to get volume ARNs for a gateway. |

Response (`DescribeCachediSCSIVolumesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CachediSCSIVolumes` | list<[CachediSCSIVolume](shapes-1.md#cachediscsivolume)> |  | An array of objects where each object contains metadata about one cached volume. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DescribeCachediSCSIVolumes`, lines 3780-3806 of the model file, verbatim): To describe gateway cached iSCSI volumes

```json
          {
            "title": "To describe gateway cached iSCSI volumes",
            "documentation": "Returns a description of the gateway cached iSCSI volumes specified in the request.",
            "input": {
              "VolumeARNs": [
                "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB"
              ]
            },
            "output": {
              "CachediSCSIVolumes": [
                {
                  "VolumeiSCSIAttributes": {
                    "ChapEnabled": true,
                    "LunNumber": 1,
                    "NetworkInterfaceId": "10.243.43.207",
                    "NetworkInterfacePort": 3260,
                    "TargetARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume"
                  },
                  "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB",
                  "VolumeId": "vol-1122AABB",
                  "VolumeSizeInBytes": 1099511627776,
                  "VolumeStatus": "AVAILABLE",
                  "VolumeType": "CACHED iSCSI"
                }
              ]
            }
          }
```

### `DescribeChapCredentials`

- Returns an array of Challenge-Handshake Authentication Protocol (CHAP) credentials information for a specified iSCSI target, one for each target-initiator pair. This operation is supported in the volume and tape gateway types.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeChapCredentials`
- CLI: `aws storagegateway describe-chap-credentials`
- boto3: `describe_chap_credentials` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeChapCredentials`

Request (`DescribeChapCredentialsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetARN` | string | yes | length 50..800 | The Amazon Resource Name (ARN) of the iSCSI volume target. Use the DescribeStorediSCSIVolumes operation to return to retrieve the TargetARN for specified VolumeARN. |

Response (`DescribeChapCredentialsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChapCredentials` | list<[ChapInfo](shapes-1.md#chapinfo)> |  | An array of ChapInfo objects that represent CHAP credentials. Each object in the array contains CHAP credential information for one target-initiator pair. If no CHAP credentials are set, an empty array is returned. CHAP credential information is provided in a JSON object with the following fields:<br>- InitiatorName: The iSCSI initiator that connects to the target.<br>- SecretToAuthenticateInitiator: The secret key that the initiator (for example, the Windows client) must provide to participate in mutual CHAP with the target.<br>- SecretToAuthenticateTarget: The secret key that the target must provide to participate in mutual CHAP with the initiator (e.g. Windows client).<br>- TargetARN: The Amazon Resource Name (ARN) of the storage volume. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `DescribeChapCredentials`, lines 3859-3875 of the model file, verbatim): To describe CHAP credetnitals for an iSCSI

```json
          {
            "title": "To describe CHAP credetnitals for an iSCSI",
            "documentation": "Returns an array of Challenge-Handshake Authentication Protocol (CHAP) credentials information for a specified iSCSI target, one for each target-initiator pair.",
            "input": {
              "TargetARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume"
            },
            "output": {
              "ChapCredentials": [
                {
                  "TargetARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume",
                  "SecretToAuthenticateInitiator": "111111111111",
                  "InitiatorName": "iqn.1991-05.com.microsoft:computername.domain.example.com",
                  "SecretToAuthenticateTarget": "222222222222"
                }
              ]
            }
          }
```

### `DescribeFileSystemAssociations`

- Gets the file system association information. This operation is only supported for FSx File Gateways.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.DescribeFileSystemAssociations`
- CLI: `aws storagegateway describe-file-system-associations`
- boto3: `describe_file_system_associations` (client `storagegateway`)
- IAM actions: `storagegateway:DescribeFileSystemAssociations`

Request (`DescribeFileSystemAssociationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemAssociationARNList` | list<string> | yes | length 1..10 | An array containing the Amazon Resource Name (ARN) of each file system association to be described. |

Response (`DescribeFileSystemAssociationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileSystemAssociationInfoList` | list<[FileSystemAssociationInfo](shapes-1.md#filesystemassociationinfo)> |  | An array containing the `FileSystemAssociationInfo` data type of each file system association to be described. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

## Notes

- Availability: the model description of the service `StorageGateway_20130630` says "Amazon FSx File Gateway is no longer available to new customers. Existing customers of FSx File Gateway can continue to use the service normally. For capabilities similar to FSx File Gateway, visit [this blog post](https://aws.amazon.com/blogs/storage/switch-your-file-share-access-from-amazon-fsx-file-gateway-to-amazon-fsx-for-windows-file-server/).".
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/storage-gateway/service/2013-06-30/storage-gateway-2013-06-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the model description of the operation `AddWorkingStorage` says "Configures one or more gateway local disks as working storage for a gateway. This operation is only supported in the stored volume gateway type. This operation is deprecated in cached volume API version 20120630. Use AddUploadBuffer instead.".
- Deprecated: input members of the operation `CreateNFSFileShare`: `KMSEncrypted` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "KMSEncrypted is deprecated, use EncryptionType instead.").
- Deprecated: input members of the operation `CreateSMBFileShare`: `KMSEncrypted` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "KMSEncrypted is deprecated, use EncryptionType instead.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_storagegateway.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/storagegateway/2013-06-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/storagegateway/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

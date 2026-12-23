---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/storage-gateway/service/2013-06-30/storage-gateway-2013-06-30.json
---

# AWS Storage Gateway operations (storage-gateway) (part 3/3)

## Signature / Usage

Operations of `storage-gateway` (sdkId `Storage Gateway`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ShutdownGateway`

- Shuts down a Tape Gateway or Volume Gateway. To specify which gateway to shut down, use the Amazon Resource Name (ARN) of the gateway in the body of your request.<br>Note:<br>This API action cannot be used to shut down S3 File Gateway or FSx File Gateway.<br>The operation shuts down the gateway service component running in the gateway's virtual machine (VM) and not the host VM.<br>Note:<br>If you want to shut down the VM, it is recommended that you first shut down the gateway component in the VM to avoid unpredictable conditions.<br>After the gateway is shutdown, you cannot call any other API except StartGateway, DescribeGatewayInformation, and ListGateways. For more information, see ActivateGateway. Your applications cannot read from or write to the gateway's storage volumes, and there are no snapshots taken.<br>Note:<br>When you make a shutdown request, you will get a `200 OK` success response immediately. However, it might take some time for the gateway to shut down. You can call the DescribeGatewayInformation API to check the status. For more information, see ActivateGateway.<br>If do not intend to use the gateway again, you must delete the gateway (using DeleteGateway) to no longer pay software charges associated with the gateway.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.ShutdownGateway`
- CLI: `aws storagegateway shutdown-gateway`
- boto3: `shutdown_gateway` (client `storagegateway`)
- IAM actions: `storagegateway:ShutdownGateway`

Request (`ShutdownGatewayInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`ShutdownGatewayOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `ShutdownGateway`, lines 9167-9176 of the model file, verbatim): To shut down a gateway service

```json
          {
            "title": "To shut down a gateway service",
            "documentation": "This operation shuts down the gateway service component running in the storage gateway's virtual machine (VM) and not the VM.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B"
            }
          }
```

### `StartAvailabilityMonitorTest`

- Start a test that verifies that the specified gateway is configured for High Availability monitoring in your host environment. This request only initiates the test and that a successful response only indicates that the test was started. It doesn't indicate that the test passed. For the status of the test, invoke the `DescribeAvailabilityMonitorTest` API.<br>Note:<br>Starting this test will cause your gateway to go offline for a brief period.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.StartAvailabilityMonitorTest`
- CLI: `aws storagegateway start-availability-monitor-test`
- boto3: `start_availability_monitor_test` (client `storagegateway`)
- IAM actions: `storagegateway:StartAvailabilityMonitorTest`

Request (`StartAvailabilityMonitorTestInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`StartAvailabilityMonitorTestOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `StartCacheReport`

- Starts generating a report of the file metadata currently cached by an S3 File Gateway for a specific file share. You can use this report to identify and resolve issues if you have files failing upload from your gateway to Amazon S3. The report is a CSV file containing a list of files which match the set of filter parameters you specify in the request.<br>Note:<br>The Files Failing Upload flag is reset every 24 hours and during gateway reboot. If this report captures the files after the reset, but before they become flagged again, they will not be reported as Files Failing Upload.<br>The following requirements must be met to successfully generate a cache report:<br>- You must have `s3:PutObject` and `s3:AbortMultipartUpload` permissions for the Amazon S3 bucket where you want to store the cache report.<br>- No other cache reports can currently be in-progress for the specified file share.<br>- There must be fewer than 10 existing cache reports for the specified file share.<br>- The gateway must be online and connected to Amazon Web Services.<br>- The root disk must have at least 20GB of free space when report generation starts.<br>- You must specify at least one value for `InclusionFilters` or `ExclusionFilters` in the request.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.StartCacheReport`
- CLI: `aws storagegateway start-cache-report`
- boto3: `start_cache_report` (client `storagegateway`)
- IAM actions: `storagegateway:AddTagsToResource`, `storagegateway:StartCacheReport`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3:PutObject`, `s3:AbortMultipartUpload`

Request (`StartCacheReportInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileShareARN` | string | yes | length 50..500 |  |
| `Role` | string | yes | length 20..2048; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):iam::([0-9]+):role/(\S+)$` | The ARN of the IAM role used when saving the cache report to Amazon S3.<br>Note:<br>The IAM role you specify must have the following permissions to write objects and stop multipart uploads to the report bucket:<br>- `s3:PutObject`<br>- `s3:AbortMultipartUpload`<br>The role must also allow the `storagegateway.amazonaws.com` service to assume the role using the `sts:AssumeRole` action. |
| `LocationARN` | string | yes | length 16..1400 | The ARN of the Amazon S3 bucket where you want to save the cache report.<br>Note:<br>We do not recommend saving the cache report to the same Amazon S3 bucket for which you are generating the report.<br>This field does not accept access point ARNs. |
| `BucketRegion` | string | yes | length 1..25 | The Amazon Web Services Region of the Amazon S3 bucket where you want to save the cache report. |
| `VPCEndpointDNSName` | string | no | length 1..255; pattern `^(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-]*[A-Za-z0-9])$` | The DNS name of the VPC endpoint associated with the Amazon S3 bucket where you want to save the cache report. Optional.<br>Note:<br>If your file share uses a VPC endpoint to connect to Amazon S3 for normal operations, we recommend using the same VPC in your `StartCacheReport` request. Cache report creation will fail if the gateway can't connect to the Amazon S3 bucket for any reason, including invalid VPC configuration. |
| `InclusionFilters` | list<[CacheReportFilter](shapes-1.md#cachereportfilter)> | no |  | The list of filters and parameters that determine which files are included in the report. You must specify at least one value for `InclusionFilters` or `ExclusionFilters` in a `StartCacheReport` request. |
| `ExclusionFilters` | list<[CacheReportFilter](shapes-1.md#cachereportfilter)> | no |  | The list of filters and parameters that determine which files are excluded from the report. You must specify at least one value for `InclusionFilters` or `ExclusionFilters` in a `StartCacheReport` request. |
| `ClientToken` | string | yes | length 5..100 | A unique identifier that you use to ensure idempotent report generation if you need to retry an unsuccessful `StartCacheReport` request. If you retry a request, use the same `ClientToken` you specified in the initial request. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 key/value tags that you can assign to the cache report. Using tags can help you categorize your reports and more easily locate them in search results. |

Response (`StartCacheReportOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CacheReportARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the cache report generated by the `StartCacheReport` request. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `StartGateway`

- Starts a gateway that you previously shut down (see ShutdownGateway). After the gateway starts, you can then make other API calls, your applications can read from or write to the gateway's storage volumes and you will be able to take snapshot backups.<br>Note:<br>When you make a request, you will get a 200 OK success response immediately. However, it might take some time for the gateway to be ready. You should call DescribeGatewayInformation and check the status before making any additional API calls. For more information, see ActivateGateway.<br>To specify which gateway to start, use the Amazon Resource Name (ARN) of the gateway in your request.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.StartGateway`
- CLI: `aws storagegateway start-gateway`
- boto3: `start_gateway` (client `storagegateway`)
- IAM actions: `storagegateway:StartGateway`

Request (`StartGatewayInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`StartGatewayOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `StartGateway`, lines 9422-9431 of the model file, verbatim): To start a gateway service

```json
          {
            "title": "To start a gateway service",
            "documentation": "Starts a gateway service that was previously shut down.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B"
            }
          }
```

### `UpdateAutomaticTapeCreationPolicy`

- Updates the automatic tape creation policy of a gateway. Use this to update the policy with a new set of automatic tape creation rules. This is only supported for tape gateways.<br>By default, there is no automatic tape creation policy.<br>Note:<br>A gateway can have only one automatic tape creation policy.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateAutomaticTapeCreationPolicy`
- CLI: `aws storagegateway update-automatic-tape-creation-policy`
- boto3: `update_automatic_tape_creation_policy` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateAutomaticTapeCreationPolicy`

Request (`UpdateAutomaticTapeCreationPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomaticTapeCreationRules` | list<[AutomaticTapeCreationRule](shapes-1.md#automatictapecreationrule)> | yes | length 1..10 | An automatic tape creation policy consists of a list of automatic tape creation rules. The rules determine when and how to automatically create new tapes. |
| `GatewayARN` | string | yes | length 50..500 |  |

Response (`UpdateAutomaticTapeCreationPolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `UpdateBandwidthRateLimit`

- Updates the bandwidth rate limits of a gateway. You can update both the upload and download bandwidth rate limit or specify only one of the two. If you don't set a bandwidth rate limit, the existing rate limit remains. This operation is supported only for the stored volume, cached volume, and tape gateway types. To update bandwidth rate limits for S3 file gateways, use UpdateBandwidthRateLimitSchedule.<br>By default, a gateway's bandwidth rate limits are not set. If you don't set any limit, the gateway does not have any limitations on its bandwidth usage and could potentially use the maximum available bandwidth.<br>To specify which gateway to update, use the Amazon Resource Name (ARN) of the gateway in your request.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateBandwidthRateLimit`
- CLI: `aws storagegateway update-bandwidth-rate-limit`
- boto3: `update_bandwidth_rate_limit` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateBandwidthRateLimit`

Request (`UpdateBandwidthRateLimitInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `AverageUploadRateLimitInBitsPerSec` | long | no | range 51200.. | The average upload bandwidth rate limit in bits per second. |
| `AverageDownloadRateLimitInBitsPerSec` | long | no | range 102400.. | The average download bandwidth rate limit in bits per second. |

Response (`UpdateBandwidthRateLimitOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `UpdateBandwidthRateLimit`, lines 11581-11592 of the model file, verbatim): To update the bandwidth rate limits of a gateway

```json
          {
            "title": "To update the bandwidth rate limits of a gateway",
            "documentation": "Updates the bandwidth rate limits of a gateway. Both the upload and download bandwidth rate limit can be set, or either one of the two. If a new limit is not set, the existing rate limit remains.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "AverageUploadRateLimitInBitsPerSec": 51200,
              "AverageDownloadRateLimitInBitsPerSec": 102400
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            }
          }
```

### `UpdateBandwidthRateLimitSchedule`

- Updates the bandwidth rate limit schedule for a specified gateway. By default, gateways do not have bandwidth rate limit schedules, which means no bandwidth rate limiting is in effect. Use this to initiate or update a gateway's bandwidth rate limit schedule. This operation is supported for volume, tape, and S3 file gateways. S3 file gateways support bandwidth rate limits for upload only. FSx file gateways do not support bandwidth rate limits.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateBandwidthRateLimitSchedule`
- CLI: `aws storagegateway update-bandwidth-rate-limit-schedule`
- boto3: `update_bandwidth_rate_limit_schedule` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateBandwidthRateLimitSchedule`

Request (`UpdateBandwidthRateLimitScheduleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `BandwidthRateLimitIntervals` | list<[BandwidthRateLimitInterval](shapes-1.md#bandwidthratelimitinterval)> | yes | length 0..20 | An array containing bandwidth rate limit schedule intervals for a gateway. When no bandwidth rate limit intervals have been scheduled, the array is empty. |

Response (`UpdateBandwidthRateLimitScheduleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `UpdateChapCredentials`

- Updates the Challenge-Handshake Authentication Protocol (CHAP) credentials for a specified iSCSI target. By default, a gateway does not have CHAP enabled; however, for added security, you might use it. This operation is supported in the volume and tape gateway types.<br>Important:<br>When you update CHAP credentials, all existing connections on the target are closed and initiators must reconnect with the new credentials.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateChapCredentials`
- CLI: `aws storagegateway update-chap-credentials`
- boto3: `update_chap_credentials` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateChapCredentials`

Request (`UpdateChapCredentialsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetARN` | string | yes | length 50..800 | The Amazon Resource Name (ARN) of the iSCSI volume target. Use the DescribeStorediSCSIVolumes operation to return the TargetARN for specified VolumeARN. |
| `SecretToAuthenticateInitiator` | string | yes | length 1..100; sensitive | The secret key that the initiator (for example, the Windows client) must provide to participate in mutual CHAP with the target.<br>Note:<br>The secret key must be between 12 and 16 bytes when encoded in UTF-8. |
| `InitiatorName` | string | yes | length 1..255; pattern `^[0-9a-z:.-]+$` | The iSCSI initiator that connects to the target. |
| `SecretToAuthenticateTarget` | string | no | length 1..100; sensitive | The secret key that the target must provide to participate in mutual CHAP with the initiator (e.g. Windows client).<br>Byte constraints: Minimum bytes of 12. Maximum bytes of 16.<br>Note:<br>The secret key must be between 12 and 16 bytes when encoded in UTF-8. |

Response (`UpdateChapCredentialsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetARN` | string | length 50..800 | The Amazon Resource Name (ARN) of the target. This is the same target specified in the request. |
| `InitiatorName` | string | length 1..255; pattern `^[0-9a-z:.-]+$` | The iSCSI initiator that connects to the target. This is the same initiator name specified in the request. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `UpdateChapCredentials`, lines 11706-11719 of the model file, verbatim): To update CHAP credentials for an iSCSI target

```json
          {
            "title": "To update CHAP credentials for an iSCSI target",
            "documentation": "Updates the Challenge-Handshake Authentication Protocol (CHAP) credentials for a specified iSCSI target.",
            "input": {
              "TargetARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume",
              "SecretToAuthenticateInitiator": "111111111111",
              "InitiatorName": "iqn.1991-05.com.microsoft:computername.domain.example.com",
              "SecretToAuthenticateTarget": "222222222222"
            },
            "output": {
              "TargetARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/target/iqn.1997-05.com.amazon:myvolume",
              "InitiatorName": "iqn.1991-05.com.microsoft:computername.domain.example.com"
            }
          }
```

### `UpdateFileSystemAssociation`

- Updates a file system association. This operation is only supported in the FSx File Gateways.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateFileSystemAssociation`
- CLI: `aws storagegateway update-file-system-association`
- boto3: `update_file_system_association` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateFileSystemAssociation`

Request (`UpdateFileSystemAssociationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemAssociationARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the file system association that you want to update. |
| `UserName` | string | no | length 1..1024; pattern `^\w[\w\.\- ]*$` | The user name of the user credential that has permission to access the root share D$ of the Amazon FSx file system. The user account must belong to the Amazon FSx delegated admin user group. |
| `Password` | string | no | length 1..1024; pattern `^[ -~]+$`; sensitive | The password of the user credential. |
| `AuditDestinationARN` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the storage used for the audit logs. |
| `CacheAttributes` | [CacheAttributes](shapes-1.md#cacheattributes) | no |  |  |

Response (`UpdateFileSystemAssociationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileSystemAssociationARN` | string | length 50..500 | The ARN of the updated file system association. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `UpdateGatewayInformation`

- Updates a gateway's metadata, which includes the gateway's name, time zone, and metadata cache size. To specify which gateway to update, use the Amazon Resource Name (ARN) of the gateway in your request.<br>Note:<br>For gateways activated after September 2, 2015, the gateway's ARN contains the gateway ID rather than the gateway name. However, changing the name of the gateway has no effect on the gateway's ARN.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateGatewayInformation`
- CLI: `aws storagegateway update-gateway-information`
- boto3: `update_gateway_information` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateGatewayInformation`

Request (`UpdateGatewayInformationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `GatewayName` | string | no | length 2..255; pattern `^[ -\.0-\[\]-~]*[!-\.0-\[\]-~][ -\.0-\[\]-~]*$` |  |
| `GatewayTimezone` | string | no | length 3..10 | A value that indicates the time zone of the gateway. |
| `CloudWatchLogGroupARN` | string | no | length 0..562 | The Amazon Resource Name (ARN) of the Amazon CloudWatch log group that you want to use to monitor and log events in the gateway.<br>For more information, see [What is Amazon CloudWatch Logs?](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html) |
| `GatewayCapacity` | [GatewayCapacity](shapes-1.md#gatewaycapacity) | no |  | Specifies the size of the gateway's metadata cache. This setting impacts gateway performance and hardware recommendations. For more information, see [Performance guidance for gateways with multiple file shares](https://docs.aws.amazon.com/filegateway/latest/files3/performance-multiple-file-shares.html) in the Amazon S3 File Gateway User Guide. |

Response (`UpdateGatewayInformationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `GatewayName` | string |  | The name you configured for your gateway. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `UpdateGatewayInformation`, lines 11869-11881 of the model file, verbatim): To update a gateway's metadata

```json
          {
            "title": "To update a gateway's metadata",
            "documentation": "Updates a gateway's metadata, which includes the gateway's name and time zone.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "GatewayName": "MyGateway2",
              "GatewayTimezone": "GMT-12:00"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "GatewayName": ""
            }
          }
```

### `UpdateGatewaySoftwareNow`

- Updates the gateway virtual machine (VM) software. The request immediately triggers the software update. By default, the gateway updates to the latest software version that is available to it. To update the gateway to a specific software version that was already made available to it instead, specify `TargetSoftwareVersion`. You can't specify `TargetSoftwareVersion` for Amazon FSx File Gateway.<br>For information about the software versions for each gateway type, see the release notes in the [Amazon S3 File Gateway User Guide](https://docs.aws.amazon.com/filegateway/latest/files3/release-notes.html), the [Volume Gateway User Guide](https://docs.aws.amazon.com/storagegateway/latest/vgw/release-notes.html), or the [Tape Gateway User Guide](https://docs.aws.amazon.com/storagegateway/latest/tgw/release-notes.html).<br>Note:<br>When you make this request, you get a `200 OK` success response immediately. However, it might take some time for the update to complete. You can call DescribeGatewayInformation to verify the gateway is in the `STATE_RUNNING` state.<br>Important:<br>A software update forces a system restart of your gateway. You can minimize the chance of any disruption to your applications by increasing your iSCSI Initiators' timeouts. For more information about increasing iSCSI Initiator timeouts for Windows and Linux, see [Customizing your Windows iSCSI settings](https://docs.aws.amazon.com/storagegateway/latest/userguide/ConfiguringiSCSIClientInitiatorWindowsClient.html#CustomizeWindowsiSCSISettings) and [Customizing your Linux iSCSI settings](https://docs.aws.amazon.com/storagegateway/latest/userguide/ConfiguringiSCSIClientInitiatorRedHatClient.html#CustomizeLinuxiSCSISettings), respectively.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateGatewaySoftwareNow`
- CLI: `aws storagegateway update-gateway-software-now`
- boto3: `update_gateway_software_now` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateGatewaySoftwareNow`

Request (`UpdateGatewaySoftwareNowInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `TargetSoftwareVersion` | string | no | length 5..32; pattern `^(0\|[1-9][0-9]*)\.(0\|[1-9][0-9]*)\.(0\|[1-9][0-9]*)$` | The available software version that you want to update the gateway to. |

Response (`UpdateGatewaySoftwareNowOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |
| `TargetSoftwareVersion` | string | length 5..32; pattern `^(0\|[1-9][0-9]*)\.(0\|[1-9][0-9]*)\.(0\|[1-9][0-9]*)$` | The available software version that you want to update the gateway to. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `UpdateGatewaySoftwareNow`, lines 11957-11966 of the model file, verbatim): To update a gateway's VM software

```json
          {
            "title": "To update a gateway's VM software",
            "documentation": "Updates the gateway virtual machine (VM) software. The request immediately triggers the software update.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            }
          }
```

### `UpdateMaintenanceStartTime`

- Updates a gateway's maintenance window schedule, with settings for monthly or weekly cadence, specific day and time to begin maintenance, and which types of updates to apply. Time configuration uses the gateway's time zone. You can pass values for a complete maintenance schedule, or update policy, or both. Previous values will persist for whichever setting you choose not to modify. If an incomplete or invalid maintenance schedule is passed, the entire request will be rejected with an error and no changes will occur.<br>A complete maintenance schedule must include values for both `MinuteOfHour` and `HourOfDay`, and either `DayOfMonth` or `DayOfWeek`.<br>Note:<br>We recommend keeping maintenance updates turned on, except in specific use cases where the brief disruptions caused by updating the gateway could critically impact your deployment.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateMaintenanceStartTime`
- CLI: `aws storagegateway update-maintenance-start-time`
- boto3: `update_maintenance_start_time` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateMaintenanceStartTime`

Request (`UpdateMaintenanceStartTimeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `HourOfDay` | integer | no | range 0..23 | The hour component of the maintenance start time represented as hh, where hh is the hour (00 to 23). The hour of the day is in the time zone of the gateway. |
| `MinuteOfHour` | integer | no | range 0..59 | The minute component of the maintenance start time represented as mm, where mm is the minute (00 to 59). The minute of the hour is in the time zone of the gateway. |
| `DayOfWeek` | integer | no | range 0..6 | The day of the week component of the maintenance start time week represented as an ordinal number from 0 to 6, where 0 represents Sunday and 6 represents Saturday. |
| `DayOfMonth` | integer | no | range 1..28 | The day of the month component of the maintenance start time represented as an ordinal number from 1 to 28, where 1 represents the first day of the month. It is not possible to set the maintenance schedule to start on days 29 through 31. |
| `SoftwareUpdatePreferences` | [SoftwareUpdatePreferences](shapes-1.md#softwareupdatepreferences) | no |  | A set of variables indicating the software update preferences for the gateway.<br>Includes `AutomaticUpdatePolicy` field with the following inputs:<br>`ALL_VERSIONS` - Enables regular gateway maintenance updates.<br>`EMERGENCY_VERSIONS_ONLY` - Disables regular gateway maintenance updates. The gateway will still receive emergency version updates on rare occasions if necessary to remedy highly critical security or durability issues. You will be notified before an emergency version update is applied. These updates are applied during your gateway's scheduled maintenance window. |

Response (`UpdateMaintenanceStartTimeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `UpdateMaintenanceStartTime`, lines 12028-12040 of the model file, verbatim): To update a gateway's maintenance start time

```json
          {
            "title": "To update a gateway's maintenance start time",
            "documentation": "Updates a gateway's weekly maintenance start time information, including day and time of the week. The maintenance time is in your gateway's time zone.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "HourOfDay": 0,
              "MinuteOfHour": 30,
              "DayOfWeek": 2
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            }
          }
```

### `UpdateNFSFileShare`

- Updates a Network File System (NFS) file share. This operation is only supported in S3 File Gateways.<br>Note:<br>To leave a file share field unchanged, set the corresponding input field to null.<br>Updates the following file share settings:<br>- Default storage class for your S3 bucket<br>- Metadata defaults for your S3 bucket<br>- Allowed NFS clients for your file share<br>- Squash settings<br>- Write status of your file share
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateNFSFileShare`
- CLI: `aws storagegateway update-nfs-file-share`
- boto3: `update_nfs_file_share` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateNFSFileShare`

Request (`UpdateNFSFileShareInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileShareARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the file share to be updated. |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | no |  | A value that specifies the type of server-side encryption that the file share will use for the data that it stores in Amazon S3.<br>Note:<br>We recommend using `EncryptionType` instead of `KMSEncrypted` to set the file share encryption method. You do not need to provide values for both parameters.<br>If values for both parameters exist in the same request, then the specified encryption methods must not conflict. For example, if `EncryptionType` is `SseS3`, then `KMSEncrypted` must be `false`. If `EncryptionType` is `SseKms` or `DsseKms`, then `KMSEncrypted` must be `true`. |
| `KMSEncrypted` | boolean | no | deprecated: KMSEncrypted is deprecated, use EncryptionType instead. | Optional. Set to `true` to use Amazon S3 server-side encryption with your own KMS key (SSE-KMS), or `false` to use a key managed by Amazon S3 (SSE-S3). To use dual-layer encryption (DSSE-KMS), set the `EncryptionType` parameter instead.<br>Note:<br>We recommend using `EncryptionType` instead of `KMSEncrypted` to set the file share encryption method. You do not need to provide values for both parameters.<br>If values for both parameters exist in the same request, then the specified encryption methods must not conflict. For example, if `EncryptionType` is `SseS3`, then `KMSEncrypted` must be `false`. If `EncryptionType` is `SseKms` or `DsseKms`, then `KMSEncrypted` must be `true`.<br>Valid Values: `true` \| `false` |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` | Optional. The Amazon Resource Name (ARN) of a symmetric KMS key used for Amazon S3 server-side encryption. Storage Gateway does not support asymmetric KMS keys. This value must be set if `KMSEncrypted` is `true`, or if `EncryptionType` is `SseKms` or `DsseKms`. |
| `NFSFileShareDefaults` | [NFSFileShareDefaults](shapes-1.md#nfsfilesharedefaults) | no |  | The default values for the file share. Optional. |
| `DefaultStorageClass` | string | no | length 5..50 | The default storage class for objects put into an Amazon S3 bucket by the S3 File Gateway. The default value is `S3_STANDARD`. Optional.<br>Valid Values: `S3_STANDARD` \| `S3_INTELLIGENT_TIERING` \| `S3_STANDARD_IA` \| `S3_ONEZONE_IA` |
| `ObjectACL` | [ObjectACL](shapes-1.md#objectacl) | no |  | A value that sets the access control list (ACL) permission for objects in the S3 bucket that a S3 File Gateway puts objects into. The default value is `private`. |
| `ClientList` | list<string> | no | length 1..100 | The list of clients that are allowed to access the S3 File Gateway. The list must contain either valid IPv4/IPv6 addresses or valid CIDR blocks. |
| `Squash` | string | no | length 5..15 | The user mapped to anonymous user.<br>Valid values are the following:<br>- `RootSquash`: Only root is mapped to anonymous user.<br>- `NoSquash`: No one is mapped to anonymous user.<br>- `AllSquash`: Everyone is mapped to anonymous user. |
| `ReadOnly` | boolean | no |  | A value that sets the write status of a file share. Set this value to `true` to set the write status to read-only, otherwise set to `false`.<br>Valid Values: `true` \| `false` |
| `GuessMIMETypeEnabled` | boolean | no |  | A value that enables guessing of the MIME type for uploaded objects based on file extensions. Set this value to `true` to enable MIME type guessing, otherwise set to `false`. The default value is `true`.<br>Valid Values: `true` \| `false` |
| `RequesterPays` | boolean | no |  | A value that sets who pays the cost of the request and the cost associated with data download from the S3 bucket. If this value is set to `true`, the requester pays the costs; otherwise, the S3 bucket owner pays. However, the S3 bucket owner always pays the cost of storing data.<br>Note:<br>`RequesterPays` is a configuration for the S3 bucket that backs the file share, so make sure that the configuration on the file share is the same as the S3 bucket configuration.<br>Valid Values: `true` \| `false` |
| `FileShareName` | string | no | length 1..255 | The name of the file share. Optional.<br>Note:<br>`FileShareName` must be set if an S3 prefix name is set in `LocationARN`, or if an access point or access point alias is used.<br>A valid NFS file share name can only contain the following characters: `a`-`z`, `A`-`Z`, `0`-`9`, `-`, `.`, and `_`. |
| `CacheAttributes` | [CacheAttributes](shapes-1.md#cacheattributes) | no |  | Specifies refresh cache information for the file share. |
| `NotificationPolicy` | string | no | length 2..100; pattern `^\{[\w\s:\{\}\[\]"]*}$` | The notification policy of the file share. `SettlingTimeInSeconds` controls the number of seconds to wait after the last point in time a client wrote to a file before generating an `ObjectUploaded` notification. Because clients can make many small writes to files, it's best to set this parameter for as long as possible to avoid generating multiple notifications for the same file in a small time period.<br>Note:<br>`SettlingTimeInSeconds` has no effect on the timing of the object uploading to Amazon S3, only the timing of the notification.<br>This setting is not meant to specify an exact time at which the notification will be sent. In some cases, the gateway might require more than the specified delay time to generate and send notifications.<br>The following example sets `NotificationPolicy` on with `SettlingTimeInSeconds` set to 60.<br>`{\"Upload\": {\"SettlingTimeInSeconds\": 60}}`<br>The following example sets `NotificationPolicy` off.<br>`{}` |
| `AuditDestinationARN` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the storage used for audit logs. |

Response (`UpdateNFSFileShareOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileShareARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the updated file share. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `UpdateSMBFileShare`

- Updates a Server Message Block (SMB) file share. This operation is only supported for S3 File Gateways.<br>Note:<br>To leave a file share field unchanged, set the corresponding input field to null.<br>Important:<br>File gateways require Security Token Service (Amazon Web Services STS) to be activated to enable you to create a file share. Make sure that Amazon Web Services STS is activated in the Amazon Web Services Region you are creating your file gateway in. If Amazon Web Services STS is not activated in this Amazon Web Services Region, activate it. For information about how to activate Amazon Web Services STS, see [Activating and deactivating Amazon Web Services STS in an Amazon Web Services Region](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_enable-regions.html) in the Identity and Access Management User Guide.<br>File gateways don't support creating hard or symbolic links on a file share.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateSMBFileShare`
- CLI: `aws storagegateway update-smb-file-share`
- boto3: `update_smb_file_share` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateSMBFileShare`

Request (`UpdateSMBFileShareInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileShareARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the SMB file share that you want to update. |
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | no |  | A value that specifies the type of server-side encryption that the file share will use for the data that it stores in Amazon S3.<br>Note:<br>We recommend using `EncryptionType` instead of `KMSEncrypted` to set the file share encryption method. You do not need to provide values for both parameters.<br>If values for both parameters exist in the same request, then the specified encryption methods must not conflict. For example, if `EncryptionType` is `SseS3`, then `KMSEncrypted` must be `false`. If `EncryptionType` is `SseKms` or `DsseKms`, then `KMSEncrypted` must be `true`. |
| `KMSEncrypted` | boolean | no | deprecated: KMSEncrypted is deprecated, use EncryptionType instead. | Optional. Set to `true` to use Amazon S3 server-side encryption with your own KMS key (SSE-KMS), or `false` to use a key managed by Amazon S3 (SSE-S3). To use dual-layer encryption (DSSE-KMS), set the `EncryptionType` parameter instead.<br>Note:<br>We recommend using `EncryptionType` instead of `KMSEncrypted` to set the file share encryption method. You do not need to provide values for both parameters.<br>If values for both parameters exist in the same request, then the specified encryption methods must not conflict. For example, if `EncryptionType` is `SseS3`, then `KMSEncrypted` must be `false`. If `EncryptionType` is `SseKms` or `DsseKms`, then `KMSEncrypted` must be `true`.<br>Valid Values: `true` \| `false` |
| `KMSKey` | string | no | length 7..2048; pattern `^(^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` | Optional. The Amazon Resource Name (ARN) of a symmetric KMS key used for Amazon S3 server-side encryption. Storage Gateway does not support asymmetric KMS keys. This value must be set if `KMSEncrypted` is `true`, or if `EncryptionType` is `SseKms` or `DsseKms`. |
| `DefaultStorageClass` | string | no | length 5..50 | The default storage class for objects put into an Amazon S3 bucket by the S3 File Gateway. The default value is `S3_STANDARD`. Optional.<br>Valid Values: `S3_STANDARD` \| `S3_INTELLIGENT_TIERING` \| `S3_STANDARD_IA` \| `S3_ONEZONE_IA` |
| `ObjectACL` | [ObjectACL](shapes-1.md#objectacl) | no |  | A value that sets the access control list (ACL) permission for objects in the S3 bucket that a S3 File Gateway puts objects into. The default value is `private`. |
| `ReadOnly` | boolean | no |  | A value that sets the write status of a file share. Set this value to `true` to set write status to read-only, otherwise set to `false`.<br>Valid Values: `true` \| `false` |
| `GuessMIMETypeEnabled` | boolean | no |  | A value that enables guessing of the MIME type for uploaded objects based on file extensions. Set this value to `true` to enable MIME type guessing, otherwise set to `false`. The default value is `true`.<br>Valid Values: `true` \| `false` |
| `RequesterPays` | boolean | no |  | A value that sets who pays the cost of the request and the cost associated with data download from the S3 bucket. If this value is set to `true`, the requester pays the costs; otherwise, the S3 bucket owner pays. However, the S3 bucket owner always pays the cost of storing data.<br>Note:<br>`RequesterPays` is a configuration for the S3 bucket that backs the file share, so make sure that the configuration on the file share is the same as the S3 bucket configuration.<br>Valid Values: `true` \| `false` |
| `SMBACLEnabled` | boolean | no |  | Set this value to `true` to enable access control list (ACL) on the SMB file share. Set it to `false` to map file and directory permissions to the POSIX permissions.<br>For more information, see [Using Windows ACLs to limit SMB file share access](https://docs.aws.amazon.com/filegateway/latest/files3/smb-acl.html) in the Amazon S3 File Gateway User Guide.<br>Valid Values: `true` \| `false` |
| `AccessBasedEnumeration` | boolean | no |  | The files and folders on this share will only be visible to users with read access. |
| `AdminUserList` | list<string> | no | length 0..100 | A list of users or groups in the Active Directory that have administrator rights to the file share. A group must be prefixed with the @ character. Acceptable formats include: `DOMAIN\User1`, `user1`, `@group1`, and `@DOMAIN\group1`. Can only be set if Authentication is set to `ActiveDirectory`. |
| `ValidUserList` | list<string> | no | length 0..100 | A list of users or groups in the Active Directory that are allowed to access the file share. A group must be prefixed with the @ character. Acceptable formats include: `DOMAIN\User1`, `user1`, `@group1`, and `@DOMAIN\group1`. Can only be set if Authentication is set to `ActiveDirectory`. |
| `InvalidUserList` | list<string> | no | length 0..100 | A list of users or groups in the Active Directory that are not allowed to access the file share. A group must be prefixed with the @ character. Acceptable formats include: `DOMAIN\User1`, `user1`, `@group1`, and `@DOMAIN\group1`. Can only be set if Authentication is set to `ActiveDirectory`. |
| `AuditDestinationARN` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the storage used for audit logs. |
| `CaseSensitivity` | [CaseSensitivity](shapes-1.md#casesensitivity) | no |  | The case of an object name in an Amazon S3 bucket. For `ClientSpecified`, the client determines the case sensitivity. For `CaseSensitive`, the gateway determines the case sensitivity. The default value is `ClientSpecified`. |
| `FileShareName` | string | no | length 1..255 | The name of the file share. Optional.<br>Note:<br>`FileShareName` must be set if an S3 prefix name is set in `LocationARN`, or if an access point or access point alias is used.<br>A valid SMB file share name cannot contain the following characters: `[`,`]`,`#`,`;`,`<`,`>`,`:`,`"`,`\`,`/`,`\|`,`?`,`*`,`+`, or ASCII control characters `1-31`. |
| `CacheAttributes` | [CacheAttributes](shapes-1.md#cacheattributes) | no |  | Specifies refresh cache information for the file share. |
| `NotificationPolicy` | string | no | length 2..100; pattern `^\{[\w\s:\{\}\[\]"]*}$` | The notification policy of the file share. `SettlingTimeInSeconds` controls the number of seconds to wait after the last point in time a client wrote to a file before generating an `ObjectUploaded` notification. Because clients can make many small writes to files, it's best to set this parameter for as long as possible to avoid generating multiple notifications for the same file in a small time period.<br>Note:<br>`SettlingTimeInSeconds` has no effect on the timing of the object uploading to Amazon S3, only the timing of the notification.<br>This setting is not meant to specify an exact time at which the notification will be sent. In some cases, the gateway might require more than the specified delay time to generate and send notifications.<br>The following example sets `NotificationPolicy` on with `SettlingTimeInSeconds` set to 60.<br>`{\"Upload\": {\"SettlingTimeInSeconds\": 60}}`<br>The following example sets `NotificationPolicy` off.<br>`{}` |
| `OplocksEnabled` | boolean | no |  | Specifies whether opportunistic locking is enabled for the SMB file share.<br>Note:<br>Enabling opportunistic locking on case-sensitive shares is not recommended for workloads that involve access to files with the same name in different case.<br>Valid Values: `true` \| `false` |

Response (`UpdateSMBFileShareOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileShareARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the updated SMB file share. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `UpdateSMBFileShareVisibility`

- Controls whether the shares on an S3 File Gateway are visible in a net view or browse list. The operation is only supported for S3 File Gateways.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateSMBFileShareVisibility`
- CLI: `aws storagegateway update-smb-file-share-visibility`
- boto3: `update_smb_file_share_visibility` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateSMBFileShareVisibility`

Request (`UpdateSMBFileShareVisibilityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `FileSharesVisible` | boolean | yes |  | The shares on this gateway appear when listing shares. |

Response (`UpdateSMBFileShareVisibilityOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `UpdateSMBLdapsSettings`

- Sets the transport that an Amazon S3 file gateway uses to communicate with your Active Directory domain controllers, and optionally sets the certificate authority (CA) certificates that the gateway trusts for LDAPS. With `LDAPS`, the gateway sends LDAP traffic to the domain controller over TCP port 636 and no longer needs port 389. It checks that each domain controller's certificate chains to a CA certificate in the bundle and contains the domain controller's fully qualified domain name (FQDN). It doesn't check whether a certificate has been revoked. To stop trusting a CA, replace the bundle with one that doesn't contain it. This action is only supported for Amazon S3 file gateways.<br>You can call this operation before or after the gateway joins the domain. If your network blocks port 389, set `LDAPS` before you join the gateway to the domain. A join over LDAP needs port 389. Applying a change doesn't require you to join the gateway to the domain again.<br>On a joined gateway, setting `LDAPS` or switching from `LDAPS` to `LDAP` briefly restarts the gateway service that looks up Active Directory users and groups. Existing SMB connections stay open.<br>`UpdateSMBLdapsSettings` doesn't test the connection to your domain controllers. If the bundle doesn't contain the CA that issued their certificates, the call succeeds, but the gateway can't look up Active Directory users and groups over LDAPS, and a later `JoinDomain` fails.<br>The CA certificate bundle is replace-only. If you specify `LdapsCaCertificateBundle`, it replaces the bundle that the gateway stores. If you omit it, the gateway keeps the stored bundle. Switching the transport to `LDAP` keeps the stored bundle, so you can switch back to `LDAPS` later without supplying it again. The gateway reuses the stored bundle as it is and doesn't check whether its certificates have expired. To rotate CA certificates, first specify a bundle that contains both the old and the new CA certificates. After all your domain controllers use certificates from the new CA, specify a bundle that contains only the new CA certificates.<br>Note:<br>Supply the certificates of the root CA and of every intermediate CA that issued your domain controllers' certificates, not a domain controller's own certificate. If a domain controller uses a self-signed certificate, supply that certificate. If your domain controller certificates were issued by AWS Private CA, use the `Certificate` value and, if it is present, the `CertificateChain` value that the `GetCertificateAuthorityCertificate` operation returns. Don't use a domain controller certificate that `GetCertificate` returns. LDAPS stops working when that certificate is renewed.<br>This operation can return the following `errorCode` values in a StorageGatewayError:<br>- `LdapsCertificateInvalid`: The bundle isn't in PEM format, contains no certificate or more than 10 certificates, contains a certificate that can't be parsed, or contains a private key or another block that isn't a certificate. Nothing is changed.<br>- `LdapsCertificateExpired`: At least one certificate in the bundle has expired. Nothing is changed.<br>- `LdapsCertificateNotFound`: You specified `LDAPS`, but the request has no bundle and the gateway has none stored. Nothing is changed.<br>- `OutdatedGateway` or `NotSupported`: The gateway software version doesn't support LDAPS. Update the gateway software. Nothing is changed.<br>If the call fails with an `InternalServerError`, the change might be partly applied. Call `UpdateSMBLdapsSettings` again with the same parameters.<br>Note:<br>For information about the network ports that LDAPS requires, see [Use LDAPS with Active Directory](https://docs.aws.amazon.com/filegateway/latest/files3/smb-ldaps.html) in the Amazon S3 File Gateway User Guide.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateSMBLdapsSettings`
- CLI: `aws storagegateway update-smb-ldaps-settings`
- boto3: `update_smb_ldaps_settings` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateSMBLdapsSettings`

Request (`UpdateSMBLdapsSettingsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the gateway. Use the ListGateways operation to return a list of gateways for your account and Amazon Web Services Region. |
| `Transport` | [LdapTransport](shapes-1.md#ldaptransport) | yes |  | The transport that the gateway uses to communicate with your Active Directory domain controllers. This parameter has no default, so specify it in every call, including a call that only replaces the bundle.<br>Valid values:<br>- `LDAP`: The gateway uses LDAP on TCP and UDP port 389.<br>- `LDAPS`: The gateway uses LDAP over TLS on TCP port 636 and validates the domain controller certificate against the CA certificates in the stored bundle and the domain controller's FQDN. A bundle must be included in the request or already stored on the gateway. |
| `LdapsCaCertificateBundle` | string | no | length 1..32768; sensitive | The CA certificates that the gateway trusts when it connects to your domain controllers over LDAPS. If you omit this parameter, the gateway keeps the bundle that it stores. Specify 1 to 10 X.509 certificates in one string of up to 32,768 characters, each as its own PEM certificate block starting on a new line. If the certificate bundle has more than 10 certificates, the request fails with `LdapsCertificateInvalid`.<br>If you specify this parameter, it replaces the stored bundle. If you specify it with `LDAP`, the gateway validates and stores it for a later switch to `LDAPS`. You can't delete a stored bundle. The gateway ignores it while the transport is `LDAP`.<br>Specify CA certificates, not a domain controller's own certificate, unless the domain controller uses a self-signed certificate. Don't include a private key. |

Response (`UpdateSMBLdapsSettingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the gateway that you updated. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `UpdateSMBLdapsSettings`, lines 12484-12494 of the model file, verbatim): To switch a gateway back to LDAP

```json
          {
            "title": "To switch a gateway back to LDAP",
            "documentation": "Sets an Amazon S3 File Gateway to use LDAP to communicate with Active Directory. The request omits LdapsCaCertificateBundle, so the gateway keeps its stored CA certificate bundle. You can switch the gateway back to LDAPS later without supplying the bundle again. When it switches back, the gateway reuses the stored bundle as it is and doesn't check whether its certificates have expired.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "Transport": "LDAP"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateSMBLdapsSettings`, lines 12495-12506 of the model file, verbatim): To switch a gateway to LDAPS with a CA certificate bundle

```json
          {
            "title": "To switch a gateway to LDAPS with a CA certificate bundle",
            "documentation": "Sets an Amazon S3 File Gateway to use LDAPS to communicate with Active Directory. The gateway stores the root CA and intermediate CA certificates as its CA certificate bundle and replaces any stored bundle. Each placeholder in the bundle value stands for one whole PEM-encoded certificate.",
            "input": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B",
              "Transport": "LDAPS",
              "LdapsCaCertificateBundle": "<PEM-encoded root CA certificate><PEM-encoded intermediate CA certificate>"
            },
            "output": {
              "GatewayARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B"
            }
          }
```

### `UpdateSMBLocalGroups`

- Updates the list of Active Directory users and groups that have special permissions for SMB file shares on the gateway.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateSMBLocalGroups`
- CLI: `aws storagegateway update-smb-local-groups`
- boto3: `update_smb_local_groups` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateSMBLocalGroups`

Request (`UpdateSMBLocalGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `SMBLocalGroups` | [SMBLocalGroups](shapes-1.md#smblocalgroups) | yes |  | A list of Active Directory users and groups that you want to grant special permissions for SMB file shares on the gateway. |

Response (`UpdateSMBLocalGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `UpdateSMBSecurityStrategy`

- Updates the SMB security strategy level for an Amazon S3 file gateway. This action is only supported for Amazon S3 file gateways.<br>Note:<br>For information about configuring this setting using the Amazon Web Services console, see [Setting a security level for your gateway](https://docs.aws.amazon.com/filegateway/latest/files3/security-strategy.html) in the Amazon S3 File Gateway User Guide.<br>A higher security strategy level can affect performance of the gateway.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateSMBSecurityStrategy`
- CLI: `aws storagegateway update-smb-security-strategy`
- boto3: `update_smb_security_strategy` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateSMBSecurityStrategy`

Request (`UpdateSMBSecurityStrategyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayARN` | string | yes | length 50..500 |  |
| `SMBSecurityStrategy` | [SMBSecurityStrategy](shapes-1.md#smbsecuritystrategy) | yes |  | Specifies the type of security strategy.<br>`ClientSpecified`: If you choose this option, requests are established based on what is negotiated by the client. This option is recommended when you want to maximize compatibility across different clients in your environment. Supported only for S3 File Gateway.<br>`MandatorySigning`: If you choose this option, File Gateway only allows connections from SMBv2 or SMBv3 clients that have signing enabled. This option works with SMB clients on Microsoft Windows Vista, Windows Server 2008 or newer.<br>`MandatoryEncryption`: If you choose this option, File Gateway only allows connections from SMBv3 clients that have encryption enabled. This option is recommended for environments that handle sensitive data. This option works with SMB clients on Microsoft Windows 8, Windows Server 2012 or newer.<br>`MandatoryEncryptionNoAes128`: If you choose this option, File Gateway only allows connections from SMBv3 clients that use 256-bit AES encryption algorithms. 128-bit algorithms are not allowed. This option is recommended for environments that handle sensitive data. It works with SMB clients on Microsoft Windows 8, Windows Server 2012, or later. |

Response (`UpdateSMBSecurityStrategyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayARN` | string | length 50..500 |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

### `UpdateSnapshotSchedule`

- Updates a snapshot schedule configured for a gateway volume. This operation is only supported in the cached volume and stored volume gateway types.<br>The default snapshot schedule for volume is once every 24 hours, starting at the creation time of the volume. You can use this API to change the snapshot schedule configured for the volume.<br>In the request you must identify the gateway volume whose snapshot schedule you want to update, and the schedule information, including when you want the snapshot to begin on a day and the frequency (in hours) of snapshots.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateSnapshotSchedule`
- CLI: `aws storagegateway update-snapshot-schedule`
- boto3: `update_snapshot_schedule` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateSnapshotSchedule`

Request (`UpdateSnapshotScheduleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeARN` | string | yes | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume. Use the ListVolumes operation to return a list of gateway volumes. |
| `StartAt` | integer | yes | range 0..23 | The hour of the day at which the snapshot schedule begins represented as hh, where hh is the hour (0 to 23). The hour of the day is in the time zone of the gateway. |
| `RecurrenceInHours` | integer | yes | range 1..24 | Frequency of snapshots. Specify the number of hours between snapshots. |
| `Description` | string | no | length 1..255 | Optional description of the snapshot that overwrites the existing description. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags that can be assigned to a snapshot. Each tag is a key-value pair.<br>Note:<br>Valid characters for key and value are letters, spaces, and numbers representable in UTF-8 format, and the following special characters: + - = . \_ : / @. The maximum length of a tag's key is 128 characters, and the maximum length for a tag's value is 256. |

Response (`UpdateSnapshotScheduleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeARN` | string | length 50..500; pattern `^arn:(aws(\|-cn\|-us-gov\|-iso[A-Za-z0-9_-]*\|-eusc)):storagegateway:[a-z\-0-9]+:[0-9]+:gateway\/(.+)\/volume\/vol-(\S+)$` | The Amazon Resource Name (ARN) of the volume. Use the ListVolumes operation to return a list of gateway volumes. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `UpdateSnapshotSchedule`, lines 12675-12687 of the model file, verbatim): To update a volume snapshot schedule

```json
          {
            "title": "To update a volume snapshot schedule",
            "documentation": "Updates a snapshot schedule configured for a gateway volume.",
            "input": {
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB",
              "StartAt": 0,
              "RecurrenceInHours": 1,
              "Description": "Hourly snapshot"
            },
            "output": {
              "VolumeARN": "arn:aws:storagegateway:us-east-1:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB"
            }
          }
```

### `UpdateVTLDeviceType`

- Updates the type of medium changer in a tape gateway. When you activate a tape gateway, you select a medium changer type for the tape gateway. This operation enables you to select a different type of medium changer after a tape gateway is activated. This operation is only supported in the tape gateway type.
- HTTP: `POST /` with `X-Amz-Target: StorageGateway_20130630.UpdateVTLDeviceType`
- CLI: `aws storagegateway update-vtl-device-type`
- boto3: `update_vtl_device_type` (client `storagegateway`)
- IAM actions: `storagegateway:UpdateVTLDeviceType`

Request (`UpdateVTLDeviceTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VTLDeviceARN` | string | yes | length 50..500 | The Amazon Resource Name (ARN) of the medium changer you want to select. |
| `DeviceType` | string | yes | length 2..50 | The type of medium changer you want to select.<br>Valid Values: `STK-L700` \| `AWS-Gateway-VTL` \| `IBM-03584L32-0402` |

Response (`UpdateVTLDeviceTypeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VTLDeviceARN` | string | length 50..500 | The Amazon Resource Name (ARN) of the medium changer you have selected. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidGatewayRequestException`](shapes-1.md#invalidgatewayrequestexception)

Example from the model (`smithy.api#examples` of `UpdateVTLDeviceType`, lines 12767-12777 of the model file, verbatim): To update a VTL device type

```json
          {
            "title": "To update a VTL device type",
            "documentation": "Updates the type of medium changer in a gateway-VTL after a gateway-VTL is activated.",
            "input": {
              "VTLDeviceARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B/device/AMZN_SGW-1FAD4876_MEDIACHANGER_00001",
              "DeviceType": "Medium Changer"
            },
            "output": {
              "VTLDeviceARN": "arn:aws:storagegateway:us-east-1:999999999999:gateway/sgw-12A3456B/device/AMZN_SGW-1FAD4876_MEDIACHANGER_00001"
            }
          }
```

## Notes

- Availability: the model description of the service `StorageGateway_20130630` says "Amazon FSx File Gateway is no longer available to new customers. Existing customers of FSx File Gateway can continue to use the service normally. For capabilities similar to FSx File Gateway, visit [this blog post](https://aws.amazon.com/blogs/storage/switch-your-file-share-access-from-amazon-fsx-file-gateway-to-amazon-fsx-for-windows-file-server/).".
- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/storage-gateway/service/2013-06-30/storage-gateway-2013-06-30.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `UpdateNFSFileShare`: `KMSEncrypted` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "KMSEncrypted is deprecated, use EncryptionType instead.").
- Deprecated: input members of the operation `UpdateSMBFileShare`: `KMSEncrypted` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "KMSEncrypted is deprecated, use EncryptionType instead.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_storagegateway.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/storagegateway/2013-06-30/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/storagegateway/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

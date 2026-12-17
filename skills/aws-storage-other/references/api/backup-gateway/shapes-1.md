---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup-gateway/service/2021-01-01/backup-gateway-2021-01-01.json
---

# AWS Backup Gateway data types (backup-gateway)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `backup-gateway`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup-gateway/service/2021-01-01/backup-gateway-2021-01-01.json#L2203-L2221 (shape `InternalServerException`, lines 2203-2221 of the model file, verbatim):

```json
    "com.amazonaws.backupgateway#InternalServerException": {
      "type": "structure",
      "members": {
        "ErrorCode": {
          "target": "com.amazonaws.backupgateway#string",
          "traits": {
            "smithy.api#documentation": "<p>A description of which internal error occured.</p>"
          }
        },
        "Message": {
          "target": "com.amazonaws.backupgateway#string"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The operation did not succeed because an internal error occurred. Try again later.</p>",
        "smithy.api#error": "server",
        "smithy.api#httpError": 500
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The operation cannot proceed because you have insufficient permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes |  | A description of why you have insufficient permissions. |
| `Message` | string | no |  |  |

### BandwidthRateLimitInterval

- Kind: structure
- Describes a bandwidth rate limit interval for a gateway. A bandwidth rate limit schedule consists of one or more bandwidth rate limit intervals. A bandwidth rate limit interval defines a period of time on one or more days of the week, during which bandwidth rate limits are specified for uploading, downloading, or both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AverageUploadRateLimitInBitsPerSec` | long | no | range 51200..8000000000000 | The average upload rate limit component of the bandwidth rate limit interval, in bits per second. This field does not appear in the response if the upload rate limit is not set. |
| `StartHourOfDay` | integer | yes | range 0..23 | The hour of the day to start the bandwidth rate limit interval. |
| `EndHourOfDay` | integer | yes | range 0..23 | The hour of the day to end the bandwidth rate limit interval. |
| `StartMinuteOfHour` | integer | yes | range 0..59 | The minute of the hour to start the bandwidth rate limit interval. The interval begins at the start of that minute. To begin an interval exactly at the start of the hour, use the value `0`. |
| `EndMinuteOfHour` | integer | yes | range 0..59 | The minute of the hour to end the bandwidth rate limit interval.<br>Important:<br>The bandwidth rate limit interval ends at the end of the minute. To end an interval at the end of an hour, use the value `59`. |
| `DaysOfWeek` | list<integer> | yes | length 1..7 | The days of the week component of the bandwidth rate limit interval, represented as ordinal numbers from 0 to 6, where 0 represents Sunday and 6 represents Saturday. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The operation cannot proceed because it is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes |  | A description of why the operation is not supported. |
| `Message` | string | no |  |  |

### Gateway

- Kind: structure
- A gateway is an Backup Gateway appliance that runs on the customer's network to provide seamless connectivity to backup storage in the Amazon Web Services Cloud.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayArn` | string | no | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway. Use the `ListGateways` operation to return a list of gateways for your account and Amazon Web Services Region. |
| `GatewayDisplayName` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]*$` | The display name of the gateway. |
| `GatewayType` | string | no |  | The type of the gateway. |
| `HypervisorId` | string | no | length 1..100 | The hypervisor ID of the gateway. |
| `LastSeenTime` | timestamp | no |  | The last time Backup gateway communicated with the gateway, in Unix format and UTC time. |

### GatewayDetails

- Kind: structure
- The details of gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayArn` | string | no | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway. Use the `ListGateways` operation to return a list of gateways for your account and Amazon Web Services Region. |
| `GatewayDisplayName` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]*$` | The display name of the gateway. |
| `GatewayType` | string | no |  | The type of the gateway type. |
| `HypervisorId` | string | no | length 1..100 | The hypervisor ID of the gateway. |
| `LastSeenTime` | timestamp | no |  | Details showing the last time Backup gateway communicated with the cloud, in Unix format and UTC time. |
| `MaintenanceStartTime` | [MaintenanceStartTime](shapes-1.md#maintenancestarttime) | no |  | Returns your gateway's weekly maintenance start time including the day and time of the week. Note that values are in terms of the gateway's time zone. Can be weekly or monthly. |
| `NextUpdateAvailabilityTime` | timestamp | no |  | Details showing the next update availability time of the gateway. |
| `VpcEndpoint` | string | no | length 1..255 | The DNS name for the virtual private cloud (VPC) endpoint the gateway uses to connect to the cloud for backup gateway. |
| `DeprecationDate` | timestamp | no |  | Date after which this gateway will not receive software updates for new features and bug fixes. |
| `SoftwareVersion` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]*$` | The version number of the software running on the gateway appliance. |

### Hypervisor

- Kind: structure
- Represents the hypervisor's permissions to which the gateway will connect.<br>A hypervisor is hardware, software, or firmware that creates and manages virtual machines, and allocates resources to them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | no | length 3..128; pattern `^.+$` | The server host of the hypervisor. This can be either an IP address or a fully-qualified domain name (FQDN). |
| `HypervisorArn` | string | no | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor. |
| `KmsKeyArn` | string | no | length 50..500; pattern `^(^arn:(aws\|aws-cn\|aws-us-gov):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` | The Amazon Resource Name (ARN) of the Key Management Service used to encrypt the hypervisor. |
| `Name` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]*$` | The name of the hypervisor. |
| `State` | string | no |  | The state of the hypervisor. |

### HypervisorDetails

- Kind: structure
- These are the details of the specified hypervisor. A hypervisor is hardware, software, or firmware that creates and manages virtual machines, and allocates resources to them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | no | length 3..128; pattern `^.+$` | The server host of the hypervisor. This can be either an IP address or a fully-qualified domain name (FQDN). |
| `HypervisorArn` | string | no | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor. |
| `KmsKeyArn` | string | no | length 50..500; pattern `^(^arn:(aws\|aws-cn\|aws-us-gov):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` | The Amazon Resource Name (ARN) of the KMS used to encrypt the hypervisor. |
| `Name` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]*$` | This is the name of the specified hypervisor. |
| `LogGroupArn` | string | no | length 0..2048; pattern `^$\|^arn:(aws\|aws-cn\|aws-us-gov):logs:([a-zA-Z0-9-]+):([0-9]+):log-group:[a-zA-Z0-9_\-\/\.]+:\*$` | The Amazon Resource Name (ARN) of the group of gateways within the requested log. |
| `State` | string | no |  | This is the current state of the specified hypervisor.<br>The possible states are `PENDING`, `ONLINE`, `OFFLINE`, or `ERROR`. |
| `LastSuccessfulMetadataSyncTime` | timestamp | no |  | This is the time when the most recent successful sync of metadata occurred. |
| `LatestMetadataSyncStatusMessage` | string | no |  | This is the most recent status for the indicated metadata sync. |
| `LatestMetadataSyncStatus` | string | no |  | This is the most recent status for the indicated metadata sync. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The operation did not succeed because an internal error occurred. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | A description of which internal error occured. |
| `Message` | string | no |  |  |

### MaintenanceStartTime

- Kind: structure
- This is your gateway's weekly maintenance start time including the day and time of the week. Note that values are in terms of the gateway's time zone. Can be weekly or monthly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DayOfMonth` | integer | no | range 1..31 | The day of the month component of the maintenance start time represented as an ordinal number from 1 to 28, where 1 represents the first day of the month and 28 represents the last day of the month. |
| `DayOfWeek` | integer | no | range 0..6 | An ordinal number between 0 and 6 that represents the day of the week, where 0 represents Sunday and 6 represents Saturday. The day of week is in the time zone of the gateway. |
| `HourOfDay` | integer | yes | range 0..23 | The hour component of the maintenance start time represented as hh, where hh is the hour (0 to 23). The hour of the day is in the time zone of the gateway. |
| `MinuteOfHour` | integer | yes | range 0..59 | The minute component of the maintenance start time represented as mm, where mm is the minute (0 to 59). The minute of the hour is in the time zone of the gateway. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- A resource that is required for the action wasn't found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | A description of which resource wasn't found. |
| `Message` | string | no |  |  |

### Tag

- Kind: structure
- A key-value pair you can use to manage, filter, and search for your resources. Allowed characters include UTF-8 letters, numbers, and the following characters: + - = . \_ : /. Spaces are not allowed in tag values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The key part of a tag's key-value pair. The key can't start with `aws:`. |
| `Value` | string | yes | length 0..256; pattern `^[^\x00]*$` | The value part of a tag's key-value pair. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- TPS has been limited to protect against intentional or unintentional high request volumes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes |  | Error: TPS has been limited to protect against intentional or unintentional high request volumes. |
| `Message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The operation did not succeed because a validation error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | A description of what caused the validation error. |
| `Message` | string | no |  |  |

### VirtualMachine

- Kind: structure
- A virtual machine that is on a hypervisor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostName` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]*$` | The host name of the virtual machine. |
| `HypervisorId` | string | no |  | The ID of the virtual machine's hypervisor. |
| `Name` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]*$` | The name of the virtual machine. |
| `Path` | string | no | length 1..4096; pattern `^[^\x00]+$` | The path of the virtual machine. |
| `ResourceArn` | string | no | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the virtual machine. For example, `arn:aws:backup-gateway:us-west-1:0000000000000:vm/vm-0000ABCDEFGIJKL`. |
| `LastBackupDate` | timestamp | no |  | The most recent date a virtual machine was backed up, in Unix format and UTC time. |

### VirtualMachineDetails

- Kind: structure
- Your `VirtualMachine` objects, ordered by their Amazon Resource Names (ARNs).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostName` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]*$` | The host name of the virtual machine. |
| `HypervisorId` | string | no |  | The ID of the virtual machine's hypervisor. |
| `Name` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]*$` | The name of the virtual machine. |
| `Path` | string | no | length 1..4096; pattern `^[^\x00]+$` | The path of the virtual machine. |
| `ResourceArn` | string | no | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the virtual machine. For example, `arn:aws:backup-gateway:us-west-1:0000000000000:vm/vm-0000ABCDEFGIJKL`. |
| `LastBackupDate` | timestamp | no |  | The most recent date a virtual machine was backed up, in Unix format and UTC time. |
| `VmwareTags` | list<[VmwareTag](shapes-1.md#vmwaretag)> | no |  | These are the details of the VMware tags associated with the specified virtual machine. |

### VmwareTag

- Kind: structure
- A VMware tag is a tag attached to a specific virtual machine. A [tag](https://docs.aws.amazon.com/aws-backup/latest/devguide/API_BGW_Tag.html) is a key-value pair you can use to manage, filter, and search for your resources.<br>The content of VMware tags can be matched to Amazon Web Services tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VmwareCategory` | string | no | length 1..80 | The is the category of VMware. |
| `VmwareTagName` | string | no | length 1..80 | This is the user-defined name of a VMware tag. |
| `VmwareTagDescription` | string | no |  | This is a user-defined description of a VMware tag. |

### VmwareToAwsTagMapping

- Kind: structure
- This displays the mapping of VMware tags to the corresponding Amazon Web Services tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VmwareCategory` | string | yes | length 1..80 | The is the category of VMware. |
| `VmwareTagName` | string | yes | length 1..80 | This is the user-defined name of a VMware tag. |
| `AwsTagKey` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The key part of the Amazon Web Services tag's key-value pair. |
| `AwsTagValue` | string | yes | length 0..256; pattern `^[^\x00]*$` | The value part of the Amazon Web Services tag's key-value pair. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup-gateway/service/2021-01-01/backup-gateway-2021-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

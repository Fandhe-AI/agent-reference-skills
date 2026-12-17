---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/snow-device-management/service/2021-08-04/snow-device-management-2021-08-04.json
---

# AWS Snow Device Management data types (snow-device-management)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `snow-device-management`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/snow-device-management/service/2021-08-04/snow-device-management-2021-08-04.json#L1632-L1638 (shape `Reboot`, lines 1632-1638 of the model file, verbatim):

```json
    "com.amazonaws.snowdevicemanagement#Reboot": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>A structure used to reboot the device.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Capacity

- Kind: structure
- The physical capacity of the Amazon Web Services Snow Family device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 0..100 | The name of the type of capacity, such as memory. |
| `unit` | string | no | length 0..20 | The unit of measure for the type of capacity. |
| `total` | long | no |  | The total capacity on the device. |
| `used` | long | no |  | The amount of capacity used on the device. |
| `available` | long | no |  | The amount of capacity available for use on the device. |

### Command

- Kind: union
- The command given to the device to execute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `unlock` | [Unlock](shapes-1.md#unlock) | no |  | Unlocks the device. |
| `reboot` | [Reboot](shapes-1.md#reboot) | no |  | Reboots the device. |

### CpuOptions

- Kind: structure
- The options for how a device's CPU is configured.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `coreCount` | integer | no |  | The number of cores that the CPU can use. |
| `threadsPerCore` | integer | no |  | The number of threads per core in the CPU. |

### DeviceSummary

- Kind: structure
- Identifying information about the device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `managedDeviceId` | string | no | length 1..64 | The ID of the device. |
| `managedDeviceArn` | string | no |  | The Amazon Resource Name (ARN) of the device. |
| `associatedWithJob` | string | no |  | The ID of the job used to order the device. |
| `tags` | map<string, string> | no |  | Optional metadata that you assign to a resource. You can use tags to categorize a resource in different ways, such as by purpose, owner, or environment. |

### EbsInstanceBlockDevice

- Kind: structure
- Describes a parameter used to set up an Amazon Elastic Block Store (Amazon EBS) volume in a block device mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachTime` | timestamp | no |  | When the attachment was initiated. |
| `deleteOnTermination` | boolean | no |  | A value that indicates whether the volume is deleted on instance termination. |
| `status` | string | no |  | The attachment state. |
| `volumeId` | string | no |  | The ID of the Amazon EBS volume. |

### ExecutionSummary

- Kind: structure
- The summary of a task execution on a specified device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | no | length 1..64 | The ID of the task. |
| `executionId` | string | no | length 1..64 | The ID of the execution. |
| `managedDeviceId` | string | no | length 1..64 | The ID of the managed device that the task is being executed on. |
| `state` | string | no |  | The state of the execution. |

### Instance

- Kind: structure
- The description of an instance. Currently, Amazon EC2 instances are the only supported instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageId` | string | no |  | The ID of the AMI used to launch the instance. |
| `amiLaunchIndex` | integer | no |  | The Amazon Machine Image (AMI) launch index, which you can use to find this instance in the launch group. |
| `instanceId` | string | no |  | The ID of the instance. |
| `state` | [InstanceState](shapes-1.md#instancestate) | no |  |  |
| `instanceType` | string | no |  | The instance type. |
| `privateIpAddress` | string | no |  | The private IPv4 address assigned to the instance. |
| `publicIpAddress` | string | no |  | The public IPv4 address assigned to the instance. |
| `createdAt` | timestamp | no |  | When the instance was created. |
| `updatedAt` | timestamp | no |  | When the instance was last updated. |
| `blockDeviceMappings` | list<[InstanceBlockDeviceMapping](shapes-1.md#instanceblockdevicemapping)> | no |  | Any block device mapping entries for the instance. |
| `securityGroups` | list<[SecurityGroupIdentifier](shapes-1.md#securitygroupidentifier)> | no |  | The security groups for the instance. |
| `cpuOptions` | [CpuOptions](shapes-1.md#cpuoptions) | no |  | The CPU options for the instance. |
| `rootDeviceName` | string | no |  | The device name of the root device volume (for example, `/dev/sda1`). |

### InstanceBlockDeviceMapping

- Kind: structure
- The description of a block device mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deviceName` | string | no |  | The block device name. |
| `ebs` | [EbsInstanceBlockDevice](shapes-1.md#ebsinstanceblockdevice) | no |  | The parameters used to automatically set up Amazon Elastic Block Store (Amazon EBS) volumes when the instance is launched. |

### InstanceState

- Kind: structure
- The description of the current state of an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | integer | no |  | The state of the instance as a 16-bit unsigned integer.<br>The high byte is all of the bits between 2^8 and (2^16)-1, which equals decimal values between 256 and 65,535. These numerical values are used for internal purposes and should be ignored.<br>The low byte is all of the bits between 2^0 and (2^8)-1, which equals decimal values between 0 and 255.<br>The valid values for the instance state code are all in the range of the low byte. These values are:<br>- `0` : `pending`<br>- `16` : `running`<br>- `32` : `shutting-down`<br>- `48` : `terminated`<br>- `64` : `stopping`<br>- `80` : `stopped`<br>You can ignore the high byte value by zeroing out all of the bits above 2^8 or 256 in decimal. |
| `name` | string | no |  | The current state of the instance. |

### InstanceSummary

- Kind: structure
- The details about the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instance` | [Instance](shapes-1.md#instance) | no |  | A structure containing details about the instance. |
| `lastUpdatedAt` | timestamp | no |  | When the instance summary was last updated. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred while processing the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### PhysicalNetworkInterface

- Kind: structure
- The details about the physical network interface for the device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `physicalNetworkInterfaceId` | string | no |  | The physical network interface ID. |
| `physicalConnectorType` | string | no |  | The physical connector type. |
| `ipAddressAssignment` | string | no |  | A value that describes whether the IP address is dynamic or persistent. |
| `ipAddress` | string | no |  | The IP address of the device. |
| `netmask` | string | no |  | The netmask used to divide the IP address into subnets. |
| `defaultGateway` | string | no |  | The default gateway of the device. |
| `macAddress` | string | no |  | The MAC address of the device. |

### Reboot

- Kind: structure
- A structure used to reboot the device.

(no members)

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request references a resource that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceSummary

- Kind: structure
- A summary of a resource available on the device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes |  | The resource type. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `id` | string | no |  | The ID of the resource. |

### SecurityGroupIdentifier

- Kind: structure
- Information about the device's security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupId` | string | no |  | The security group ID. |
| `groupName` | string | no |  | The security group name. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### SoftwareInformation

- Kind: structure
- Information about the software on the device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `installedVersion` | string | no |  | The version of the software currently installed on the device. |
| `installingVersion` | string | no |  | The version of the software being installed on the device. |
| `installState` | string | no |  | The state of the software that is installed or that is being installed on the device. |

### TaskSummary

- Kind: structure
- Information about the task assigned to one or many devices.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | yes | length 1..64 | The task ID. |
| `taskArn` | string | no |  | The Amazon Resource Name (ARN) of the task. |
| `state` | string | no |  | The state of the task assigned to one or many devices. |
| `tags` | map<string, string> | no |  | Optional metadata that you assign to a resource. You can use tags to categorize a resource in different ways, such as by purpose, owner, or environment. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Unlock

- Kind: structure
- A structure used to unlock a device.

(no members)

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/snow-device-management/service/2021-08-04/snow-device-management-2021-08-04.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

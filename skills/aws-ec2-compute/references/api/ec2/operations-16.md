---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 16/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ModifyInstanceAttribute`

- Modifies the specified attribute of the specified instance. You can specify only one attribute at a time.<br>Note: Using this action to change the security groups associated with an elastic network interface (ENI) attached to an instance can result in an error if the instance has more than one ENI. To change the security groups associated with an ENI attached to an instance that has multiple ENIs, we recommend that you use the ModifyNetworkInterfaceAttribute action.<br>To modify some attributes, the instance must be stopped. For more information, see [Modify a stopped instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_ChangingAttributesWhileInstanceStopped.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyInstanceAttribute`
- CLI: `aws ec2 modify-instance-attribute`
- boto3: `modify_instance_attribute` (client `ec2`)
- IAM actions: `ec2:ModifyInstanceAttribute`

Request (`ModifyInstanceAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDestCheck` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Enable or disable source/destination checks, which ensure that the instance is either the source or the destination of any traffic that it receives. If the value is `true`, source/destination checks are enabled; otherwise, they are disabled. The default value is `true`. You must disable source/destination checks if the instance runs services such as network address translation, routing, or firewalls. |
| `EnclaveOptions` | [EnclaveOptionsRequest](shapes-3.md#enclaveoptionsrequest) | no |  | Enables or disables the instance for Amazon Web Services Nitro Enclaves. For more information, see the [Amazon Web Services Nitro Enclaves User Guide](https://docs.aws.amazon.com/enclaves/latest/user/nitro-enclave.html). |
| `DisableApiStop` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Indicates whether an instance is enabled for stop protection. For more information, see [Enable stop protection for your instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-stop-protection.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceId` | string | yes |  | The ID of the instance. |
| `Attribute` | [InstanceAttributeName](shapes-4.md#instanceattributename) | no |  | The name of the attribute to modify.<br>Note:<br>When changing the instance type: If the original instance type is configured for configurable bandwidth, and the desired instance type doesn't support configurable bandwidth, first set the existing bandwidth configuration to `default` using the ModifyInstanceNetworkPerformanceOptions operation.<br>Important:<br>You can modify the following attributes only: `disableApiTermination` \| `instanceType` \| `kernel` \| `ramdisk` \| `instanceInitiatedShutdownBehavior` \| `blockDeviceMapping` \| `userData` \| `sourceDestCheck` \| `groupSet` \| `ebsOptimized` \| `sriovNetSupport` \| `enaSupport` \| `nvmeSupport` \| `disableApiStop` \| `enclaveOptions` |
| `Value` | string | no | sensitive | A new value for the attribute. Use only with the `kernel`, `ramdisk`, `userData`, `disableApiTermination`, or `instanceInitiatedShutdownBehavior` attribute. |
| `BlockDeviceMappings` | list<[InstanceBlockDeviceMappingSpecification](shapes-4.md#instanceblockdevicemappingspecification)> | no |  | Modifies the `DeleteOnTermination` attribute for volumes that are currently attached. The volume must be owned by the caller. If no value is specified for `DeleteOnTermination`, the default is `true` and the volume is deleted when the instance is terminated. You can't modify the `DeleteOnTermination` attribute for volumes that are attached to Amazon Web Services-managed resources.<br>To add instance store volumes to an Amazon EBS-backed instance, you must add them when you launch the instance. For more information, see [Update the block device mapping when launching an instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-device-mapping-concepts.html#Using_OverridingAMIBDM) in the Amazon EC2 User Guide. |
| `DisableApiTermination` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Enable or disable termination protection for the instance. If the value is `true`, you can't terminate the instance using the Amazon EC2 console, command line interface, or API. You can't enable termination protection for Spot Instances. |
| `InstanceType` | [AttributeValue](shapes-1.md#attributevalue) | no |  | Changes the instance type to the specified value. For more information, see [Instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html) in the Amazon EC2 User Guide. If the instance type is not valid, the error returned is `InvalidInstanceAttributeValue`. |
| `Kernel` | [AttributeValue](shapes-1.md#attributevalue) | no |  | Changes the instance's kernel to the specified value. We recommend that you use PV-GRUB instead of kernels and RAM disks. For more information, see [PV-GRUB](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/UserProvidedKernels.html). |
| `Ramdisk` | [AttributeValue](shapes-1.md#attributevalue) | no |  | Changes the instance's RAM disk to the specified value. We recommend that you use PV-GRUB instead of kernels and RAM disks. For more information, see [PV-GRUB](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/UserProvidedKernels.html). |
| `UserData` | [SecureBlobAttributeValue](shapes-10.md#secureblobattributevalue) | no |  | Changes the instance's user data to the specified value. User data must be base64-encoded. Depending on the tool or SDK that you're using, the base64-encoding might be performed for you. For more information, see [Work with instance user data](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instancedata-add-user-data.html). |
| `InstanceInitiatedShutdownBehavior` | [AttributeValue](shapes-1.md#attributevalue) | no |  | Specifies whether an instance stops or terminates when you initiate shutdown from the instance (using the operating system command for system shutdown). |
| `Groups` | list<string> | no |  | Replaces the security groups of the instance with the specified security groups. You must specify the ID of at least one security group, even if it's just the default security group for the VPC. |
| `EbsOptimized` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Specifies whether the instance is optimized for Amazon EBS I/O. This optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal EBS I/O performance. This optimization isn't available with all instance types. Additional usage charges apply when using an EBS Optimized instance. |
| `SriovNetSupport` | [AttributeValue](shapes-1.md#attributevalue) | no |  | Set to `simple` to enable enhanced networking with the Intel 82599 Virtual Function interface for the instance.<br>There is no way to disable enhanced networking with the Intel 82599 Virtual Function interface at this time.<br>This option is supported only for HVM instances. Specifying this option with a PV instance can make it unreachable. |
| `EnaSupport` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Set to `true` to enable enhanced networking with ENA for the instance.<br>This option is supported only for HVM instances. Specifying this option with a PV instance can make it unreachable. |

Response: none

Example from the model (`smithy.api#examples` of `ModifyInstanceAttribute`, lines 112289-112299 of the model file, verbatim): To enable enhanced networking

```json
          {
            "title": "To enable enhanced networking",
            "documentation": "This example enables enhanced networking for the specified stopped instance.",
            "input": {
              "InstanceId": "i-1234567890abcdef0",
              "EnaSupport": {
                "Value": true
              }
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `ModifyInstanceAttribute`, lines 112300-112310 of the model file, verbatim): To modify the instance type

```json
          {
            "title": "To modify the instance type",
            "documentation": "This example modifies the instance type of the specified stopped instance.",
            "input": {
              "InstanceId": "i-1234567890abcdef0",
              "InstanceType": {
                "Value": "m5.large"
              }
            },
            "output": {}
          }
```

### `ModifyInstanceCapacityReservationAttributes`

- Modifies the Capacity Reservation settings for a stopped instance. Use this action to configure an instance to target a specific Capacity Reservation, run in any `open` Capacity Reservation with matching attributes, run in On-Demand Instance capacity, or only run in a Capacity Reservation.
- HTTP: `POST /` with `Action=ModifyInstanceCapacityReservationAttributes`
- CLI: `aws ec2 modify-instance-capacity-reservation-attributes`
- boto3: `modify_instance_capacity_reservation_attributes` (client `ec2`)
- IAM actions: `ec2:ModifyInstanceCapacityReservationAttributes`

Request (`ModifyInstanceCapacityReservationAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance to be modified. |
| `CapacityReservationSpecification` | [CapacityReservationSpecification](shapes-2.md#capacityreservationspecification) | yes |  | Information about the Capacity Reservation targeting option. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyInstanceCapacityReservationAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ModifyInstanceConnectEndpoint`

- Modifies the specified EC2 Instance Connect Endpoint.<br>For more information, see [Modify an EC2 Instance Connect Endpoint](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/modify-ec2-instance-connect-endpoint.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyInstanceConnectEndpoint`
- CLI: `aws ec2 modify-instance-connect-endpoint`
- boto3: `modify_instance_connect_endpoint` (client `ec2`)
- IAM actions: `ec2:ModifyInstanceConnectEndpoint`

Request (`ModifyInstanceConnectEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceConnectEndpointId` | string | yes |  | The ID of the EC2 Instance Connect Endpoint to modify. |
| `IpAddressType` | [IpAddressType](shapes-6.md#ipaddresstype) | no |  | The new IP address type for the EC2 Instance Connect Endpoint.<br>Note:<br>`PreserveClientIp` is only supported on IPv4 EC2 Instance Connect Endpoints. To use `PreserveClientIp`, the value for `IpAddressType` must be `ipv4`. |
| `SecurityGroupIds` | list<string> | no | length 0..16 | Changes the security groups for the EC2 Instance Connect Endpoint. The new set of groups you specify replaces the current set. You must specify at least one group, even if it's just the default security group in the VPC. You must specify the ID of the security group, not the name. |
| `PreserveClientIp` | boolean | no |  | Indicates whether the client IP address is preserved as the source when you connect to a resource. The following are the possible values.<br>- `true` - Use the IP address of the client. Your instance must have an IPv4 address.<br>- `false` - Use the IP address of the network interface. |

Response (`ModifyInstanceConnectEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Is `true` if the request succeeds and an error otherwise. |

### `ModifyInstanceCpuOptions`

- By default, all vCPUs for the instance type are active when you launch an instance. When you configure the number of active vCPUs for the instance, it can help you save on licensing costs and optimize performance. The base cost of the instance remains unchanged.<br>The number of active vCPUs equals the number of threads per CPU core multiplied by the number of cores. The instance must be in a `Stopped` state before you make changes.<br>Note:<br>Some instance type options do not support this capability. For more information, see [Supported CPU options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cpu-options-supported-instances-values.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyInstanceCpuOptions`
- CLI: `aws ec2 modify-instance-cpu-options`
- boto3: `modify_instance_cpu_options` (client `ec2`)
- IAM actions: `ec2:ModifyInstanceCpuOptions`

Request (`ModifyInstanceCpuOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance to update. |
| `CoreCount` | integer | no |  | The number of CPU cores to activate for the specified instance. |
| `ThreadsPerCore` | integer | no |  | The number of threads to run for each CPU core. |
| `NestedVirtualization` | [NestedVirtualizationSpecification](shapes-7.md#nestedvirtualizationspecification) | no |  | Indicates whether to enable or disable nested virtualization for the instance. When nested virtualization is enabled, Virtual Secure Mode (VSM) is automatically disabled for the instance. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyInstanceCpuOptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceId` | string |  | The ID of the instance that was updated. |
| `CoreCount` | integer |  | The number of CPU cores that are running for the specified instance after the update. |
| `ThreadsPerCore` | integer |  | The number of threads that are running per CPU core for the specified instance after the update. |
| `NestedVirtualization` | [NestedVirtualizationSpecification](shapes-7.md#nestedvirtualizationspecification) |  | Indicates whether nested virtualization has been enabled or disabled. |

### `ModifyInstanceCreditSpecification`

- Modifies the credit option for CPU usage on a running or stopped burstable performance instance. The credit options are `standard` and `unlimited`.<br>For more information, see [Burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyInstanceCreditSpecification`
- CLI: `aws ec2 modify-instance-credit-specification`
- boto3: `modify_instance_credit_specification` (client `ec2`)
- IAM actions: `ec2:ModifyInstanceCreditSpecification`

Request (`ModifyInstanceCreditSpecificationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `InstanceCreditSpecifications` | list<[InstanceCreditSpecificationRequest](shapes-4.md#instancecreditspecificationrequest)> | yes |  | Information about the credit option for CPU usage. |

Response (`ModifyInstanceCreditSpecificationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuccessfulInstanceCreditSpecifications` | list<[SuccessfulInstanceCreditSpecificationItem](shapes-10.md#successfulinstancecreditspecificationitem)> |  | Information about the instances whose credit option for CPU usage was successfully modified. |
| `UnsuccessfulInstanceCreditSpecifications` | list<[UnsuccessfulInstanceCreditSpecificationItem](shapes-13.md#unsuccessfulinstancecreditspecificationitem)> |  | Information about the instances whose credit option for CPU usage was not modified. |

### `ModifyInstanceEventStartTime`

- Modifies the start time for a scheduled Amazon EC2 instance event.
- HTTP: `POST /` with `Action=ModifyInstanceEventStartTime`
- CLI: `aws ec2 modify-instance-event-start-time`
- boto3: `modify_instance_event_start_time` (client `ec2`)
- IAM actions: `ec2:ModifyInstanceEventStartTime`

Request (`ModifyInstanceEventStartTimeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceId` | string | yes |  | The ID of the instance with the scheduled event. |
| `InstanceEventId` | string | yes |  | The ID of the event whose date and time you are modifying. |
| `NotBefore` | timestamp | yes |  | The new date and time when the event will take place. |

Response (`ModifyInstanceEventStartTimeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Event` | [InstanceStatusEvent](shapes-4.md#instancestatusevent) |  | Information about the event. |

### `ModifyInstanceEventWindow`

- Modifies the specified event window.<br>You can define either a set of time ranges or a cron expression when modifying the event window, but not both.<br>To modify the targets associated with the event window, use the AssociateInstanceEventWindow and DisassociateInstanceEventWindow API.<br>If Amazon Web Services has already scheduled an event, modifying an event window won't change the time of the scheduled event.<br>For more information, see [Define event windows for scheduled events](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/event-windows.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyInstanceEventWindow`
- CLI: `aws ec2 modify-instance-event-window`
- boto3: `modify_instance_event_window` (client `ec2`)
- IAM actions: `ec2:ModifyInstanceEventWindow`

Request (`ModifyInstanceEventWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Name` | string | no |  | The name of the event window. |
| `InstanceEventWindowId` | string | yes |  | The ID of the event window. |
| `TimeRanges` | list<[InstanceEventWindowTimeRangeRequest](shapes-15.md#instanceeventwindowtimerangerequest)> | no |  | The time ranges of the event window. |
| `CronExpression` | string | no |  | The cron expression of the event window, for example, `* 0-4,20-23 * * 1,5`.<br>Constraints:<br>- Only hour and day of the week values are supported.<br>- For day of the week values, you can specify either integers `0` through `6`, or alternative single values `SUN` through `SAT`.<br>- The minute, month, and year must be specified by `*`.<br>- The hour value must be one or a multiple range, for example, `0-4` or `0-4,20-23`.<br>- Each hour range must be >= 2 hours, for example, `0-2` or `20-23`.<br>- The event window must be >= 4 hours. The combined total time ranges in the event window must be >= 4 hours.<br>For more information about cron expressions, see [cron](https://en.wikipedia.org/wiki/Cron) on the Wikipedia website. |

Response (`ModifyInstanceEventWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceEventWindow` | [InstanceEventWindow](shapes-15.md#instanceeventwindow) |  | Information about the event window. |

### `ModifyInstanceMaintenanceOptions`

- Modifies the recovery behavior of your instance to disable simplified automatic recovery or set the recovery behavior to default. The default configuration will not enable simplified automatic recovery for an unsupported instance type. For more information, see [Simplified automatic recovery](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-recover.html#instance-configuration-recovery).<br>Modifies the reboot migration behavior during a user-initiated reboot of an instance that has a pending `system-reboot` event. For more information, see [Enable or disable reboot migration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/schedevents_actions_reboot.html#reboot-migration).
- HTTP: `POST /` with `Action=ModifyInstanceMaintenanceOptions`
- CLI: `aws ec2 modify-instance-maintenance-options`
- boto3: `modify_instance_maintenance_options` (client `ec2`)
- IAM actions: `ec2:ModifyInstanceMaintenanceOptions`

Request (`ModifyInstanceMaintenanceOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance. |
| `AutoRecovery` | [InstanceAutoRecoveryState](shapes-4.md#instanceautorecoverystate) | no |  | Disables the automatic recovery behavior of your instance or sets it to default. |
| `RebootMigration` | [InstanceRebootMigrationState](shapes-4.md#instancerebootmigrationstate) | no |  | Specifies whether to attempt reboot migration during a user-initiated reboot of an instance that has a scheduled `system-reboot` event:<br>- `default` - Amazon EC2 attempts to migrate the instance to new hardware (reboot migration). If successful, the `system-reboot` event is cleared. If unsuccessful, an in-place reboot occurs and the event remains scheduled.<br>- `disabled` - Amazon EC2 keeps the instance on the same hardware (in-place reboot). The `system-reboot` event remains scheduled.<br>This setting only applies to supported instances that have a scheduled reboot event. For more information, see [Enable or disable reboot migration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/schedevents_actions_reboot.html#reboot-migration) in the Amazon EC2 User Guide. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyInstanceMaintenanceOptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceId` | string |  | The ID of the instance. |
| `AutoRecovery` | [InstanceAutoRecoveryState](shapes-4.md#instanceautorecoverystate) |  | Provides information on the current automatic recovery behavior of your instance. |
| `RebootMigration` | [InstanceRebootMigrationState](shapes-4.md#instancerebootmigrationstate) |  | Specifies whether to attempt reboot migration during a user-initiated reboot of an instance that has a scheduled `system-reboot` event:<br>- `default` - Amazon EC2 attempts to migrate the instance to new hardware (reboot migration). If successful, the `system-reboot` event is cleared. If unsuccessful, an in-place reboot occurs and the event remains scheduled.<br>- `disabled` - Amazon EC2 keeps the instance on the same hardware (in-place reboot). The `system-reboot` event remains scheduled.<br>This setting only applies to supported instances that have a scheduled reboot event. For more information, see [Enable or disable reboot migration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/schedevents_actions_reboot.html#reboot-migration) in the Amazon EC2 User Guide. |

### `ModifyInstanceMetadataDefaults`

- Modifies the default instance metadata service (IMDS) settings at the account level in the specified Amazon Web Services Region.<br>Note:<br>To remove a parameter's account-level default setting, specify `no-preference`. If an account-level setting is cleared with `no-preference`, then the instance launch considers the other instance metadata settings. For more information, see [Order of precedence for instance metadata options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html#instance-metadata-options-order-of-precedence) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyInstanceMetadataDefaults`
- CLI: `aws ec2 modify-instance-metadata-defaults`
- boto3: `modify_instance_metadata_defaults` (client `ec2`)
- IAM actions: `ec2:ModifyInstanceMetadataDefaults`

Request (`ModifyInstanceMetadataDefaultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpTokens` | [MetadataDefaultHttpTokensState](shapes-7.md#metadatadefaulthttptokensstate) | no |  | Indicates whether IMDSv2 is required.<br>- `optional` – IMDSv2 is optional, which means that you can use either IMDSv2 or IMDSv1.<br>- `required` – IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2. |
| `HttpPutResponseHopLimit` | integer | no |  | The maximum number of hops that the metadata token can travel. To indicate no preference, specify `-1`.<br>Possible values: Integers from `1` to `64`, and `-1` to indicate no preference |
| `HttpEndpoint` | [DefaultInstanceMetadataEndpointState](shapes-2.md#defaultinstancemetadataendpointstate) | no |  | Enables or disables the IMDS endpoint on an instance. When disabled, the instance metadata can't be accessed. |
| `InstanceMetadataTags` | [DefaultInstanceMetadataTagsState](shapes-2.md#defaultinstancemetadatatagsstate) | no |  | Enables or disables access to an instance's tags from the instance metadata. For more information, see [View tags for your EC2 instances using instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/work-with-tags-in-IMDS.html) in the Amazon EC2 User Guide. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `HttpTokensEnforced` | [DefaultHttpTokensEnforcedState](shapes-2.md#defaulthttptokensenforcedstate) | no |  | Specifies whether to enforce the requirement of IMDSv2 on an instance at the time of launch. When enforcement is enabled, the instance can't launch unless IMDSv2 (`HttpTokens`) is set to `required`. For more information, see [Enforce IMDSv2 at the account level](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-new-instances.html#enforce-imdsv2-at-the-account-level) in the Amazon EC2 User Guide. |

Response (`ModifyInstanceMetadataDefaultsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | If the request succeeds, the response returns `true`. If the request fails, no response is returned, and instead an error message is returned. |

### `ModifyInstanceMetadataOptions`

- Modify the instance metadata parameters on a running or stopped instance. When you modify the parameters on a stopped instance, they are applied when the instance is started. When you modify the parameters on a running instance, the API responds with a state of “pending”. After the parameter modifications are successfully applied to the instance, the state of the modifications changes from “pending” to “applied” in subsequent describe-instances API calls. For more information, see [Instance metadata and user data](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyInstanceMetadataOptions`
- CLI: `aws ec2 modify-instance-metadata-options`
- boto3: `modify_instance_metadata_options` (client `ec2`)
- IAM actions: `ec2:ModifyInstanceMetadataOptions`

Request (`ModifyInstanceMetadataOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance. |
| `HttpTokens` | [HttpTokensState](shapes-4.md#httptokensstate) | no |  | Indicates whether IMDSv2 is required.<br>- `optional` - IMDSv2 is optional. You can choose whether to send a session token in your instance metadata retrieval requests. If you retrieve IAM role credentials without a session token, you receive the IMDSv1 role credentials. If you retrieve IAM role credentials using a valid session token, you receive the IMDSv2 role credentials.<br>- `required` - IMDSv2 is required. You must send a session token in your instance metadata retrieval requests. With this option, retrieving the IAM role credentials always returns IMDSv2 credentials; IMDSv1 credentials are not available.<br>Default:<br>- If the value of `ImdsSupport` for the Amazon Machine Image (AMI) for your instance is `v2.0` and the account level default is set to `no-preference`, the default is `required`.<br>- If the value of `ImdsSupport` for the Amazon Machine Image (AMI) for your instance is `v2.0`, but the account level default is set to `V1 or V2`, the default is `optional`.<br>The default value can also be affected by other combinations of parameters. For more information, see [Order of precedence for instance metadata options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html#instance-metadata-options-order-of-precedence) in the Amazon EC2 User Guide. |
| `HttpPutResponseHopLimit` | integer | no |  | The desired HTTP PUT response hop limit for instance metadata requests. The larger the number, the further instance metadata requests can travel. If no parameter is specified, the existing state is maintained.<br>Possible values: Integers from 1 to 64 |
| `HttpEndpoint` | [InstanceMetadataEndpointState](shapes-4.md#instancemetadataendpointstate) | no |  | Enables or disables the HTTP metadata endpoint on your instances. If this parameter is not specified, the existing state is maintained.<br>If you specify a value of `disabled`, you cannot access your instance metadata. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `HttpProtocolIpv6` | [InstanceMetadataProtocolState](shapes-4.md#instancemetadataprotocolstate) | no |  | Enables or disables the IPv6 endpoint for the instance metadata service. Applies only if you enabled the HTTP metadata endpoint. |
| `InstanceMetadataTags` | [InstanceMetadataTagsState](shapes-4.md#instancemetadatatagsstate) | no |  | Set to `enabled` to allow access to instance tags from the instance metadata. Set to `disabled` to turn off access to instance tags from the instance metadata. For more information, see [View tags for your EC2 instances using instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/work-with-tags-in-IMDS.html). |

Response (`ModifyInstanceMetadataOptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceId` | string |  | The ID of the instance. |
| `InstanceMetadataOptions` | [InstanceMetadataOptionsResponse](shapes-4.md#instancemetadataoptionsresponse) |  | The metadata options for the instance. |

### `ModifyInstanceNetworkPerformanceOptions`

- Change the configuration of the network performance options for an existing instance.
- HTTP: `POST /` with `Action=ModifyInstanceNetworkPerformanceOptions`
- CLI: `aws ec2 modify-instance-network-performance-options`
- boto3: `modify_instance_network_performance_options` (client `ec2`)
- IAM actions: `ec2:ModifyInstanceNetworkPerformanceOptions`

Request (`ModifyInstanceNetworkPerformanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance to update. |
| `BandwidthWeighting` | [InstanceBandwidthWeighting](shapes-4.md#instancebandwidthweighting) | yes |  | Specify the bandwidth weighting option to boost the associated type of baseline bandwidth, as follows:<br>default<br>This option uses the standard bandwidth configuration for your instance type.<br>vpc-1<br>This option boosts your networking baseline bandwidth and reduces your EBS baseline bandwidth.<br>ebs-1<br>This option boosts your EBS baseline bandwidth and reduces your networking baseline bandwidth. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyInstanceNetworkPerformanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceId` | string |  | The instance ID that was updated. |
| `BandwidthWeighting` | [InstanceBandwidthWeighting](shapes-4.md#instancebandwidthweighting) |  | Contains the updated configuration for bandwidth weighting on the specified instance. |

### `ModifyInstancePlacement`

- Modifies the placement attributes for a specified instance. You can do the following:<br>- Modify the affinity between an instance and a [Dedicated Host](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-overview.html). When affinity is set to `host` and the instance is not associated with a specific Dedicated Host, the next time the instance is started, it is automatically associated with the host on which it lands. If the instance is restarted or rebooted, this relationship persists.<br>- Change the Dedicated Host with which an instance is associated.<br>- Change the instance tenancy of an instance.<br>- Move an instance to or from a [placement group](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html).<br>At least one attribute for affinity, host ID, tenancy, or placement group name must be specified in the request. Affinity and tenancy can be modified in the same request.<br>To modify the host ID, tenancy, placement group, or partition for an instance, the instance must be in the `stopped` state.
- HTTP: `POST /` with `Action=ModifyInstancePlacement`
- CLI: `aws ec2 modify-instance-placement`
- boto3: `modify_instance_placement` (client `ec2`)
- IAM actions: `ec2:ModifyInstancePlacement`

Request (`ModifyInstancePlacementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no |  | The name of the placement group in which to place the instance. For spread placement groups, the instance must have a tenancy of `default`. For cluster and partition placement groups, the instance must have a tenancy of `default` or `dedicated`.<br>To remove an instance from a placement group, specify an empty string (""). |
| `PartitionNumber` | integer | no |  | The number of the partition in which to place the instance. Valid only if the placement group strategy is set to `partition`. |
| `HostResourceGroupArn` | string | no |  | The ARN of the host resource group in which to place the instance. The instance must have a tenancy of `host` to specify this parameter. |
| `GroupId` | string | no |  | The Group Id of a placement group. You must specify the Placement Group Group Id to launch an instance in a shared placement group. |
| `InstanceId` | string | yes |  | The ID of the instance that you are modifying. |
| `Tenancy` | [HostTenancy](shapes-4.md#hosttenancy) | no |  | The tenancy for the instance.<br>Note:<br>For T3 instances, you must launch the instance on a Dedicated Host to use a tenancy of `host`. You can't change the tenancy from `host` to `dedicated` or `default`. Attempting to make one of these unsupported tenancy changes results in an `InvalidRequest` error code. |
| `Affinity` | [Affinity](shapes-1.md#affinity) | no |  | The affinity setting for the instance. For more information, see [Host affinity](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/how-dedicated-hosts-work.html#dedicated-hosts-affinity) in the Amazon EC2 User Guide. |
| `HostId` | string | no |  | The ID of the Dedicated Host with which to associate the instance. |

Response (`ModifyInstancePlacementResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Is `true` if the request succeeds, and an error otherwise. |

### `ModifyIpam`

- Modify the configurations of an IPAM.
- HTTP: `POST /` with `Action=ModifyIpam`
- CLI: `aws ec2 modify-ipam`
- boto3: `modify_ipam` (client `ec2`)
- IAM actions: `ec2:ModifyIpam`

Request (`ModifyIpamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamId` | string | yes |  | The ID of the IPAM you want to modify. |
| `Description` | string | no |  | The description of the IPAM you want to modify. |
| `AddOperatingRegions` | list<[AddIpamOperatingRegion](shapes-1.md#addipamoperatingregion)> | no | length 0..50 | Choose the operating Regions for the IPAM. Operating Regions are Amazon Web Services Regions where the IPAM is allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions you select as operating Regions.<br>For more information about operating Regions, see [Create an IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/create-ipam.html) in the Amazon VPC IPAM User Guide. |
| `RemoveOperatingRegions` | list<[RemoveIpamOperatingRegion](shapes-9.md#removeipamoperatingregion)> | no | length 0..50 | The operating Regions to remove. |
| `Tier` | [IpamTier](shapes-6.md#ipamtier) | no |  | IPAM is offered in a Free Tier and an Advanced Tier. For more information about the features available in each tier and the costs associated with the tiers, see [Amazon VPC pricing > IPAM tab](http://aws.amazon.com/vpc/pricing/). |
| `EnablePrivateGua` | boolean | no |  | Enable this option to use your own GUA ranges as private IPv6 addresses. This option is disabled by default. |
| `MeteredAccount` | [IpamMeteredAccount](shapes-6.md#ipammeteredaccount) | no |  | A metered account is an Amazon Web Services account that is charged for active IP addresses managed in IPAM. For more information, see [Enable cost distribution](https://docs.aws.amazon.com/vpc/latest/ipam/ipam-enable-cost-distro.html) in the Amazon VPC IPAM User Guide.<br>Possible values:<br>- `ipam-owner` (default): The Amazon Web Services account which owns the IPAM is charged for all active IP addresses managed in IPAM.<br>- `resource-owner`: The Amazon Web Services account that owns the IP address is charged for the active IP address. |

Response (`ModifyIpamResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Ipam` | [Ipam](shapes-11.md#ipam) |  | The results of the modification. |

### `ModifyIpamPolicyAllocationRules`

- Modifies the allocation rules in an IPAM policy.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations.<br>Allocation rules are optional configurations within an IPAM policy that map Amazon Web Services resource types to specific IPAM pools. If no rules are defined, the resource types default to using Amazon-provided IP addresses.
- HTTP: `POST /` with `Action=ModifyIpamPolicyAllocationRules`
- CLI: `aws ec2 modify-ipam-policy-allocation-rules`
- boto3: `modify_ipam_policy_allocation_rules` (client `ec2`)
- IAM actions: `ec2:ModifyIpamPolicyAllocationRules`

Request (`ModifyIpamPolicyAllocationRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPolicyId` | string | yes |  | The ID of the IPAM policy whose allocation rules you want to modify. |
| `Locale` | string | yes |  | The locale for which to modify the allocation rules. |
| `ResourceType` | [IpamPolicyResourceType](shapes-6.md#ipampolicyresourcetype) | yes |  | The resource type for which to modify the allocation rules.<br>The Amazon Web Services service or resource type that can use IP addresses through IPAM policies. Supported services and resource types include:<br>- Elastic IP addresses<br>- Application Load Balancers<br>- Amazon RDS<br>- NAT gateways in regional availability mode<br>- Lambda Network Connector<br>- Automated Internet Firewall |
| `AllocationRules` | list<[IpamPolicyAllocationRuleRequest](shapes-6.md#ipampolicyallocationrulerequest)> | no |  | The new allocation rules to apply to the IPAM policy.<br>Allocation rules are optional configurations within an IPAM policy that map Amazon Web Services resource types to specific IPAM pools. If no rules are defined, the resource types default to using Amazon-provided IP addresses. |

Response (`ModifyIpamPolicyAllocationRulesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPolicyDocument` | [IpamPolicyDocument](shapes-6.md#ipampolicydocument) |  | The modified IPAM policy containing the updated allocation rules. |

### `ModifyIpamPool`

- Modify the configurations of an IPAM pool.<br>For more information, see [Modify a pool](https://docs.aws.amazon.com/vpc/latest/ipam/mod-pool-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=ModifyIpamPool`
- CLI: `aws ec2 modify-ipam-pool`
- boto3: `modify_ipam_pool` (client `ec2`)
- IAM actions: `ec2:ModifyIpamPool`

Request (`ModifyIpamPoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPoolId` | string | yes |  | The ID of the IPAM pool you want to modify. |
| `Description` | string | no |  | The description of the IPAM pool you want to modify. |
| `AutoImport` | boolean | no |  | If true, IPAM will continuously look for resources within the CIDR range of this pool and automatically import them as allocations into your IPAM. The CIDRs that will be allocated for these resources must not already be allocated to other resources in order for the import to succeed. IPAM will import a CIDR regardless of its compliance with the pool's allocation rules, so a resource might be imported and subsequently marked as noncompliant. If IPAM discovers multiple CIDRs that overlap, IPAM will import the largest CIDR only. If IPAM discovers multiple CIDRs with matching CIDRs, IPAM will randomly import one of them only.<br>A locale must be set on the pool for this feature to work. |
| `AllocationMinNetmaskLength` | integer | no | range 0..128 | The minimum netmask length required for CIDR allocations in this IPAM pool to be compliant. Possible netmask lengths for IPv4 addresses are 0 - 32. Possible netmask lengths for IPv6 addresses are 0 - 128. The minimum netmask length must be less than the maximum netmask length. |
| `AllocationMaxNetmaskLength` | integer | no | range 0..128 | The maximum netmask length possible for CIDR allocations in this IPAM pool to be compliant. Possible netmask lengths for IPv4 addresses are 0 - 32. Possible netmask lengths for IPv6 addresses are 0 - 128.The maximum netmask length must be greater than the minimum netmask length. |
| `AllocationDefaultNetmaskLength` | integer | no | range 0..128 | The default netmask length for allocations added to this pool. If, for example, the CIDR assigned to this pool is 10.0.0.0/8 and you enter 16 here, new allocations will default to 10.0.0.0/16. |
| `ClearAllocationDefaultNetmaskLength` | boolean | no |  | Clear the default netmask length allocation rule for this pool. |
| `AddAllocationResourceTags` | list<[RequestIpamResourceTag](shapes-9.md#requestipamresourcetag)> | no |  | Add tag allocation rules to a pool. For more information about allocation rules, see [Create a top-level pool](https://docs.aws.amazon.com/vpc/latest/ipam/create-top-ipam.html) in the Amazon VPC IPAM User Guide. |
| `RemoveAllocationResourceTags` | list<[RequestIpamResourceTag](shapes-9.md#requestipamresourcetag)> | no |  | Remove tag allocation rules from a pool. |

Response (`ModifyIpamPoolResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPool` | [IpamPool](shapes-11.md#ipampool) |  | The results of the modification. |

### `ModifyIpamPoolAllocation`

- Modifies the description of an IPAM pool allocation. For more information, see [Modify an IPAM pool allocation](https://docs.aws.amazon.com/vpc/latest/ipam/modify-alloc-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=ModifyIpamPoolAllocation`
- CLI: `aws ec2 modify-ipam-pool-allocation`
- boto3: `modify_ipam_pool_allocation` (client `ec2`)
- IAM actions: `ec2:ModifyIpamPoolAllocation`

Request (`ModifyIpamPoolAllocationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPoolAllocationId` | string | yes |  | The ID of the IPAM pool allocation you want to modify. |
| `Description` | string | no |  | The new description for the IPAM pool allocation. If you submit a `null` value, the description is removed from the allocation. |

Response (`ModifyIpamPoolAllocationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPoolAllocation` | [IpamPoolAllocation](shapes-11.md#ipampoolallocation) |  | The modified IPAM pool allocation. |

### `ModifyIpamPrefixListResolver`

- Modifies an IPAM prefix list resolver. You can update the description and CIDR selection rules. Changes to rules will trigger re-evaluation and potential updates to associated prefix lists.
- HTTP: `POST /` with `Action=ModifyIpamPrefixListResolver`
- CLI: `aws ec2 modify-ipam-prefix-list-resolver`
- boto3: `modify_ipam_prefix_list_resolver` (client `ec2`)
- IAM actions: `ec2:ModifyIpamPrefixListResolver`

Request (`ModifyIpamPrefixListResolverRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPrefixListResolverId` | string | yes |  | The ID of the IPAM prefix list resolver to modify. |
| `Description` | string | no |  | A new description for the IPAM prefix list resolver. |
| `Rules` | list<[IpamPrefixListResolverRuleRequest](shapes-9.md#ipamprefixlistresolverrulerequest)> | no |  | The updated CIDR selection rules for the resolver. These rules replace the existing rules entirely. |

Response (`ModifyIpamPrefixListResolverResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPrefixListResolver` | [IpamPrefixListResolver](shapes-11.md#ipamprefixlistresolver) |  | Information about the modified IPAM prefix list resolver. |

### `ModifyIpamPrefixListResolverTarget`

- Modifies an IPAM prefix list resolver target. You can update version tracking settings and the desired version of the target prefix list.
- HTTP: `POST /` with `Action=ModifyIpamPrefixListResolverTarget`
- CLI: `aws ec2 modify-ipam-prefix-list-resolver-target`
- boto3: `modify_ipam_prefix_list_resolver_target` (client `ec2`)
- IAM actions: `ec2:ModifyIpamPrefixListResolverTarget`

Request (`ModifyIpamPrefixListResolverTargetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPrefixListResolverTargetId` | string | yes |  | The ID of the IPAM prefix list resolver target to modify. |
| `DesiredVersion` | long | no |  | The desired version of the prefix list to target. This allows you to pin the target to a specific version. |
| `TrackLatestVersion` | boolean | no |  | Indicates whether the resolver target should automatically track the latest version of the prefix list. When enabled, the target will always synchronize with the most current version.<br>Choose this for automatic updates when you want your prefix lists to stay current with infrastructure changes without manual intervention. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`ModifyIpamPrefixListResolverTargetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPrefixListResolverTarget` | [IpamPrefixListResolverTarget](shapes-11.md#ipamprefixlistresolvertarget) |  | Information about the modified IPAM prefix list resolver target. |

### `ModifyIpamResourceCidr`

- Modify a resource CIDR. You can use this action to transfer resource CIDRs between scopes and ignore resource CIDRs that you do not want to manage. If set to false, the resource will not be tracked for overlap, it cannot be auto-imported into a pool, and it will be removed from any pool it has an allocation in.<br>For more information, see [Move resource CIDRs between scopes](https://docs.aws.amazon.com/vpc/latest/ipam/move-resource-ipam.html) and [Change the monitoring state of resource CIDRs](https://docs.aws.amazon.com/vpc/latest/ipam/change-monitoring-state-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=ModifyIpamResourceCidr`
- CLI: `aws ec2 modify-ipam-resource-cidr`
- boto3: `modify_ipam_resource_cidr` (client `ec2`)
- IAM actions: `ec2:ModifyIpamResourceCidr`

Request (`ModifyIpamResourceCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ResourceId` | string | yes |  | The ID of the resource you want to modify. |
| `ResourceCidr` | string | yes |  | The CIDR of the resource you want to modify. |
| `ResourceRegion` | string | yes |  | The Amazon Web Services Region of the resource you want to modify. |
| `CurrentIpamScopeId` | string | yes |  | The ID of the current scope that the resource CIDR is in. |
| `DestinationIpamScopeId` | string | no |  | The ID of the scope you want to transfer the resource CIDR to. |
| `Monitored` | boolean | yes |  | Determines if the resource is monitored by IPAM. If a resource is monitored, the resource is discovered by IPAM and you can view details about the resource’s CIDR. |

Response (`ModifyIpamResourceCidrResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamResourceCidr` | [IpamResourceCidr](shapes-6.md#ipamresourcecidr) |  | The CIDR of the resource. |

### `ModifyIpamResourceDiscovery`

- Modifies a resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and monitor resources that belong to the owning account.
- HTTP: `POST /` with `Action=ModifyIpamResourceDiscovery`
- CLI: `aws ec2 modify-ipam-resource-discovery`
- boto3: `modify_ipam_resource_discovery` (client `ec2`)
- IAM actions: `ec2:ModifyIpamResourceDiscovery`

Request (`ModifyIpamResourceDiscoveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamResourceDiscoveryId` | string | yes |  | A resource discovery ID. |
| `Description` | string | no |  | A resource discovery description. |
| `AddOperatingRegions` | list<[AddIpamOperatingRegion](shapes-1.md#addipamoperatingregion)> | no | length 0..50 | Add operating Regions to the resource discovery. Operating Regions are Amazon Web Services Regions where the IPAM is allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions you select as operating Regions. |
| `RemoveOperatingRegions` | list<[RemoveIpamOperatingRegion](shapes-9.md#removeipamoperatingregion)> | no | length 0..50 | Remove operating Regions. |
| `AddOrganizationalUnitExclusions` | list<[AddIpamOrganizationalUnitExclusion](shapes-1.md#addipamorganizationalunitexclusion)> | no | length 0..10 | Add an Organizational Unit (OU) exclusion to your IPAM. If your IPAM is integrated with Amazon Web Services Organizations and you add an organizational unit (OU) exclusion, IPAM will not manage the IP addresses in accounts in that OU exclusion. There is a limit on the number of exclusions you can create. For more information, see [Quotas for your IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/quotas-ipam.html) in the Amazon VPC IPAM User Guide.<br>Note:<br>The resulting set of exclusions must not result in "overlap", meaning two or more OU exclusions must not exclude the same OU. For more information and examples, see the Amazon Web Services CLI request process in [Add or remove OU exclusions](https://docs.aws.amazon.com/vpc/latest/ipam/exclude-ous.html#exclude-ous-create-delete) in the Amazon VPC User Guide. |
| `RemoveOrganizationalUnitExclusions` | list<[RemoveIpamOrganizationalUnitExclusion](shapes-9.md#removeipamorganizationalunitexclusion)> | no | length 0..10 | Remove an Organizational Unit (OU) exclusion to your IPAM. If your IPAM is integrated with Amazon Web Services Organizations and you add an organizational unit (OU) exclusion, IPAM will not manage the IP addresses in accounts in that OU exclusion. There is a limit on the number of exclusions you can create. For more information, see [Quotas for your IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/quotas-ipam.html) in the Amazon VPC IPAM User Guide.<br>Note:<br>The resulting set of exclusions must not result in "overlap", meaning two or more OU exclusions must not exclude the same OU. For more information and examples, see the Amazon Web Services CLI request process in [Add or remove OU exclusions](https://docs.aws.amazon.com/vpc/latest/ipam/exclude-ous.html#exclude-ous-create-delete) in the Amazon VPC User Guide. |

Response (`ModifyIpamResourceDiscoveryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamResourceDiscovery` | [IpamResourceDiscovery](shapes-11.md#ipamresourcediscovery) |  | A resource discovery. |

### `ModifyIpamRoutingPolicyRegistration`

- Modifies an existing routing policy registration. You can update the authorized ASNs, maximum prefix length, and other properties of a Route Origin Authorization (ROA).
- HTTP: `POST /` with `Action=ModifyIpamRoutingPolicyRegistration`
- CLI: `aws ec2 modify-ipam-routing-policy-registration`
- boto3: `modify_ipam_routing_policy_registration` (client `ec2`)
- IAM actions: `ec2:ModifyIpamRoutingPolicyRegistration`

Request (`ModifyIpamRoutingPolicyRegistrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamInternetRegistryAssociationId` | string | yes |  | The ID of the IPAM internet registry association. |
| `Cidr` | string | yes |  | The IP address prefix in CIDR notation identifying the routing policy registration to modify. |
| `Asns` | list<string> | yes |  | The updated list of Autonomous System Numbers (ASNs) authorized to originate the prefix. |
| `PermitMoreSpecificAnnouncements` | boolean | no |  | Specifies whether to permit more specific route announcements than the CIDR prefix. Default: `false`. |
| `MaxLength` | integer | no | range 0..48 | The new maximum prefix length that the ASNs are authorized to announce. Must be greater than or equal to the prefix length of the CIDR. |
| `Description` | string | no |  | A new description for the routing policy registration. |
| `Force` | boolean | no |  | Forces the modification even if it conflicts with an announced route. Default: `false`. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the operation ignores the request, but does not return an error. |

Response (`ModifyIpamRoutingPolicyRegistrationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamRoutingPolicyRegistrationDelta` | [IpamRoutingPolicyRegistrationDelta](shapes-6.md#ipamroutingpolicyregistrationdelta) |  | Information about the routing policy registration delta created by this modification. |

### `ModifyIpamScope`

- Modify an IPAM scope.
- HTTP: `POST /` with `Action=ModifyIpamScope`
- CLI: `aws ec2 modify-ipam-scope`
- boto3: `modify_ipam_scope` (client `ec2`)
- IAM actions: `ec2:ModifyIpamScope`

Request (`ModifyIpamScopeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamScopeId` | string | yes |  | The ID of the scope you want to modify. |
| `Description` | string | no |  | The description of the scope you want to modify. |
| `ExternalAuthorityConfiguration` | [ExternalAuthorityConfiguration](shapes-6.md#externalauthorityconfiguration) | no |  | The configuration that links an Amazon VPC IPAM scope to an external authority system. It specifies the type of external system and the external resource identifier that identifies your account or instance in that system.<br>In IPAM, an external authority is a third-party IP address management system that provides CIDR blocks when you provision address space for top-level IPAM pools. This allows you to use your existing IP management system to control which address ranges are allocated to Amazon Web Services while using Amazon VPC IPAM to manage subnets within those ranges. |
| `RemoveExternalAuthorityConfiguration` | boolean | no |  | Remove the external authority configuration. `true` to remove. |

Response (`ModifyIpamScopeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamScope` | [IpamScope](shapes-11.md#ipamscope) |  | The results of the modification. |

### `ModifyLaunchTemplate`

- Modifies a launch template. You can specify which version of the launch template to set as the default version. When launching an instance, the default version applies when a launch template version is not specified.
- HTTP: `POST /` with `Action=ModifyLaunchTemplate`
- CLI: `aws ec2 modify-launch-template`
- boto3: `modify_launch_template` (client `ec2`)
- IAM actions: `ec2:ModifyLaunchTemplate`

Request (`ModifyLaunchTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If a client token isn't specified, a randomly generated token is used in the request to ensure idempotency.<br>For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html).<br>Constraint: Maximum 128 ASCII characters. |
| `LaunchTemplateId` | string | no |  | The ID of the launch template.<br>You must specify either the launch template ID or the launch template name, but not both. |
| `LaunchTemplateName` | string | no | length 3..128; pattern `^[a-zA-Z0-9\(\)\.\-/_]+$` | The name of the launch template.<br>You must specify either the launch template ID or the launch template name, but not both. |
| `DefaultVersion` | string | no |  | The version number of the launch template to set as the default version. |

Response (`ModifyLaunchTemplateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LaunchTemplate` | [LaunchTemplate](shapes-11.md#launchtemplate) |  | Information about the launch template. |

Example from the model (`smithy.api#examples` of `ModifyLaunchTemplate`, lines 114082-114099 of the model file, verbatim): To change the default version of a launch template

```json
          {
            "title": "To change the default version of a launch template",
            "documentation": "This example specifies version 2 as the default version of the specified launch template.",
            "input": {
              "LaunchTemplateId": "lt-0abcd290751193123",
              "DefaultVersion": "2"
            },
            "output": {
              "LaunchTemplate": {
                "LatestVersionNumber": 2,
                "LaunchTemplateId": "lt-0abcd290751193123",
                "LaunchTemplateName": "WebServers",
                "DefaultVersionNumber": 2,
                "CreatedBy": "arn:aws:iam::123456789012:root",
                "CreateTime": "2017-12-01T13:35:46.000Z"
              }
            }
          }
```

### `ModifyLocalGatewayRoute`

- Modifies the specified local gateway route.
- HTTP: `POST /` with `Action=ModifyLocalGatewayRoute`
- CLI: `aws ec2 modify-local-gateway-route`
- boto3: `modify_local_gateway_route` (client `ec2`)
- IAM actions: `ec2:ModifyLocalGatewayRoute`

Request (`ModifyLocalGatewayRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | no |  | The CIDR block used for destination matches. The value that you provide must match the CIDR of an existing route in the table. |
| `LocalGatewayRouteTableId` | string | yes |  | The ID of the local gateway route table. |
| `LocalGatewayVirtualInterfaceGroupId` | string | no |  | The ID of the virtual interface group. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `DestinationPrefixListId` | string | no |  | The ID of the prefix list. Use a prefix list in place of `DestinationCidrBlock`. You cannot use `DestinationPrefixListId` and `DestinationCidrBlock` in the same request. |

Response (`ModifyLocalGatewayRouteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Route` | [LocalGatewayRoute](shapes-7.md#localgatewayroute) |  | Information about the local gateway route table. |

### `ModifyManagedPrefixList`

- Modifies the specified managed prefix list.<br>Adding or removing entries in a prefix list creates a new version of the prefix list. Changing the name of the prefix list does not affect the version.<br>If you specify a current version number that does not match the true current version number, the request fails.
- HTTP: `POST /` with `Action=ModifyManagedPrefixList`
- CLI: `aws ec2 modify-managed-prefix-list`
- boto3: `modify_managed_prefix_list` (client `ec2`)
- IAM actions: `ec2:ModifyManagedPrefixList`

Request (`ModifyManagedPrefixListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PrefixListId` | string | yes |  | The ID of the prefix list. |
| `CurrentVersion` | long | no |  | The current version of the prefix list. |
| `PrefixListName` | string | no |  | A name for the prefix list. |
| `AddEntries` | list<[AddPrefixListEntry](shapes-1.md#addprefixlistentry)> | no | length 0..100 | One or more entries to add to the prefix list. |
| `RemoveEntries` | list<[RemovePrefixListEntry](shapes-9.md#removeprefixlistentry)> | no | length 0..100 | One or more entries to remove from the prefix list. |
| `MaxEntries` | integer | no |  | The maximum number of entries for the prefix list. You cannot modify the entries of a prefix list and modify the size of a prefix list at the same time.<br>If any of the resources that reference the prefix list cannot support the new maximum size, the modify operation fails. Check the state message for the IDs of the first ten resources that do not support the new maximum size. |
| `IpamPrefixListResolverSyncEnabled` | boolean | no |  | Indicates whether synchronization with an IPAM prefix list resolver should be enabled for this managed prefix list. When enabled, the prefix list CIDRs are automatically updated based on the associated resolver's CIDR selection rules. |

Response (`ModifyManagedPrefixListResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PrefixList` | [ManagedPrefixList](shapes-11.md#managedprefixlist) |  | Information about the prefix list. |

### `ModifyManagedResourceVisibility`

- Modifies the managed resource visibility configuration for the account. Use this operation to control whether managed resources are hidden or visible by default. Visibility settings are account-wide and affect all IAM principals uniformly. Hidden resources remain fully operational and billable.
- HTTP: `POST /` with `Action=ModifyManagedResourceVisibility`
- CLI: `aws ec2 modify-managed-resource-visibility`
- boto3: `modify_managed_resource_visibility` (client `ec2`)
- IAM actions: `ec2:ModifyManagedResourceVisibility`

Request (`ModifyManagedResourceVisibilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `DefaultVisibility` | [ManagedResourceDefaultVisibility](shapes-7.md#managedresourcedefaultvisibility) | yes |  | The default visibility setting for managed resources. Valid values: `hidden` \| `visible`. |

Response (`ModifyManagedResourceVisibilityResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Visibility` | [ManagedResourceVisibilitySettings](shapes-7.md#managedresourcevisibilitysettings) |  | The updated managed resource visibility settings for the account. |

### `ModifyMetricCategory`

- Modifies the metrics in the specified metric category. The metrics that you specify replace the existing metrics.<br>Instances that are associated with the metric category are updated asynchronously.<br>For more information, see [Use metric categories for additional metrics](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-detailed-monitoring.html#detailed-monitoring-metric-categories) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyMetricCategory`
- CLI: `aws ec2 modify-metric-category`
- boto3: `modify_metric_category` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ModifyMetricCategoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricCategoryId` | string | yes |  | The ID of the metric category. |
| `Metrics` | list<string> | yes |  | The names of the metrics for the metric category. These metrics replace the existing metrics, and must differ from the current set.<br>Specify each metric by its Amazon CloudWatch metric name or its OpenTelemetry metric name. The two names for a measurement are separate entries, and you can include both.<br>In Regions where Amazon CloudWatch OpenTelemetry metrics aren't available, you can't specify OpenTelemetry metric names. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyMetricCategoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MetricCategory` | [MetricCategory](shapes-11.md#metriccategory) |  | Information about the metric category. |

### `ModifyNetworkInterfaceAttribute`

- Modifies the specified network interface attribute. You can specify only one attribute at a time. You can use this action to attach and detach security groups from an existing EC2 instance.
- HTTP: `POST /` with `Action=ModifyNetworkInterfaceAttribute`
- CLI: `aws ec2 modify-network-interface-attribute`
- boto3: `modify_network_interface_attribute` (client `ec2`)
- IAM actions: `ec2:ModifyNetworkInterfaceAttribute`

Request (`ModifyNetworkInterfaceAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnaSrdSpecification` | [EnaSrdSpecification](shapes-3.md#enasrdspecification) | no |  | Updates the ENA Express configuration for the network interface that’s attached to the instance. |
| `EnablePrimaryIpv6` | boolean | no |  | If you’re modifying a network interface in a dual-stack or IPv6-only subnet, you have the option to assign a primary IPv6 IP address. A primary IPv6 address is an IPv6 GUA address associated with an ENI that you have enabled to use a primary IPv6 address. Use this option if the instance that this ENI will be attached to relies on its IPv6 address not changing. Amazon Web Services will automatically assign an IPv6 address associated with the ENI attached to your instance to be the primary IPv6 address. Once you enable an IPv6 GUA address to be a primary IPv6, you cannot disable it. When you enable an IPv6 GUA address to be a primary IPv6, the first IPv6 GUA will be made the primary IPv6 address until the instance is terminated or the network interface is detached. If you have multiple IPv6 addresses associated with an ENI attached to your instance and you enable a primary IPv6 address, the first IPv6 GUA address associated with the ENI becomes the primary IPv6 address. |
| `ConnectionTrackingSpecification` | [ConnectionTrackingSpecificationRequest](shapes-2.md#connectiontrackingspecificationrequest) | no |  | A connection tracking specification. |
| `AssociatePublicIpAddress` | boolean | no |  | Indicates whether to assign a public IPv4 address to a network interface. This option can be enabled for any network interface but will only apply to the primary network interface (eth0). |
| `AssociatedSubnetIds` | list<string> | no |  | A list of subnet IDs to associate with the network interface. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkInterfaceId` | string | yes |  | The ID of the network interface. |
| `Description` | [AttributeValue](shapes-1.md#attributevalue) | no |  | A description for the network interface. |
| `SourceDestCheck` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Enable or disable source/destination checks, which ensure that the instance is either the source or the destination of any traffic that it receives. If the value is `true`, source/destination checks are enabled; otherwise, they are disabled. The default value is `true`. You must disable source/destination checks if the instance runs services such as network address translation, routing, or firewalls. |
| `Groups` | list<string> | no |  | Changes the security groups for the network interface. The new set of groups you specify replaces the current set. You must specify at least one group, even if it's just the default security group in the VPC. You must specify the ID of the security group, not the name. |
| `Attachment` | [NetworkInterfaceAttachmentChanges](shapes-7.md#networkinterfaceattachmentchanges) | no |  | Information about the interface attachment. If modifying the `delete on termination` attribute, you must specify the ID of the interface attachment. |

Response: none

Example from the model (`smithy.api#examples` of `ModifyNetworkInterfaceAttribute`, lines 114441-114451 of the model file, verbatim): To modify the attachment attribute of a network interface

```json
          {
            "title": "To modify the attachment attribute of a network interface",
            "documentation": "This example modifies the attachment attribute of the specified network interface.",
            "input": {
              "NetworkInterfaceId": "eni-686ea200",
              "Attachment": {
                "AttachmentId": "eni-attach-43348162",
                "DeleteOnTermination": false
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ModifyNetworkInterfaceAttribute`, lines 114452-114461 of the model file, verbatim): To modify the description attribute of a network interface

```json
          {
            "title": "To modify the description attribute of a network interface",
            "documentation": "This example modifies the description attribute of the specified network interface.",
            "input": {
              "NetworkInterfaceId": "eni-686ea200",
              "Description": {
                "Value": "My description"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ModifyNetworkInterfaceAttribute`, lines 114462-114472 of the model file, verbatim): To modify the groupSet attribute of a network interface

```json
          {
            "title": "To modify the groupSet attribute of a network interface",
            "documentation": "This example command modifies the groupSet attribute of the specified network interface.",
            "input": {
              "NetworkInterfaceId": "eni-686ea200",
              "Groups": [
                "sg-903004f8",
                "sg-1a2b3c4d"
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ModifyNetworkInterfaceAttribute`, lines 114473-114482 of the model file, verbatim): To modify the sourceDestCheck attribute of a network interface

```json
          {
            "title": "To modify the sourceDestCheck attribute of a network interface",
            "documentation": "This example command modifies the sourceDestCheck attribute of the specified network interface.",
            "input": {
              "NetworkInterfaceId": "eni-686ea200",
              "SourceDestCheck": {
                "Value": false
              }
            }
          }
```

### `ModifyNetworkingFlexCostAllocationPolicy`

- Modifies a flex cost allocation policy. Changing a policy document or `ShowBackEnabled` creates a new version of the policy. Changing only the description doesn't create a new version.<br>A policy can have up to 100 versions. Versions are never removed, so after a policy reaches 100 versions, you can't change its policy document or `ShowBackEnabled`. Policies that are managed by a declarative policy aren't subject to this limit.
- HTTP: `POST /` with `Action=ModifyNetworkingFlexCostAllocationPolicy`
- CLI: `aws ec2 modify-networking-flex-cost-allocation-policy`
- boto3: `modify_networking_flex_cost_allocation_policy` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ModifyNetworkingFlexCostAllocationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FcaPolicyId` | string | yes | length 22..22; pattern `^fcap-[a-f0-9]{17}$` | The ID of the flex cost allocation policy to modify. This parameter is required. |
| `NatFcaPolicyDocument` | [NatFlexCostAllocationPolicyDocument](shapes-7.md#natflexcostallocationpolicydocument) | no |  | The updated policy document that defines cost allocation for NAT gateways. |
| `InstanceFcaPolicyDocument` | [InstanceFlexCostAllocationPolicyDocument](shapes-4.md#instanceflexcostallocationpolicydocument) | no |  | The updated policy document that defines cost allocation for EC2 instances. |
| `PcxFcaPolicyDocument` | [PcxFlexCostAllocationPolicyDocument](shapes-8.md#pcxflexcostallocationpolicydocument) | no |  | The updated policy document that defines cost allocation for Amazon VPC peering connections. |
| `ShowBackEnabled` | boolean | no |  | Specifies whether showback reporting is enabled for the policy. If you omit this parameter, the current setting is unchanged. |
| `Description` | string | no |  | A description for the policy. The description can be up to 1024 characters long. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyNetworkingFlexCostAllocationPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FcaPolicyId` | string | length 22..22; pattern `^fcap-[a-f0-9]{17}$` | The ID of the flex cost allocation policy. |
| `UpdatedAt` | timestamp |  | The date and time when the policy was updated. |
| `Version` | integer | range 1..2147483647 | The version number of the policy that this modification created. |
| `VersionExpectedEffectiveAt` | timestamp |  | The date and time when the new version of the policy is expected to apply to network traffic. |

### `ModifyPrivateDnsNameOptions`

- Modifies the options for instance hostnames for the specified instance.
- HTTP: `POST /` with `Action=ModifyPrivateDnsNameOptions`
- CLI: `aws ec2 modify-private-dns-name-options`
- boto3: `modify_private_dns_name_options` (client `ec2`)
- IAM actions: `ec2:ModifyPrivateDnsNameOptions`

Request (`ModifyPrivateDnsNameOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceId` | string | yes |  | The ID of the instance. |
| `PrivateDnsHostnameType` | [HostnameType](shapes-4.md#hostnametype) | no |  | The type of hostname for EC2 instances. For IPv4 only subnets, an instance DNS name must be based on the instance IPv4 address. For IPv6 only subnets, an instance DNS name must be based on the instance ID. For dual-stack subnets, you can specify whether DNS names use the instance IPv4 address or the instance ID. |
| `EnableResourceNameDnsARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS A records. |
| `EnableResourceNameDnsAAAARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records. |

Response (`ModifyPrivateDnsNameOptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ModifyPublicIpDnsNameOptions`

- Modify public hostname options for a network interface. For more information, see [EC2 instance hostnames, DNS names, and domains](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-naming.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyPublicIpDnsNameOptions`
- CLI: `aws ec2 modify-public-ip-dns-name-options`
- boto3: `modify_public_ip_dns_name_options` (client `ec2`)
- IAM actions: `ec2:ModifyPublicIpDnsNameOptions`

Request (`ModifyPublicIpDnsNameOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInterfaceId` | string | yes |  | A network interface ID. |
| `HostnameType` | [PublicIpDnsOption](shapes-8.md#publicipdnsoption) | yes |  | The public hostname type. For more information, see [EC2 instance hostnames, DNS names, and domains](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-naming.html) in the Amazon EC2 User Guide.<br>- `public-dual-stack-dns-name`: A dual-stack public hostname for a network interface. Requests from within the VPC resolve to both the private IPv4 address and the IPv6 Global Unicast Address of the network interface. Requests from the internet resolve to both the public IPv4 and the IPv6 GUA address of the network interface.<br>- `public-ipv4-dns-name`: An IPv4-enabled public hostname for a network interface. Requests from within the VPC resolve to the private primary IPv4 address of the network interface. Requests from the internet resolve to the public IPv4 address of the network interface.<br>- `public-ipv6-dns-name`: An IPv6-enabled public hostname for a network interface. Requests from within the VPC or from the internet resolve to the IPv6 GUA of the network interface. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyPublicIpDnsNameOptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | boolean |  | Whether or not the request was successful. |

### `ModifyReservedInstances`

- Modifies the configuration of your Reserved Instances, such as the Availability Zone, instance count, or instance type. The Reserved Instances to be modified must be identical, except for Availability Zone, network platform, and instance type.<br>For more information, see [Modify Reserved Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-modifying.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyReservedInstances`
- CLI: `aws ec2 modify-reserved-instances`
- boto3: `modify_reserved_instances` (client `ec2`)
- IAM actions: `ec2:ModifyReservedInstances`

Request (`ModifyReservedInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedInstancesIds` | list<string> | yes |  | The IDs of the Reserved Instances to modify. |
| `ClientToken` | string | no |  | A unique, case-sensitive token you provide to ensure idempotency of your modification request. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `TargetConfigurations` | list<[ReservedInstancesConfiguration](shapes-15.md#reservedinstancesconfiguration)> | yes |  | The configuration settings for the Reserved Instances to modify. |

Response (`ModifyReservedInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservedInstancesModificationId` | string |  | The ID for the modification. |

### `ModifyRouteServer`

- Modifies the configuration of an existing route server.<br>Amazon VPC Route Server simplifies routing for traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases the manageability of VPC routing and interoperability with third-party workloads.<br>Route server supports the follow route table types:<br>- VPC route tables not associated with subnets<br>- Subnet route tables<br>- Internet gateway route tables<br>Route server does not support route tables associated with virtual private gateways. To propagate routes into a transit gateway route table, use [Transit Gateway Connect](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-connect.html).<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=ModifyRouteServer`
- CLI: `aws ec2 modify-route-server`
- boto3: `modify_route_server` (client `ec2`)
- IAM actions: `ec2:ModifyRouteServer`

Request (`ModifyRouteServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | yes |  | The ID of the route server to modify. |
| `PersistRoutes` | [RouteServerPersistRoutesAction](shapes-9.md#routeserverpersistroutesaction) | no |  | Specifies whether to persist routes after all BGP sessions are terminated.<br>- enable: Routes will be persisted in FIB and RIB after all BGP sessions are terminated.<br>- disable: Routes will not be persisted in FIB and RIB after all BGP sessions are terminated.<br>- reset: If a route server has persisted routes due to all BGP sessions having ended, reset will withdraw all routes and reset route server to an empty FIB and RIB. |
| `PersistRoutesDuration` | long | no |  | The number of minutes a route server will wait after BGP is re-established to unpersist the routes in the FIB and RIB. Value must be in the range of 1-5. Required if PersistRoutes is `enabled`.<br>If you set the duration to 1 minute, then when your network appliance re-establishes BGP with route server, it has 1 minute to relearn it's adjacent network and advertise those routes to route server before route server resumes normal functionality. In most cases, 1 minute is probably sufficient. If, however, you have concerns that your BGP network may not be capable of fully re-establishing and re-learning everything in 1 minute, you can increase the duration up to 5 minutes. |
| `SnsNotificationsEnabled` | boolean | no |  | Specifies whether to enable SNS notifications for route server events. Enabling SNS notifications persists BGP status changes to an SNS topic provisioned by Amazon Web Services. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyRouteServerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServer` | [RouteServer](shapes-11.md#routeserver) |  | Information about the modified route server. |

### `ModifySecurityGroupRules`

- Modifies the rules of a security group.
- HTTP: `POST /` with `Action=ModifySecurityGroupRules`
- CLI: `aws ec2 modify-security-group-rules`
- boto3: `modify_security_group_rules` (client `ec2`)
- IAM actions: `ec2:ModifySecurityGroupRules`

Request (`ModifySecurityGroupRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | yes |  | The ID of the security group. |
| `SecurityGroupRules` | list<[SecurityGroupRuleUpdate](shapes-10.md#securitygroupruleupdate)> | yes |  | Information about the security group properties to update. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifySecurityGroupRulesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, returns an error. |

### `ModifySnapshotAttribute`

- Adds or removes permission settings for the specified snapshot. You may add or remove specified Amazon Web Services account IDs from a snapshot's list of create volume permissions, but you cannot do both in a single operation. If you need to both add and remove account IDs for a snapshot, you must use multiple operations. You can make up to 500 modifications to a snapshot in a single operation.<br>Encrypted snapshots and snapshots with Amazon Web Services Marketplace product codes cannot be made public. Snapshots encrypted with your default KMS key cannot be shared with other accounts.<br>For more information about modifying snapshot permissions, see [Share a snapshot](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-modifying-snapshot-permissions.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=ModifySnapshotAttribute`
- CLI: `aws ec2 modify-snapshot-attribute`
- boto3: `modify_snapshot_attribute` (client `ec2`)
- IAM actions: `ec2:ModifySnapshotAttribute`

Request (`ModifySnapshotAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [SnapshotAttributeName](shapes-10.md#snapshotattributename) | no |  | The snapshot attribute to modify. Only volume creation permissions can be modified. |
| `CreateVolumePermission` | [CreateVolumePermissionModifications](shapes-8.md#createvolumepermissionmodifications) | no |  | A JSON representation of the snapshot attribute modification. |
| `GroupNames` | list<string> | no |  | The group to modify for the snapshot. |
| `OperationType` | [OperationType](shapes-8.md#operationtype) | no |  | The type of operation to perform to the attribute. |
| `SnapshotId` | string | yes |  | The ID of the snapshot. |
| `UserIds` | list<string> | no |  | The account ID to modify for the snapshot. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `ModifySnapshotAttribute`, lines 115014-115026 of the model file, verbatim): To make a snapshot public

```json
          {
            "title": "To make a snapshot public",
            "documentation": "This example makes the snapshot ``snap-1234567890abcdef0`` public.",
            "input": {
              "SnapshotId": "snap-1234567890abcdef0",
              "Attribute": "createVolumePermission",
              "OperationType": "add",
              "GroupNames": [
                "all"
              ]
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `ModifySnapshotAttribute`, lines 115027-115039 of the model file, verbatim): To modify a snapshot attribute

```json
          {
            "title": "To modify a snapshot attribute",
            "documentation": "This example modifies snapshot ``snap-1234567890abcdef0`` to remove the create volume permission for a user with the account ID ``123456789012``. If the command succeeds, no output is returned.",
            "input": {
              "SnapshotId": "snap-1234567890abcdef0",
              "Attribute": "createVolumePermission",
              "OperationType": "remove",
              "UserIds": [
                "123456789012"
              ]
            },
            "output": {}
          }
```

### `ModifySnapshotTier`

- Archives an Amazon EBS snapshot. When you archive a snapshot, it is converted to a full snapshot that includes all of the blocks of data that were written to the volume at the time the snapshot was created, and moved from the standard tier to the archive tier. For more information, see [Archive Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-archive.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=ModifySnapshotTier`
- CLI: `aws ec2 modify-snapshot-tier`
- boto3: `modify_snapshot_tier` (client `ec2`)
- IAM actions: `ec2:ModifySnapshotTier`

Request (`ModifySnapshotTierRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | yes |  | The ID of the snapshot. |
| `StorageTier` | [TargetStorageTier](shapes-12.md#targetstoragetier) | no |  | The name of the storage tier. You must specify `archive`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifySnapshotTierResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotId` | string |  | The ID of the snapshot. |
| `TieringStartTime` | timestamp |  | The date and time when the archive process was started. |

### `ModifySpotFleetRequest`

- Modifies the specified Spot Fleet request.<br>You can only modify a Spot Fleet request of type `maintain`.<br>While the Spot Fleet request is being modified, it is in the `modifying` state.<br>To scale up your Spot Fleet, increase its target capacity. The Spot Fleet launches the additional Spot Instances according to the allocation strategy for the Spot Fleet request. If the allocation strategy is `lowestPrice`, the Spot Fleet launches instances using the Spot Instance pool with the lowest price. If the allocation strategy is `diversified`, the Spot Fleet distributes the instances across the Spot Instance pools. If the allocation strategy is `capacityOptimized`, Spot Fleet launches instances from Spot Instance pools with optimal capacity for the number of instances that are launching.<br>To scale down your Spot Fleet, decrease its target capacity. First, the Spot Fleet cancels any open requests that exceed the new target capacity. You can request that the Spot Fleet terminate Spot Instances until the size of the fleet no longer exceeds the new target capacity. If the allocation strategy is `lowestPrice`, the Spot Fleet terminates the instances with the highest price per unit. If the allocation strategy is `capacityOptimized`, the Spot Fleet terminates the instances in the Spot Instance pools that have the least available Spot Instance capacity. If the allocation strategy is `diversified`, the Spot Fleet terminates instances across the Spot Instance pools. Alternatively, you can request that the Spot Fleet keep the fleet at its current size, but not replace any Spot Instances that are interrupted or that you terminate manually.<br>If you are finished with your Spot Fleet for now, but will use it again later, you can set the target capacity to 0.
- HTTP: `POST /` with `Action=ModifySpotFleetRequest`
- CLI: `aws ec2 modify-spot-fleet-request`
- boto3: `modify_spot_fleet_request` (client `ec2`)
- IAM actions: `ec2:ModifySpotFleetRequest`

Request (`ModifySpotFleetRequestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateConfigs` | list<[LaunchTemplateConfig](shapes-13.md#launchtemplateconfig)> | no |  | The launch template and overrides. You can only use this parameter if you specified a launch template (`LaunchTemplateConfigs`) in your Spot Fleet request. If you specified `LaunchSpecifications` in your Spot Fleet request, then omit this parameter. |
| `OnDemandTargetCapacity` | integer | no |  | The number of On-Demand Instances in the fleet. |
| `Context` | string | no |  | Reserved. |
| `SpotFleetRequestId` | string | yes |  | The ID of the Spot Fleet request. |
| `TargetCapacity` | integer | no |  | The size of the fleet. |
| `ExcessCapacityTerminationPolicy` | [ExcessCapacityTerminationPolicy](shapes-3.md#excesscapacityterminationpolicy) | no |  | Indicates whether running instances should be terminated if the target capacity of the Spot Fleet request is decreased below the current size of the Spot Fleet.<br>Supported only for fleets of type `maintain`. |

Response (`ModifySpotFleetRequestResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | If the request succeeds, the response returns `true`. If the request fails, no response is returned, and instead an error message is returned. |

Example from the model (`smithy.api#examples` of `ModifySpotFleetRequest`, lines 115174-115184 of the model file, verbatim): To increase the target capacity of a Spot fleet request

```json
          {
            "title": "To increase the target capacity of a Spot fleet request",
            "documentation": "This example increases the target capacity of the specified Spot fleet request.",
            "input": {
              "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE",
              "TargetCapacity": 20
            },
            "output": {
              "Return": true
            }
          }
```

### `ModifySubnetAttribute`

- Modifies a subnet attribute. You can only modify one attribute at a time.<br>Use this action to modify subnets on Amazon Web Services Outposts.<br>- To modify a subnet on an Outpost rack, set both `MapCustomerOwnedIpOnLaunch` and `CustomerOwnedIpv4Pool`. These two parameters act as a single attribute.<br>- To modify a subnet on an Outpost server, set either `EnableLniAtDeviceIndex` or `DisableLniAtDeviceIndex`.<br>For more information about Amazon Web Services Outposts, see the following:<br>- [Outpost servers](https://docs.aws.amazon.com/outposts/latest/userguide/how-servers-work.html)<br>- [Outpost racks](https://docs.aws.amazon.com/outposts/latest/userguide/how-racks-work.html)
- HTTP: `POST /` with `Action=ModifySubnetAttribute`
- CLI: `aws ec2 modify-subnet-attribute`
- boto3: `modify_subnet_attribute` (client `ec2`)
- IAM actions: `ec2:ModifySubnetAttribute`

Request (`ModifySubnetAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssignIpv6AddressOnCreation` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Specify `true` to indicate that network interfaces created in the specified subnet should be assigned an IPv6 address. This includes a network interface that's created when launching an instance into the subnet (the instance therefore receives an IPv6 address).<br>If you enable the IPv6 addressing feature for your subnet, your network interface or instance only receives an IPv6 address if it's created using version `2016-11-15` or later of the Amazon EC2 API. |
| `MapPublicIpOnLaunch` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Specify `true` to indicate that network interfaces attached to instances created in the specified subnet should be assigned a public IPv4 address.<br>Amazon Web Services charges for all public IPv4 addresses, including public IPv4 addresses associated with running instances and Elastic IP addresses. For more information, see the Public IPv4 Address tab on the [Amazon VPC pricing page](http://aws.amazon.com/vpc/pricing/). |
| `SubnetId` | string | yes |  | The ID of the subnet. |
| `MapCustomerOwnedIpOnLaunch` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Specify `true` to indicate that network interfaces attached to instances created in the specified subnet should be assigned a customer-owned IPv4 address.<br>When this value is `true`, you must specify the customer-owned IP pool using `CustomerOwnedIpv4Pool`. |
| `CustomerOwnedIpv4Pool` | string | no |  | The customer-owned IPv4 address pool associated with the subnet.<br>You must set this value when you specify `true` for `MapCustomerOwnedIpOnLaunch`. |
| `EnableDns64` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Indicates whether DNS queries made to the Amazon-provided DNS Resolver in this subnet should return synthetic IPv6 addresses for IPv4-only destinations.<br>You must first configure a NAT gateway in a public subnet (separate from the subnet containing the IPv6-only workloads). For example, the subnet containing the NAT gateway should have a `0.0.0.0/0` route pointing to the internet gateway. For more information, see [Configure DNS64 and NAT64](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-nat64-dns64.html#nat-gateway-nat64-dns64-walkthrough) in the Amazon VPC User Guide. |
| `PrivateDnsHostnameTypeOnLaunch` | [HostnameType](shapes-4.md#hostnametype) | no |  | The type of hostname to assign to instances in the subnet at launch. For IPv4-only and dual-stack (IPv4 and IPv6) subnets, an instance DNS name can be based on the instance IPv4 address (ip-name) or the instance ID (resource-name). For IPv6 only subnets, an instance DNS name must be based on the instance ID (resource-name). |
| `EnableResourceNameDnsARecordOnLaunch` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS A records. |
| `EnableResourceNameDnsAAAARecordOnLaunch` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records. |
| `EnableLniAtDeviceIndex` | integer | no |  | Indicates the device position for local network interfaces in this subnet. For example, `1` indicates local network interfaces in this subnet are the secondary network interface (eth1). A local network interface cannot be the primary network interface (eth0). |
| `DisableLniAtDeviceIndex` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Specify `true` to indicate that local network interfaces at the current position should be disabled. |

Response: none

Example from the model (`smithy.api#examples` of `ModifySubnetAttribute`, lines 115270-115279 of the model file, verbatim): To change a subnet's public IP addressing behavior

```json
          {
            "title": "To change a subnet's public IP addressing behavior",
            "documentation": "This example modifies the specified subnet so that all instances launched into this subnet are assigned a public IP address.",
            "input": {
              "SubnetId": "subnet-1a2b3c4d",
              "MapPublicIpOnLaunch": {
                "Value": true
              }
            }
          }
```

### `ModifyTrafficMirrorFilterNetworkServices`

- Allows or restricts mirroring network services.<br>By default, Amazon DNS network services are not eligible for Traffic Mirror. Use `AddNetworkServices` to add network services to a Traffic Mirror filter. When a network service is added to the Traffic Mirror filter, all traffic related to that network service will be mirrored. When you no longer want to mirror network services, use `RemoveNetworkServices` to remove the network services from the Traffic Mirror filter.
- HTTP: `POST /` with `Action=ModifyTrafficMirrorFilterNetworkServices`
- CLI: `aws ec2 modify-traffic-mirror-filter-network-services`
- boto3: `modify_traffic_mirror_filter_network_services` (client `ec2`)
- IAM actions: `ec2:ModifyTrafficMirrorFilterNetworkServices`

Request (`ModifyTrafficMirrorFilterNetworkServicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorFilterId` | string | yes |  | The ID of the Traffic Mirror filter. |
| `AddNetworkServices` | list<[TrafficMirrorNetworkService](shapes-12.md#trafficmirrornetworkservice)> | no |  | The network service, for example Amazon DNS, that you want to mirror. |
| `RemoveNetworkServices` | list<[TrafficMirrorNetworkService](shapes-12.md#trafficmirrornetworkservice)> | no |  | The network service, for example Amazon DNS, that you no longer want to mirror. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyTrafficMirrorFilterNetworkServicesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorFilter` | [TrafficMirrorFilter](shapes-12.md#trafficmirrorfilter) |  | The Traffic Mirror filter that the network service is associated with. |

### `ModifyTrafficMirrorFilterRule`

- Modifies the specified Traffic Mirror rule.<br>`DestinationCidrBlock` and `SourceCidrBlock` must both be an IPv4 range or an IPv6 range.
- HTTP: `POST /` with `Action=ModifyTrafficMirrorFilterRule`
- CLI: `aws ec2 modify-traffic-mirror-filter-rule`
- boto3: `modify_traffic_mirror_filter_rule` (client `ec2`)
- IAM actions: `ec2:ModifyTrafficMirrorFilterRule`

Request (`ModifyTrafficMirrorFilterRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorFilterRuleId` | string | yes |  | The ID of the Traffic Mirror rule. |
| `TrafficDirection` | [TrafficDirection](shapes-12.md#trafficdirection) | no |  | The type of traffic to assign to the rule. |
| `RuleNumber` | integer | no |  | The number of the Traffic Mirror rule. This number must be unique for each Traffic Mirror rule in a given direction. The rules are processed in ascending order by rule number. |
| `RuleAction` | [TrafficMirrorRuleAction](shapes-12.md#trafficmirrorruleaction) | no |  | The action to assign to the rule. |
| `DestinationPortRange` | [TrafficMirrorPortRangeRequest](shapes-12.md#trafficmirrorportrangerequest) | no |  | The destination ports that are associated with the Traffic Mirror rule. |
| `SourcePortRange` | [TrafficMirrorPortRangeRequest](shapes-12.md#trafficmirrorportrangerequest) | no |  | The port range to assign to the Traffic Mirror rule. |
| `Protocol` | integer | no |  | The protocol, for example TCP, to assign to the Traffic Mirror rule. |
| `DestinationCidrBlock` | string | no |  | The destination CIDR block to assign to the Traffic Mirror rule. |
| `SourceCidrBlock` | string | no |  | The source CIDR block to assign to the Traffic Mirror rule. |
| `Description` | string | no |  | The description to assign to the Traffic Mirror rule. |
| `RemoveFields` | list<[TrafficMirrorFilterRuleField](shapes-12.md#trafficmirrorfilterrulefield)> | no |  | The properties that you want to remove from the Traffic Mirror filter rule.<br>When you remove a property from a Traffic Mirror filter rule, the property is set to the default. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyTrafficMirrorFilterRuleResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorFilterRule` | [TrafficMirrorFilterRule](shapes-12.md#trafficmirrorfilterrule) |  | Note:<br>Tags are not returned for ModifyTrafficMirrorFilterRule.<br>A Traffic Mirror rule. |

### `ModifyTrafficMirrorSession`

- Modifies a Traffic Mirror session.
- HTTP: `POST /` with `Action=ModifyTrafficMirrorSession`
- CLI: `aws ec2 modify-traffic-mirror-session`
- boto3: `modify_traffic_mirror_session` (client `ec2`)
- IAM actions: `ec2:ModifyTrafficMirrorSession`

Request (`ModifyTrafficMirrorSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorSessionId` | string | yes |  | The ID of the Traffic Mirror session. |
| `TrafficMirrorTargetId` | string | no |  | The Traffic Mirror target. The target must be in the same VPC as the source, or have a VPC peering connection with the source. |
| `TrafficMirrorFilterId` | string | no |  | The ID of the Traffic Mirror filter. |
| `PacketLength` | integer | no |  | The number of bytes in each packet to mirror. These are bytes after the VXLAN header. To mirror a subset, set this to the length (in bytes) to mirror. For example, if you set this value to 100, then the first 100 bytes that meet the filter criteria are copied to the target. Do not specify this parameter when you want to mirror the entire packet.<br>For sessions with Network Load Balancer (NLB) traffic mirror targets, the default `PacketLength` will be set to 8500. Valid values are 1-8500. Setting a `PacketLength` greater than 8500 will result in an error response. |
| `SessionNumber` | integer | no |  | The session number determines the order in which sessions are evaluated when an interface is used by multiple sessions. The first session with a matching filter is the one that mirrors the packets.<br>Valid values are 1-32766. |
| `VirtualNetworkId` | integer | no |  | The virtual network ID of the Traffic Mirror session. |
| `Description` | string | no |  | The description to assign to the Traffic Mirror session. |
| `RemoveFields` | list<[TrafficMirrorSessionField](shapes-12.md#trafficmirrorsessionfield)> | no |  | The properties that you want to remove from the Traffic Mirror session.<br>When you remove a property from a Traffic Mirror session, the property is set to the default. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyTrafficMirrorSessionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorSession` | [TrafficMirrorSession](shapes-12.md#trafficmirrorsession) |  | Information about the Traffic Mirror session. |

### `ModifyTransitGateway`

- Modifies the specified transit gateway. When you modify a transit gateway, the modified options are applied to new transit gateway attachments only. Your existing transit gateway attachments are not modified.
- HTTP: `POST /` with `Action=ModifyTransitGateway`
- CLI: `aws ec2 modify-transit-gateway`
- boto3: `modify_transit_gateway` (client `ec2`)
- IAM actions: `ec2:ModifyTransitGateway`

Request (`ModifyTransitGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | yes |  | The ID of the transit gateway. |
| `Description` | string | no |  | The description for the transit gateway. |
| `Options` | [ModifyTransitGatewayOptions](shapes-15.md#modifytransitgatewayoptions) | no |  | The options to modify. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyTransitGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGateway` | [TransitGateway](shapes-15.md#transitgateway) |  | Information about the transit gateway. |

### `ModifyTransitGatewayAttachmentNatConfiguration`

- Modifies the NAT configuration for the specified transit gateway attachment. Use this operation to do the following:<br>- Enable or disable NAT gateway support for the attachment.<br>- Specify whether the transit gateway installs routes for the NAT CIDRs.<br>- Replace the NAT gateway rules for the attachment.<br>Only the owner of the transit gateway can modify the NAT configuration.<br>With NAT gateway support enabled, the transit gateway translates addresses in each rule's `MatchSourceCidr` range to the corresponding addresses in its `NatCidr` range.<br>The transit gateway applies changes asynchronously. To check the result, use `GetTransitGatewayAttachmentNatConfiguration`.
- HTTP: `POST /` with `Action=ModifyTransitGatewayAttachmentNatConfiguration`
- CLI: `aws ec2 modify-transit-gateway-attachment-nat-configuration`
- boto3: `modify_transit_gateway_attachment_nat_configuration` (client `ec2`)
- IAM actions: `ec2:ModifyTransitGatewayAttachmentNatConfiguration`

Request (`ModifyTransitGatewayAttachmentNatConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the transit gateway attachment. |
| `NatGatewaySupport` | [TransitGatewayAttachmentNatGatewaySupportValue](shapes-12.md#transitgatewayattachmentnatgatewaysupportvalue) | no |  | Specifies whether to enable or disable NAT gateway support for the attachment. To enable NAT gateway support, the attachment must have at least one NAT gateway rule. You can't modify the NAT configuration while NAT gateway support is `enabling` or `disabling`. If you omit this parameter, the current value doesn't change. |
| `NatSystemRouteSupport` | [TransitGatewayAttachmentNatSystemRouteSupportValue](shapes-12.md#transitgatewayattachmentnatsystemroutesupportvalue) | no |  | Specifies whether the transit gateway installs routes for the NAT CIDRs in the route tables to which the attachment propagates. For VPC attachments, the transit gateway always installs these routes. You can enable or disable this option only for Amazon Web Services Direct Connect gateway attachments and Site-to-Site VPN attachments that use dynamic routing. For these attachments, the default is `enable`. If you omit this parameter, the current value doesn't change. |
| `NatGatewayRules` | list<[TransitGatewayNatRuleRequest](shapes-12.md#transitgatewaynatrulerequest)> | no | length 0..50 | The NAT gateway rules for the attachment. The rules that you specify replace all existing NAT gateway rules for the attachment. You can specify up to 50 rules for an attachment. If you omit this parameter, the existing rules don't change. To remove all rules, use `ResetNatGatewayRules`. |
| `ResetNatGatewayRules` | boolean | no |  | Specifies whether to remove all NAT gateway rules from the attachment. If you omit this parameter, the transit gateway doesn't remove any rules. You can't specify this parameter together with `NatGatewayRules`. Because you can't enable NAT gateway support without rules, also set `NatGatewaySupport` to `disable` in the same request if NAT gateway support is currently enabled. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyTransitGatewayAttachmentNatConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayAttachmentId` | string |  | The ID of the transit gateway attachment. |
| `NatGatewaySupport` | [TransitGatewayAttachmentNatGatewaySupportState](shapes-12.md#transitgatewayattachmentnatgatewaysupportstate) |  | The state of NAT gateway support for the attachment. |
| `NatSystemRouteSupport` | [TransitGatewayAttachmentNatSystemRouteSupportValue](shapes-12.md#transitgatewayattachmentnatsystemroutesupportvalue) |  | Specifies whether the transit gateway installs routes for the NAT CIDRs in the route tables to which the attachment propagates. |
| `NatGatewayRules` | list<[TransitGatewayNatRule](shapes-12.md#transitgatewaynatrule)> | length 0..50 | The NAT gateway rules for the attachment. |

### `ModifyTransitGatewayMeteringPolicy`

- Modifies a transit gateway metering policy.
- HTTP: `POST /` with `Action=ModifyTransitGatewayMeteringPolicy`
- CLI: `aws ec2 modify-transit-gateway-metering-policy`
- boto3: `modify_transit_gateway_metering_policy` (client `ec2`)
- IAM actions: `ec2:ModifyTransitGatewayMeteringPolicy`

Request (`ModifyTransitGatewayMeteringPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMeteringPolicyId` | string | yes |  | The ID of the transit gateway metering policy to modify. |
| `AddMiddleboxAttachmentIds` | list<string> | no |  | The IDs of middlebox attachments to add to the metering policy. |
| `RemoveMiddleboxAttachmentIds` | list<string> | no |  | The IDs of middlebox attachments to remove from the metering policy. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyTransitGatewayMeteringPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayMeteringPolicy` | [TransitGatewayMeteringPolicy](shapes-12.md#transitgatewaymeteringpolicy) |  | Information about the modified transit gateway metering policy. |

### `ModifyTransitGatewayNetworkFunctionAttachment`

- Adds Availability Zones to or removes Availability Zones from the specified network function attachment. The attachment must be in the `available` state. You must specify at least one Availability Zone to add or remove, and the attachment must keep at least one Availability Zone.<br>Adding an Availability Zone provisions a new Gateway Load Balancer endpoint in that Availability Zone. If the endpoint service doesn't automatically accept connection requests, the endpoint service owner must accept the endpoint connection for each Availability Zone that you add.
- HTTP: `POST /` with `Action=ModifyTransitGatewayNetworkFunctionAttachment`
- CLI: `aws ec2 modify-transit-gateway-network-function-attachment`
- boto3: `modify_transit_gateway_network_function_attachment` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ModifyTransitGatewayNetworkFunctionAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the network function attachment. |
| `AddAvailabilityZones` | list<string> | no |  | The names of the Availability Zones to add to the attachment. You can't add and remove the same Availability Zone in a single request. |
| `AddAvailabilityZoneIds` | list<string> | no |  | The IDs of the Availability Zones to add to the attachment. You can't add and remove the same Availability Zone in a single request. |
| `RemoveAvailabilityZones` | list<string> | no |  | The names of the Availability Zones to remove from the attachment. Each Availability Zone must be currently in the attachment. |
| `RemoveAvailabilityZoneIds` | list<string> | no |  | The IDs of the Availability Zones to remove from the attachment. Each Availability Zone must be currently in the attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyTransitGatewayNetworkFunctionAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayNetworkFunctionAttachment` | [TransitGatewayNetworkFunctionAttachment](shapes-12.md#transitgatewaynetworkfunctionattachment) |  | Information about the network function attachment. |

### `ModifyTransitGatewayPeeringAttachment`

- Modifies the options for a transit gateway peering attachment. The peering attachment must be in the `available` state.<br>You can allow multipath resilience for your side of an inter-Region transit gateway peering attachment between supported Regions. Multipath resilience isn't supported for transit gateway peering attachments in the same Region. It takes effect only when both the requester and the accepter allow it. To modify the requester side, send the request in the Region of the requester transit gateway. To modify the accepter side, send the request in the Region of the accepter transit gateway. To check whether multipath resilience is in effect, use DescribeTransitGatewayPeeringAttachments and check `multipathResilienceStatus`.
- HTTP: `POST /` with `Action=ModifyTransitGatewayPeeringAttachment`
- CLI: `aws ec2 modify-transit-gateway-peering-attachment`
- boto3: `modify_transit_gateway_peering_attachment` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ModifyTransitGatewayPeeringAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the transit gateway peering attachment. |
| `Options` | [ModifyTransitGatewayPeeringAttachmentRequestOptions](shapes-12.md#modifytransitgatewaypeeringattachmentrequestoptions) | no |  | The options to modify for the transit gateway peering attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyTransitGatewayPeeringAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPeeringAttachment` | [TransitGatewayPeeringAttachment](shapes-12.md#transitgatewaypeeringattachment) |  | Information about the transit gateway peering attachment. |

### `ModifyTransitGatewayPolicyTableEntry`

- Modifies the specified transit gateway policy table entry.
- HTTP: `POST /` with `Action=ModifyTransitGatewayPolicyTableEntry`
- CLI: `aws ec2 modify-transit-gateway-policy-table-entry`
- boto3: `modify_transit_gateway_policy_table_entry` (client `ec2`)
- IAM actions: `ec2:ModifyTransitGatewayPolicyTableEntry`

Request (`ModifyTransitGatewayPolicyTableEntryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPolicyTableId` | string | yes |  | The ID of the transit gateway policy table. |
| `PolicyRuleNumber` | string | yes |  | The rule number of the policy table entry to modify. |
| `PolicyRule` | [TransitGatewayRequestPolicyRule](shapes-13.md#transitgatewayrequestpolicyrule) | no |  | The updated matching criteria for the policy table entry. Unspecified fields retain their current values. |
| `TargetRouteTableId` | string | no |  | The ID of the transit gateway route table to use for traffic matching this rule. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyTransitGatewayPolicyTableEntryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPolicyTableEntry` | [TransitGatewayPolicyTableEntry](shapes-12.md#transitgatewaypolicytableentry) |  | Describes a transit gateway policy table entry |

### `ModifyTransitGatewayPrefixListReference`

- Modifies a reference (route) to a prefix list in a specified transit gateway route table.
- HTTP: `POST /` with `Action=ModifyTransitGatewayPrefixListReference`
- CLI: `aws ec2 modify-transit-gateway-prefix-list-reference`
- boto3: `modify_transit_gateway_prefix_list_reference` (client `ec2`)
- IAM actions: `ec2:ModifyTransitGatewayPrefixListReference`

Request (`ModifyTransitGatewayPrefixListReferenceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the transit gateway route table. |
| `PrefixListId` | string | yes |  | The ID of the prefix list. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment to which traffic is routed. |
| `Blackhole` | boolean | no |  | Indicates whether to drop traffic that matches this route. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyTransitGatewayPrefixListReferenceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPrefixListReference` | [TransitGatewayPrefixListReference](shapes-12.md#transitgatewayprefixlistreference) |  | Information about the prefix list reference. |

### `ModifyTransitGatewayVpcAttachment`

- Modifies the specified VPC attachment.
- HTTP: `POST /` with `Action=ModifyTransitGatewayVpcAttachment`
- CLI: `aws ec2 modify-transit-gateway-vpc-attachment`
- boto3: `modify_transit_gateway_vpc_attachment` (client `ec2`)
- IAM actions: `ec2:ModifyTransitGatewayVpcAttachment`

Request (`ModifyTransitGatewayVpcAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the attachment. |
| `AddSubnetIds` | list<string> | no |  | The IDs of one or more subnets to add. You can specify at most one subnet per Availability Zone. |
| `RemoveSubnetIds` | list<string> | no |  | The IDs of one or more subnets to remove. |
| `Options` | [ModifyTransitGatewayVpcAttachmentRequestOptions](shapes-10.md#modifytransitgatewayvpcattachmentrequestoptions) | no |  | The new VPC attachment options. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyTransitGatewayVpcAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayVpcAttachment` | [TransitGatewayVpcAttachment](shapes-13.md#transitgatewayvpcattachment) |  | Information about the modified attachment. |

### `ModifyVerifiedAccessEndpoint`

- Modifies the configuration of the specified Amazon Web Services Verified Access endpoint.
- HTTP: `POST /` with `Action=ModifyVerifiedAccessEndpoint`
- CLI: `aws ec2 modify-verified-access-endpoint`
- boto3: `modify_verified_access_endpoint` (client `ec2`)
- IAM actions: `ec2:ModifyVerifiedAccessEndpoint`

Request (`ModifyVerifiedAccessEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessEndpointId` | string | yes |  | The ID of the Verified Access endpoint. |
| `VerifiedAccessGroupId` | string | no |  | The ID of the Verified Access group. |
| `LoadBalancerOptions` | [ModifyVerifiedAccessEndpointLoadBalancerOptions](shapes-13.md#modifyverifiedaccessendpointloadbalanceroptions) | no |  | The load balancer details if creating the Verified Access endpoint as `load-balancer`type. |
| `NetworkInterfaceOptions` | [ModifyVerifiedAccessEndpointEniOptions](shapes-13.md#modifyverifiedaccessendpointenioptions) | no |  | The network interface options. |
| `Description` | string | no |  | A description for the Verified Access endpoint. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `RdsOptions` | [ModifyVerifiedAccessEndpointRdsOptions](shapes-7.md#modifyverifiedaccessendpointrdsoptions) | no |  | The RDS options. |
| `CidrOptions` | [ModifyVerifiedAccessEndpointCidrOptions](shapes-7.md#modifyverifiedaccessendpointcidroptions) | no |  | The CIDR options. |

Response (`ModifyVerifiedAccessEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessEndpoint` | [VerifiedAccessEndpoint](shapes-13.md#verifiedaccessendpoint) |  | Details about the Verified Access endpoint. |

### `ModifyVerifiedAccessEndpointPolicy`

- Modifies the specified Amazon Web Services Verified Access endpoint policy.
- HTTP: `POST /` with `Action=ModifyVerifiedAccessEndpointPolicy`
- CLI: `aws ec2 modify-verified-access-endpoint-policy`
- boto3: `modify_verified_access_endpoint_policy` (client `ec2`)
- IAM actions: `ec2:ModifyVerifiedAccessEndpointPolicy`

Request (`ModifyVerifiedAccessEndpointPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessEndpointId` | string | yes |  | The ID of the Verified Access endpoint. |
| `PolicyEnabled` | boolean | no |  | The status of the Verified Access policy. |
| `PolicyDocument` | string | no |  | The Verified Access policy document. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SseSpecification` | [VerifiedAccessSseSpecificationRequest](shapes-13.md#verifiedaccessssespecificationrequest) | no |  | The options for server side encryption. |

Response (`ModifyVerifiedAccessEndpointPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyEnabled` | boolean |  | The status of the Verified Access policy. |
| `PolicyDocument` | string |  | The Verified Access policy document. |
| `SseSpecification` | [VerifiedAccessSseSpecificationResponse](shapes-13.md#verifiedaccessssespecificationresponse) |  | The options in use for server side encryption. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

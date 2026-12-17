---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup-gateway/service/2021-01-01/backup-gateway-2021-01-01.json
---

# AWS Backup Gateway operations (backup-gateway)

## Signature / Usage

Operations of `backup-gateway` (sdkId `Backup Gateway`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateGatewayToServer`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: BackupOnPremises_v20210101.AssociateGatewayToServer
```

## Options / Props

### `AssociateGatewayToServer`

- Associates a backup gateway with your server. After you complete the association process, you can back up and restore your VMs through the gateway.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.AssociateGatewayToServer`
- CLI: `aws backup-gateway associate-gateway-to-server`
- boto3: `associate_gateway_to_server` (client `backup-gateway`)
- IAM actions: `backup-gateway:AssociateGatewayToServer`

Request (`AssociateGatewayToServerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayArn` | string | yes | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway. Use the `ListGateways` operation to return a list of gateways for your account and Amazon Web Services Region. |
| `ServerArn` | string | yes | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the server that hosts your virtual machines. |

Response (`AssociateGatewayToServerOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayArn` | string | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of a gateway. |

Errors: [`ConflictException`](shapes-1.md#conflictexception)

### `CreateGateway`

- Creates a backup gateway. After you create a gateway, you can associate it with a server using the `AssociateGatewayToServer` operation.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.CreateGateway`
- CLI: `aws backup-gateway create-gateway`
- boto3: `create_gateway` (client `backup-gateway`)
- IAM actions: `backup-gateway:CreateGateway`, `backup-gateway:TagResource`

Request (`CreateGatewayInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivationKey` | string | yes | length 1..50; pattern `^[0-9a-zA-Z\-]+$` | The activation key of the created gateway. |
| `GatewayDisplayName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9-]*$` | The display name of the created gateway. |
| `GatewayType` | string | yes |  | The type of created gateway. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of up to 50 tags to assign to the gateway. Each tag is a key-value pair. |

Response (`CreateGatewayOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayArn` | string | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway you create. |

### `DeleteGateway`

- Deletes a backup gateway.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.DeleteGateway`
- CLI: `aws backup-gateway delete-gateway`
- boto3: `delete_gateway` (client `backup-gateway`)
- IAM actions: `backup-gateway:DeleteGateway`
- Idempotent

Request (`DeleteGatewayInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayArn` | string | yes | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway to delete. |

Response (`DeleteGatewayOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayArn` | string | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway you deleted. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteHypervisor`

- Deletes a hypervisor.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.DeleteHypervisor`
- CLI: `aws backup-gateway delete-hypervisor`
- boto3: `delete_hypervisor` (client `backup-gateway`)
- IAM actions: `backup-gateway:DeleteHypervisor`
- Idempotent

Request (`DeleteHypervisorInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HypervisorArn` | string | yes | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor to delete. |

Response (`DeleteHypervisorOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HypervisorArn` | string | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor you deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateGatewayFromServer`

- Disassociates a backup gateway from the specified server. After the disassociation process finishes, the gateway can no longer access the virtual machines on the server.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.DisassociateGatewayFromServer`
- CLI: `aws backup-gateway disassociate-gateway-from-server`
- boto3: `disassociate_gateway_from_server` (client `backup-gateway`)
- IAM actions: `backup-gateway:DisassociateGatewayFromServer`

Request (`DisassociateGatewayFromServerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayArn` | string | yes | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway to disassociate. |

Response (`DisassociateGatewayFromServerOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayArn` | string | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway you disassociated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetBandwidthRateLimitSchedule`

- Retrieves the bandwidth rate limit schedule for a specified gateway. By default, gateways do not have bandwidth rate limit schedules, which means no bandwidth rate limiting is in effect. Use this to get a gateway's bandwidth rate limit schedule.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.GetBandwidthRateLimitSchedule`
- CLI: `aws backup-gateway get-bandwidth-rate-limit-schedule`
- boto3: `get_bandwidth_rate_limit_schedule` (client `backup-gateway`)
- IAM actions: `backup-gateway:GetBandwidthRateLimitSchedule`
- Read-only

Request (`GetBandwidthRateLimitScheduleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayArn` | string | yes | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway. Use the [`ListGateways`](https://docs.aws.amazon.com/aws-backup/latest/devguide/API_BGW_ListGateways.html) operation to return a list of gateways for your account and Amazon Web Services Region. |

Response (`GetBandwidthRateLimitScheduleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayArn` | string | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway. Use the [`ListGateways`](https://docs.aws.amazon.com/aws-backup/latest/devguide/API_BGW_ListGateways.html) operation to return a list of gateways for your account and Amazon Web Services Region. |
| `BandwidthRateLimitIntervals` | list<[BandwidthRateLimitInterval](shapes-1.md#bandwidthratelimitinterval)> | length 0..20 | An array containing bandwidth rate limit schedule intervals for a gateway. When no bandwidth rate limit intervals have been scheduled, the array is empty. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetGateway`

- By providing the ARN (Amazon Resource Name), this API returns the gateway.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.GetGateway`
- CLI: `aws backup-gateway get-gateway`
- boto3: `get_gateway` (client `backup-gateway`)
- IAM actions: `backup-gateway:GetGateway`
- Read-only

Request (`GetGatewayInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayArn` | string | yes | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway. |

Response (`GetGatewayOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Gateway` | [GatewayDetails](shapes-1.md#gatewaydetails) |  | By providing the ARN (Amazon Resource Name), this API returns the gateway. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetHypervisor`

- This action requests information about the specified hypervisor to which the gateway will connect. A hypervisor is hardware, software, or firmware that creates and manages virtual machines, and allocates resources to them.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.GetHypervisor`
- CLI: `aws backup-gateway get-hypervisor`
- boto3: `get_hypervisor` (client `backup-gateway`)
- IAM actions: `backup-gateway:GetHypervisor`
- Read-only

Request (`GetHypervisorInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HypervisorArn` | string | yes | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor. |

Response (`GetHypervisorOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Hypervisor` | [HypervisorDetails](shapes-1.md#hypervisordetails) |  | Details about the requested hypervisor. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetHypervisorPropertyMappings`

- This action retrieves the property mappings for the specified hypervisor. A hypervisor property mapping displays the relationship of entity properties available from the hypervisor to the properties available in Amazon Web Services.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.GetHypervisorPropertyMappings`
- CLI: `aws backup-gateway get-hypervisor-property-mappings`
- boto3: `get_hypervisor_property_mappings` (client `backup-gateway`)
- IAM actions: `backup-gateway:GetHypervisorPropertyMappings`
- Read-only

Request (`GetHypervisorPropertyMappingsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HypervisorArn` | string | yes | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor. |

Response (`GetHypervisorPropertyMappingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HypervisorArn` | string | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor. |
| `VmwareToAwsTagMappings` | list<[VmwareToAwsTagMapping](shapes-1.md#vmwaretoawstagmapping)> |  | This is a display of the mappings of VMware tags to the Amazon Web Services tags. |
| `IamRoleArn` | string | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::([0-9]+):role/(\S+)$` | The Amazon Resource Name (ARN) of the IAM role. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetVirtualMachine`

- By providing the ARN (Amazon Resource Name), this API returns the virtual machine.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.GetVirtualMachine`
- CLI: `aws backup-gateway get-virtual-machine`
- boto3: `get_virtual_machine` (client `backup-gateway`)
- IAM actions: `backup-gateway:GetVirtualMachine`
- Read-only

Request (`GetVirtualMachineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the virtual machine. |

Response (`GetVirtualMachineOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualMachine` | [VirtualMachineDetails](shapes-1.md#virtualmachinedetails) |  | This object contains the basic attributes of `VirtualMachine` contained by the output of `GetVirtualMachine` |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ImportHypervisorConfiguration`

- Connect to a hypervisor by importing its configuration.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.ImportHypervisorConfiguration`
- CLI: `aws backup-gateway import-hypervisor-configuration`
- boto3: `import_hypervisor_configuration` (client `backup-gateway`)
- IAM actions: `backup-gateway:ImportHypervisorConfiguration`, `backup-gateway:TagResource`

Request (`ImportHypervisorConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..100; pattern `^[a-zA-Z0-9-]*$` | The name of the hypervisor. |
| `Host` | string | yes | length 3..128; pattern `^.+$` | The server host of the hypervisor. This can be either an IP address or a fully-qualified domain name (FQDN). |
| `Username` | string | no | length 1..100; pattern `^[ -\.0-\[\]-~]*[!-\.0-\[\]-~][ -\.0-\[\]-~]*$`; sensitive | The username for the hypervisor. |
| `Password` | string | no | length 1..100; pattern `^[ -~]+$`; sensitive | The password for the hypervisor. |
| `KmsKeyArn` | string | no | length 50..500; pattern `^(^arn:(aws\|aws-cn\|aws-us-gov):kms:([a-zA-Z0-9-]+):([0-9]+):(key\|alias)/(\S+)$)\|(^alias/(\S+)$)$` | The Key Management Service for the hypervisor. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags of the hypervisor configuration to import. |

Response (`ImportHypervisorConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HypervisorArn` | string | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor you disassociated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception)

### `ListGateways`

- Lists backup gateways owned by an Amazon Web Services account in an Amazon Web Services Region. The returned list is ordered by gateway Amazon Resource Name (ARN).
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.ListGateways`
- CLI: `aws backup-gateway list-gateways`
- boto3: `list_gateways` (client `backup-gateway`)
- IAM actions: `backup-gateway:ListGateways`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Gateways`
- Read-only

Request (`ListGatewaysInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1.. | The maximum number of gateways to list. |
| `NextToken` | string | no | length 1..1000; pattern `^.+$` | The next item following a partial list of returned resources. For example, if a request is made to return `MaxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Response (`ListGatewaysOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Gateways` | list<[Gateway](shapes-1.md#gateway)> |  | A list of your gateways. |
| `NextToken` | string | length 1..1000; pattern `^.+$` | The next item following a partial list of returned resources. For example, if a request is made to return `maxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

### `ListHypervisors`

- Lists your hypervisors.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.ListHypervisors`
- CLI: `aws backup-gateway list-hypervisors`
- boto3: `list_hypervisors` (client `backup-gateway`)
- IAM actions: `backup-gateway:ListHypervisors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Hypervisors`
- Read-only

Request (`ListHypervisorsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1.. | The maximum number of hypervisors to list. |
| `NextToken` | string | no | length 1..1000; pattern `^.+$` | The next item following a partial list of returned resources. For example, if a request is made to return `maxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Response (`ListHypervisorsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Hypervisors` | list<[Hypervisor](shapes-1.md#hypervisor)> |  | A list of your `Hypervisor` objects, ordered by their Amazon Resource Names (ARNs). |
| `NextToken` | string | length 1..1000; pattern `^.+$` | The next item following a partial list of returned resources. For example, if a request is made to return `maxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

### `ListTagsForResource`

- Lists the tags applied to the resource identified by its Amazon Resource Name (ARN).
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.ListTagsForResource`
- CLI: `aws backup-gateway list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `backup-gateway`)
- IAM actions: `backup-gateway:ListTagsForResource`

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the resource's tags to list. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the resource's tags that you listed. |
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | A list of the resource's tags. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListVirtualMachines`

- Lists your virtual machines.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.ListVirtualMachines`
- CLI: `aws backup-gateway list-virtual-machines`
- boto3: `list_virtual_machines` (client `backup-gateway`)
- IAM actions: `backup-gateway:ListVirtualMachines`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `VirtualMachines`
- Read-only

Request (`ListVirtualMachinesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HypervisorArn` | string | no | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor connected to your virtual machine. |
| `MaxResults` | integer | no | range 1.. | The maximum number of virtual machines to list. |
| `NextToken` | string | no | length 1..1000; pattern `^.+$` | The next item following a partial list of returned resources. For example, if a request is made to return `maxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Response (`ListVirtualMachinesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualMachines` | list<[VirtualMachine](shapes-1.md#virtualmachine)> |  | A list of your `VirtualMachine` objects, ordered by their Amazon Resource Names (ARNs). |
| `NextToken` | string | length 1..1000; pattern `^.+$` | The next item following a partial list of returned resources. For example, if a request is made to return `maxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

### `PutBandwidthRateLimitSchedule`

- This action sets the bandwidth rate limit schedule for a specified gateway. By default, gateways do not have a bandwidth rate limit schedule, which means no bandwidth rate limiting is in effect. Use this to initiate a gateway's bandwidth rate limit schedule.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.PutBandwidthRateLimitSchedule`
- CLI: `aws backup-gateway put-bandwidth-rate-limit-schedule`
- boto3: `put_bandwidth_rate_limit_schedule` (client `backup-gateway`)
- IAM actions: `backup-gateway:PutBandwidthRateLimitSchedule`
- Idempotent

Request (`PutBandwidthRateLimitScheduleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayArn` | string | yes | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway. Use the [`ListGateways`](https://docs.aws.amazon.com/aws-backup/latest/devguide/API_BGW_ListGateways.html) operation to return a list of gateways for your account and Amazon Web Services Region. |
| `BandwidthRateLimitIntervals` | list<[BandwidthRateLimitInterval](shapes-1.md#bandwidthratelimitinterval)> | yes | length 0..20 | An array containing bandwidth rate limit schedule intervals for a gateway. When no bandwidth rate limit intervals have been scheduled, the array is empty. |

Response (`PutBandwidthRateLimitScheduleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayArn` | string | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway. Use the [`ListGateways`](https://docs.aws.amazon.com/aws-backup/latest/devguide/API_BGW_ListGateways.html) operation to return a list of gateways for your account and Amazon Web Services Region. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutHypervisorPropertyMappings`

- This action sets the property mappings for the specified hypervisor. A hypervisor property mapping displays the relationship of entity properties available from the hypervisor to the properties available in Amazon Web Services.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.PutHypervisorPropertyMappings`
- CLI: `aws backup-gateway put-hypervisor-property-mappings`
- boto3: `put_hypervisor_property_mappings` (client `backup-gateway`)
- IAM actions: `backup-gateway:PutHypervisorPropertyMappings`, `iam:PassRole`
- Idempotent

Request (`PutHypervisorPropertyMappingsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HypervisorArn` | string | yes | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor. |
| `VmwareToAwsTagMappings` | list<[VmwareToAwsTagMapping](shapes-1.md#vmwaretoawstagmapping)> | yes |  | This action requests the mappings of VMware tags to the Amazon Web Services tags. |
| `IamRoleArn` | string | yes | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::([0-9]+):role/(\S+)$` | The Amazon Resource Name (ARN) of the IAM role. |

Response (`PutHypervisorPropertyMappingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HypervisorArn` | string | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutMaintenanceStartTime`

- Set the maintenance start time for a gateway.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.PutMaintenanceStartTime`
- CLI: `aws backup-gateway put-maintenance-start-time`
- boto3: `put_maintenance_start_time` (client `backup-gateway`)
- IAM actions: `backup-gateway:PutMaintenanceStartTime`

Request (`PutMaintenanceStartTimeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayArn` | string | yes | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) for the gateway, used to specify its maintenance start time. |
| `HourOfDay` | integer | yes | range 0..23 | The hour of the day to start maintenance on a gateway. |
| `MinuteOfHour` | integer | yes | range 0..59 | The minute of the hour to start maintenance on a gateway. |
| `DayOfWeek` | integer | no | range 0..6 | The day of the week to start maintenance on a gateway. |
| `DayOfMonth` | integer | no | range 1..31 | The day of the month start maintenance on a gateway.<br>Valid values range from `Sunday` to `Saturday`. |

Response (`PutMaintenanceStartTimeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayArn` | string | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of a gateway for which you set the maintenance start time. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartVirtualMachinesMetadataSync`

- This action sends a request to sync metadata across the specified virtual machines.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.StartVirtualMachinesMetadataSync`
- CLI: `aws backup-gateway start-virtual-machines-metadata-sync`
- boto3: `start_virtual_machines_metadata_sync` (client `backup-gateway`)
- IAM actions: `backup-gateway:StartVirtualMachinesMetadataSync`, `iam:PassRole`

Request (`StartVirtualMachinesMetadataSyncInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HypervisorArn` | string | yes | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor. |

Response (`StartVirtualMachinesMetadataSyncOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HypervisorArn` | string | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Tag the resource.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.TagResource`
- CLI: `aws backup-gateway tag-resource`
- boto3: `tag_resource` (client `backup-gateway`)
- IAM actions: `backup-gateway:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the resource to tag. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | A list of tags to assign to the resource. |

Response (`TagResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceARN` | string | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the resource you tagged. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TestHypervisorConfiguration`

- Tests your hypervisor configuration to validate that backup gateway can connect with the hypervisor and its resources.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.TestHypervisorConfiguration`
- CLI: `aws backup-gateway test-hypervisor-configuration`
- boto3: `test_hypervisor_configuration` (client `backup-gateway`)
- IAM actions: `backup-gateway:TestHypervisorConfiguration`

Request (`TestHypervisorConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayArn` | string | yes | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway to the hypervisor to test. |
| `Host` | string | yes | length 3..128; pattern `^.+$` | The server host of the hypervisor. This can be either an IP address or a fully-qualified domain name (FQDN). |
| `Username` | string | no | length 1..100; pattern `^[ -\.0-\[\]-~]*[!-\.0-\[\]-~][ -\.0-\[\]-~]*$`; sensitive | The username for the hypervisor. |
| `Password` | string | no | length 1..100; pattern `^[ -~]+$`; sensitive | The password for the hypervisor. |

Response (`TestHypervisorConfigurationOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Removes tags from the resource.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.UntagResource`
- CLI: `aws backup-gateway untag-resource`
- boto3: `untag_resource` (client `backup-gateway`)
- IAM actions: `backup-gateway:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the resource from which to remove tags. |
| `TagKeys` | list<string> | yes |  | The list of tag keys specifying which tags to remove. |

Response (`UntagResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceARN` | string | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the resource from which you removed tags. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateGatewayInformation`

- Updates a gateway's name. Specify which gateway to update using the Amazon Resource Name (ARN) of the gateway in your request.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.UpdateGatewayInformation`
- CLI: `aws backup-gateway update-gateway-information`
- boto3: `update_gateway_information` (client `backup-gateway`)
- IAM actions: `backup-gateway:UpdateGatewayInformation`

Request (`UpdateGatewayInformationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayArn` | string | yes | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway to update. |
| `GatewayDisplayName` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]*$` | The updated display name of the gateway. |

Response (`UpdateGatewayInformationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayArn` | string | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway you updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateGatewaySoftwareNow`

- Updates the gateway virtual machine (VM) software. The request immediately triggers the software update.<br>Note:<br>When you make this request, you get a `200 OK` success response immediately. However, it might take some time for the update to complete.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.UpdateGatewaySoftwareNow`
- CLI: `aws backup-gateway update-gateway-software-now`
- boto3: `update_gateway_software_now` (client `backup-gateway`)
- IAM actions: `backup-gateway:UpdateGatewaySoftwareNow`

Request (`UpdateGatewaySoftwareNowInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayArn` | string | yes | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway to be updated. |

Response (`UpdateGatewaySoftwareNowOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GatewayArn` | string | length 50..180; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the gateway you updated. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateHypervisor`

- Updates a hypervisor metadata, including its host, username, and password. Specify which hypervisor to update using the Amazon Resource Name (ARN) of the hypervisor in your request.
- HTTP: `POST /` with `X-Amz-Target: BackupOnPremises_v20210101.UpdateHypervisor`
- CLI: `aws backup-gateway update-hypervisor`
- boto3: `update_hypervisor` (client `backup-gateway`)
- IAM actions: `backup-gateway:UpdateHypervisor`

Request (`UpdateHypervisorInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HypervisorArn` | string | yes | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor to update. |
| `Host` | string | no | length 3..128; pattern `^.+$` | The updated host of the hypervisor. This can be either an IP address or a fully-qualified domain name (FQDN). |
| `Username` | string | no | length 1..100; pattern `^[ -\.0-\[\]-~]*[!-\.0-\[\]-~][ -\.0-\[\]-~]*$`; sensitive | The updated username for the hypervisor. |
| `Password` | string | no | length 1..100; pattern `^[ -~]+$`; sensitive | The updated password for the hypervisor. |
| `Name` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]*$` | The updated name for the hypervisor |
| `LogGroupArn` | string | no | length 0..2048; pattern `^$\|^arn:(aws\|aws-cn\|aws-us-gov):logs:([a-zA-Z0-9-]+):([0-9]+):log-group:[a-zA-Z0-9_\-\/\.]+:\*$` | The Amazon Resource Name (ARN) of the group of gateways within the requested log. |

Response (`UpdateHypervisorOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HypervisorArn` | string | length 50..500; pattern `^arn:(aws\|aws-cn\|aws-us-gov):backup-gateway(:[a-zA-Z-0-9]+){3}\/[a-zA-Z-0-9]+$` | The Amazon Resource Name (ARN) of the hypervisor you updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup-gateway/service/2021-01-01/backup-gateway-2021-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup-gateway.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/backup-gateway/2021-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/backup-gateway/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

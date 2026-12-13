---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/global-accelerator/service/2018-08-08/global-accelerator-2018-08-08.json
---

# AWS Global Accelerator operations (global-accelerator)

## Signature / Usage

Operations of `global-accelerator` (sdkId `Global Accelerator`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddCustomRoutingEndpoints`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: GlobalAccelerator_V20180706.AddCustomRoutingEndpoints
```

## Options / Props

### `AddCustomRoutingEndpoints`

- Associate a virtual private cloud (VPC) subnet endpoint with your custom routing accelerator.<br>The listener port range must be large enough to support the number of IP addresses that can be specified in your subnet. The number of ports required is: subnet size times the number of ports per destination EC2 instances. For example, a subnet defined as /24 requires a listener port range of at least 255 ports.<br>Note: You must have enough remaining listener ports available to map to the subnet ports, or the call will fail with a LimitExceededException.<br>By default, all destinations in a subnet in a custom routing accelerator cannot receive traffic. To enable all destinations to receive traffic, or to specify individual port mappings that can receive traffic, see the [AllowCustomRoutingTraffic](https://docs.aws.amazon.com/global-accelerator/latest/api/API_AllowCustomRoutingTraffic.html) operation.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.AddCustomRoutingEndpoints`
- CLI: `aws globalaccelerator add-custom-routing-endpoints`
- boto3: `add_custom_routing_endpoints` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:AddCustomRoutingEndpoints`

Request (`AddCustomRoutingEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointConfigurations` | list<[CustomRoutingEndpointConfiguration](shapes-1.md#customroutingendpointconfiguration)> | yes | length 1..20 | The list of endpoint objects to add to a custom routing accelerator. |
| `EndpointGroupArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group for the custom routing endpoint. |

Response (`AddCustomRoutingEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointDescriptions` | list<[CustomRoutingEndpointDescription](shapes-1.md#customroutingendpointdescription)> |  | The endpoint objects added to the custom routing accelerator. |
| `EndpointGroupArn` | string | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group for the custom routing endpoint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`EndpointAlreadyExistsException`](shapes-1.md#endpointalreadyexistsexception), [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `AddEndpoints`

- Add endpoints to an endpoint group. The `AddEndpoints` API operation is the recommended option for adding endpoints. The alternative options are to add endpoints when you create an endpoint group (with the [CreateEndpointGroup](https://docs.aws.amazon.com/global-accelerator/latest/api/API_CreateEndpointGroup.html) API) or when you update an endpoint group (with the [UpdateEndpointGroup](https://docs.aws.amazon.com/global-accelerator/latest/api/API_UpdateEndpointGroup.html) API).<br>There are two advantages to using `AddEndpoints` to add endpoints in Global Accelerator:<br>- It's faster, because Global Accelerator only has to resolve the new endpoints that you're adding, rather than resolving new and existing endpoints.<br>- It's more convenient, because you don't need to specify the current endpoints that are already in the endpoint group, in addition to the new endpoints that you want to add.<br>For information about endpoint types and requirements for endpoints that you can add to Global Accelerator, see [Endpoints for standard accelerators](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoints.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.AddEndpoints`
- CLI: `aws globalaccelerator add-endpoints`
- boto3: `add_endpoints` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:AddEndpoints`, `globalaccelerator:UpdateEndpointGroup`

Request (`AddEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointConfigurations` | list<[EndpointConfiguration](shapes-1.md#endpointconfiguration)> | yes | length 0..10 | The list of endpoint objects. |
| `EndpointGroupArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group. |

Response (`AddEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointDescriptions` | list<[EndpointDescription](shapes-1.md#endpointdescription)> |  | The list of endpoint objects. |
| `EndpointGroupArn` | string | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `AdvertiseByoipCidr`

- Advertises an IPv4 address range that is provisioned for use with your Amazon Web Services resources through bring your own IP addresses (BYOIP). It can take a few minutes before traffic to the specified addresses starts routing to Amazon Web Services because of propagation delays.<br>To stop advertising the BYOIP address range, use [WithdrawByoipCidr](https://docs.aws.amazon.com/global-accelerator/latest/api/WithdrawByoipCidr.html).<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.AdvertiseByoipCidr`
- CLI: `aws globalaccelerator advertise-byoip-cidr`
- boto3: `advertise_byoip_cidr` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:AdvertiseByoipCidr`

Request (`AdvertiseByoipCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes | length 0..255 | The address range, in CIDR notation. This must be the exact range that you provisioned. You can't advertise only a portion of the provisioned range.<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide. |

Response (`AdvertiseByoipCidrResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByoipCidr` | [ByoipCidr](shapes-1.md#byoipcidr) |  | Information about the address range. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ByoipCidrNotFoundException`](shapes-1.md#byoipcidrnotfoundexception), [`IncorrectCidrStateException`](shapes-1.md#incorrectcidrstateexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `AllowCustomRoutingTraffic`

- Specify the Amazon EC2 instance (destination) IP addresses and ports for a VPC subnet endpoint that can receive traffic for a custom routing accelerator. You can allow traffic to all destinations in the subnet endpoint, or allow traffic to a specified list of destination IP addresses and ports in the subnet. Note that you cannot specify IP addresses or ports outside of the range that you configured for the endpoint group.<br>After you make changes, you can verify that the updates are complete by checking the status of your accelerator: the status changes from IN_PROGRESS to DEPLOYED.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.AllowCustomRoutingTraffic`
- CLI: `aws globalaccelerator allow-custom-routing-traffic`
- boto3: `allow_custom_routing_traffic` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:AllowCustomRoutingTraffic`

Request (`AllowCustomRoutingTrafficRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointGroupArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group. |
| `EndpointId` | string | yes | length 0..255 | An ID for the endpoint. For custom routing accelerators, this is the virtual private cloud (VPC) subnet ID. |
| `DestinationAddresses` | list<string> | no | length 0..100 | A list of specific Amazon EC2 instance IP addresses (destination addresses) in a subnet that you want to allow to receive traffic. The IP addresses must be a subset of the IP addresses that you specified for the endpoint group.<br>`DestinationAddresses` is required if `AllowAllTrafficToEndpoint` is `FALSE` or is not specified. |
| `DestinationPorts` | list<integer> | no | length 0..100 | A list of specific Amazon EC2 instance ports (destination ports) that you want to allow to receive traffic. |
| `AllowAllTrafficToEndpoint` | boolean | no |  | Indicates whether all destination IP addresses and ports for a specified VPC subnet endpoint can receive traffic from a custom routing accelerator. The value is TRUE or FALSE.<br>When set to TRUE, all destinations in the custom routing VPC subnet can receive traffic. Note that you cannot specify destination IP addresses and ports when the value is set to TRUE.<br>When set to FALSE (or not specified), you must specify a list of destination IP addresses that are allowed to receive traffic. A list of ports is optional. If you don't specify a list of ports, the ports that can accept traffic is the same as the ports configured for the endpoint group.<br>The default value is FALSE. |

Response: none

Errors: [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `CreateAccelerator`

- Create an accelerator. An accelerator includes one or more listeners that process inbound connections and direct traffic to one or more endpoint groups, each of which includes endpoints, such as Network Load Balancers.<br>Important:<br>Global Accelerator is a global service that supports endpoints in multiple Amazon Web Services Regions but you must specify the US West (Oregon) Region to create, update, or otherwise work with accelerators. That is, for example, specify `--region us-west-2` on Amazon Web Services CLI commands.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.CreateAccelerator`
- CLI: `aws globalaccelerator create-accelerator`
- boto3: `create_accelerator` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:CreateAccelerator`, `globalaccelerator:TagResource`

Request (`CreateAcceleratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..255 | The name of the accelerator. The name can have a maximum of 64 characters, must contain only alphanumeric characters, periods (.), or hyphens (-), and must not begin or end with a hyphen or period. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type that an accelerator supports. For a standard accelerator, the value can be IPV4 or DUAL_STACK. |
| `IpAddresses` | list<string> | no | length 0..2 | Optionally, if you've added your own IP address pool to Global Accelerator (BYOIP), you can choose an IPv4 address from your own pool to use for the accelerator's static IPv4 address when you create an accelerator.<br>After you bring an address range to Amazon Web Services, it appears in your account as an address pool. When you create an accelerator, you can assign one IPv4 address from your range to it. Global Accelerator assigns you a second static IPv4 address from an Amazon IP address range. If you bring two IPv4 address ranges to Amazon Web Services, you can assign one IPv4 address from each range to your accelerator. This restriction is because Global Accelerator assigns each address range to a different network zone, for high availability.<br>You can specify one or two addresses, separated by a space. Do not include the /32 suffix.<br>If you create an accelerator with only IP addresses provided by Global Accelerator, you can't update it later to use BYOIP addresses. If you create an accelerator with at least one BYOIP address, you can update its IP addresses later. For more information, see [Update an accelerator to change your IP addresses](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.update-accelerator.html) in the Global Accelerator Developer Guide.<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide. |
| `Enabled` | boolean | no |  | Indicates whether an accelerator is enabled. The value is true or false. The default value is true.<br>If the value is set to true, an accelerator cannot be deleted. If set to false, the accelerator can be deleted. |
| `IdempotencyToken` | string | yes | length 0..255 | A unique, case-sensitive identifier that you provide to ensure the idempotency—that is, the uniqueness—of an accelerator. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Create tags for an accelerator.<br>For more information, see [Tagging in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/tagging-in-global-accelerator.html) in the Global Accelerator Developer Guide. |

Response (`CreateAcceleratorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Accelerator` | [Accelerator](shapes-1.md#accelerator) |  | The accelerator that is created by specifying a listener and the supported IP address types. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `CreateCrossAccountAttachment`

- Create a cross-account attachment in Global Accelerator. You create a cross-account attachment to specify the principals who have permission to work with resources in accelerators in their own account. You specify, in the same attachment, the resources that are shared.<br>A principal can be an Amazon Web Services account number or the Amazon Resource Name (ARN) for an accelerator. For account numbers that are listed as principals, to work with a resource listed in the attachment, you must sign in to an account specified as a principal. Then, you can work with resources that are listed, with any of your accelerators. If an accelerator ARN is listed in the cross-account attachment as a principal, anyone with permission to make updates to the accelerator can work with resources that are listed in the attachment.<br>Specify each principal and resource separately. To specify two CIDR address pools, list them individually under `Resources`, and so on. For a command line operation, for example, you might use a statement like the following:<br>`"Resources": [{"Cidr": "169.254.60.0/24"},{"Cidr": "169.254.59.0/24"}]`<br>For more information, see [Working with cross-account attachments and resources in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/cross-account-resources.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.CreateCrossAccountAttachment`
- CLI: `aws globalaccelerator create-cross-account-attachment`
- boto3: `create_cross_account_attachment` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:CreateCrossAccountAttachment`, `globalaccelerator:TagResource`

Request (`CreateCrossAccountAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..64; pattern `^[\S\s]+$` | The name of the cross-account attachment. |
| `Principals` | list<string> | no |  | The principals to include in the cross-account attachment. A principal can be an Amazon Web Services account number or the Amazon Resource Name (ARN) for an accelerator. |
| `Resources` | list<[Resource](shapes-1.md#resource)> | no |  | The Amazon Resource Names (ARNs) for the resources to include in the cross-account attachment. A resource can be any supported Amazon Web Services resource type for Global Accelerator or a CIDR range for a bring your own IP address (BYOIP) address pool. |
| `IdempotencyToken` | string | yes | length 0..255 | A unique, case-sensitive identifier that you provide to ensure the idempotency—that is, the uniqueness—of the request. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Add tags for a cross-account attachment.<br>For more information, see [Tagging in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/tagging-in-global-accelerator.html) in the Global Accelerator Developer Guide. |

Response (`CreateCrossAccountAttachmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CrossAccountAttachment` | [Attachment](shapes-1.md#attachment) |  | Information about the cross-account attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `CreateCustomRoutingAccelerator`

- Create a custom routing accelerator. A custom routing accelerator directs traffic to one of possibly thousands of Amazon EC2 instance destinations running in a single or multiple virtual private clouds (VPC) subnet endpoints.<br>Be aware that, by default, all destination EC2 instances in a VPC subnet endpoint cannot receive traffic. To enable all destinations to receive traffic, or to specify individual port mappings that can receive traffic, see the [AllowCustomRoutingTraffic](https://docs.aws.amazon.com/global-accelerator/latest/api/API_AllowCustomRoutingTraffic.html) operation.<br>Important:<br>Global Accelerator is a global service that supports endpoints in multiple Amazon Web Services Regions but you must specify the US West (Oregon) Region to create, update, or otherwise work with accelerators. That is, for example, specify `--region us-west-2` on Amazon Web Services CLI commands.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.CreateCustomRoutingAccelerator`
- CLI: `aws globalaccelerator create-custom-routing-accelerator`
- boto3: `create_custom_routing_accelerator` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:CreateCustomRoutingAccelerator`, `globalaccelerator:TagResource`

Request (`CreateCustomRoutingAcceleratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..255 | The name of a custom routing accelerator. The name can have a maximum of 64 characters, must contain only alphanumeric characters or hyphens (-), and must not begin or end with a hyphen. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type that an accelerator supports. For a custom routing accelerator, the value must be IPV4. |
| `IpAddresses` | list<string> | no | length 0..2 | Optionally, if you've added your own IP address pool to Global Accelerator (BYOIP), you can choose an IPv4 address from your own pool to use for the accelerator's static IPv4 address when you create an accelerator.<br>After you bring an address range to Amazon Web Services, it appears in your account as an address pool. When you create an accelerator, you can assign one IPv4 address from your range to it. Global Accelerator assigns you a second static IPv4 address from an Amazon IP address range. If you bring two IPv4 address ranges to Amazon Web Services, you can assign one IPv4 address from each range to your accelerator. This restriction is because Global Accelerator assigns each address range to a different network zone, for high availability.<br>You can specify one or two addresses, separated by a space. Do not include the /32 suffix.<br>If you create an accelerator with only IP addresses provided by Global Accelerator, you can't update it later to use BYOIP addresses. If you create an accelerator with at least one BYOIP address, you can update its IP addresses later. For more information, see [Update an accelerator to change your IP addresses](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.update-accelerator.html) in the Global Accelerator Developer Guide.<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide. |
| `Enabled` | boolean | no |  | Indicates whether an accelerator is enabled. The value is true or false. The default value is true.<br>If the value is set to true, an accelerator cannot be deleted. If set to false, the accelerator can be deleted. |
| `IdempotencyToken` | string | yes | length 0..255 | A unique, case-sensitive identifier that you provide to ensure the idempotency—that is, the uniqueness—of the request. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Create tags for an accelerator.<br>For more information, see [Tagging in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/tagging-in-global-accelerator.html) in the Global Accelerator Developer Guide. |

Response (`CreateCustomRoutingAcceleratorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Accelerator` | [CustomRoutingAccelerator](shapes-1.md#customroutingaccelerator) |  | The accelerator that is created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `CreateCustomRoutingEndpointGroup`

- Create an endpoint group for the specified listener for a custom routing accelerator. An endpoint group is a collection of endpoints in one Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.CreateCustomRoutingEndpointGroup`
- CLI: `aws globalaccelerator create-custom-routing-endpoint-group`
- boto3: `create_custom_routing_endpoint_group` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:CreateCustomRoutingEndpointGroup`

Request (`CreateCustomRoutingEndpointGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the listener for a custom routing endpoint. |
| `EndpointGroupRegion` | string | yes | length 0..255 | The Amazon Web Services Region where the endpoint group is located. A listener can have only one endpoint group in a specific Region. |
| `DestinationConfigurations` | list<[CustomRoutingDestinationConfiguration](shapes-1.md#customroutingdestinationconfiguration)> | yes | length 1..100 | Sets the port range and protocol for all endpoints (virtual private cloud subnets) in a custom routing endpoint group to accept client traffic on. |
| `IdempotencyToken` | string | yes | length 0..255 | A unique, case-sensitive identifier that you provide to ensure the idempotency—that is, the uniqueness—of the request. |

Response (`CreateCustomRoutingEndpointGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointGroup` | [CustomRoutingEndpointGroup](shapes-1.md#customroutingendpointgroup) |  | The information about the endpoint group created for a custom routing accelerator. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EndpointGroupAlreadyExistsException`](shapes-1.md#endpointgroupalreadyexistsexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidPortRangeException`](shapes-1.md#invalidportrangeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `CreateCustomRoutingListener`

- Create a listener to process inbound connections from clients to a custom routing accelerator. Connections arrive to assigned static IP addresses on the port range that you specify.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.CreateCustomRoutingListener`
- CLI: `aws globalaccelerator create-custom-routing-listener`
- boto3: `create_custom_routing_listener` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:CreateCustomRoutingListener`

Request (`CreateCustomRoutingListenerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the accelerator for a custom routing listener. |
| `PortRanges` | list<[PortRange](shapes-1.md#portrange)> | yes | length 1..10 | The port range to support for connections from clients to your accelerator.<br>Separately, you set port ranges for endpoints. For more information, see [About endpoints for custom routing accelerators](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-custom-routing-endpoints.html). |
| `IdempotencyToken` | string | yes | length 0..255 | A unique, case-sensitive identifier that you provide to ensure the idempotency—that is, the uniqueness—of the request. |

Response (`CreateCustomRoutingListenerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Listener` | [CustomRoutingListener](shapes-1.md#customroutinglistener) |  | The listener that you've created for a custom routing accelerator. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidPortRangeException`](shapes-1.md#invalidportrangeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateEndpointGroup`

- Create an endpoint group for the specified listener. An endpoint group is a collection of endpoints in one Amazon Web Services Region. A resource must be valid and active when you add it as an endpoint.<br>For more information about endpoint types and requirements for endpoints that you can add to Global Accelerator, see [Endpoints for standard accelerators](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoints.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.CreateEndpointGroup`
- CLI: `aws globalaccelerator create-endpoint-group`
- boto3: `create_endpoint_group` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:CreateEndpointGroup`

Request (`CreateEndpointGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the listener. |
| `EndpointGroupRegion` | string | yes | length 0..255 | The Amazon Web Services Region where the endpoint group is located. A listener can have only one endpoint group in a specific Region. |
| `EndpointConfigurations` | list<[EndpointConfiguration](shapes-1.md#endpointconfiguration)> | no | length 0..10 | The list of endpoint objects. |
| `TrafficDialPercentage` | float | no | range 0..100 | The percentage of traffic to send to an Amazon Web Services Region. Additional traffic is distributed to other endpoint groups for this listener.<br>Use this action to increase (dial up) or decrease (dial down) traffic to a specific Region. The percentage is applied to the traffic that would otherwise have been routed to the Region based on optimal routing.<br>The default value is 100. |
| `HealthCheckPort` | integer | no | range 1..65535 | The port that Global Accelerator uses to check the health of endpoints that are part of this endpoint group. The default port is the listener port that this endpoint group is associated with. If listener port is a list of ports, Global Accelerator uses the first port in the list. |
| `HealthCheckProtocol` | [HealthCheckProtocol](shapes-1.md#healthcheckprotocol) | no |  | The protocol that Global Accelerator uses to check the health of endpoints that are part of this endpoint group. The default value is TCP. |
| `HealthCheckPath` | string | no | length 0..255; pattern `^/[-a-zA-Z0-9@:%_\\+.~#?&/=]*$` | If the protocol is HTTP/S, then this specifies the path that is the destination for health check targets. The default value is slash (/). |
| `HealthCheckIntervalSeconds` | integer | no | range 10..30 | The time—10 seconds or 30 seconds—between each health check for an endpoint. The default value is 30. |
| `ThresholdCount` | integer | no | range 1..10 | The number of consecutive health checks required to set the state of a healthy endpoint to unhealthy, or to set an unhealthy endpoint to healthy. The default value is 3. |
| `IdempotencyToken` | string | yes | length 0..255 | A unique, case-sensitive identifier that you provide to ensure the idempotency—that is, the uniqueness—of the request. |
| `PortOverrides` | list<[PortOverride](shapes-1.md#portoverride)> | no | length 0..10 | Override specific listener ports used to route traffic to endpoints that are part of this endpoint group. For example, you can create a port override in which the listener receives user traffic on ports 80 and 443, but your accelerator routes that traffic to ports 1080 and 1443, respectively, on the endpoints.<br>For more information, see [Overriding listener ports](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoint-groups-port-override.html) in the Global Accelerator Developer Guide. |

Response (`CreateEndpointGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointGroup` | [EndpointGroup](shapes-1.md#endpointgroup) |  | The information about the endpoint group that was created. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EndpointGroupAlreadyExistsException`](shapes-1.md#endpointgroupalreadyexistsexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `CreateListener`

- Create a listener to process inbound connections from clients to an accelerator. Connections arrive to assigned static IP addresses on a port, port range, or list of port ranges that you specify.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.CreateListener`
- CLI: `aws globalaccelerator create-listener`
- boto3: `create_listener` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:CreateListener`

Request (`CreateListenerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of your accelerator. |
| `PortRanges` | list<[PortRange](shapes-1.md#portrange)> | yes | length 1..10 | The list of port ranges to support for connections from clients to your accelerator. |
| `Protocol` | [Protocol](shapes-1.md#protocol) | yes |  | The protocol for connections from clients to your accelerator. |
| `ClientAffinity` | [ClientAffinity](shapes-1.md#clientaffinity) | no |  | Client affinity lets you direct all requests from a user to the same endpoint, if you have stateful applications, regardless of the port and protocol of the client request. Client affinity gives you control over whether to always route each client to the same specific endpoint.<br>Global Accelerator uses a consistent-flow hashing algorithm to choose the optimal endpoint for a connection. If client affinity is `NONE`, Global Accelerator uses the "five-tuple" (5-tuple) properties—source IP address, source port, destination IP address, destination port, and protocol—to select the hash value, and then chooses the best endpoint. However, with this setting, if someone uses different ports to connect to Global Accelerator, their connections might not be always routed to the same endpoint because the hash value changes.<br>If you want a given client to always be routed to the same endpoint, set client affinity to `SOURCE_IP` instead. When you use the `SOURCE_IP` setting, Global Accelerator uses the "two-tuple" (2-tuple) properties— source (client) IP address and destination IP address—to select the hash value.<br>The default value is `NONE`. |
| `IdempotencyToken` | string | yes | length 0..255 | A unique, case-sensitive identifier that you provide to ensure the idempotency—that is, the uniqueness—of the request. |

Response (`CreateListenerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Listener` | [Listener](shapes-1.md#listener) |  | The listener that you've created. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidPortRangeException`](shapes-1.md#invalidportrangeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DeleteAccelerator`

- Delete an accelerator. Before you can delete an accelerator, you must disable it and remove all dependent resources (listeners and endpoint groups). To disable the accelerator, update the accelerator to set `Enabled` to false.<br>Important:<br>When you create an accelerator, by default, Global Accelerator provides you with a set of two static IP addresses. Alternatively, you can bring your own IP address ranges to Global Accelerator and assign IP addresses from those ranges.<br>The IP addresses are assigned to your accelerator for as long as it exists, even if you disable the accelerator and it no longer accepts or routes traffic. However, when you delete an accelerator, you lose the static IP addresses that are assigned to the accelerator, so you can no longer route traffic by using them. As a best practice, ensure that you have permissions in place to avoid inadvertently deleting accelerators. You can use IAM policies with Global Accelerator to limit the users who have permissions to delete an accelerator. For more information, see [Identity and access management](https://docs.aws.amazon.com/global-accelerator/latest/dg/auth-and-access-control.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DeleteAccelerator`
- CLI: `aws globalaccelerator delete-accelerator`
- boto3: `delete_accelerator` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DeleteAccelerator`

Request (`DeleteAcceleratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of an accelerator. |

Response: none

Errors: [`AcceleratorNotDisabledException`](shapes-1.md#acceleratornotdisabledexception), [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`AssociatedListenerFoundException`](shapes-1.md#associatedlistenerfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `DeleteCrossAccountAttachment`

- Delete a cross-account attachment. When you delete an attachment, Global Accelerator revokes the permission to use the resources in the attachment from all principals in the list of principals. Global Accelerator revokes the permission for specific resources.<br>For more information, see [Working with cross-account attachments and resources in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/cross-account-resources.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DeleteCrossAccountAttachment`
- CLI: `aws globalaccelerator delete-cross-account-attachment`
- boto3: `delete_cross_account_attachment` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DeleteCrossAccountAttachment`

Request (`DeleteCrossAccountAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachmentArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) for the cross-account attachment to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AttachmentNotFoundException`](shapes-1.md#attachmentnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `DeleteCustomRoutingAccelerator`

- Delete a custom routing accelerator. Before you can delete an accelerator, you must disable it and remove all dependent resources (listeners and endpoint groups). To disable the accelerator, update the accelerator to set `Enabled` to false.<br>Important:<br>When you create a custom routing accelerator, by default, Global Accelerator provides you with a set of two static IP addresses.<br>The IP addresses are assigned to your accelerator for as long as it exists, even if you disable the accelerator and it no longer accepts or routes traffic. However, when you delete an accelerator, you lose the static IP addresses that are assigned to the accelerator, so you can no longer route traffic by using them. As a best practice, ensure that you have permissions in place to avoid inadvertently deleting accelerators. You can use IAM policies with Global Accelerator to limit the users who have permissions to delete an accelerator. For more information, see [Identity and access management](https://docs.aws.amazon.com/global-accelerator/latest/dg/auth-and-access-control.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DeleteCustomRoutingAccelerator`
- CLI: `aws globalaccelerator delete-custom-routing-accelerator`
- boto3: `delete_custom_routing_accelerator` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DeleteCustomRoutingAccelerator`

Request (`DeleteCustomRoutingAcceleratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the custom routing accelerator to delete. |

Response: none

Errors: [`AcceleratorNotDisabledException`](shapes-1.md#acceleratornotdisabledexception), [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`AssociatedListenerFoundException`](shapes-1.md#associatedlistenerfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `DeleteCustomRoutingEndpointGroup`

- Delete an endpoint group from a listener for a custom routing accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DeleteCustomRoutingEndpointGroup`
- CLI: `aws globalaccelerator delete-custom-routing-endpoint-group`
- boto3: `delete_custom_routing_endpoint_group` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DeleteCustomRoutingEndpointGroup`

Request (`DeleteCustomRoutingEndpointGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointGroupArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group to delete. |

Response: none

Errors: [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `DeleteCustomRoutingListener`

- Delete a listener for a custom routing accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DeleteCustomRoutingListener`
- CLI: `aws globalaccelerator delete-custom-routing-listener`
- boto3: `delete_custom_routing_listener` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DeleteCustomRoutingListener`

Request (`DeleteCustomRoutingListenerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the listener to delete. |

Response: none

Errors: [`AssociatedEndpointGroupFoundException`](shapes-1.md#associatedendpointgroupfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `DeleteEndpointGroup`

- Delete an endpoint group from a listener.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DeleteEndpointGroup`
- CLI: `aws globalaccelerator delete-endpoint-group`
- boto3: `delete_endpoint_group` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DeleteEndpointGroup`

Request (`DeleteEndpointGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointGroupArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group to delete. |

Response: none

Errors: [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `DeleteListener`

- Delete a listener from an accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DeleteListener`
- CLI: `aws globalaccelerator delete-listener`
- boto3: `delete_listener` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DeleteListener`

Request (`DeleteListenerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the listener. |

Response: none

Errors: [`AssociatedEndpointGroupFoundException`](shapes-1.md#associatedendpointgroupfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `DenyCustomRoutingTraffic`

- Specify the Amazon EC2 instance (destination) IP addresses and ports for a VPC subnet endpoint that cannot receive traffic for a custom routing accelerator. You can deny traffic to all destinations in the VPC endpoint, or deny traffic to a specified list of destination IP addresses and ports. Note that you cannot specify IP addresses or ports outside of the range that you configured for the endpoint group.<br>After you make changes, you can verify that the updates are complete by checking the status of your accelerator: the status changes from IN_PROGRESS to DEPLOYED.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DenyCustomRoutingTraffic`
- CLI: `aws globalaccelerator deny-custom-routing-traffic`
- boto3: `deny_custom_routing_traffic` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DenyCustomRoutingTraffic`

Request (`DenyCustomRoutingTrafficRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointGroupArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group. |
| `EndpointId` | string | yes | length 0..255 | An ID for the endpoint. For custom routing accelerators, this is the virtual private cloud (VPC) subnet ID. |
| `DestinationAddresses` | list<string> | no | length 0..100 | A list of specific Amazon EC2 instance IP addresses (destination addresses) in a subnet that you want to prevent from receiving traffic. The IP addresses must be a subset of the IP addresses allowed for the VPC subnet associated with the endpoint group. |
| `DestinationPorts` | list<integer> | no | length 0..100 | A list of specific Amazon EC2 instance ports (destination ports) in a subnet endpoint that you want to prevent from receiving traffic. |
| `DenyAllTrafficToEndpoint` | boolean | no |  | Indicates whether all destination IP addresses and ports for a specified VPC subnet endpoint cannot receive traffic from a custom routing accelerator. The value is TRUE or FALSE.<br>When set to TRUE, no destinations in the custom routing VPC subnet can receive traffic. Note that you cannot specify destination IP addresses and ports when the value is set to TRUE.<br>When set to FALSE (or not specified), you must specify a list of destination IP addresses that cannot receive traffic. A list of ports is optional. If you don't specify a list of ports, the ports that can accept traffic is the same as the ports configured for the endpoint group.<br>The default value is FALSE. |

Response: none

Errors: [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `DeprovisionByoipCidr`

- Releases the specified address range that you provisioned to use with your Amazon Web Services resources through bring your own IP addresses (BYOIP) and deletes the corresponding address pool.<br>Before you can release an address range, you must stop advertising it by using [WithdrawByoipCidr](https://docs.aws.amazon.com/global-accelerator/latest/api/WithdrawByoipCidr.html) and you must not have any accelerators that are using static IP addresses allocated from its address range.<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DeprovisionByoipCidr`
- CLI: `aws globalaccelerator deprovision-byoip-cidr`
- boto3: `deprovision_byoip_cidr` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DeprovisionByoipCidr`

Request (`DeprovisionByoipCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes | length 0..255 | The address range, in CIDR notation. The prefix must be the same prefix that you specified when you provisioned the address range.<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide. |

Response (`DeprovisionByoipCidrResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByoipCidr` | [ByoipCidr](shapes-1.md#byoipcidr) |  | Information about the address range. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ByoipCidrNotFoundException`](shapes-1.md#byoipcidrnotfoundexception), [`IncorrectCidrStateException`](shapes-1.md#incorrectcidrstateexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `DescribeAccelerator`

- Describe an accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DescribeAccelerator`
- CLI: `aws globalaccelerator describe-accelerator`
- boto3: `describe_accelerator` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DescribeAccelerator`

Request (`DescribeAcceleratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the accelerator to describe. |

Response (`DescribeAcceleratorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Accelerator` | [Accelerator](shapes-1.md#accelerator) |  | The description of the accelerator. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `DescribeAcceleratorAttributes`

- Describe the attributes of an accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DescribeAcceleratorAttributes`
- CLI: `aws globalaccelerator describe-accelerator-attributes`
- boto3: `describe_accelerator_attributes` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DescribeAcceleratorAttributes`

Request (`DescribeAcceleratorAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the accelerator with the attributes that you want to describe. |

Response (`DescribeAcceleratorAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AcceleratorAttributes` | [AcceleratorAttributes](shapes-1.md#acceleratorattributes) |  | The attributes of the accelerator. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `DescribeCrossAccountAttachment`

- Gets configuration information about a cross-account attachment.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DescribeCrossAccountAttachment`
- CLI: `aws globalaccelerator describe-cross-account-attachment`
- boto3: `describe_cross_account_attachment` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DescribeCrossAccountAttachment`

Request (`DescribeCrossAccountAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachmentArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) for the cross-account attachment to describe. |

Response (`DescribeCrossAccountAttachmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CrossAccountAttachment` | [Attachment](shapes-1.md#attachment) |  | Information about the cross-account attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AttachmentNotFoundException`](shapes-1.md#attachmentnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `DescribeCustomRoutingAccelerator`

- Describe a custom routing accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DescribeCustomRoutingAccelerator`
- CLI: `aws globalaccelerator describe-custom-routing-accelerator`
- boto3: `describe_custom_routing_accelerator` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DescribeCustomRoutingAccelerator`

Request (`DescribeCustomRoutingAcceleratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the accelerator to describe. |

Response (`DescribeCustomRoutingAcceleratorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Accelerator` | [CustomRoutingAccelerator](shapes-1.md#customroutingaccelerator) |  | The description of the custom routing accelerator. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `DescribeCustomRoutingAcceleratorAttributes`

- Describe the attributes of a custom routing accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DescribeCustomRoutingAcceleratorAttributes`
- CLI: `aws globalaccelerator describe-custom-routing-accelerator-attributes`
- boto3: `describe_custom_routing_accelerator_attributes` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DescribeCustomRoutingAcceleratorAttributes`

Request (`DescribeCustomRoutingAcceleratorAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the custom routing accelerator to describe the attributes for. |

Response (`DescribeCustomRoutingAcceleratorAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AcceleratorAttributes` | [CustomRoutingAcceleratorAttributes](shapes-1.md#customroutingacceleratorattributes) |  | The attributes of the custom routing accelerator. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `DescribeCustomRoutingEndpointGroup`

- Describe an endpoint group for a custom routing accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DescribeCustomRoutingEndpointGroup`
- CLI: `aws globalaccelerator describe-custom-routing-endpoint-group`
- boto3: `describe_custom_routing_endpoint_group` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DescribeCustomRoutingEndpointGroup`

Request (`DescribeCustomRoutingEndpointGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointGroupArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group to describe. |

Response (`DescribeCustomRoutingEndpointGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointGroup` | [CustomRoutingEndpointGroup](shapes-1.md#customroutingendpointgroup) |  | The description of an endpoint group for a custom routing accelerator. |

Errors: [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `DescribeCustomRoutingListener`

- The description of a listener for a custom routing accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DescribeCustomRoutingListener`
- CLI: `aws globalaccelerator describe-custom-routing-listener`
- boto3: `describe_custom_routing_listener` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DescribeCustomRoutingListener`

Request (`DescribeCustomRoutingListenerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the listener to describe. |

Response (`DescribeCustomRoutingListenerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Listener` | [CustomRoutingListener](shapes-1.md#customroutinglistener) |  | The description of a listener for a custom routing accelerator. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `DescribeEndpointGroup`

- Describe an endpoint group.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DescribeEndpointGroup`
- CLI: `aws globalaccelerator describe-endpoint-group`
- boto3: `describe_endpoint_group` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DescribeEndpointGroup`

Request (`DescribeEndpointGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointGroupArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group to describe. |

Response (`DescribeEndpointGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointGroup` | [EndpointGroup](shapes-1.md#endpointgroup) |  | The description of an endpoint group. |

Errors: [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `DescribeListener`

- Describe a listener.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.DescribeListener`
- CLI: `aws globalaccelerator describe-listener`
- boto3: `describe_listener` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:DescribeListener`

Request (`DescribeListenerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the listener to describe. |

Response (`DescribeListenerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Listener` | [Listener](shapes-1.md#listener) |  | The description of a listener. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `ListAccelerators`

- List the accelerators for an Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListAccelerators`
- CLI: `aws globalaccelerator list-accelerators`
- boto3: `list_accelerators` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListAccelerators`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Accelerators`, pageSize `MaxResults`

Request (`ListAcceleratorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The number of Global Accelerator objects that you want to return with this call. The default value is 10. |
| `NextToken` | string | no | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Response (`ListAcceleratorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Accelerators` | list<[Accelerator](shapes-1.md#accelerator)> |  | The list of accelerators for a customer account. |
| `NextToken` | string | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListByoipCidrs`

- Lists the IP address ranges that were specified in calls to [ProvisionByoipCidr](https://docs.aws.amazon.com/global-accelerator/latest/api/ProvisionByoipCidr.html), including the current state and a history of state changes.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListByoipCidrs`
- CLI: `aws globalaccelerator list-byoip-cidrs`
- boto3: `list_byoip_cidrs` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListByoipCidrs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ByoipCidrs`, pageSize `MaxResults`

Request (`ListByoipCidrsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no | length 0..255 | The token for the next page of results. |

Response (`ListByoipCidrsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByoipCidrs` | list<[ByoipCidr](shapes-1.md#byoipcidr)> |  | Information about your address ranges. |
| `NextToken` | string | length 0..255 | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListCrossAccountAttachments`

- List the cross-account attachments that have been created in Global Accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListCrossAccountAttachments`
- CLI: `aws globalaccelerator list-cross-account-attachments`
- boto3: `list_cross_account_attachments` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListCrossAccountAttachments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CrossAccountAttachments`, pageSize `MaxResults`

Request (`ListCrossAccountAttachmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The number of cross-account attachment objects that you want to return with this call. The default value is 10. |
| `NextToken` | string | no | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Response (`ListCrossAccountAttachmentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CrossAccountAttachments` | list<[Attachment](shapes-1.md#attachment)> |  | Information about the cross-account attachments. |
| `NextToken` | string | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListCrossAccountResourceAccounts`

- List the accounts that have cross-account resources.<br>For more information, see [Working with cross-account attachments and resources in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/cross-account-resources.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListCrossAccountResourceAccounts`
- CLI: `aws globalaccelerator list-cross-account-resource-accounts`
- boto3: `list_cross_account_resource_accounts` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListCrossAccountResourceAccounts`

Request (`ListCrossAccountResourceAccountsRequest`):

(no members)

Response (`ListCrossAccountResourceAccountsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceOwnerAwsAccountIds` | list<string> |  | The account IDs of principals (resource owners) in a cross-account attachment who can work with resources listed in the same attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception)

### `ListCrossAccountResources`

- List the cross-account resources available to work with.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListCrossAccountResources`
- CLI: `aws globalaccelerator list-cross-account-resources`
- boto3: `list_cross_account_resources` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListCrossAccountResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CrossAccountResources`, pageSize `MaxResults`

Request (`ListCrossAccountResourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of an accelerator in a cross-account attachment. |
| `ResourceOwnerAwsAccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The account ID of a resource owner in a cross-account attachment. |
| `MaxResults` | integer | no | range 1..100 | The number of cross-account resource objects that you want to return with this call. The default value is 10. |
| `NextToken` | string | no | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Response (`ListCrossAccountResourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CrossAccountResources` | list<[CrossAccountResource](shapes-1.md#crossaccountresource)> |  | The cross-account resources used with an accelerator. |
| `NextToken` | string | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListCustomRoutingAccelerators`

- List the custom routing accelerators for an Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListCustomRoutingAccelerators`
- CLI: `aws globalaccelerator list-custom-routing-accelerators`
- boto3: `list_custom_routing_accelerators` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListCustomRoutingAccelerators`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Accelerators`, pageSize `MaxResults`

Request (`ListCustomRoutingAcceleratorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The number of custom routing Global Accelerator objects that you want to return with this call. The default value is 10. |
| `NextToken` | string | no | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Response (`ListCustomRoutingAcceleratorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Accelerators` | list<[CustomRoutingAccelerator](shapes-1.md#customroutingaccelerator)> |  | The list of custom routing accelerators for a customer account. |
| `NextToken` | string | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListCustomRoutingEndpointGroups`

- List the endpoint groups that are associated with a listener for a custom routing accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListCustomRoutingEndpointGroups`
- CLI: `aws globalaccelerator list-custom-routing-endpoint-groups`
- boto3: `list_custom_routing_endpoint_groups` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListCustomRoutingEndpointGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EndpointGroups`, pageSize `MaxResults`

Request (`ListCustomRoutingEndpointGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the listener to list endpoint groups for. |
| `MaxResults` | integer | no | range 1..100 | The number of endpoint group objects that you want to return with this call. The default value is 10. |
| `NextToken` | string | no | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Response (`ListCustomRoutingEndpointGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointGroups` | list<[CustomRoutingEndpointGroup](shapes-1.md#customroutingendpointgroup)> |  | The list of the endpoint groups associated with a listener for a custom routing accelerator. |
| `NextToken` | string | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `ListCustomRoutingListeners`

- List the listeners for a custom routing accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListCustomRoutingListeners`
- CLI: `aws globalaccelerator list-custom-routing-listeners`
- boto3: `list_custom_routing_listeners` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListCustomRoutingListeners`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Listeners`, pageSize `MaxResults`

Request (`ListCustomRoutingListenersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the accelerator to list listeners for. |
| `MaxResults` | integer | no | range 1..100 | The number of listener objects that you want to return with this call. The default value is 10. |
| `NextToken` | string | no | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Response (`ListCustomRoutingListenersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Listeners` | list<[CustomRoutingListener](shapes-1.md#customroutinglistener)> |  | The list of listeners for a custom routing accelerator. |
| `NextToken` | string | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListCustomRoutingPortMappings`

- Provides a complete mapping from the public accelerator IP address and port to destination EC2 instance IP addresses and ports in the virtual private cloud (VPC) subnet endpoint for a custom routing accelerator. For each subnet endpoint that you add, Global Accelerator creates a new static port mapping for the accelerator. The port mappings don't change after Global Accelerator generates them, so you can retrieve and cache the full mapping on your servers.<br>If you remove a subnet from your accelerator, Global Accelerator removes (reclaims) the port mappings. If you add a subnet to your accelerator, Global Accelerator creates new port mappings (the existing ones don't change). If you add or remove EC2 instances in your subnet, the port mappings don't change, because the mappings are created when you add the subnet to Global Accelerator.<br>The mappings also include a flag for each destination denoting which destination IP addresses and ports are allowed or denied traffic.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListCustomRoutingPortMappings`
- CLI: `aws globalaccelerator list-custom-routing-port-mappings`
- boto3: `list_custom_routing_port_mappings` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListCustomRoutingPortMappings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PortMappings`, pageSize `MaxResults`

Request (`ListCustomRoutingPortMappingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the accelerator to list the custom routing port mappings for. |
| `EndpointGroupArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group to list the custom routing port mappings for. |
| `MaxResults` | integer | no | range 1..20000 | The number of destination port mappings that you want to return with this call. The default value is 10. |
| `NextToken` | string | no | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Response (`ListCustomRoutingPortMappingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PortMappings` | list<[PortMapping](shapes-1.md#portmapping)> |  | The port mappings for a custom routing accelerator. |
| `NextToken` | string | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListCustomRoutingPortMappingsByDestination`

- List the port mappings for a specific EC2 instance (destination) in a VPC subnet endpoint. The response is the mappings for one destination IP address. This is useful when your subnet endpoint has mappings that span multiple custom routing accelerators in your account, or for scenarios where you only want to list the port mappings for a specific destination instance.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListCustomRoutingPortMappingsByDestination`
- CLI: `aws globalaccelerator list-custom-routing-port-mappings-by-destination`
- boto3: `list_custom_routing_port_mappings_by_destination` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListCustomRoutingPortMappingsByDestination`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DestinationPortMappings`, pageSize `MaxResults`

Request (`ListCustomRoutingPortMappingsByDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointId` | string | yes | length 0..255 | The ID for the virtual private cloud (VPC) subnet. |
| `DestinationAddress` | string | yes | length 0..255 | The endpoint IP address in a virtual private cloud (VPC) subnet for which you want to receive back port mappings. |
| `MaxResults` | integer | no | range 1..20000 | The number of destination port mappings that you want to return with this call. The default value is 10. |
| `NextToken` | string | no | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Response (`ListCustomRoutingPortMappingsByDestinationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DestinationPortMappings` | list<[DestinationPortMapping](shapes-1.md#destinationportmapping)> |  | The port mappings for the endpoint IP address that you specified in the request. |
| `NextToken` | string | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Errors: [`EndpointNotFoundException`](shapes-1.md#endpointnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListEndpointGroups`

- List the endpoint groups that are associated with a listener.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListEndpointGroups`
- CLI: `aws globalaccelerator list-endpoint-groups`
- boto3: `list_endpoint_groups` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListEndpointGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EndpointGroups`, pageSize `MaxResults`

Request (`ListEndpointGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the listener. |
| `MaxResults` | integer | no | range 1..100 | The number of endpoint group objects that you want to return with this call. The default value is 10. |
| `NextToken` | string | no | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Response (`ListEndpointGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointGroups` | list<[EndpointGroup](shapes-1.md#endpointgroup)> |  | The list of the endpoint groups associated with a listener. |
| `NextToken` | string | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `ListListeners`

- List the listeners for an accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListListeners`
- CLI: `aws globalaccelerator list-listeners`
- boto3: `list_listeners` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListListeners`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Listeners`, pageSize `MaxResults`

Request (`ListListenersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the accelerator for which you want to list listener objects. |
| `MaxResults` | integer | no | range 1..100 | The number of listener objects that you want to return with this call. The default value is 10. |
| `NextToken` | string | no | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Response (`ListListenersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Listeners` | list<[Listener](shapes-1.md#listener)> |  | The list of listeners for an accelerator. |
| `NextToken` | string | length 0..255 | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListTagsForResource`

- List all tags for an accelerator.<br>For more information, see [Tagging in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/tagging-in-global-accelerator.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ListTagsForResource`
- CLI: `aws globalaccelerator list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the accelerator to list tags for. An ARN uniquely identifies an accelerator. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | Root level tag for the Tags parameters. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`AttachmentNotFoundException`](shapes-1.md#attachmentnotfoundexception), [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `ProvisionByoipCidr`

- Provisions an IP address range to use with your Amazon Web Services resources through bring your own IP addresses (BYOIP) and creates a corresponding address pool. After the address range is provisioned, it is ready to be advertised using [AdvertiseByoipCidr](https://docs.aws.amazon.com/global-accelerator/latest/api/AdvertiseByoipCidr.html).<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.ProvisionByoipCidr`
- CLI: `aws globalaccelerator provision-byoip-cidr`
- boto3: `provision_byoip_cidr` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:ProvisionByoipCidr`

Request (`ProvisionByoipCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes | length 0..255 | The public IPv4 address range, in CIDR notation. The most specific IP prefix that you can specify is /24. The address range cannot overlap with another address range that you've brought to this Amazon Web Services Region or another Region.<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide. |
| `CidrAuthorizationContext` | [CidrAuthorizationContext](shapes-1.md#cidrauthorizationcontext) | yes |  | A signed document that proves that you are authorized to bring the specified IP address range to Amazon using BYOIP. |

Response (`ProvisionByoipCidrResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByoipCidr` | [ByoipCidr](shapes-1.md#byoipcidr) |  | Information about the address range. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IncorrectCidrStateException`](shapes-1.md#incorrectcidrstateexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `RemoveCustomRoutingEndpoints`

- Remove endpoints from a custom routing accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.RemoveCustomRoutingEndpoints`
- CLI: `aws globalaccelerator remove-custom-routing-endpoints`
- boto3: `remove_custom_routing_endpoints` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:RemoveCustomRoutingEndpoints`

Request (`RemoveCustomRoutingEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointIds` | list<string> | yes |  | The IDs for the endpoints. For custom routing accelerators, endpoint IDs are the virtual private cloud (VPC) subnet IDs. |
| `EndpointGroupArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group to remove endpoints from. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`EndpointNotFoundException`](shapes-1.md#endpointnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `RemoveEndpoints`

- Remove endpoints from an endpoint group.<br>The `RemoveEndpoints` API operation is the recommended option for removing endpoints. The alternative is to remove endpoints by updating an endpoint group by using the [UpdateEndpointGroup](https://docs.aws.amazon.com/global-accelerator/latest/api/API_UpdateEndpointGroup.html) API operation. There are two advantages to using `RemoveEndpoints` to remove endpoints instead:<br>- It's more convenient, because you only need to specify the endpoints that you want to remove. With the `UpdateEndpointGroup` API operation, you must specify all of the endpoints in the endpoint group except the ones that you want to remove from the group.<br>- It's faster, because Global Accelerator doesn't need to resolve any endpoints. With the `UpdateEndpointGroup` API operation, Global Accelerator must resolve all of the endpoints that remain in the group.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.RemoveEndpoints`
- CLI: `aws globalaccelerator remove-endpoints`
- boto3: `remove_endpoints` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:RemoveEndpoints`, `globalaccelerator:UpdateEndpointGroup`

Request (`RemoveEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointIdentifiers` | list<[EndpointIdentifier](shapes-1.md#endpointidentifier)> | yes | length 1..10 | The identifiers of the endpoints that you want to remove. |
| `EndpointGroupArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `TagResource`

- Add tags to an accelerator resource.<br>For more information, see [Tagging in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/tagging-in-global-accelerator.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.TagResource`
- CLI: `aws globalaccelerator tag-resource`
- boto3: `tag_resource` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the Global Accelerator resource to add tags to. An ARN uniquely identifies a resource. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The tags to add to a resource. A tag consists of a key and a value that you define. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `UntagResource`

- Remove tags from a Global Accelerator resource. When you specify a tag key, the action removes both that key and its associated value. The operation succeeds even if you attempt to remove tags from an accelerator that was already removed.<br>For more information, see [Tagging in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/tagging-in-global-accelerator.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.UntagResource`
- CLI: `aws globalaccelerator untag-resource`
- boto3: `untag_resource` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the Global Accelerator resource to remove tags from. An ARN uniquely identifies a resource. |
| `TagKeys` | list<string> | yes | length 0..200 | The tag key pairs that you want to remove from the specified resources. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

### `UpdateAccelerator`

- Update an accelerator to make changes, such as the following:<br>- Change the name of the accelerator.<br>- Disable the accelerator so that it no longer accepts or routes traffic, or so that you can delete it.<br>- Enable the accelerator, if it is disabled.<br>- Change the IP address type to dual-stack if it is IPv4, or change the IP address type to IPv4 if it's dual-stack.<br>Be aware that static IP addresses remain assigned to your accelerator for as long as it exists, even if you disable the accelerator and it no longer accepts or routes traffic. However, when you delete the accelerator, you lose the static IP addresses that are assigned to it, so you can no longer route traffic by using them.<br>Important:<br>Global Accelerator is a global service that supports endpoints in multiple Amazon Web Services Regions but you must specify the US West (Oregon) Region to create, update, or otherwise work with accelerators. That is, for example, specify `--region us-west-2` on Amazon Web Services CLI commands.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.UpdateAccelerator`
- CLI: `aws globalaccelerator update-accelerator`
- boto3: `update_accelerator` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:UpdateAccelerator`

Request (`UpdateAcceleratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the accelerator to update. |
| `Name` | string | no | length 0..255 | The name of the accelerator. The name can have a maximum of 64 characters, must contain only alphanumeric characters, periods (.), or hyphens (-), and must not begin or end with a hyphen or period. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type that an accelerator supports. For a standard accelerator, the value can be IPV4 or DUAL_STACK. |
| `IpAddresses` | list<string> | no | length 0..2 | The IP addresses for an accelerator. Specify one or two IPv4 addresses. Do not include the /32 suffix.<br>You can update IP addresses only for an accelerator that you created with at least one BYOIP address. You can't update an accelerator that has only IP addresses provided by Global Accelerator to use BYOIP addresses. Instead, create a new accelerator with your BYOIP addresses.<br>For more information, see [Update an accelerator to change your IP addresses](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.update-accelerator.html) in the Global Accelerator Developer Guide. |
| `Enabled` | boolean | no |  | Indicates whether an accelerator is enabled. The value is true or false. The default value is true.<br>If the value is set to true, the accelerator cannot be deleted. If set to false, the accelerator can be deleted. |

Response (`UpdateAcceleratorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Accelerator` | [Accelerator](shapes-1.md#accelerator) |  | Information about the updated accelerator. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `UpdateAcceleratorAttributes`

- Update the attributes for an accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.UpdateAcceleratorAttributes`
- CLI: `aws globalaccelerator update-accelerator-attributes`
- boto3: `update_accelerator_attributes` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:UpdateAcceleratorAttributes`

Request (`UpdateAcceleratorAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the accelerator that you want to update. |
| `FlowLogsEnabled` | boolean | no |  | Update whether flow logs are enabled. The default value is false. If the value is true, `FlowLogsS3Bucket` and `FlowLogsS3Prefix` must be specified.<br>For more information, see [Flow Logs](https://docs.aws.amazon.com/global-accelerator/latest/dg/monitoring-global-accelerator.flow-logs.html) in the Global Accelerator Developer Guide. |
| `FlowLogsS3Bucket` | string | no | length 0..255 | The name of the Amazon S3 bucket for the flow logs. Attribute is required if `FlowLogsEnabled` is `true`. The bucket must exist and have a bucket policy that grants Global Accelerator permission to write to the bucket. |
| `FlowLogsS3Prefix` | string | no | length 0..255 | Update the prefix for the location in the Amazon S3 bucket for the flow logs. Attribute is required if `FlowLogsEnabled` is `true`.<br>If you specify slash (/) for the S3 bucket prefix, the log file bucket folder structure will include a double slash (//), like the following:<br>s3-bucket_name//AWSLogs/aws_account_id |

Response (`UpdateAcceleratorAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AcceleratorAttributes` | [AcceleratorAttributes](shapes-1.md#acceleratorattributes) |  | Updated attributes for the accelerator. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `UpdateCrossAccountAttachment`

- Update a cross-account attachment to add or remove principals or resources. When you update an attachment to remove a principal (account ID or accelerator) or a resource, Global Accelerator revokes the permission for specific resources.<br>For more information, see [Working with cross-account attachments and resources in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/cross-account-resources.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.UpdateCrossAccountAttachment`
- CLI: `aws globalaccelerator update-cross-account-attachment`
- boto3: `update_cross_account_attachment` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:UpdateCrossAccountAttachment`

Request (`UpdateCrossAccountAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachmentArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the cross-account attachment to update. |
| `Name` | string | no | length 0..64; pattern `^[\S\s]+$` | The name of the cross-account attachment. |
| `AddPrincipals` | list<string> | no |  | The principals to add to the cross-account attachment. A principal is an account or the Amazon Resource Name (ARN) of an accelerator that the attachment gives permission to work with resources from another account. The resources are also listed in the attachment.<br>To add more than one principal, separate the account numbers or accelerator ARNs, or both, with commas. |
| `RemovePrincipals` | list<string> | no |  | The principals to remove from the cross-account attachment. A principal is an account or the Amazon Resource Name (ARN) of an accelerator that the attachment gives permission to work with resources from another account. The resources are also listed in the attachment.<br>To remove more than one principal, separate the account numbers or accelerator ARNs, or both, with commas. |
| `AddResources` | list<[Resource](shapes-1.md#resource)> | no |  | The resources to add to the cross-account attachment. A resource listed in a cross-account attachment can be used with an accelerator by the principals that are listed in the attachment.<br>To add more than one resource, separate the resource ARNs with commas. |
| `RemoveResources` | list<[Resource](shapes-1.md#resource)> | no |  | The resources to remove from the cross-account attachment. A resource listed in a cross-account attachment can be used with an accelerator by the principals that are listed in the attachment.<br>To remove more than one resource, separate the resource ARNs with commas. |

Response (`UpdateCrossAccountAttachmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CrossAccountAttachment` | [Attachment](shapes-1.md#attachment) |  | Information about the updated cross-account attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AttachmentNotFoundException`](shapes-1.md#attachmentnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `UpdateCustomRoutingAccelerator`

- Update a custom routing accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.UpdateCustomRoutingAccelerator`
- CLI: `aws globalaccelerator update-custom-routing-accelerator`
- boto3: `update_custom_routing_accelerator` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:UpdateCustomRoutingAccelerator`

Request (`UpdateCustomRoutingAcceleratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the accelerator to update. |
| `Name` | string | no | length 0..255 | The name of the accelerator. The name can have a maximum of 64 characters, must contain only alphanumeric characters, periods (.), or hyphens (-), and must not begin or end with a hyphen or period. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type that an accelerator supports. For a custom routing accelerator, the value must be IPV4. |
| `IpAddresses` | list<string> | no | length 0..2 | The IP addresses for an accelerator. |
| `Enabled` | boolean | no |  | Indicates whether an accelerator is enabled. The value is true or false. The default value is true.<br>If the value is set to true, the accelerator cannot be deleted. If set to false, the accelerator can be deleted. |

Response (`UpdateCustomRoutingAcceleratorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Accelerator` | [CustomRoutingAccelerator](shapes-1.md#customroutingaccelerator) |  | Information about the updated custom routing accelerator. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `UpdateCustomRoutingAcceleratorAttributes`

- Update the attributes for a custom routing accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.UpdateCustomRoutingAcceleratorAttributes`
- CLI: `aws globalaccelerator update-custom-routing-accelerator-attributes`
- boto3: `update_custom_routing_accelerator_attributes` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:UpdateCustomRoutingAcceleratorAttributes`

Request (`UpdateCustomRoutingAcceleratorAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the custom routing accelerator to update attributes for. |
| `FlowLogsEnabled` | boolean | no |  | Update whether flow logs are enabled. The default value is false. If the value is true, `FlowLogsS3Bucket` and `FlowLogsS3Prefix` must be specified.<br>For more information, see [Flow logs](https://docs.aws.amazon.com/global-accelerator/latest/dg/monitoring-global-accelerator.flow-logs.html) in the Global Accelerator Developer Guide. |
| `FlowLogsS3Bucket` | string | no | length 0..255 | The name of the Amazon S3 bucket for the flow logs. Attribute is required if `FlowLogsEnabled` is `true`. The bucket must exist and have a bucket policy that grants Global Accelerator permission to write to the bucket. |
| `FlowLogsS3Prefix` | string | no | length 0..255 | Update the prefix for the location in the Amazon S3 bucket for the flow logs. Attribute is required if `FlowLogsEnabled` is `true`.<br>If you specify slash (/) for the S3 bucket prefix, the log file bucket folder structure will include a double slash (//), like the following:<br>DOC-EXAMPLE-BUCKET//AWSLogs/aws_account_id |

Response (`UpdateCustomRoutingAcceleratorAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AcceleratorAttributes` | [CustomRoutingAcceleratorAttributes](shapes-1.md#customroutingacceleratorattributes) |  | Updated custom routing accelerator. |

Errors: [`AcceleratorNotFoundException`](shapes-1.md#acceleratornotfoundexception), [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`TransactionInProgressException`](shapes-1.md#transactioninprogressexception)

### `UpdateCustomRoutingListener`

- Update a listener for a custom routing accelerator.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.UpdateCustomRoutingListener`
- CLI: `aws globalaccelerator update-custom-routing-listener`
- boto3: `update_custom_routing_listener` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:UpdateCustomRoutingListener`

Request (`UpdateCustomRoutingListenerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the listener to update. |
| `PortRanges` | list<[PortRange](shapes-1.md#portrange)> | yes | length 1..10 | The updated port range to support for connections from clients to your accelerator. If you remove ports that are currently being used by a subnet endpoint, the call fails.<br>Separately, you set port ranges for endpoints. For more information, see [About endpoints for custom routing accelerators](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-custom-routing-endpoints.html). |

Response (`UpdateCustomRoutingListenerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Listener` | [CustomRoutingListener](shapes-1.md#customroutinglistener) |  | Information for the updated listener for a custom routing accelerator. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidPortRangeException`](shapes-1.md#invalidportrangeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `UpdateEndpointGroup`

- Update an endpoint group. A resource must be valid and active when you add it as an endpoint.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.UpdateEndpointGroup`
- CLI: `aws globalaccelerator update-endpoint-group`
- boto3: `update_endpoint_group` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:UpdateEndpointGroup`

Request (`UpdateEndpointGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointGroupArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group. |
| `EndpointConfigurations` | list<[EndpointConfiguration](shapes-1.md#endpointconfiguration)> | no | length 0..10 | The list of endpoint objects. A resource must be valid and active when you add it as an endpoint. |
| `TrafficDialPercentage` | float | no | range 0..100 | The percentage of traffic to send to an Amazon Web Services Region. Additional traffic is distributed to other endpoint groups for this listener.<br>Use this action to increase (dial up) or decrease (dial down) traffic to a specific Region. The percentage is applied to the traffic that would otherwise have been routed to the Region based on optimal routing.<br>The default value is 100. |
| `HealthCheckPort` | integer | no | range 1..65535 | The port that Global Accelerator uses to check the health of endpoints that are part of this endpoint group. The default port is the listener port that this endpoint group is associated with. If the listener port is a list of ports, Global Accelerator uses the first port in the list. |
| `HealthCheckProtocol` | [HealthCheckProtocol](shapes-1.md#healthcheckprotocol) | no |  | The protocol that Global Accelerator uses to check the health of endpoints that are part of this endpoint group. The default value is TCP. |
| `HealthCheckPath` | string | no | length 0..255; pattern `^/[-a-zA-Z0-9@:%_\\+.~#?&/=]*$` | If the protocol is HTTP/S, then this specifies the path that is the destination for health check targets. The default value is slash (/). |
| `HealthCheckIntervalSeconds` | integer | no | range 10..30 | The time—10 seconds or 30 seconds—between each health check for an endpoint. The default value is 30. |
| `ThresholdCount` | integer | no | range 1..10 | The number of consecutive health checks required to set the state of a healthy endpoint to unhealthy, or to set an unhealthy endpoint to healthy. The default value is 3. |
| `PortOverrides` | list<[PortOverride](shapes-1.md#portoverride)> | no | length 0..10 | Override specific listener ports used to route traffic to endpoints that are part of this endpoint group. For example, you can create a port override in which the listener receives user traffic on ports 80 and 443, but your accelerator routes that traffic to ports 1080 and 1443, respectively, on the endpoints.<br>For more information, see [Overriding listener ports](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoint-groups-port-override.html) in the Global Accelerator Developer Guide. |

Response (`UpdateEndpointGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointGroup` | [EndpointGroup](shapes-1.md#endpointgroup) |  | The information about the endpoint group that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EndpointGroupNotFoundException`](shapes-1.md#endpointgroupnotfoundexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `UpdateListener`

- Update a listener.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.UpdateListener`
- CLI: `aws globalaccelerator update-listener`
- boto3: `update_listener` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:UpdateListener`

Request (`UpdateListenerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes | length 0..255 | The Amazon Resource Name (ARN) of the listener to update. |
| `PortRanges` | list<[PortRange](shapes-1.md#portrange)> | no | length 1..10 | The updated list of port ranges for the connections from clients to the accelerator. |
| `Protocol` | [Protocol](shapes-1.md#protocol) | no |  | The updated protocol for the connections from clients to the accelerator. |
| `ClientAffinity` | [ClientAffinity](shapes-1.md#clientaffinity) | no |  | Client affinity lets you direct all requests from a user to the same endpoint, if you have stateful applications, regardless of the port and protocol of the client request. Client affinity gives you control over whether to always route each client to the same specific endpoint.<br>Global Accelerator uses a consistent-flow hashing algorithm to choose the optimal endpoint for a connection. If client affinity is `NONE`, Global Accelerator uses the "five-tuple" (5-tuple) properties—source IP address, source port, destination IP address, destination port, and protocol—to select the hash value, and then chooses the best endpoint. However, with this setting, if someone uses different ports to connect to Global Accelerator, their connections might not be always routed to the same endpoint because the hash value changes.<br>If you want a given client to always be routed to the same endpoint, set client affinity to `SOURCE_IP` instead. When you use the `SOURCE_IP` setting, Global Accelerator uses the "two-tuple" (2-tuple) properties— source (client) IP address and destination IP address—to select the hash value.<br>The default value is `NONE`. |

Response (`UpdateListenerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Listener` | [Listener](shapes-1.md#listener) |  | Information for the updated listener. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception), [`InvalidPortRangeException`](shapes-1.md#invalidportrangeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `WithdrawByoipCidr`

- Stops advertising an address range that is provisioned as an address pool. You can perform this operation at most once every 10 seconds, even if you specify different address ranges each time.<br>It can take a few minutes before traffic to the specified addresses stops routing to Amazon Web Services because of propagation delays.<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: GlobalAccelerator_V20180706.WithdrawByoipCidr`
- CLI: `aws globalaccelerator withdraw-byoip-cidr`
- boto3: `withdraw_byoip_cidr` (client `globalaccelerator`)
- IAM actions: `globalaccelerator:WithdrawByoipCidr`

Request (`WithdrawByoipCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes | length 0..255 | The address range, in CIDR notation.<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide. |

Response (`WithdrawByoipCidrResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByoipCidr` | [ByoipCidr](shapes-1.md#byoipcidr) |  | Information about the BYOIP address pool. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ByoipCidrNotFoundException`](shapes-1.md#byoipcidrnotfoundexception), [`IncorrectCidrStateException`](shapes-1.md#incorrectcidrstateexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidArgumentException`](shapes-1.md#invalidargumentexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/global-accelerator/service/2018-08-08/global-accelerator-2018-08-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_globalaccelerator.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/globalaccelerator/2018-08-08/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/globalaccelerator/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

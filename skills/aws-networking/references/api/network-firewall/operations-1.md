---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json
---

# AWS Network Firewall operations (network-firewall) (part 1/2)

## Signature / Usage

Operations of `network-firewall` (sdkId `Network Firewall`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptNetworkFirewallTransitGatewayAttachment`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: NetworkFirewall_20201112.AcceptNetworkFirewallTransitGatewayAttachment
```

## Options / Props

### `AcceptNetworkFirewallTransitGatewayAttachment`

- Accepts a transit gateway attachment request for Network Firewall. When you accept the attachment request, Network Firewall creates the necessary routing components to enable traffic flow between the transit gateway and firewall endpoints.<br>You must accept a transit gateway attachment to complete the creation of a transit gateway-attached firewall, unless auto-accept is enabled on the transit gateway. After acceptance, use DescribeFirewall to verify the firewall status.<br>To reject an attachment instead of accepting it, use RejectNetworkFirewallTransitGatewayAttachment.<br>Note:<br>It can take several minutes for the attachment acceptance to complete and the firewall to become available.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.AcceptNetworkFirewallTransitGatewayAttachment`
- CLI: `aws network-firewall accept-network-firewall-transit-gateway-attachment`
- boto3: `accept_network_firewall_transit_gateway_attachment` (client `network-firewall`)
- IAM actions: `network-firewall:AcceptNetworkFirewallTransitGatewayAttachment`

Request (`AcceptNetworkFirewallTransitGatewayAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes | length 1..128; pattern `^tgw-attach-[0-9a-z]+$` | Required. The unique identifier of the transit gateway attachment to accept. This ID is returned in the response when creating a transit gateway-attached firewall. |

Response (`AcceptNetworkFirewallTransitGatewayAttachmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayAttachmentId` | string | length 1..128; pattern `^tgw-attach-[0-9a-z]+$` | The unique identifier of the transit gateway attachment that was accepted. |
| `TransitGatewayAttachmentStatus` | [TransitGatewayAttachmentStatus](shapes-2.md#transitgatewayattachmentstatus) |  | The current status of the transit gateway attachment. Valid values are:<br>- `CREATING` - The attachment is being created<br>- `DELETING` - The attachment is being deleted<br>- `DELETED` - The attachment has been deleted<br>- `FAILED` - The attachment creation has failed and cannot be recovered<br>- `ERROR` - The attachment is in an error state that might be recoverable<br>- `READY` - The attachment is active and processing traffic<br>- `PENDING_ACCEPTANCE` - The attachment is waiting to be accepted<br>- `REJECTING` - The attachment is in the process of being rejected<br>- `REJECTED` - The attachment has been rejected |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `AssociateAvailabilityZones`

- Associates the specified Availability Zones with a transit gateway-attached firewall. For each Availability Zone, Network Firewall creates a firewall endpoint to process traffic. You can specify one or more Availability Zones where you want to deploy the firewall.<br>After adding Availability Zones, you must update your transit gateway route tables to direct traffic through the new firewall endpoints. Use DescribeFirewall to monitor the status of the new endpoints.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.AssociateAvailabilityZones`
- CLI: `aws network-firewall associate-availability-zones`
- boto3: `associate_availability_zones` (client `network-firewall`)
- IAM actions: `network-firewall:AssociateAvailabilityZones`

Request (`AssociateAvailabilityZonesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `AvailabilityZoneMappings` | list<[AvailabilityZoneMapping](shapes-1.md#availabilityzonemapping)> | yes |  | Required. The Availability Zones where you want to create firewall endpoints. You must specify at least one Availability Zone. |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | The type of firewall that the request targets. Network Firewall supports the following firewall types:<br>- `IGW_FIREWALL` - An internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC.<br>- `FIREWALL` - A standard Network Firewall firewall.<br>If you specify the firewall ARN, the type must match the resource type in the ARN. If you specify only the firewall name, Network Firewall uses this value to identify the firewall. If you don't specify a type, the default is `FIREWALL`. |

Response (`AssociateAvailabilityZonesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `AvailabilityZoneMappings` | list<[AvailabilityZoneMapping](shapes-1.md#availabilityzonemapping)> |  | The Availability Zones where Network Firewall created firewall endpoints. Each mapping specifies an Availability Zone where the firewall processes traffic. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |

Errors: [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `AssociateFirewallPolicy`

- Associates a FirewallPolicy to a Firewall.<br>A firewall policy defines how to monitor and manage your VPC network traffic, using a collection of inspection rule groups and other settings. Each firewall requires one firewall policy association, and you can use the same firewall policy for multiple firewalls.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.AssociateFirewallPolicy`
- CLI: `aws network-firewall associate-firewall-policy`
- boto3: `associate_firewall_policy` (client `network-firewall`)
- IAM actions: `network-firewall:AssociateFirewallPolicy`

Request (`AssociateFirewallPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallPolicyArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall policy. |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | The type of firewall that the request targets. Network Firewall supports the following firewall types:<br>- `IGW_FIREWALL` - An internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC.<br>- `FIREWALL` - A standard Network Firewall firewall.<br>If you specify the firewall ARN, the type must match the resource type in the ARN. If you specify only the firewall name, Network Firewall uses this value to identify the firewall. If you don't specify a type, the default is `FIREWALL`. |

Response (`AssociateFirewallPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `FirewallPolicyArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall policy. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `AssociateSubnets`

- Associates the specified subnets in the Amazon VPC to the firewall. You can specify one subnet for each of the Availability Zones that the VPC spans.<br>This request creates an Network Firewall firewall endpoint in each of the subnets. To enable the firewall's protections, you must also modify the VPC's route tables for each subnet's Availability Zone, to redirect the traffic that's coming into and going out of the zone through the firewall endpoint.<br>For a proxy mode firewall, use this operation to add Availability Zones to the firewall. For each subnet, specify a NAT gateway in `NatGatewayCreateMappings` in the same Availability Zone. You can't add an Availability Zone that the firewall already uses. The firewall keeps working in its other Availability Zones while Network Firewall sets up the new one. If Network Firewall can't set up the new Availability Zone, it removes the Availability Zone from the firewall. It also deletes the NAT gateway that it created there. The Availability Zone's `Attachment` status shows the reason. You can then add the Availability Zone again.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.AssociateSubnets`
- CLI: `aws network-firewall associate-subnets`
- boto3: `associate_subnets` (client `network-firewall`)
- IAM actions: `network-firewall:AssociateSubnets`

Request (`AssociateSubnetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `SubnetMappings` | list<[SubnetMapping](shapes-2.md#subnetmapping)> | yes |  | The IDs of the subnets that you want to associate with the firewall. |
| `NatGatewayCreateMappings` | list<[NatGatewayCreateMapping](shapes-1.md#natgatewaycreatemapping)> | no | length 1..20 | The NAT gateways that Network Firewall creates for the Availability Zones that you add to a proxy mode firewall. For a proxy mode firewall, you must specify one mapping for each Availability Zone in `SubnetMappings`, and no other Availability Zones. Each NAT gateway subnet must be in the firewall's VPC and can't be one of the firewall endpoint subnets.<br>You can't specify this for a firewall that isn't a proxy mode firewall. |

Response (`AssociateSubnetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `SubnetMappings` | list<[SubnetMapping](shapes-2.md#subnetmapping)> |  | The IDs of the subnets that are associated with the firewall. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |

Errors: [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateContainerAssociation`

- Creates a Network Firewall container association. The association monitors container lifecycle events in your Amazon ECS or Amazon EKS clusters and resolves running container addresses for use in firewall rules.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.CreateContainerAssociation`
- CLI: `aws network-firewall create-container-association`
- boto3: `create_container_association` (client `network-firewall`)
- IAM actions: `network-firewall:CreateContainerAssociation`, `network-firewall:TagResource`

Request (`CreateContainerAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerAssociationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the container association. You can't change the name of a container association after you create it. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the container association. |
| `Type` | [ContainerMonitoringType](shapes-1.md#containermonitoringtype) | yes |  | The type of containers to monitor. You can't change the container type after creation. Valid values:<br>- `ECS` - Amazon Elastic Container Service<br>- `EKS` - Amazon Elastic Kubernetes Service |
| `ContainerMonitoringConfigurations` | list<[ContainerMonitoringConfiguration](shapes-1.md#containermonitoringconfiguration)> | yes |  | The monitoring configurations for the container association. Each configuration specifies an Amazon ECS or Amazon EKS cluster to monitor and optional attribute filters to narrow which containers are tracked. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |

Response (`CreateContainerAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContainerAssociationName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the container association. |
| `ContainerAssociationArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the container association. |
| `Description` | string | length 0..512; pattern `^.*$` | A description of the container association. |
| `Type` | [ContainerMonitoringType](shapes-1.md#containermonitoringtype) |  | The container type. Valid values:<br>- `ECS` - Amazon Elastic Container Service<br>- `EKS` - Amazon Elastic Kubernetes Service |
| `ContainerMonitoringConfigurations` | list<[ContainerMonitoringConfiguration](shapes-1.md#containermonitoringconfiguration)> |  | The monitoring configurations for the container association. |
| `Status` | [ContainerAssociationStatus](shapes-1.md#containerassociationstatus) |  | The current status of the container association. For a new container association, the status is `CREATING`. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | length 1..200 | The key:value pairs to associate with the resource. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the container association. The token marks the state of the container association resource at the time of the request.<br>To make changes to the container association, you provide the token in your request. Network Firewall uses the token to ensure that the container association hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the container association again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |

Errors: [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateFirewall`

- Creates an Network Firewall Firewall and accompanying FirewallStatus for a VPC.<br>The firewall defines the configuration settings for an Network Firewall firewall. The settings that you can define at creation include the firewall policy, the subnets in your VPC to use for the firewall endpoints, and any tags that are attached to the firewall Amazon Web Services resource.<br>After you create a firewall, you can provide additional settings, like the logging configuration.<br>To update the settings for a firewall, you use the operations that apply to the settings themselves, for example UpdateLoggingConfiguration, AssociateSubnets, and UpdateFirewallDeleteProtection.<br>To manage a firewall's tags, use the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and UntagResource.<br>To retrieve information about firewalls, use ListFirewalls and DescribeFirewall.<br>To generate a report on the last 30 days of traffic monitored by a firewall, use StartAnalysisReport.<br>To create a proxy mode firewall, specify `VpcEndpoint` and `NatGatewayCreateMappings` instead of `VpcId` and `SubnetMappings`. A proxy mode firewall is an explicit forward proxy. Your clients send HTTP and HTTPS proxy requests to the firewall's proxy DNS name, which `DescribeFirewall` returns in each Availability Zone's `Attachment`. The firewall evaluates proxy traffic with the stateful rules in its firewall policy, and sends allowed traffic out through the NAT gateway in the same Availability Zone. Your clients don't need route table changes. In each Availability Zone, the firewall has one endpoint and one NAT gateway, which Network Firewall creates for you.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.CreateFirewall`
- CLI: `aws network-firewall create-firewall`
- boto3: `create_firewall` (client `network-firewall`)
- IAM actions: `network-firewall:AssociateFirewallPolicy`, `network-firewall:CreateFirewall`, `network-firewall:TagResource`

Request (`CreateFirewallRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `FirewallPolicyArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the FirewallPolicy that you want to use for the firewall. |
| `VpcId` | string | no | length 1..128; pattern `^vpc-[0-9a-f]+$` | The unique identifier of the VPC where Network Firewall should create the firewall.<br>You can't change this setting after you create the firewall. |
| `SubnetMappings` | list<[SubnetMapping](shapes-2.md#subnetmapping)> | no |  | The public subnets to use for your Network Firewall firewalls. Each subnet must belong to a different Availability Zone in the VPC. Network Firewall creates a firewall endpoint in each subnet. |
| `DeleteProtection` | boolean | no | model default `false` | A flag indicating whether it is possible to delete the firewall. A setting of `TRUE` indicates that the firewall is protected against deletion. Use this setting to protect against accidentally deleting a firewall that is in use. When you create a firewall, the operation initializes this flag to `TRUE`. |
| `SubnetChangeProtection` | boolean | no | model default `false` | A setting indicating whether the firewall is protected against changes to the subnet associations. Use this setting to protect against accidentally modifying the subnet associations for a firewall that is in use. When you create a firewall, the operation initializes this setting to `TRUE`. |
| `FirewallPolicyChangeProtection` | boolean | no | model default `false` | A setting indicating whether the firewall is protected against a change to the firewall policy association. Use this setting to protect against accidentally modifying the firewall policy for a firewall that is in use. When you create a firewall, the operation initializes this setting to `TRUE`. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the firewall. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains settings for encryption of your firewall resources. |
| `EnabledAnalysisTypes` | list<[EnabledAnalysisType](shapes-1.md#enabledanalysistype)> | no |  | An optional setting indicating the specific traffic analysis types to enable on the firewall. |
| `TransitGatewayId` | string | no | length 1..128; pattern `^tgw-[0-9a-z]+$` | Required when creating a transit gateway-attached firewall. The unique identifier of the transit gateway to attach to this firewall. You can provide either a transit gateway from your account or one that has been shared with you through Resource Access Manager.<br>Important:<br>After creating the firewall, you cannot change the transit gateway association. To use a different transit gateway, you must create a new firewall.<br>For information about creating firewalls, see CreateFirewall. For specific guidance about transit gateway-attached firewalls, see [Considerations for transit gateway-attached firewalls](https://docs.aws.amazon.com/network-firewall/latest/developerguide/tgw-firewall-considerations.html) in the Network Firewall Developer Guide. |
| `AvailabilityZoneMappings` | list<[AvailabilityZoneMapping](shapes-1.md#availabilityzonemapping)> | no |  | Required. The Availability Zones where you want to create firewall endpoints for a transit gateway-attached firewall. You must specify at least one Availability Zone. Consider enabling the firewall in every Availability Zone where you have workloads to maintain Availability Zone isolation.<br>You can modify Availability Zones later using AssociateAvailabilityZones or DisassociateAvailabilityZones, but this may briefly disrupt traffic. The `AvailabilityZoneChangeProtection` setting controls whether you can make these modifications. |
| `AvailabilityZoneChangeProtection` | boolean | no | model default `false` | Optional. A setting indicating whether the firewall is protected against changes to its Availability Zone configuration. When set to `TRUE`, you cannot add or remove Availability Zones without first disabling this protection using UpdateAvailabilityZoneChangeProtection.<br>Default value: `FALSE` |
| `IgwFirewallConfiguration` | [IgwFirewallConfiguration](shapes-1.md#igwfirewallconfiguration) | no |  | Settings that make this firewall an internet gateway firewall. An internet gateway firewall inspects all traffic between a VPC and its internet gateway, without changes to your subnets or route tables. Amazon Web Services Network Security Manager creates and manages internet gateway firewalls on your behalf, so you don't include this setting when you create a standard Network Firewall firewall.<br>When this setting is present, `FirewallName` must equal the `VpcId`, `AvailabilityZoneMappings` is required and must use Availability Zone IDs, and you can't specify `SubnetMappings` or a transit gateway. |
| `NatGatewayCreateMappings` | list<[NatGatewayCreateMapping](shapes-1.md#natgatewaycreatemapping)> | no | length 1..20 | The NAT gateways that Network Firewall creates for a proxy mode firewall, one for each Availability Zone. When you specify this, you create a proxy mode firewall. Destinations see the IP address of the NAT gateway in the client's Availability Zone as the source of the traffic.<br>Specify one mapping for each Availability Zone in `VpcEndpoint`, and no other Availability Zones. Each NAT gateway subnet must be in the `VpcEndpoint` VPC and can't be one of the firewall endpoint subnets.<br>You need permission to call the Amazon EC2 `CreateNatGateway` action.<br>If Network Firewall can't set up an Availability Zone, for example because Amazon EC2 rejects the NAT gateway, it removes the Availability Zone from the firewall. It also deletes the NAT gateway that it created there. The Availability Zone's `Attachment` status is `FAILED`, and its status message explains why. You can add the Availability Zone again with `AssociateSubnets`. If no Availability Zone can be set up, the firewall status is `FAILED`. |
| `ProxySettings` | [ProxySettings](shapes-1.md#proxysettings) | no |  | The proxy settings for a proxy mode firewall: the ports and protocols on which the firewall's proxy listens for traffic, and optionally your own domain name and certificate. If you don't specify listeners, the firewall listens for HTTP on port 3128 and HTTPS on port 8443.<br>To change the listeners later, use `UpdateProxySettings`. |
| `VpcEndpoint` | [VpcEndpoint](shapes-2.md#vpcendpoint) | no |  | The VPC and subnets for the endpoints of a proxy mode firewall. Network Firewall creates a firewall endpoint in each subnet that you specify. It also creates the firewall's NAT gateways in this VPC, in the subnets that you specify in `NatGatewayCreateMappings`.<br>To create a proxy mode firewall, you must specify `VpcEndpoint` and `NatGatewayCreateMappings`, and you must not specify the top-level `VpcId` and `SubnetMappings`. Specify one subnet for each Availability Zone where you want to use the firewall. |
| `TransparentFilteringNatScope` | [TransparentFilteringNatScope](shapes-2.md#transparentfilteringnatscope) | no |  | How a proxy mode firewall handles traffic that isn't sent to its proxy listener. If you don't specify a value, the firewall uses `NAT_ALL`. You can choose from the following values:<br>- `NAT_ALL` - After inspection, the firewall sends this traffic out through its NAT gateway, which translates the source address.<br>- `NAT_NONE` - After inspection, the firewall returns this traffic to the firewall endpoint without address translation.<br>You can specify this only for a proxy mode firewall, and you can't change it after you create the firewall. |

Response (`CreateFirewallResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Firewall` | [Firewall](shapes-2.md#firewall) |  | The configuration settings for the firewall. These settings include the firewall policy and the subnets in your VPC to use for the firewall endpoints. |
| `FirewallStatus` | [FirewallStatus](shapes-2.md#firewallstatus) |  | Detailed information about the current status of a Firewall. You can retrieve this for a firewall by calling DescribeFirewall and providing the firewall name and ARN.<br>The firewall status indicates a combined status. It indicates whether all subnets are up-to-date with the latest firewall configurations, which is based on the sync states config values, and also whether all subnets have their endpoints fully enabled, based on their sync states attachment values. |

Errors: [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateFirewallPolicy`

- Creates the firewall policy for the firewall according to the specifications.<br>An Network Firewall firewall policy defines the behavior of a firewall, in a collection of stateless and stateful rule groups and other settings. You can use one firewall policy for multiple firewalls.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.CreateFirewallPolicy`
- CLI: `aws network-firewall create-firewall-policy`
- boto3: `create_firewall_policy` (client `network-firewall`)
- IAM actions: `network-firewall:CreateFirewallPolicy`, `network-firewall:ListRuleGroups`, `network-firewall:ListTLSInspectionConfigurations`, `network-firewall:TagResource`

Request (`CreateFirewallPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallPolicyName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall policy. You can't change the name of a firewall policy after you create it. |
| `FirewallPolicy` | [FirewallPolicy](shapes-2.md#firewallpolicy) | yes |  | The rule groups and policy actions to use in the firewall policy. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the firewall policy. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |
| `DryRun` | boolean | no | model default `false` | Indicates whether you want Network Firewall to just check the validity of the request, rather than run the request.<br>If set to `TRUE`, Network Firewall checks whether the request can run successfully, but doesn't actually make the requested changes. The call returns the value that the request would return if you ran it with dry run set to `FALSE`, but doesn't make additions or changes to your resources. This option allows you to make sure that you have the required permissions to run the request and that your request parameters are valid.<br>If set to `FALSE`, Network Firewall makes the requested changes to your resources. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains settings for encryption of your firewall policy resources. |

Response (`CreateFirewallPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the firewall policy. The token marks the state of the policy resource at the time of the request.<br>To make changes to the policy, you provide the token in your request. Network Firewall uses the token to ensure that the policy hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall policy again to get a current copy of it with current token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallPolicyResponse` | [FirewallPolicyResponse](shapes-2.md#firewallpolicyresponse) |  | The high-level properties of a firewall policy. This, along with the FirewallPolicy, define the policy. You can retrieve all objects for a firewall policy by calling DescribeFirewallPolicy. |

Errors: [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateFirewallPolicyV2`

- Creates a Next Generation policy according to the specifications.<br>A Next Generation policy defines the behavior of a firewall in a collection of firewall engine and IPS engine rule groups and other settings. You can use one firewall policy for multiple firewalls. For more information, see [Next Generation policies](https://docs.aws.amazon.com/network-firewall/latest/developerguide/firewall-policies-v2.html) in the Network Firewall Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.CreateFirewallPolicyV2`
- CLI: `aws network-firewall create-firewall-policy-v2`
- boto3: `create_firewall_policy_v2` (client `network-firewall`)
- IAM actions: `network-firewall:CreateFirewallPolicyV2`, `network-firewall:ListRuleGroups`, `network-firewall:ListTLSInspectionConfigurations`, `network-firewall:TagResource`

Request (`CreateFirewallPolicyV2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallPolicyV2Name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the Next Generation policy. You can't change the name of a firewall policy after you create it. |
| `FirewallPolicyV2` | [FirewallPolicyV2](shapes-2.md#firewallpolicyv2) | yes |  | The rule groups and other settings that define the Next Generation policy. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the firewall policy. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |
| `DryRun` | boolean | no | model default `false` | Indicates whether you want Network Firewall to just check the validity of the request, rather than run the request.<br>If set to `TRUE`, Network Firewall checks whether the request can run successfully, but doesn't actually make the requested changes. The call returns the value that the request would return if you ran it with dry run set to `FALSE`, but doesn't make additions or changes to your resources. This option allows you to make sure that you have the required permissions to run the request and that your request parameters are valid.<br>If set to `FALSE`, Network Firewall makes the requested changes to your resources. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains settings for encryption of your firewall policy resources. |

Response (`CreateFirewallPolicyV2Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the firewall policy. The token marks the state of the policy resource at the time of the request.<br>To make changes to the policy, you provide the token in your request. Network Firewall uses the token to ensure that the policy hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall policy again to get a current copy of it with current token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallPolicyV2Response` | [FirewallPolicyV2Response](shapes-2.md#firewallpolicyv2response) |  | The high-level properties of the Next Generation policy. This, along with the FirewallPolicyV2, define the policy. You can retrieve all objects for a Next Generation policy by calling DescribeFirewallPolicyV2. |

Errors: [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateRuleGroup`

- Creates the specified stateless or stateful rule group, which includes the rules for network traffic inspection, a capacity setting, and tags.<br>You provide your rule group specification in your request using either `RuleGroup` or `Rules`.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.CreateRuleGroup`
- CLI: `aws network-firewall create-rule-group`
- boto3: `create_rule_group` (client `network-firewall`)
- IAM actions: `network-firewall:CreateRuleGroup`, `network-firewall:TagResource`

Request (`CreateRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the rule group. You can't change the name of a rule group after you create it. |
| `RuleGroup` | [RuleGroup](shapes-2.md#rulegroup) | no |  | An object that defines the rule group rules.<br>Note:<br>You must provide either this rule group setting or a `Rules` setting, but not both. |
| `FirewallRuleGroup` | [FirewallRuleGroup](shapes-2.md#firewallrulegroup) | no |  | An object that defines the rules in a firewall engine rule group, for use in a Next Generation policy. |
| `IpsRuleGroup` | [IpsRuleGroup](shapes-1.md#ipsrulegroup) | no |  | An object that defines the rules in an IPS engine rule group, for use in a Next Generation policy. |
| `Rules` | string | no | length 0..2000000 | A string containing stateful rule group rules specifications in Suricata flat format, with one rule per line. Use this to import your existing Suricata compatible rule groups.<br>Note:<br>You must provide either this rules setting or a populated `RuleGroup` setting, but not both.<br>You can provide your rule group specification in Suricata flat format through this setting when you create or update your rule group. The call response returns a RuleGroup object that Network Firewall has populated from your string. |
| `Type` | [RuleGroupType](shapes-1.md#rulegrouptype) | yes |  | Indicates the type of the rule group. Valid values are:<br>- `STATELESS` - Stateless rules, for use in a Classic Network Firewall policy.<br>- `STATEFUL` - Stateful rules, for use in a Classic Network Firewall policy.<br>- `FIREWALL` - Firewall engine rules, for use in a Next Generation policy.<br>- `IPS` - IPS engine rules, for use in a Next Generation policy. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the rule group. |
| `Capacity` | integer | yes |  | The maximum operating resources that this rule group can use. Rule group capacity is fixed at creation. When you update a rule group, you are limited to this capacity. When you reference a rule group from a firewall policy, Network Firewall reserves this capacity for the rule group.<br>You can retrieve the capacity that would be required for a rule group before you create the rule group by calling CreateRuleGroup with `DryRun` set to `TRUE`.<br>Note:<br>You can't change or exceed this capacity when you update the rule group, so leave room for your rule group to grow.<br>Capacity for a stateless rule group<br>For a stateless rule group, the capacity required is the sum of the capacity requirements of the individual rules that you expect to have in the rule group.<br>To calculate the capacity requirement of a single rule, multiply the capacity requirement values of each of the rule's match settings:<br>- A match setting with no criteria specified has a value of 1.<br>- A match setting with `Any` specified has a value of 1.<br>- All other match settings have a value equal to the number of elements provided in the setting. For example, a protocol setting ["UDP"] and a source setting ["10.0.0.0/24"] each have a value of 1. A protocol setting ["UDP","TCP"] has a value of 2. A source setting ["10.0.0.0/24","10.0.0.1/24","10.0.0.2/24"] has a value of 3.<br>A rule with no criteria specified in any of its match settings has a capacity requirement of 1. A rule with protocol setting ["UDP","TCP"], source setting ["10.0.0.0/24","10.0.0.1/24","10.0.0.2/24"], and a single specification or no specification for each of the other match settings has a capacity requirement of 6.<br>Capacity for a stateful rule group<br>For a stateful rule group, the minimum capacity required is the number of individual rules that you expect to have in the rule group. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |
| `DryRun` | boolean | no | model default `false` | Indicates whether you want Network Firewall to just check the validity of the request, rather than run the request.<br>If set to `TRUE`, Network Firewall checks whether the request can run successfully, but doesn't actually make the requested changes. The call returns the value that the request would return if you ran it with dry run set to `FALSE`, but doesn't make additions or changes to your resources. This option allows you to make sure that you have the required permissions to run the request and that your request parameters are valid.<br>If set to `FALSE`, Network Firewall makes the requested changes to your resources. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains settings for encryption of your rule group resources. |
| `SourceMetadata` | [SourceMetadata](shapes-1.md#sourcemetadata) | no |  | A complex type that contains metadata about the rule group that your own rule group is copied from. You can use the metadata to keep track of updates made to the originating rule group. |
| `AnalyzeRuleGroup` | boolean | no | model default `false` | Indicates whether you want Network Firewall to analyze the stateless rules in the rule group for rule behavior such as asymmetric routing. If set to `TRUE`, Network Firewall runs the analysis and then creates the rule group for you. To run the stateless rule group analyzer without creating the rule group, set `DryRun` to `TRUE`. |
| `SummaryConfiguration` | [SummaryConfiguration](shapes-2.md#summaryconfiguration) | no |  | An object that contains a `RuleOptions` array of strings. You use `RuleOptions` to determine which of the following RuleSummary values are returned in response to `DescribeRuleGroupSummary`.<br>- `Metadata` - returns<br>- `Msg`<br>- `SID` |

Response (`CreateRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the rule group. The token marks the state of the rule group resource at the time of the request.<br>To make changes to the rule group, you provide the token in your request. Network Firewall uses the token to ensure that the rule group hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the rule group again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |
| `RuleGroupResponse` | [RuleGroupResponse](shapes-2.md#rulegroupresponse) |  | The high-level properties of a rule group. This, along with the RuleGroup, define the rule group. You can retrieve all objects for a rule group by calling DescribeRuleGroup. |

Errors: [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateTLSInspectionConfiguration`

- Creates an Network Firewall TLS inspection configuration. Network Firewall uses TLS inspection configurations to decrypt your firewall's inbound and outbound SSL/TLS traffic. After decryption, Network Firewall inspects the traffic according to your firewall policy's stateful rules, and then re-encrypts it before sending it to its destination. You can enable inspection of your firewall's inbound traffic, outbound traffic, or both. To use TLS inspection with your firewall, you must first import or provision certificates using ACM, create a TLS inspection configuration, add that configuration to a new firewall policy, and then associate that policy with your firewall.<br>To update the settings for a TLS inspection configuration, use UpdateTLSInspectionConfiguration.<br>To manage a TLS inspection configuration's tags, use the standard Amazon Web Services resource tagging operations, ListTagsForResource, TagResource, and UntagResource.<br>To retrieve information about TLS inspection configurations, use ListTLSInspectionConfigurations and DescribeTLSInspectionConfiguration.<br>For more information about TLS inspection configurations, see [Inspecting SSL/TLS traffic with TLS inspection configurations](https://docs.aws.amazon.com/network-firewall/latest/developerguide/tls-inspection.html) in the Network Firewall Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.CreateTLSInspectionConfiguration`
- CLI: `aws network-firewall create-tls-inspection-configuration`
- boto3: `create_tls_inspection_configuration` (client `network-firewall`)
- IAM actions: `network-firewall:CreateTLSInspectionConfiguration`, `network-firewall:TagResource`

Request (`CreateTLSInspectionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TLSInspectionConfigurationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the TLS inspection configuration. You can't change the name of a TLS inspection configuration after you create it. |
| `TLSInspectionConfiguration` | [TLSInspectionConfiguration](shapes-2.md#tlsinspectionconfiguration) | yes |  | The object that defines a TLS inspection configuration. This, along with TLSInspectionConfigurationResponse, define the TLS inspection configuration. You can retrieve all objects for a TLS inspection configuration by calling DescribeTLSInspectionConfiguration.<br>Network Firewall uses a TLS inspection configuration to decrypt traffic. Network Firewall re-encrypts the traffic before sending it to its destination.<br>To use a TLS inspection configuration, you add it to a new Network Firewall firewall policy, then you apply the firewall policy to a firewall. Network Firewall acts as a proxy service to decrypt and inspect the traffic traveling through your firewalls. You can reference a TLS inspection configuration from more than one firewall policy, and you can use a firewall policy in more than one firewall. For more information about using TLS inspection configurations, see [Inspecting SSL/TLS traffic with TLS inspection configurations](https://docs.aws.amazon.com/network-firewall/latest/developerguide/tls-inspection.html) in the Network Firewall Developer Guide. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the TLS inspection configuration. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  |  |

Response (`CreateTLSInspectionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the TLS inspection configuration. The token marks the state of the TLS inspection configuration resource at the time of the request.<br>To make changes to the TLS inspection configuration, you provide the token in your request. Network Firewall uses the token to ensure that the TLS inspection configuration hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the TLS inspection configuration again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |
| `TLSInspectionConfigurationResponse` | [TLSInspectionConfigurationResponse](shapes-2.md#tlsinspectionconfigurationresponse) |  | The high-level properties of a TLS inspection configuration. This, along with the TLSInspectionConfiguration, define the TLS inspection configuration. You can retrieve all objects for a TLS inspection configuration by calling DescribeTLSInspectionConfiguration. |

Errors: [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateVpcEndpointAssociation`

- Creates a firewall endpoint for an Network Firewall firewall. This type of firewall endpoint is independent of the firewall endpoints that you specify in the `Firewall` itself, and you define it in addition to those endpoints after the firewall has been created. You can define a VPC endpoint association using a different VPC than the one you used in the firewall specifications.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.CreateVpcEndpointAssociation`
- CLI: `aws network-firewall create-vpc-endpoint-association`
- boto3: `create_vpc_endpoint_association` (client `network-firewall`)
- IAM actions: `network-firewall:CreateVpcEndpointAssociation`, `network-firewall:ListFirewalls`, `network-firewall:TagResource`

Request (`CreateVpcEndpointAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `VpcId` | string | yes | length 1..128; pattern `^vpc-[0-9a-f]+$` | The unique identifier of the VPC where you want to create a firewall endpoint. |
| `SubnetMapping` | [SubnetMapping](shapes-2.md#subnetmapping) | yes |  |  |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the VPC endpoint association. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |

Response (`CreateVpcEndpointAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcEndpointAssociation` | [VpcEndpointAssociation](shapes-2.md#vpcendpointassociation) |  | The configuration settings for the VPC endpoint association. These settings include the firewall and the VPC and subnet to use for the firewall endpoint. |
| `VpcEndpointAssociationStatus` | [VpcEndpointAssociationStatus](shapes-2.md#vpcendpointassociationstatus) |  | Detailed information about the current status of a VpcEndpointAssociation. You can retrieve this by calling DescribeVpcEndpointAssociation and providing the VPC endpoint association ARN. |

Errors: [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DeleteContainerAssociation`

- Deletes a container association. The resource transitions to a `DELETING` state. Deletion is asynchronous - Network Firewall returns immediately while cleanup proceeds in the background. You can't delete a container association while a rule group references it.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DeleteContainerAssociation`
- CLI: `aws network-firewall delete-container-association`
- boto3: `delete_container_association` (client `network-firewall`)
- IAM actions: `network-firewall:DeleteContainerAssociation`

Request (`DeleteContainerAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerAssociationName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the container association.<br>You must specify the ARN or the name, and you can specify both. |
| `ContainerAssociationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the container association.<br>You must specify the ARN or the name, and you can specify both. |

Response (`DeleteContainerAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContainerAssociationName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the container association. |
| `ContainerAssociationArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the container association. |
| `Status` | [ContainerAssociationStatus](shapes-1.md#containerassociationstatus) |  | The current status of the container association. After deletion is initiated, the status is `DELETING`. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DeleteFirewall`

- Deletes the specified Firewall and its FirewallStatus. This operation requires the firewall's `DeleteProtection` flag to be `FALSE`. You can't revert this operation.<br>You can check whether a firewall is in use by reviewing the route tables for the Availability Zones where you have firewall subnet mappings. Retrieve the subnet mappings by calling DescribeFirewall. You define and update the route tables through Amazon VPC. As needed, update the route tables for the zones to remove the firewall endpoints. When the route tables no longer use the firewall endpoints, you can remove the firewall safely.<br>To delete a firewall, remove the delete protection if you need to using UpdateFirewallDeleteProtection, then delete the firewall by calling DeleteFirewall.<br>Deleting a proxy mode firewall detaches its NAT gateways. To also delete the NAT gateways that Network Firewall created for the firewall, specify `DeleteAssociatedNatGateways`.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DeleteFirewall`
- CLI: `aws network-firewall delete-firewall`
- boto3: `delete_firewall` (client `network-firewall`)
- IAM actions: `network-firewall:DeleteFirewall`

Request (`DeleteFirewallRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | The type of firewall that the request targets. Network Firewall supports the following firewall types:<br>- `IGW_FIREWALL` - An internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC.<br>- `FIREWALL` - A standard Network Firewall firewall.<br>If you specify the firewall ARN, the type must match the resource type in the ARN. If you specify only the firewall name, Network Firewall uses this value to identify the firewall. If you don't specify a type, the default is `FIREWALL`. |
| `DeleteAssociatedNatGateways` | boolean | no | model default `false` | Specifies whether to delete the NAT gateways that Network Firewall created for a proxy mode firewall when you delete the firewall. You can choose from the following values:<br>- `FALSE` - Network Firewall detaches the NAT gateways from the firewall and keeps them. This is the default.<br>- `TRUE` - Network Firewall also deletes the NAT gateways. The firewall status stays `DELETING` until they're deleted. You need permission to call the Amazon EC2 `DeleteNatGateway` action.<br>You can't specify `TRUE` for a firewall that isn't a proxy mode firewall. |

Response (`DeleteFirewallResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Firewall` | [Firewall](shapes-2.md#firewall) |  |  |
| `FirewallStatus` | [FirewallStatus](shapes-2.md#firewallstatus) |  |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DeleteFirewallPolicy`

- Deletes the specified FirewallPolicy.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DeleteFirewallPolicy`
- CLI: `aws network-firewall delete-firewall-policy`
- boto3: `delete_firewall_policy` (client `network-firewall`)
- IAM actions: `network-firewall:DeleteFirewallPolicy`

Request (`DeleteFirewallPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallPolicyName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall policy. You can't change the name of a firewall policy after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallPolicyArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall policy.<br>You must specify the ARN or the name, and you can specify both. |

Response (`DeleteFirewallPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallPolicyResponse` | [FirewallPolicyResponse](shapes-2.md#firewallpolicyresponse) |  | The object containing the definition of the FirewallPolicyResponse that you asked to delete. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DeleteFirewallPolicyV2`

- Deletes the specified FirewallPolicyV2.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DeleteFirewallPolicyV2`
- CLI: `aws network-firewall delete-firewall-policy-v2`
- boto3: `delete_firewall_policy_v2` (client `network-firewall`)
- IAM actions: `network-firewall:DeleteFirewallPolicyV2`

Request (`DeleteFirewallPolicyV2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallPolicyV2Arn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the Next Generation policy.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallPolicyV2Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the Next Generation policy. You can't change the name of a firewall policy after you create it.<br>You must specify the ARN or the name, and you can specify both. |

Response (`DeleteFirewallPolicyV2Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallPolicyV2Response` | [FirewallPolicyV2Response](shapes-2.md#firewallpolicyv2response) |  | The high-level properties of the Next Generation policy that you asked to delete. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DeleteNetworkFirewallTransitGatewayAttachment`

- Deletes a transit gateway attachment from a Network Firewall. Either the firewall owner or the transit gateway owner can delete the attachment.<br>Important:<br>After you delete a transit gateway attachment, traffic will no longer flow through the firewall endpoints.<br>After you initiate the delete operation, use DescribeFirewall to monitor the deletion status.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DeleteNetworkFirewallTransitGatewayAttachment`
- CLI: `aws network-firewall delete-network-firewall-transit-gateway-attachment`
- boto3: `delete_network_firewall_transit_gateway_attachment` (client `network-firewall`)
- IAM actions: `network-firewall:DeleteNetworkFirewallTransitGatewayAttachment`

Request (`DeleteNetworkFirewallTransitGatewayAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes | length 1..128; pattern `^tgw-attach-[0-9a-z]+$` | Required. The unique identifier of the transit gateway attachment to delete. |

Response (`DeleteNetworkFirewallTransitGatewayAttachmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayAttachmentId` | string | length 1..128; pattern `^tgw-attach-[0-9a-z]+$` | The ID of the transit gateway attachment that was deleted. |
| `TransitGatewayAttachmentStatus` | [TransitGatewayAttachmentStatus](shapes-2.md#transitgatewayattachmentstatus) |  | The current status of the transit gateway attachment deletion process.<br>Valid values are:<br>- `CREATING` - The attachment is being created<br>- `DELETING` - The attachment is being deleted<br>- `DELETED` - The attachment has been deleted<br>- `FAILED` - The attachment creation has failed and cannot be recovered<br>- `ERROR` - The attachment is in an error state that might be recoverable<br>- `READY` - The attachment is active and processing traffic<br>- `PENDING_ACCEPTANCE` - The attachment is waiting to be accepted<br>- `REJECTING` - The attachment is in the process of being rejected<br>- `REJECTED` - The attachment has been rejected |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DeleteProxy`

- Deletes the specified proxy.<br>Detaches a Proxy configuration from a NAT Gateway.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DeleteProxy`
- CLI: `aws network-firewall delete-proxy`
- boto3: `delete_proxy` (client `network-firewall`)
- IAM actions: `network-firewall:DeleteProxy`

Request (`DeleteProxyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NatGatewayId` | string | yes | length 1.. | The NAT Gateway the proxy is attached to. |
| `ProxyName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the proxy. You can't change the name of a proxy after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `ProxyArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a proxy.<br>You must specify the ARN or the name, and you can specify both. |

Response (`DeleteProxyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NatGatewayId` | string | length 1.. | The NAT Gateway the Proxy was attached to. |
| `ProxyName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the proxy. You can't change the name of a proxy after you create it. |
| `ProxyArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a proxy. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DeleteResourcePolicy`

- Deletes a resource policy that you created in a PutResourcePolicy request.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DeleteResourcePolicy`
- CLI: `aws network-firewall delete-resource-policy`
- boto3: `delete_resource_policy` (client `network-firewall`)
- IAM actions: `network-firewall:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the rule group or firewall policy whose resource policy you want to delete. |

Response (`DeleteResourcePolicyResponse`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidResourcePolicyException`](shapes-1.md#invalidresourcepolicyexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DeleteRuleGroup`

- Deletes the specified RuleGroup.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DeleteRuleGroup`
- CLI: `aws network-firewall delete-rule-group`
- boto3: `delete_rule_group` (client `network-firewall`)
- IAM actions: `network-firewall:DeleteRuleGroup`

Request (`DeleteRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the rule group. You can't change the name of a rule group after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `RuleGroupArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the rule group.<br>You must specify the ARN or the name, and you can specify both. |
| `Type` | [RuleGroupType](shapes-1.md#rulegrouptype) | no |  | Indicates the type of the rule group. Valid values are:<br>- `STATELESS` - Stateless rules, for use in a Classic Network Firewall policy.<br>- `STATEFUL` - Stateful rules, for use in a Classic Network Firewall policy.<br>- `FIREWALL` - Firewall engine rules, for use in a Next Generation policy.<br>- `IPS` - IPS engine rules, for use in a Next Generation policy.<br>Note:<br>This setting is required for requests that do not include the `RuleGroupARN`. |

Response (`DeleteRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RuleGroupResponse` | [RuleGroupResponse](shapes-2.md#rulegroupresponse) |  | The high-level properties of a rule group. This, along with the RuleGroup, define the rule group. You can retrieve all objects for a rule group by calling DescribeRuleGroup. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `DeleteTLSInspectionConfiguration`

- Deletes the specified TLSInspectionConfiguration.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DeleteTLSInspectionConfiguration`
- CLI: `aws network-firewall delete-tls-inspection-configuration`
- boto3: `delete_tls_inspection_configuration` (client `network-firewall`)
- IAM actions: `network-firewall:DeleteTLSInspectionConfiguration`

Request (`DeleteTLSInspectionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TLSInspectionConfigurationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the TLS inspection configuration.<br>You must specify the ARN or the name, and you can specify both. |
| `TLSInspectionConfigurationName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the TLS inspection configuration. You can't change the name of a TLS inspection configuration after you create it.<br>You must specify the ARN or the name, and you can specify both. |

Response (`DeleteTLSInspectionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TLSInspectionConfigurationResponse` | [TLSInspectionConfigurationResponse](shapes-2.md#tlsinspectionconfigurationresponse) |  | The high-level properties of a TLS inspection configuration. This, along with the TLSInspectionConfiguration, define the TLS inspection configuration. You can retrieve all objects for a TLS inspection configuration by calling DescribeTLSInspectionConfiguration. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DeleteVpcEndpointAssociation`

- Deletes the specified VpcEndpointAssociation.<br>You can check whether an endpoint association is in use by reviewing the route tables for the Availability Zones where you have the endpoint subnet mapping. You can retrieve the subnet mapping by calling DescribeVpcEndpointAssociation. You define and update the route tables through Amazon VPC. As needed, update the route tables for the Availability Zone to remove the firewall endpoint for the association. When the route tables no longer use the firewall endpoint, you can remove the endpoint association safely.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DeleteVpcEndpointAssociation`
- CLI: `aws network-firewall delete-vpc-endpoint-association`
- boto3: `delete_vpc_endpoint_association` (client `network-firewall`)
- IAM actions: `network-firewall:DeleteVpcEndpointAssociation`

Request (`DeleteVpcEndpointAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointAssociationArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a VPC endpoint association. |

Response (`DeleteVpcEndpointAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcEndpointAssociation` | [VpcEndpointAssociation](shapes-2.md#vpcendpointassociation) |  | The configuration settings for the VPC endpoint association. These settings include the firewall and the VPC and subnet to use for the firewall endpoint. |
| `VpcEndpointAssociationStatus` | [VpcEndpointAssociationStatus](shapes-2.md#vpcendpointassociationstatus) |  | Detailed information about the current status of a VpcEndpointAssociation. You can retrieve this by calling DescribeVpcEndpointAssociation and providing the VPC endpoint association ARN. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeContainerAssociation`

- Retrieves the configuration and status of a container association.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeContainerAssociation`
- CLI: `aws network-firewall describe-container-association`
- boto3: `describe_container_association` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeContainerAssociation`

Request (`DescribeContainerAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerAssociationName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the container association.<br>You must specify the ARN or the name, and you can specify both. |
| `ContainerAssociationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the container association.<br>You must specify the ARN or the name, and you can specify both. |

Response (`DescribeContainerAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContainerAssociationName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the container association. |
| `ContainerAssociationArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the container association. |
| `Description` | string | length 0..512; pattern `^.*$` | A description of the container association. |
| `Type` | [ContainerMonitoringType](shapes-1.md#containermonitoringtype) |  | The container type. Valid values:<br>- `ECS` - Amazon Elastic Container Service<br>- `EKS` - Amazon Elastic Kubernetes Service |
| `ContainerMonitoringConfigurations` | list<[ContainerMonitoringConfiguration](shapes-1.md#containermonitoringconfiguration)> |  | The monitoring configurations for the container association. |
| `Status` | [ContainerAssociationStatus](shapes-1.md#containerassociationstatus) |  | The current status of the container association. |
| `ResolvedCidrCount` | integer | range 0..1000000 | The number of CIDR blocks resolved from the monitored containers. |
| `LastUpdatedTime` | timestamp |  | The most recent time that Network Firewall updated the container association. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | length 1..200 | The key:value pairs to associate with the resource. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the container association. The token marks the state of the container association resource at the time of the request.<br>To make changes to the container association, you provide the token in your request. Network Firewall uses the token to ensure that the container association hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the container association again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeFirewall`

- Returns the data objects for the specified firewall.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeFirewall`
- CLI: `aws network-firewall describe-firewall`
- boto3: `describe_firewall` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeFirewall`

Request (`DescribeFirewallRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | The type of firewall that the request targets. Network Firewall supports the following firewall types:<br>- `IGW_FIREWALL` - An internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC.<br>- `FIREWALL` - A standard Network Firewall firewall.<br>If you specify the firewall ARN, the type must match the resource type in the ARN. If you specify only the firewall name, Network Firewall uses this value to identify the firewall. If you don't specify a type, the default is `FIREWALL`. |

Response (`DescribeFirewallResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `Firewall` | [Firewall](shapes-2.md#firewall) |  | The configuration settings for the firewall. These settings include the firewall policy and the subnets in your VPC to use for the firewall endpoints. |
| `FirewallStatus` | [FirewallStatus](shapes-2.md#firewallstatus) |  | Detailed information about the current status of a Firewall. You can retrieve this for a firewall by calling DescribeFirewall and providing the firewall name and ARN.<br>The firewall status indicates a combined status. It indicates whether all subnets are up-to-date with the latest firewall configurations, which is based on the sync states config values, and also whether all subnets have their endpoints fully enabled, based on their sync states attachment values. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeFirewallMetadata`

- Returns the high-level information about a firewall, including the Availability Zones where the Firewall is currently in use.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeFirewallMetadata`
- CLI: `aws network-firewall describe-firewall-metadata`
- boto3: `describe_firewall_metadata` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeFirewallMetadata`

Request (`DescribeFirewallMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |

Response (`DescribeFirewallMetadataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallPolicyArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall policy. |
| `Description` | string | length 0..512; pattern `^.*$` | A description of the firewall. |
| `Status` | [FirewallStatusValue](shapes-1.md#firewallstatusvalue) |  | The readiness of the configured firewall to handle network traffic across all of the Availability Zones where you have it configured. This setting is `READY` only when the `ConfigurationSyncStateSummary` value is `IN_SYNC` and the `Attachment` `Status` values for all of the configured subnets are `READY`.<br>For an internet gateway firewall, this setting is `STANDBY` while no Availability Zone in the VPC has resources that need the firewall. Network Firewall provisions the firewall in an Availability Zone when the first resource is launched there. |
| `SupportedAvailabilityZones` | map<string, [AvailabilityZoneMetadata](shapes-1.md#availabilityzonemetadata)> |  | The Availability Zones that the firewall currently supports. This includes all Availability Zones for which the firewall has a subnet defined. |
| `TransitGatewayAttachmentId` | string | length 1..128; pattern `^tgw-attach-[0-9a-z]+$` | The unique identifier of the transit gateway attachment associated with this firewall. This field is only present for transit gateway-attached firewalls. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeFirewallPolicy`

- Returns the data objects for the specified firewall policy.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeFirewallPolicy`
- CLI: `aws network-firewall describe-firewall-policy`
- boto3: `describe_firewall_policy` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeFirewallPolicy`

Request (`DescribeFirewallPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallPolicyName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall policy. You can't change the name of a firewall policy after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallPolicyArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall policy.<br>You must specify the ARN or the name, and you can specify both. |

Response (`DescribeFirewallPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the firewall policy. The token marks the state of the policy resource at the time of the request.<br>To make changes to the policy, you provide the token in your request. Network Firewall uses the token to ensure that the policy hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall policy again to get a current copy of it with current token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallPolicyResponse` | [FirewallPolicyResponse](shapes-2.md#firewallpolicyresponse) |  | The high-level properties of a firewall policy. This, along with the FirewallPolicy, define the policy. You can retrieve all objects for a firewall policy by calling DescribeFirewallPolicy. |
| `FirewallPolicy` | [FirewallPolicy](shapes-2.md#firewallpolicy) |  | The policy for the specified firewall policy. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeFirewallPolicyV2`

- Returns the data objects for the specified Next Generation policy.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeFirewallPolicyV2`
- CLI: `aws network-firewall describe-firewall-policy-v2`
- boto3: `describe_firewall_policy_v2` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeFirewallPolicyV2`

Request (`DescribeFirewallPolicyV2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallPolicyV2Arn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the Next Generation policy.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallPolicyV2Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the Next Generation policy. You can't change the name of a firewall policy after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `RuleOutputFormat` | [RuleOutputFormat](shapes-1.md#ruleoutputformat) | no |  | The format in which to return the rules of any firewall engine rule groups that are embedded in the policy. Specify `FIREWALL_RULES` for structured `FirewallRule` objects or `RULES_STRING` for a Suricata-compatible firewall-mode rule string. If you don't specify a format, Network Firewall returns each embedded rule group in the format you provided it in. Referenced rule groups aren't affected. |

Response (`DescribeFirewallPolicyV2Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the firewall policy. The token marks the state of the policy resource at the time of the request.<br>To make changes to the policy, you provide the token in your request. Network Firewall uses the token to ensure that the policy hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall policy again to get a current copy of it with current token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallPolicyV2Response` | [FirewallPolicyV2Response](shapes-2.md#firewallpolicyv2response) |  | The high-level properties of the Next Generation policy. This, along with the FirewallPolicyV2, define the policy. |
| `FirewallPolicyV2` | [FirewallPolicyV2](shapes-2.md#firewallpolicyv2) |  | The rule groups and other settings that define the specified Next Generation policy. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeFlowOperation`

- Returns key information about a specific flow operation.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeFlowOperation`
- CLI: `aws network-firewall describe-flow-operation`
- boto3: `describe_flow_operation` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeFlowOperation`

Request (`DescribeFlowOperationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `AvailabilityZone` | string | no |  | The name of the Availability Zone where the firewall is located. For example, `us-east-2a`.<br>Defines the scope a flow operation. You can use up to 20 filters to configure a single flow operation. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone where the firewall is located. For example, `use2-az1`. Availability Zone IDs are the same in every Amazon Web Services account, so use this parameter when you coordinate resources across accounts. Specify either `AvailabilityZone` or `AvailabilityZoneId`, not both. If you specify both, the request fails. |
| `VpcEndpointAssociationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a VPC endpoint association. |
| `VpcEndpointId` | string | no | length 5..256; pattern `^vpce-[a-zA-Z0-9]*$` | A unique identifier for the primary endpoint associated with a firewall. |
| `FlowOperationId` | string | yes | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A unique identifier for the flow operation. This ID is returned in the responses to start and list commands. You provide to describe commands. |

Response (`DescribeFlowOperationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `AvailabilityZone` | string |  | The name of the Availability Zone where the firewall is located. For example, `us-east-2a`.<br>Defines the scope a flow operation. You can use up to 20 filters to configure a single flow operation. |
| `AvailabilityZoneId` | string |  | The ID of the Availability Zone where the firewall is located. For example, `use2-az1`. |
| `VpcEndpointAssociationArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a VPC endpoint association. |
| `VpcEndpointId` | string | length 5..256; pattern `^vpce-[a-zA-Z0-9]*$` | A unique identifier for the primary endpoint associated with a firewall. |
| `FlowOperationId` | string | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A unique identifier for the flow operation. This ID is returned in the responses to start and list commands. You provide to describe commands. |
| `FlowOperationType` | [FlowOperationType](shapes-1.md#flowoperationtype) |  | Defines the type of `FlowOperation`. |
| `FlowOperationStatus` | [FlowOperationStatus](shapes-1.md#flowoperationstatus) |  | Returns the status of the flow operation. This string is returned in the responses to start, list, and describe commands.<br>If the status is `COMPLETED_WITH_ERRORS`, results may be returned with any number of `Flows` missing from the response. If the status is `FAILED`, `Flows` returned will be empty. |
| `StatusMessage` | string | length 1..256; pattern `^[a-zA-Z0-9- ]+$` | If the asynchronous operation fails, Network Firewall populates this with the reason for the error or failure. Options include `Flow operation error` and `Flow timeout`. |
| `FlowRequestTimestamp` | timestamp |  | A timestamp indicating when the Suricata engine identified flows impacted by an operation. |
| `FlowOperation` | [FlowOperation](shapes-1.md#flowoperation) |  | Returns key information about a flow operation, such as related statuses, unique identifiers, and all filters defined in the operation. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeLoggingConfiguration`

- Returns the logging configuration for the specified firewall.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeLoggingConfiguration`
- CLI: `aws network-firewall describe-logging-configuration`
- boto3: `describe_logging_configuration` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeLoggingConfiguration`

Request (`DescribeLoggingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | The type of firewall that the request targets. Network Firewall supports the following firewall types:<br>- `IGW_FIREWALL` - An internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC.<br>- `FIREWALL` - A standard Network Firewall firewall.<br>If you specify the firewall ARN, the type must match the resource type in the ARN. If you specify only the firewall name, Network Firewall uses this value to identify the firewall. If you don't specify a type, the default is `FIREWALL`. |

Response (`DescribeLoggingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `LoggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) |  |  |
| `EnableMonitoringDashboard` | boolean |  | A boolean that reflects whether or not the firewall monitoring dashboard is enabled on a firewall.<br>Returns `TRUE` when the firewall monitoring dashboard is enabled on the firewall. Returns `FALSE` when the firewall monitoring dashboard is not enabled on the firewall. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeProxy`

- Returns the data objects for the specified proxy.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeProxy`
- CLI: `aws network-firewall describe-proxy`
- boto3: `describe_proxy` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeProxy`

Request (`DescribeProxyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProxyName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the proxy. You can't change the name of a proxy after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `ProxyArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a proxy.<br>You must specify the ARN or the name, and you can specify both. |

Response (`DescribeProxyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Proxy` | [DescribeProxyResource](shapes-2.md#describeproxyresource) |  | Proxy attached to a NAT gateway. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the proxy. The token marks the state of the proxy resource at the time of the request.<br>To make changes to the proxy, you provide the token in your request. Network Firewall uses the token to ensure that the proxy hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the proxy again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeResourcePolicy`

- Retrieves a resource policy that you created in a PutResourcePolicy request.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeResourcePolicy`
- CLI: `aws network-firewall describe-resource-policy`
- boto3: `describe_resource_policy` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeResourcePolicy`

Request (`DescribeResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the rule group or firewall policy whose resource policy you want to retrieve. |

Response (`DescribeResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | string | length 1..395000; pattern `\S` | The IAM policy for the resource. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeRuleGroup`

- Returns the data objects for the specified rule group.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeRuleGroup`
- CLI: `aws network-firewall describe-rule-group`
- boto3: `describe_rule_group` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeRuleGroup`

Request (`DescribeRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the rule group. You can't change the name of a rule group after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `RuleGroupArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the rule group.<br>You must specify the ARN or the name, and you can specify both. |
| `Type` | [RuleGroupType](shapes-1.md#rulegrouptype) | no |  | Indicates the type of the rule group. Valid values are:<br>- `STATELESS` - Stateless rules, for use in a Classic Network Firewall policy.<br>- `STATEFUL` - Stateful rules, for use in a Classic Network Firewall policy.<br>- `FIREWALL` - Firewall engine rules, for use in a Next Generation policy.<br>- `IPS` - IPS engine rules, for use in a Next Generation policy.<br>Note:<br>This setting is required for requests that do not include the `RuleGroupARN`. |
| `AnalyzeRuleGroup` | boolean | no | model default `false` | Indicates whether you want Network Firewall to analyze the stateless rules in the rule group for rule behavior such as asymmetric routing. If set to `TRUE`, Network Firewall runs the analysis. |
| `RuleOutputFormat` | [RuleOutputFormat](shapes-1.md#ruleoutputformat) | no |  | For a firewall engine rule group, the format in which to return the rules. Specify one of the following values:<br>- `FIREWALL_RULES` - Returns the rules as structured `FirewallRule` objects.<br>- `RULES_STRING` - Returns the rules as a Suricata-compatible firewall-mode rule string.<br>If you don't specify a format, Network Firewall returns the rules in the format you provided them in. This setting applies only to `FIREWALL` and `IPS` rule groups; IPS engine rule groups support only `RULES_STRING`. |

Response (`DescribeRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the rule group. The token marks the state of the rule group resource at the time of the request.<br>To make changes to the rule group, you provide the token in your request. Network Firewall uses the token to ensure that the rule group hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the rule group again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |
| `RuleGroup` | [RuleGroup](shapes-2.md#rulegroup) |  | The object that defines the rules in a rule group. This, along with RuleGroupResponse, define the rule group. You can retrieve all objects for a rule group by calling DescribeRuleGroup.<br>Network Firewall uses a rule group to inspect and control network traffic. You define stateless rule groups to inspect individual packets and you define stateful rule groups to inspect packets in the context of their traffic flow.<br>To use a rule group, you include it by reference in an Network Firewall firewall policy, then you use the policy in a firewall. You can reference a rule group from more than one firewall policy, and you can use a firewall policy in more than one firewall. |
| `FirewallRuleGroup` | [FirewallRuleGroup](shapes-2.md#firewallrulegroup) |  | The object that defines the rules in a firewall engine rule group, for use in a Next Generation policy. |
| `IpsRuleGroup` | [IpsRuleGroup](shapes-1.md#ipsrulegroup) |  | The object that defines the rules in an IPS engine rule group, for use in a Next Generation policy. |
| `RuleGroupResponse` | [RuleGroupResponse](shapes-2.md#rulegroupresponse) |  | The high-level properties of a rule group. This, along with the RuleGroup, define the rule group. You can retrieve all objects for a rule group by calling DescribeRuleGroup. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeRuleGroupMetadata`

- High-level information about a rule group, returned by operations like create and describe. You can use the information provided in the metadata to retrieve and manage a rule group. You can retrieve all objects for a rule group by calling DescribeRuleGroup.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeRuleGroupMetadata`
- CLI: `aws network-firewall describe-rule-group-metadata`
- boto3: `describe_rule_group_metadata` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeRuleGroupMetadata`

Request (`DescribeRuleGroupMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the rule group. You can't change the name of a rule group after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `RuleGroupArn` | string | no | length 1..256; pattern `^arn:aws` | The descriptive name of the rule group. You can't change the name of a rule group after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `Type` | [RuleGroupType](shapes-1.md#rulegrouptype) | no |  | Indicates the type of the rule group. Valid values are:<br>- `STATELESS` - Stateless rules, for use in a Classic Network Firewall policy.<br>- `STATEFUL` - Stateful rules, for use in a Classic Network Firewall policy.<br>- `FIREWALL` - Firewall engine rules, for use in a Next Generation policy.<br>- `IPS` - IPS engine rules, for use in a Next Generation policy.<br>Note:<br>This setting is required for requests that do not include the `RuleGroupARN`. |

Response (`DescribeRuleGroupMetadataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RuleGroupArn` | string | length 1..256; pattern `^arn:aws` | The descriptive name of the rule group. You can't change the name of a rule group after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `RuleGroupName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the rule group. You can't change the name of a rule group after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `Description` | string | length 0..512; pattern `^.*$` | Returns the metadata objects for the specified rule group. |
| `Type` | [RuleGroupType](shapes-1.md#rulegrouptype) |  | Indicates the type of the rule group. Valid values are:<br>- `STATELESS` - Stateless rules, for use in a Classic Network Firewall policy.<br>- `STATEFUL` - Stateful rules, for use in a Classic Network Firewall policy.<br>- `FIREWALL` - Firewall engine rules, for use in a Next Generation policy.<br>- `IPS` - IPS engine rules, for use in a Next Generation policy.<br>Note:<br>This setting is required for requests that do not include the `RuleGroupARN`. |
| `Capacity` | integer |  | The maximum operating resources that this rule group can use. Rule group capacity is fixed at creation. When you update a rule group, you are limited to this capacity. When you reference a rule group from a firewall policy, Network Firewall reserves this capacity for the rule group.<br>You can retrieve the capacity that would be required for a rule group before you create the rule group by calling CreateRuleGroup with `DryRun` set to `TRUE`. |
| `StatefulRuleOptions` | [StatefulRuleOptions](shapes-2.md#statefulruleoptions) |  |  |
| `LastModifiedTime` | timestamp |  | A timestamp indicating when the rule group was last modified. |
| `VendorName` | string |  | The name of the Amazon Web Services Marketplace vendor that provides this rule group. |
| `ProductId` | string |  | The unique identifier for the product listing associated with this rule group. |
| `ListingName` | string |  | The display name of the product listing for this rule group. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeRuleGroupSummary`

- Returns detailed information for a stateful rule group.<br>For active threat defense Amazon Web Services managed rule groups, this operation provides insight into the protections enabled by the rule group, based on Suricata rule metadata fields. Summaries are available for rule groups you manage and for active threat defense Amazon Web Services managed rule groups.<br>To modify how threat information appears in summaries, use the `SummaryConfiguration` parameter in UpdateRuleGroup.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeRuleGroupSummary`
- CLI: `aws network-firewall describe-rule-group-summary`
- boto3: `describe_rule_group_summary` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeRuleGroupSummary`

Request (`DescribeRuleGroupSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the rule group. You can't change the name of a rule group after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `RuleGroupArn` | string | no | length 1..256; pattern `^arn:aws` | Required. The Amazon Resource Name (ARN) of the rule group.<br>You must specify the ARN or the name, and you can specify both. |
| `Type` | [RuleGroupType](shapes-1.md#rulegrouptype) | no |  | The type of rule group you want a summary for. This is a required field.<br>Valid value: `STATEFUL`<br>Note that `STATELESS` exists but is not currently supported. If you provide `STATELESS`, an exception is returned. |

Response (`DescribeRuleGroupSummaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RuleGroupName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the rule group. You can't change the name of a rule group after you create it. |
| `Description` | string | length 0..512; pattern `^.*$` | A description of the rule group. |
| `Summary` | [Summary](shapes-2.md#summary) |  | A complex type that contains rule information based on the rule group's configured summary settings. The content varies depending on the fields that you specified to extract in your SummaryConfiguration. When you haven't configured any summary settings, this returns an empty array. The response might include:<br>- Rule identifiers<br>- Rule descriptions<br>- Any metadata fields that you specified in your SummaryConfiguration |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeTLSInspectionConfiguration`

- Returns the data objects for the specified TLS inspection configuration.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeTLSInspectionConfiguration`
- CLI: `aws network-firewall describe-tls-inspection-configuration`
- boto3: `describe_tls_inspection_configuration` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeTLSInspectionConfiguration`

Request (`DescribeTLSInspectionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TLSInspectionConfigurationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the TLS inspection configuration.<br>You must specify the ARN or the name, and you can specify both. |
| `TLSInspectionConfigurationName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the TLS inspection configuration. You can't change the name of a TLS inspection configuration after you create it.<br>You must specify the ARN or the name, and you can specify both. |

Response (`DescribeTLSInspectionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic locking. Network Firewall returns a token to your requests that access the TLS inspection configuration. The token marks the state of the TLS inspection configuration resource at the time of the request.<br>To make changes to the TLS inspection configuration, you provide the token in your request. Network Firewall uses the token to ensure that the TLS inspection configuration hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the TLS inspection configuration again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. |
| `TLSInspectionConfiguration` | [TLSInspectionConfiguration](shapes-2.md#tlsinspectionconfiguration) |  | The object that defines a TLS inspection configuration. This, along with TLSInspectionConfigurationResponse, define the TLS inspection configuration. You can retrieve all objects for a TLS inspection configuration by calling DescribeTLSInspectionConfiguration.<br>Network Firewall uses a TLS inspection configuration to decrypt traffic. Network Firewall re-encrypts the traffic before sending it to its destination.<br>To use a TLS inspection configuration, you add it to a new Network Firewall firewall policy, then you apply the firewall policy to a firewall. Network Firewall acts as a proxy service to decrypt and inspect the traffic traveling through your firewalls. You can reference a TLS inspection configuration from more than one firewall policy, and you can use a firewall policy in more than one firewall. For more information about using TLS inspection configurations, see [Inspecting SSL/TLS traffic with TLS inspection configurations](https://docs.aws.amazon.com/network-firewall/latest/developerguide/tls-inspection.html) in the Network Firewall Developer Guide. |
| `TLSInspectionConfigurationResponse` | [TLSInspectionConfigurationResponse](shapes-2.md#tlsinspectionconfigurationresponse) |  | The high-level properties of a TLS inspection configuration. This, along with the TLSInspectionConfiguration, define the TLS inspection configuration. You can retrieve all objects for a TLS inspection configuration by calling DescribeTLSInspectionConfiguration. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeVpcEndpointAssociation`

- Returns the data object for the specified VPC endpoint association.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DescribeVpcEndpointAssociation`
- CLI: `aws network-firewall describe-vpc-endpoint-association`
- boto3: `describe_vpc_endpoint_association` (client `network-firewall`)
- IAM actions: `network-firewall:DescribeVpcEndpointAssociation`

Request (`DescribeVpcEndpointAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointAssociationArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a VPC endpoint association. |

Response (`DescribeVpcEndpointAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcEndpointAssociation` | [VpcEndpointAssociation](shapes-2.md#vpcendpointassociation) |  | The configuration settings for the VPC endpoint association. These settings include the firewall and the VPC and subnet to use for the firewall endpoint. |
| `VpcEndpointAssociationStatus` | [VpcEndpointAssociationStatus](shapes-2.md#vpcendpointassociationstatus) |  | Detailed information about the current status of a VpcEndpointAssociation. You can retrieve this by calling DescribeVpcEndpointAssociation and providing the VPC endpoint association ARN. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DisassociateAvailabilityZones`

- Removes the specified Availability Zone associations from a transit gateway-attached firewall. This removes the firewall endpoints from these Availability Zones and stops traffic filtering in those zones. Before removing an Availability Zone, ensure you've updated your transit gateway route tables to redirect traffic appropriately.<br>Note:<br>If `AvailabilityZoneChangeProtection` is enabled, you must first disable it using UpdateAvailabilityZoneChangeProtection.<br>To verify the status of your Availability Zone changes, use DescribeFirewall.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DisassociateAvailabilityZones`
- CLI: `aws network-firewall disassociate-availability-zones`
- boto3: `disassociate_availability_zones` (client `network-firewall`)
- IAM actions: `network-firewall:DisassociateAvailabilityZones`

Request (`DisassociateAvailabilityZonesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `AvailabilityZoneMappings` | list<[AvailabilityZoneMapping](shapes-1.md#availabilityzonemapping)> | yes |  | Required. The Availability Zones to remove from the firewall's configuration. |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | The type of firewall that the request targets. Network Firewall supports the following firewall types:<br>- `IGW_FIREWALL` - An internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC.<br>- `FIREWALL` - A standard Network Firewall firewall.<br>If you specify the firewall ARN, the type must match the resource type in the ARN. If you specify only the firewall name, Network Firewall uses this value to identify the firewall. If you don't specify a type, the default is `FIREWALL`. |

Response (`DisassociateAvailabilityZonesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `AvailabilityZoneMappings` | list<[AvailabilityZoneMapping](shapes-1.md#availabilityzonemapping)> |  | The remaining Availability Zones where the firewall has endpoints after the disassociation. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DisassociateSubnets`

- Removes the specified subnet associations from the firewall. This removes the firewall endpoints from the subnets and removes any network filtering protections that the endpoints were providing.<br>For a proxy mode firewall, this also removes the firewall's proxy DNS record in the Availability Zone and detaches the Availability Zone's NAT gateway from the firewall. Network Firewall keeps the NAT gateway. You can't remove the firewall's last Availability Zone. To do that, delete the firewall. If a VPC endpoint association exists in the Availability Zone, delete it first.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.DisassociateSubnets`
- CLI: `aws network-firewall disassociate-subnets`
- boto3: `disassociate_subnets` (client `network-firewall`)
- IAM actions: `network-firewall:DisassociateSubnets`

Request (`DisassociateSubnetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `SubnetIds` | list<string> | yes |  | The unique identifiers for the subnets that you want to disassociate. |

Response (`DisassociateSubnetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallName` | string | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `SubnetMappings` | list<[SubnetMapping](shapes-2.md#subnetmapping)> |  | The IDs of the subnets that are associated with the firewall. |
| `UpdateToken` | string | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request.<br>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.<br>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTokenException`](shapes-1.md#invalidtokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetAnalysisReportResults`

- The results of a `COMPLETED` analysis report generated with StartAnalysisReport.<br>For more information, see AnalysisTypeReportResult.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.GetAnalysisReportResults`
- CLI: `aws network-firewall get-analysis-report-results`
- boto3: `get_analysis_report_results` (client `network-firewall`)
- IAM actions: `network-firewall:GetAnalysisReportResults`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AnalysisReportResults`, pageSize `MaxResults`

Request (`GetAnalysisReportResultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `AnalysisReportId` | string | yes | length 1..128; pattern `^\S+$` | The unique ID of the query that ran when you requested an analysis report. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `NextToken` | string | no | length 1..1024 | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |

Response (`GetAnalysisReportResultsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | string |  | The status of the analysis report you specify. Statuses include `RUNNING`, `COMPLETED`, or `FAILED`. |
| `StartTime` | timestamp |  | The date and time within the last 30 days from which to start retrieving analysis data, in UTC format (for example, `YYYY-MM-DDTHH:MM:SSZ`. |
| `EndTime` | timestamp |  | The date and time, up to the current date, from which to stop retrieving analysis data, in UTC format (for example, `YYYY-MM-DDTHH:MM:SSZ`). |
| `ReportTime` | timestamp |  | The date and time the analysis report was ran. |
| `AnalysisType` | [EnabledAnalysisType](shapes-1.md#enabledanalysistype) |  | The type of traffic that will be used to generate a report. |
| `NextToken` | string | length 1..1024 | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `AnalysisReportResults` | list<[AnalysisTypeReportResult](shapes-2.md#analysistypereportresult)> |  | Retrieves the results of a traffic analysis report. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListAnalysisReports`

- Returns a list of all traffic analysis reports generated within the last 30 days.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListAnalysisReports`
- CLI: `aws network-firewall list-analysis-reports`
- boto3: `list_analysis_reports` (client `network-firewall`)
- IAM actions: `network-firewall:ListAnalysisReports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AnalysisReports`, pageSize `MaxResults`

Request (`ListAnalysisReportsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it.<br>You must specify the ARN or the name, and you can specify both. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>You must specify the ARN or the name, and you can specify both. |
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListAnalysisReportsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnalysisReports` | list<[AnalysisReport](shapes-1.md#analysisreport)> |  | The `id` and `ReportTime` associated with a requested analysis report. Does not provide the status of the analysis report. |
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListContainerAssociations`

- Lists the container associations in your account and Region. Use the `NextToken` parameter in subsequent requests to retrieve additional results.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListContainerAssociations`
- CLI: `aws network-firewall list-container-associations`
- boto3: `list_container_associations` (client `network-firewall`)
- IAM actions: `network-firewall:ListContainerAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ContainerAssociations`, pageSize `MaxResults`

Request (`ListContainerAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Response (`ListContainerAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContainerAssociations` | list<[ContainerAssociationSummary](shapes-1.md#containerassociationsummary)> |  | The container association metadata objects for the account and Region. |
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListContextStores`

- Lists the active context stores that are associated with your firewalls. A context store records network resources that can be used to evaluate context-aware rules. You can list the following resource types: VPCs, subnets, security groups, and transit gateway attachments.<br>When using a small page size, a single call might not return the full list. A response can contain fewer than `MaxResults` results, or none, and still include a `NextToken`. Keep making requests until the response does not include a `NextToken`.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListContextStores`
- CLI: `aws network-firewall list-context-stores`
- boto3: `list_context_stores` (client `network-firewall`)
- IAM actions: `network-firewall:ListContextStores`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ContextStores`, pageSize `MaxResults`

Request (`ListContextStoresRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListContextStoresResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `ContextStores` | list<[ContextStore](shapes-1.md#contextstore)> |  | The context stores that are associated with your firewalls. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListFirewallPolicies`

- Retrieves the metadata for the firewall policies that you have defined. Depending on your setting for max results and the number of firewall policies, a single call might not return the full list.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListFirewallPolicies`
- CLI: `aws network-firewall list-firewall-policies`
- boto3: `list_firewall_policies` (client `network-firewall`)
- IAM actions: `network-firewall:ListFirewallPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FirewallPolicies`, pageSize `MaxResults`

Request (`ListFirewallPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListFirewallPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `FirewallPolicies` | list<[FirewallPolicyMetadata](shapes-1.md#firewallpolicymetadata)> |  | The metadata for the firewall policies. Depending on your setting for max results and the number of firewall policies that you have, this might not be the full list. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListFirewallPoliciesV2`

- Retrieves the metadata for the Next Generation policies that you have defined. Depending on your setting for max results and the number of firewall policies, a single call might not return the full list.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListFirewallPoliciesV2`
- CLI: `aws network-firewall list-firewall-policies-v2`
- boto3: `list_firewall_policies_v2` (client `network-firewall`)
- IAM actions: `network-firewall:ListFirewallPoliciesV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FirewallPoliciesV2`, pageSize `MaxResults`

Request (`ListFirewallPoliciesV2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListFirewallPoliciesV2Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `FirewallPoliciesV2` | list<[FirewallPolicyV2Metadata](shapes-1.md#firewallpolicyv2metadata)> |  | The metadata for the Next Generation policies. Depending on your setting for max results and the number of firewall policies that you have, this might not be the full list. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListFirewalls`

- Retrieves the metadata for the firewalls that you have defined. If you provide VPC identifiers in your request, this returns only the firewalls for those VPCs.<br>Depending on your setting for max results and the number of firewalls, a single call might not return the full list.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListFirewalls`
- CLI: `aws network-firewall list-firewalls`
- boto3: `list_firewalls` (client `network-firewall`)
- IAM actions: `network-firewall:ListFirewalls`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Firewalls`, pageSize `MaxResults`

Request (`ListFirewallsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `VpcIds` | list<string> | no |  | The unique identifiers of the VPCs that you want Network Firewall to retrieve the firewalls for. Leave this blank to retrieve all firewalls that you have defined. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |
| `FirewallType` | [FirewallType](shapes-1.md#firewalltype) | no |  | Specifies the firewall type to filter the results by. You can specify one of the following values:<br>- `IGW_FIREWALL` - Returns only internet gateway firewalls, which Amazon Web Services Network Security Manager creates and manages for your VPCs.<br>- `FIREWALL` - Returns only standard Network Firewall firewalls.<br>If you don't specify a type, the default is to return firewalls of both types. |

Response (`ListFirewallsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `Firewalls` | list<[FirewallMetadata](shapes-1.md#firewallmetadata)> |  | The firewall metadata objects for the VPCs that you specified. Depending on your setting for max results and the number of firewalls you have, a single call might not be the full list. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListFlowOperationResults`

- Returns the results of a specific flow operation.<br>Flow operations let you manage the flows tracked in the flow table, also known as the firewall table.<br>A flow is network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be considered part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListFlowOperationResults`
- CLI: `aws network-firewall list-flow-operation-results`
- boto3: `list_flow_operation_results` (client `network-firewall`)
- IAM actions: `network-firewall:ListFlowOperationResults`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Flows`, pageSize `MaxResults`

Request (`ListFlowOperationResultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FlowOperationId` | string | yes | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A unique identifier for the flow operation. This ID is returned in the responses to start and list commands. You provide to describe commands. |
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |
| `AvailabilityZone` | string | no |  | The name of the Availability Zone where the firewall is located. For example, `us-east-2a`.<br>Defines the scope a flow operation. You can use up to 20 filters to configure a single flow operation. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone where the firewall is located. For example, `use2-az1`. Availability Zone IDs are the same in every Amazon Web Services account, so use this parameter when you coordinate resources across accounts. Specify either `AvailabilityZone` or `AvailabilityZoneId`, not both. If you specify both, the request fails. |
| `VpcEndpointId` | string | no | length 5..256; pattern `^vpce-[a-zA-Z0-9]*$` | A unique identifier for the primary endpoint associated with a firewall. |
| `VpcEndpointAssociationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a VPC endpoint association. |

Response (`ListFlowOperationResultsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallArn` | string | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `AvailabilityZone` | string |  | The name of the Availability Zone where the firewall is located. For example, `us-east-2a`.<br>Defines the scope a flow operation. You can use up to 20 filters to configure a single flow operation. |
| `AvailabilityZoneId` | string |  | The ID of the Availability Zone where the firewall is located. For example, `use2-az1`. |
| `VpcEndpointAssociationArn` | string | length 1..256; pattern `^arn:aws` |  |
| `VpcEndpointId` | string | length 5..256; pattern `^vpce-[a-zA-Z0-9]*$` |  |
| `FlowOperationId` | string | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A unique identifier for the flow operation. This ID is returned in the responses to start and list commands. You provide to describe commands. |
| `FlowOperationStatus` | [FlowOperationStatus](shapes-1.md#flowoperationstatus) |  | Returns the status of the flow operation. This string is returned in the responses to start, list, and describe commands.<br>If the status is `COMPLETED_WITH_ERRORS`, results may be returned with any number of `Flows` missing from the response. If the status is `FAILED`, `Flows` returned will be empty. |
| `StatusMessage` | string | length 1..256; pattern `^[a-zA-Z0-9- ]+$` | If the asynchronous operation fails, Network Firewall populates this with the reason for the error or failure. Options include `Flow operation error` and `Flow timeout`. |
| `FlowRequestTimestamp` | timestamp |  | A timestamp indicating when the Suricata engine identified flows impacted by an operation. |
| `Flows` | list<[Flow](shapes-1.md#flow)> |  | Any number of arrays, where each array is a single flow identified in the scope of the operation. If multiple flows were in the scope of the operation, multiple `Flows` arrays are returned. |
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListFlowOperations`

- Returns a list of all flow operations ran in a specific firewall. You can optionally narrow the request scope by specifying the operation type or Availability Zone associated with a firewall's flow operations.<br>Flow operations let you manage the flows tracked in the flow table, also known as the firewall table.<br>A flow is network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be considered part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListFlowOperations`
- CLI: `aws network-firewall list-flow-operations`
- boto3: `list_flow_operations` (client `network-firewall`)
- IAM actions: `network-firewall:ListFlowOperations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FlowOperations`, pageSize `MaxResults`

Request (`ListFlowOperationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `AvailabilityZone` | string | no |  | The name of the Availability Zone where the firewall is located. For example, `us-east-2a`.<br>Defines the scope a flow operation. You can use up to 20 filters to configure a single flow operation. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone where the firewall is located. For example, `use2-az1`. Availability Zone IDs are the same in every Amazon Web Services account, so use this parameter when you coordinate resources across accounts. Specify either `AvailabilityZone` or `AvailabilityZoneId`, not both. If you specify both, the request fails. |
| `VpcEndpointAssociationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a VPC endpoint association. |
| `VpcEndpointId` | string | no | length 5..256; pattern `^vpce-[a-zA-Z0-9]*$` | A unique identifier for the primary endpoint associated with a firewall. |
| `FlowOperationType` | [FlowOperationType](shapes-1.md#flowoperationtype) | no |  | An optional string that defines whether any or all operation types are returned. |
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListFlowOperationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlowOperations` | list<[FlowOperationMetadata](shapes-1.md#flowoperationmetadata)> |  | Flow operations let you manage the flows tracked in the flow table, also known as the firewall table.<br>A flow is network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be considered part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort. |
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListResourcesInContextStore`

- Lists the resources that a context store records. The context store must be associated with a transit gateway that your firewall is attached to. You can filter the results by Region, resource type, or both.<br>When using a small page size, a single call might not return the full list. A response can contain fewer than `MaxResults` results, or none, and still include a `NextToken`. Keep making requests until the response does not include a `NextToken`.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListResourcesInContextStore`
- CLI: `aws network-firewall list-resources-in-context-store`
- boto3: `list_resources_in_context_store` (client `network-firewall`)
- IAM actions: `network-firewall:ListResourcesInContextStore`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceContexts`, pageSize `MaxResults`

Request (`ListResourcesInContextStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContextStoreId` | string | yes |  | The unique identifier of the context store. To get the identifiers of the context stores that are associated with your firewalls, call `ListContextStores`. |
| `Filters` | [ContextFilters](shapes-1.md#contextfilters) | no |  | Optional filters that limit the results to resources in a specific Region, of a specific resource type, or both. If you specify both filters, Network Firewall returns only the resources that match both. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request.<br>A token is valid only for the same `ContextStoreId` and filters as the request that returned it. |

Response (`ListResourcesInContextStoreResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceContexts` | list<[ResourceContext](shapes-1.md#resourcecontext)> |  | The resources that the context store records and that match your filters. |
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListRuleGroups`

- Retrieves the metadata for the rule groups that you have defined. Depending on your setting for max results and the number of rule groups, a single call might not return the full list.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListRuleGroups`
- CLI: `aws network-firewall list-rule-groups`
- boto3: `list_rule_groups` (client `network-firewall`)
- IAM actions: `network-firewall:ListRuleGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RuleGroups`, pageSize `MaxResults`

Request (`ListRuleGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |
| `Scope` | [ResourceManagedStatus](shapes-1.md#resourcemanagedstatus) | no |  | The scope of the request. The default setting of `ACCOUNT` or a setting of `NULL` returns all of the rule groups in your account. A setting of `MANAGED` returns all available managed rule groups. |
| `ManagedType` | [ResourceManagedType](shapes-1.md#resourcemanagedtype) | no |  | Indicates the general category of the Amazon Web Services managed rule group. |
| `SubscriptionStatus` | [SubscriptionStatus](shapes-2.md#subscriptionstatus) | no |  | Filters the results to show only rule groups with the specified subscription status. Use this to find subscribed or unsubscribed rule groups. |
| `Type` | [RuleGroupType](shapes-1.md#rulegrouptype) | no |  | Indicates whether the rule group is stateless or stateful. If the rule group is stateless, it contains stateless rules. If it is stateful, it contains stateful rules. |

Response (`ListRuleGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `RuleGroups` | list<[RuleGroupMetadata](shapes-1.md#rulegroupmetadata)> |  | The rule group metadata objects that you've defined. Depending on your setting for max results and the number of rule groups, this might not be the full list. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListTLSInspectionConfigurations`

- Retrieves the metadata for the TLS inspection configurations that you have defined. Depending on your setting for max results and the number of TLS inspection configurations, a single call might not return the full list.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListTLSInspectionConfigurations`
- CLI: `aws network-firewall list-tls-inspection-configurations`
- boto3: `list_tls_inspection_configurations` (client `network-firewall`)
- IAM actions: `network-firewall:ListTLSInspectionConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TLSInspectionConfigurations`, pageSize `MaxResults`

Request (`ListTLSInspectionConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListTLSInspectionConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `TLSInspectionConfigurations` | list<[TLSInspectionConfigurationMetadata](shapes-2.md#tlsinspectionconfigurationmetadata)> |  | The TLS inspection configuration metadata objects that you've defined. Depending on your setting for max results and the number of TLS inspection configurations, this might not be the full list. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListTagsForResource`

- Retrieves the tags associated with the specified resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource.<br>You can tag the Amazon Web Services resources that you manage through Network Firewall: firewalls, firewall policies, and rule groups.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListTagsForResource`
- CLI: `aws network-firewall list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `network-firewall`)
- IAM actions: `network-firewall:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`, pageSize `MaxResults`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 0..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |
| `ResourceArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | length 1..200 | The tags that are associated with the resource. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListVpcEndpointAssociations`

- Retrieves the metadata for the VPC endpoint associations that you have defined. If you specify a fireawll, this returns only the endpoint associations for that firewall.<br>Depending on your setting for max results and the number of associations, a single call might not return the full list.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.ListVpcEndpointAssociations`
- CLI: `aws network-firewall list-vpc-endpoint-associations`
- boto3: `list_vpc_endpoint_associations` (client `network-firewall`)
- IAM actions: `network-firewall:ListVpcEndpointAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VpcEndpointAssociations`, pageSize `MaxResults`

Request (`ListVpcEndpointAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall.<br>If you don't specify this, Network Firewall retrieves all VPC endpoint associations that you have defined. |

Response (`ListVpcEndpointAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..4096; pattern `^[0-9A-Za-z:\/+=]+$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `VpcEndpointAssociations` | list<[VpcEndpointAssociationMetadata](shapes-2.md#vpcendpointassociationmetadata)> |  | The VPC endpoint assocation metadata objects for the firewall that you specified. If you didn't specify a firewall, this is all VPC endpoint associations that you have defined.<br>Depending on your setting for max results and the number of firewalls you have, a single call might not be the full list. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `PutResourcePolicy`

- Creates or updates an IAM policy for your rule group, firewall policy, or firewall. Use this to share these resources between accounts. This operation works in conjunction with the Amazon Web Services Resource Access Manager (RAM) service to manage resource sharing for Network Firewall.<br>For information about using sharing with Network Firewall resources, see [Sharing Network Firewall resources](https://docs.aws.amazon.com/network-firewall/latest/developerguide/sharing.html) in the Network Firewall Developer Guide.<br>Use this operation to create or update a resource policy for your Network Firewall rule group, firewall policy, or firewall. In the resource policy, you specify the accounts that you want to share the Network Firewall resource with and the operations that you want the accounts to be able to perform.<br>When you add an account in the resource policy, you then run the following Resource Access Manager (RAM) operations to access and accept the shared resource.<br>- [GetResourceShareInvitations](https://docs.aws.amazon.com/ram/latest/APIReference/API_GetResourceShareInvitations.html) - Returns the Amazon Resource Names (ARNs) of the resource share invitations.<br>- [AcceptResourceShareInvitation](https://docs.aws.amazon.com/ram/latest/APIReference/API_AcceptResourceShareInvitation.html) - Accepts the share invitation for a specified resource share.<br>For additional information about resource sharing using RAM, see [Resource Access Manager User Guide](https://docs.aws.amazon.com/ram/latest/userguide/what-is.html).
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.PutResourcePolicy`
- CLI: `aws network-firewall put-resource-policy`
- boto3: `put_resource_policy` (client `network-firewall`)
- IAM actions: `network-firewall:PutResourcePolicy`

Request (`PutResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the account that you want to share your Network Firewall resources with. |
| `Policy` | string | yes | length 1..395000; pattern `\S` | The IAM policy statement that lists the accounts that you want to share your Network Firewall resources with and the operations that you want the accounts to be able to perform.<br>For a rule group resource, you can specify the following operations in the Actions section of the statement:<br>- network-firewall:CreateFirewallPolicy<br>- network-firewall:UpdateFirewallPolicy<br>- network-firewall:ListRuleGroups<br>For a firewall policy resource, you can specify the following operations in the Actions section of the statement:<br>- network-firewall:AssociateFirewallPolicy<br>- network-firewall:ListFirewallPolicies<br>For a firewall resource, you can specify the following operations in the Actions section of the statement:<br>- network-firewall:CreateVpcEndpointAssociation<br>- network-firewall:DescribeFirewallMetadata<br>- network-firewall:ListFirewalls<br>In the Resource section of the statement, you specify the ARNs for the Network Firewall resources that you want to share with the account that you specified in `Arn`. |

Response (`PutResourcePolicyResponse`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidResourcePolicyException`](shapes-1.md#invalidresourcepolicyexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `RejectNetworkFirewallTransitGatewayAttachment`

- Rejects a transit gateway attachment request for Network Firewall. When you reject the attachment request, Network Firewall cancels the creation of routing components between the transit gateway and firewall endpoints.<br>Only the transit gateway owner can reject the attachment. After rejection, no traffic will flow through the firewall endpoints for this attachment.<br>Use DescribeFirewall to monitor the rejection status. To accept the attachment instead of rejecting it, use AcceptNetworkFirewallTransitGatewayAttachment.<br>Note:<br>Once rejected, you cannot reverse this action. To establish connectivity, you must create a new transit gateway-attached firewall.
- HTTP: `POST /` with `X-Amz-Target: NetworkFirewall_20201112.RejectNetworkFirewallTransitGatewayAttachment`
- CLI: `aws network-firewall reject-network-firewall-transit-gateway-attachment`
- boto3: `reject_network_firewall_transit_gateway_attachment` (client `network-firewall`)
- IAM actions: `network-firewall:RejectNetworkFirewallTransitGatewayAttachment`

Request (`RejectNetworkFirewallTransitGatewayAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes | length 1..128; pattern `^tgw-attach-[0-9a-z]+$` | Required. The unique identifier of the transit gateway attachment to reject. This ID is returned in the response when creating a transit gateway-attached firewall. |

Response (`RejectNetworkFirewallTransitGatewayAttachmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayAttachmentId` | string | length 1..128; pattern `^tgw-attach-[0-9a-z]+$` | The unique identifier of the transit gateway attachment that was rejected. |
| `TransitGatewayAttachmentStatus` | [TransitGatewayAttachmentStatus](shapes-2.md#transitgatewayattachmentstatus) |  | The current status of the transit gateway attachment. Valid values are:<br>- `CREATING` - The attachment is being created<br>- `DELETING` - The attachment is being deleted<br>- `DELETED` - The attachment has been deleted<br>- `FAILED` - The attachment creation has failed and cannot be recovered<br>- `ERROR` - The attachment is in an error state that might be recoverable<br>- `READY` - The attachment is active and processing traffic<br>- `PENDING_ACCEPTANCE` - The attachment is waiting to be accepted<br>- `REJECTING` - The attachment is in the process of being rejected<br>- `REJECTED` - The attachment has been rejected<br>For information about troubleshooting endpoint failures, see [Troubleshooting firewall endpoint failures](https://docs.aws.amazon.com/network-firewall/latest/developerguide/firewall-troubleshooting-endpoint-failures.html) in the Network Firewall Developer Guide. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-firewall.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/network-firewall/2020-11-12/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/network-firewall/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

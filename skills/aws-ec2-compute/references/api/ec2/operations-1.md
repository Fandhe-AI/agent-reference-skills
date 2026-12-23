---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 1/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AcceptAddressTransfer`

- Accepts an Elastic IP address transfer. For more information, see [Accept a transferred Elastic IP address](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-eips.html#using-instance-addressing-eips-transfer-accept) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=AcceptAddressTransfer`
- CLI: `aws ec2 accept-address-transfer`
- boto3: `accept_address_transfer` (client `ec2`)
- IAM actions: `ec2:AcceptAddressTransfer`, `ec2:CreateTags`

Request (`AcceptAddressTransferRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | yes |  | The Elastic IP address you are accepting for transfer. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AcceptAddressTransferResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddressTransfer` | [AddressTransfer](shapes-1.md#addresstransfer) |  | An Elastic IP address transfer. |

### `AcceptCapacityReservationBillingOwnership`

- Accepts a request to assign billing of the available capacity of a shared Capacity Reservation to your account. For more information, see [Billing assignment for shared Amazon EC2 Capacity Reservations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/assign-billing.html).
- HTTP: `POST /` with `Action=AcceptCapacityReservationBillingOwnership`
- CLI: `aws ec2 accept-capacity-reservation-billing-ownership`
- boto3: `accept_capacity_reservation_billing_ownership` (client `ec2`)
- IAM actions: `ec2:AcceptCapacityReservationBillingOwnership`

Request (`AcceptCapacityReservationBillingOwnershipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `CapacityReservationId` | string | yes |  | The ID of the Capacity Reservation for which to accept the request. |

Response (`AcceptCapacityReservationBillingOwnershipResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `AcceptReservedInstancesExchangeQuote`

- Accepts the Convertible Reserved Instance exchange quote described in the GetReservedInstancesExchangeQuote call.
- HTTP: `POST /` with `Action=AcceptReservedInstancesExchangeQuote`
- CLI: `aws ec2 accept-reserved-instances-exchange-quote`
- boto3: `accept_reserved_instances_exchange_quote` (client `ec2`)
- IAM actions: `ec2:AcceptReservedInstancesExchangeQuote`

Request (`AcceptReservedInstancesExchangeQuoteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ReservedInstanceIds` | list<string> | yes |  | The IDs of the Convertible Reserved Instances to exchange for another Convertible Reserved Instance of the same or higher value. |
| `TargetConfigurations` | list<[TargetConfigurationRequest](shapes-12.md#targetconfigurationrequest)> | no |  | The configuration of the target Convertible Reserved Instance to exchange for your current Convertible Reserved Instances. |

Response (`AcceptReservedInstancesExchangeQuoteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExchangeId` | string |  | The ID of the successful exchange. |

### `AcceptTransitGatewayClientVpnAttachment`

- Accepts a Transit Gateway attachment request for a Client VPN endpoint. The Transit Gateway owner must accept the attachment request before the Client VPN endpoint can route traffic through the Transit Gateway.
- HTTP: `POST /` with `Action=AcceptTransitGatewayClientVpnAttachment`
- CLI: `aws ec2 accept-transit-gateway-client-vpn-attachment`
- boto3: `accept_transit_gateway_client_vpn_attachment` (client `ec2`)
- IAM actions: `ec2:AcceptTransitGatewayClientVpnAttachment`

Request (`AcceptTransitGatewayClientVpnAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the Transit Gateway attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AcceptTransitGatewayClientVpnAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayClientVpnAttachment` | [TransitGatewayClientVpnAttachment](shapes-12.md#transitgatewayclientvpnattachment) |  | Information about the Transit Gateway Client VPN attachment. |

### `AcceptTransitGatewayMulticastDomainAssociations`

- Accepts a request to associate subnets with a transit gateway multicast domain.
- HTTP: `POST /` with `Action=AcceptTransitGatewayMulticastDomainAssociations`
- CLI: `aws ec2 accept-transit-gateway-multicast-domain-associations`
- boto3: `accept_transit_gateway_multicast_domain_associations` (client `ec2`)
- IAM actions: `ec2:AcceptTransitGatewayMulticastDomainAssociations`

Request (`AcceptTransitGatewayMulticastDomainAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | no |  | The ID of the transit gateway multicast domain. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the transit gateway attachment. |
| `SubnetIds` | list<string> | no |  | The IDs of the subnets to associate with the transit gateway multicast domain. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AcceptTransitGatewayMulticastDomainAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Associations` | [TransitGatewayMulticastDomainAssociations](shapes-12.md#transitgatewaymulticastdomainassociations) |  | Information about the multicast domain associations. |

### `AcceptTransitGatewayPeeringAttachment`

- Accepts a transit gateway peering attachment request. The peering attachment must be in the `pendingAcceptance` state.
- HTTP: `POST /` with `Action=AcceptTransitGatewayPeeringAttachment`
- CLI: `aws ec2 accept-transit-gateway-peering-attachment`
- boto3: `accept_transit_gateway_peering_attachment` (client `ec2`)
- IAM actions: `ec2:AcceptTransitGatewayPeeringAttachment`

Request (`AcceptTransitGatewayPeeringAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the transit gateway attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AcceptTransitGatewayPeeringAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPeeringAttachment` | [TransitGatewayPeeringAttachment](shapes-12.md#transitgatewaypeeringattachment) |  | The transit gateway peering attachment. |

### `AcceptTransitGatewaySseConnectAttachment`

- Accepts an SSE Connect attachment to a transit gateway. To use this operation, you must have ownership of the transit gateway and must have shared it with the SSE Connect owner using Amazon Web Services Resource Access Manager (Amazon Web Services RAM).<br>The attachment must be in the `pendingAcceptance` state. To reject the attachment, use RejectTransitGatewaySseConnectAttachment.
- HTTP: `POST /` with `Action=AcceptTransitGatewaySseConnectAttachment`
- CLI: `aws ec2 accept-transit-gateway-sse-connect-attachment`
- boto3: `accept_transit_gateway_sse_connect_attachment` (client `ec2`)
- IAM actions: `ec2:AcceptTransitGatewaySseConnectAttachment`

Request (`AcceptTransitGatewaySseConnectAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the SSE Connect attachment to accept. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AcceptTransitGatewaySseConnectAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayAttachment` | [TransitGatewayAttachment](shapes-12.md#transitgatewayattachment) |  | The SSE Connect attachment that you accepted, including its state. |

### `AcceptTransitGatewayVpcAttachment`

- Accepts a request to attach a VPC to a transit gateway.<br>The VPC attachment must be in the `pendingAcceptance` state. Use DescribeTransitGatewayVpcAttachments to view your pending VPC attachment requests. Use RejectTransitGatewayVpcAttachment to reject a VPC attachment request.
- HTTP: `POST /` with `Action=AcceptTransitGatewayVpcAttachment`
- CLI: `aws ec2 accept-transit-gateway-vpc-attachment`
- boto3: `accept_transit_gateway_vpc_attachment` (client `ec2`)
- IAM actions: `ec2:AcceptTransitGatewayVpcAttachment`

Request (`AcceptTransitGatewayVpcAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AcceptTransitGatewayVpcAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayVpcAttachment` | [TransitGatewayVpcAttachment](shapes-13.md#transitgatewayvpcattachment) |  | The VPC attachment. |

### `AcceptVpcEndpointConnections`

- Accepts connection requests to your VPC endpoint service.
- HTTP: `POST /` with `Action=AcceptVpcEndpointConnections`
- CLI: `aws ec2 accept-vpc-endpoint-connections`
- boto3: `accept_vpc_endpoint_connections` (client `ec2`)
- IAM actions: `ec2:AcceptVpcEndpointConnections`

Request (`AcceptVpcEndpointConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ServiceId` | string | yes |  | The ID of the VPC endpoint service. |
| `VpcEndpointIds` | list<string> | yes |  | The IDs of the interface VPC endpoints.<br>You must specify either `VpcEndpointIds` or `TransitGatewayAttachmentIds`, but not both. |
| `TransitGatewayAttachmentIds` | list<string> | no | length 0..50 | The IDs of the transit gateway attachments to accept. This parameter is supported only for Gateway Load Balancer endpoint services.<br>You must specify either `VpcEndpointIds` or `TransitGatewayAttachmentIds`, but not both. |

Response (`AcceptVpcEndpointConnectionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Unsuccessful` | list<[UnsuccessfulItem](shapes-13.md#unsuccessfulitem)> |  | Information about the interface endpoints that were not accepted, if applicable. |

### `AcceptVpcPeeringConnection`

- Accept a VPC peering connection request. To accept a request, the VPC peering connection must be in the `pending-acceptance` state, and you must be the owner of the peer VPC. Use DescribeVpcPeeringConnections to view your outstanding VPC peering connection requests.<br>For an inter-Region VPC peering connection request, you must accept the VPC peering connection in the Region of the accepter VPC.<br>If the requester allows multipath resilience, accepting the request also allows multipath resilience for the accepter VPC, and the `multipathResilienceStatus` of the VPC peering connection becomes `enabled`. Additional charges apply. For more information, see [Amazon VPC pricing](http://aws.amazon.com/vpc/pricing/). To stop allowing multipath resilience for the accepter VPC, use ModifyVpcPeeringConnectionOptions and set `AllowMultipathResilience` to `false`.
- HTTP: `POST /` with `Action=AcceptVpcPeeringConnection`
- CLI: `aws ec2 accept-vpc-peering-connection`
- boto3: `accept_vpc_peering_connection` (client `ec2`)
- IAM actions: `ec2:AcceptVpcPeeringConnection`

Request (`AcceptVpcPeeringConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcPeeringConnectionId` | string | yes |  | The ID of the VPC peering connection. You must specify this parameter in the request. |

Response (`AcceptVpcPeeringConnectionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcPeeringConnection` | [VpcPeeringConnection](shapes-15.md#vpcpeeringconnection) |  | Information about the VPC peering connection. |

### `AdvertiseByoipCidr`

- Advertises an IPv4 or IPv6 address range that is provisioned for use with your Amazon Web Services resources through bring your own IP addresses (BYOIP).<br>You can perform this operation at most once every 10 seconds, even if you specify different address ranges each time.<br>We recommend that you stop advertising the BYOIP CIDR from other locations when you advertise it from Amazon Web Services. To minimize down time, you can configure your Amazon Web Services resources to use an address from a BYOIP CIDR before it is advertised, and then simultaneously stop advertising it from the current location and start advertising it through Amazon Web Services.<br>It can take a few minutes before traffic to the specified addresses starts routing to Amazon Web Services because of BGP propagation delays.
- HTTP: `POST /` with `Action=AdvertiseByoipCidr`
- CLI: `aws ec2 advertise-byoip-cidr`
- boto3: `advertise_byoip_cidr` (client `ec2`)
- IAM actions: `ec2:AdvertiseByoipCidr`

Request (`AdvertiseByoipCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes |  | The address range, in CIDR notation. This must be the exact range that you provisioned. You can't advertise only a portion of the provisioned range. |
| `Asn` | string | no |  | The public 2-byte or 4-byte ASN that you want to advertise. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkBorderGroup` | string | no |  | If you have [Local Zones](https://docs.aws.amazon.com/local-zones/latest/ug/how-local-zones-work.html) enabled, you can choose a network border group for Local Zones when you provision and advertise a BYOIPv4 CIDR. Choose the network border group carefully as the EIP and the Amazon Web Services resource it is associated with must reside in the same network border group.<br>You can provision BYOIP address ranges to and advertise them in the following Local Zone network border groups:<br>- us-east-1-dfw-2<br>- us-west-2-lax-1<br>- us-west-2-phx-2<br>Note:<br>You cannot provision or advertise BYOIPv6 address ranges in Local Zones at this time. |

Response (`AdvertiseByoipCidrResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByoipCidr` | [ByoipCidr](shapes-1.md#byoipcidr) |  | Information about the address range. |

### `AllocateAddress`

- Allocates an Elastic IP address to your Amazon Web Services account. After you allocate the Elastic IP address you can associate it with an instance or network interface. After you release an Elastic IP address, it is released to the IP address pool and can be allocated to a different Amazon Web Services account.<br>You can allocate an Elastic IP address from one of the following address pools:<br>- Amazon's pool of IPv4 addresses<br>- Public IPv4 address range that you own and bring to your Amazon Web Services account using [Bring Your Own IP Addresses (BYOIP)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html)<br>- An IPv4 IPAM pool with an Amazon-provided or BYOIP public IPv4 address range<br>- IPv4 addresses from your on-premises network made available for use with an Outpost using a [customer-owned IP address pool](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html#ip-addressing) (CoIP pool)<br>For more information, see [Elastic IP Addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html) in the Amazon EC2 User Guide.<br>If you release an Elastic IP address, you might be able to recover it. You cannot recover an Elastic IP address that you released after it is allocated to another Amazon Web Services account. To attempt to recover an Elastic IP address that you released, specify it in this operation.<br>You can allocate a carrier IP address which is a public IP address from a telecommunication carrier, to a network interface which resides in a subnet in a Wavelength Zone (for example an EC2 instance).
- HTTP: `POST /` with `Action=AllocateAddress`
- CLI: `aws ec2 allocate-address`
- boto3: `allocate_address` (client `ec2`)
- IAM actions: `ec2:AllocateAddress`, `ec2:CreateTags`

Request (`AllocateAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | [DomainType](shapes-2.md#domaintype) | no |  | The network (`vpc`). |
| `Address` | string | no |  | The Elastic IP address to recover or an IPv4 address from an address pool. |
| `PublicIpv4Pool` | string | no |  | The ID of an address pool that you own. Use this parameter to let Amazon EC2 select an address from the address pool. To specify a specific address from the address pool, use the `Address` parameter instead. |
| `NetworkBorderGroup` | string | no |  | A unique set of Availability Zones, Local Zones, or Wavelength Zones from which Amazon Web Services advertises IP addresses. Use this parameter to limit the IP address to this location. IP addresses cannot move between network border groups. |
| `CustomerOwnedIpv4Pool` | string | no |  | The ID of a customer-owned address pool. Use this parameter to let Amazon EC2 select an address from the address pool. Alternatively, specify a specific address from the address pool. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the Elastic IP address. |
| `IpamPoolId` | string | no |  | The ID of an IPAM pool which has an Amazon-provided or BYOIP public IPv4 CIDR provisioned to it. For more information, see [Allocate sequential Elastic IP addresses from an IPAM pool](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-eip-pool.html) in the Amazon VPC IPAM User Guide. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AllocateAddressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AllocationId` | string |  | The ID that represents the allocation of the Elastic IP address. |
| `PublicIpv4Pool` | string |  | The ID of an address pool that you own. |
| `NetworkBorderGroup` | string |  | The set of Availability Zones, Local Zones, or Wavelength Zones from which Amazon Web Services advertises IP addresses. |
| `Domain` | [DomainType](shapes-2.md#domaintype) |  | The network (`vpc`). |
| `CustomerOwnedIp` | string |  | The customer-owned IP address. |
| `CustomerOwnedIpv4Pool` | string |  | The ID of the customer-owned address pool. |
| `CarrierIp` | string |  | The carrier IP address. Available only for network interfaces that reside in a subnet in a Wavelength Zone. |
| `PublicIp` | string |  | The Amazon-owned IP address. Not available when using an address pool that you own. |

Example from the model (`smithy.api#examples` of `AllocateAddress`, lines 2243-2253 of the model file, verbatim): To allocate an Elastic IP address

```json
          {
            "title": "To allocate an Elastic IP address",
            "documentation": "This example allocates an Elastic IP address.",
            "output": {
              "PublicIp": "203.0.113.0",
              "AllocationId": "eipalloc-64d5890a",
              "PublicIpv4Pool": "amazon",
              "NetworkBorderGroup": "us-east-1",
              "Domain": "vpc"
            }
          }
```

### `AllocateHosts`

- Allocates a Dedicated Host to your account. At a minimum, specify the supported instance type or instance family, the Availability Zone in which to allocate the host, and the number of hosts to allocate.
- HTTP: `POST /` with `Action=AllocateHosts`
- CLI: `aws ec2 allocate-hosts`
- boto3: `allocate_hosts` (client `ec2`)
- IAM actions: `ec2:AllocateHosts`, `ec2:CreateTags`

Request (`AllocateHostsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceFamily` | string | no |  | Specifies the instance family to be supported by the Dedicated Hosts. If you specify an instance family, the Dedicated Hosts support multiple instance types within that instance family.<br>If you want the Dedicated Hosts to support a specific instance type only, omit this parameter and specify InstanceType instead. You cannot specify InstanceFamily and InstanceType in the same request. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the Dedicated Host during creation. |
| `HostRecovery` | [HostRecovery](shapes-4.md#hostrecovery) | no |  | Indicates whether to enable or disable host recovery for the Dedicated Host. Host recovery is disabled by default. For more information, see [Host recovery](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-recovery.html) in the Amazon EC2 User Guide.<br>Default: `off` |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Web Services Outpost on which to allocate the Dedicated Host. If you specify OutpostArn, you can optionally specify AssetIds.<br>If you are allocating the Dedicated Host in a Region, omit this parameter. |
| `HostMaintenance` | [HostMaintenance](shapes-4.md#hostmaintenance) | no |  | Indicates whether to enable or disable host maintenance for the Dedicated Host. For more information, see [Host maintenance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-maintenance.html) in the Amazon EC2 User Guide. |
| `AssetIds` | list<string> | no |  | The IDs of the Outpost hardware assets on which to allocate the Dedicated Hosts. Targeting specific hardware assets on an Outpost can help to minimize latency between your workloads. This parameter is supported only if you specify OutpostArn. If you are allocating the Dedicated Hosts in a Region, omit this parameter.<br>- If you specify this parameter, you can omit Quantity. In this case, Amazon EC2 allocates a Dedicated Host on each specified hardware asset.<br>- If you specify both AssetIds and Quantity, then the value for Quantity must be equal to the number of asset IDs specified. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |
| `CpuOptions` | [HostCpuOptionsRequest](shapes-3.md#hostcpuoptionsrequest) | no |  | The CPU configuration options to apply to the Dedicated Host. |
| `AutoPlacement` | [AutoPlacement](shapes-1.md#autoplacement) | no |  | Indicates whether the host accepts any untargeted instance launches that match its instance type configuration, or if it only accepts Host tenancy instance launches that specify its unique host ID. For more information, see [Understanding auto-placement and affinity](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/how-dedicated-hosts-work.html#dedicated-hosts-understanding) in the Amazon EC2 User Guide.<br>Default: `off` |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `InstanceType` | string | no |  | Specifies the instance type to be supported by the Dedicated Hosts. If you specify an instance type, the Dedicated Hosts support instances of the specified instance type only.<br>If you want the Dedicated Hosts to support multiple instance types in a specific instance family, omit this parameter and specify InstanceFamily instead. You cannot specify InstanceType and InstanceFamily in the same request. |
| `Quantity` | integer | no |  | The number of Dedicated Hosts to allocate to your account with these parameters. If you are allocating the Dedicated Hosts on an Outpost, and you specify AssetIds, you can omit this parameter. In this case, Amazon EC2 allocates a Dedicated Host on each specified hardware asset. If you specify both AssetIds and Quantity, then the value that you specify for Quantity must be equal to the number of asset IDs specified. |
| `AvailabilityZone` | string | no |  | The Availability Zone in which to allocate the Dedicated Host. |

Response (`AllocateHostsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HostIds` | list<string> |  | The ID of the allocated Dedicated Host. This is used to launch an instance onto a specific host. |

### `AllocateIpamPoolCidr`

- Allocate a CIDR from an IPAM pool. The Region you use should be the IPAM pool locale. The locale is the Amazon Web Services Region where this IPAM pool is available for allocations.<br>In IPAM, an allocation is a CIDR assignment from an IPAM pool to another IPAM pool or to a resource. For more information, see [Allocate CIDRs](https://docs.aws.amazon.com/vpc/latest/ipam/allocate-cidrs-ipam.html) in the Amazon VPC IPAM User Guide.<br>Note:<br>This action creates an allocation with strong consistency. The returned CIDR will not overlap with any other allocations from the same pool.
- HTTP: `POST /` with `Action=AllocateIpamPoolCidr`
- CLI: `aws ec2 allocate-ipam-pool-cidr`
- boto3: `allocate_ipam_pool_cidr` (client `ec2`)
- IAM actions: `ec2:AllocateIpamPoolCidr`, `ec2:CreateTags`

Request (`AllocateIpamPoolCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPoolId` | string | yes |  | The ID of the IPAM pool from which you would like to allocate a CIDR. |
| `Cidr` | string | no |  | The CIDR you would like to allocate from the IPAM pool. Note the following:<br>- If there is no DefaultNetmaskLength allocation rule set on the pool, you must specify either the NetmaskLength or the CIDR.<br>- If the DefaultNetmaskLength allocation rule is set on the pool, you can specify either the NetmaskLength or the CIDR and the DefaultNetmaskLength allocation rule will be ignored.<br>Possible values: Any available IPv4 or IPv6 CIDR. |
| `NetmaskLength` | integer | no |  | The netmask length of the CIDR you would like to allocate from the IPAM pool. Note the following:<br>- If there is no DefaultNetmaskLength allocation rule set on the pool, you must specify either the NetmaskLength or the CIDR.<br>- If the DefaultNetmaskLength allocation rule is set on the pool, you can specify either the NetmaskLength or the CIDR and the DefaultNetmaskLength allocation rule will be ignored.<br>Possible netmask lengths for IPv4 addresses are 0 - 32. Possible netmask lengths for IPv6 addresses are 0 - 128. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `Description` | string | no |  | A description for the allocation. |
| `PreviewNextCidr` | boolean | no |  | A preview of the next available CIDR in a pool. |
| `AllowedCidrs` | list<string> | no |  | Include a particular CIDR range that can be returned by the pool. Allowed CIDRs are only allowed if using netmask length for allocation. |
| `DisallowedCidrs` | list<string> | no |  | Exclude a particular CIDR range from being returned by the pool. Disallowed CIDRs are only allowed if using netmask length for allocation. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>If you specify tags, the request is authorized against the allocation resource in addition to the pool resource. |

Response (`AllocateIpamPoolCidrResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPoolAllocation` | [IpamPoolAllocation](shapes-11.md#ipampoolallocation) |  | Information about the allocation created. |

### `ApplySecurityGroupsToClientVpnTargetNetwork`

- Applies a security group to the association between the target network and the Client VPN endpoint. This action replaces the existing security groups with the specified security groups.
- HTTP: `POST /` with `Action=ApplySecurityGroupsToClientVpnTargetNetwork`
- CLI: `aws ec2 apply-security-groups-to-client-vpn-target-network`
- boto3: `apply_security_groups_to_client_vpn_target_network` (client `ec2`)
- IAM actions: `ec2:ApplySecurityGroupsToClientVpnTargetNetwork`

Request (`ApplySecurityGroupsToClientVpnTargetNetworkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint. |
| `VpcId` | string | yes |  | The ID of the VPC in which the associated target network is located. |
| `SecurityGroupIds` | list<string> | yes |  | The IDs of the security groups to apply to the associated target network. Up to 5 security groups can be applied to an associated target network. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ApplySecurityGroupsToClientVpnTargetNetworkResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecurityGroupIds` | list<string> |  | The IDs of the applied security groups. |

### `AssignIpv6Addresses`

- Assigns the specified IPv6 addresses to the specified network interface. You can specify specific IPv6 addresses, or you can specify the number of IPv6 addresses to be automatically assigned from the subnet's IPv6 CIDR block range. You can assign as many IPv6 addresses to a network interface as you can assign private IPv4 addresses, and the limit varies by instance type.<br>You must specify either the IPv6 addresses or the IPv6 address count in the request.<br>You can optionally use Prefix Delegation on the network interface. You must specify either the IPV6 Prefix Delegation prefixes, or the IPv6 Prefix Delegation count. For information, see [Assigning prefixes to network interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-prefix-eni.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=AssignIpv6Addresses`
- CLI: `aws ec2 assign-ipv6-addresses`
- boto3: `assign_ipv6_addresses` (client `ec2`)
- IAM actions: `ec2:AssignIpv6Addresses`

Request (`AssignIpv6AddressesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6PrefixCount` | integer | no |  | The number of IPv6 prefixes that Amazon Web Services automatically assigns to the network interface. You cannot use this option if you use the `Ipv6Prefixes` option. |
| `Ipv6Prefixes` | list<string> | no |  | One or more IPv6 prefixes assigned to the network interface. You can't use this option if you use the `Ipv6PrefixCount` option. |
| `NetworkInterfaceId` | string | yes |  | The ID of the network interface. |
| `Ipv6Addresses` | list<string> | no |  | The IPv6 addresses to be assigned to the network interface. You can't use this option if you're specifying a number of IPv6 addresses. |
| `Ipv6AddressCount` | integer | no |  | The number of additional IPv6 addresses to assign to the network interface. The specified number of IPv6 addresses are assigned in addition to the existing IPv6 addresses that are already assigned to the network interface. Amazon EC2 automatically selects the IPv6 addresses from the subnet range. You can't use this option if specifying specific IPv6 addresses. |

Response (`AssignIpv6AddressesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssignedIpv6Addresses` | list<string> |  | The new IPv6 addresses assigned to the network interface. Existing IPv6 addresses that were assigned to the network interface before the request are not included. |
| `AssignedIpv6Prefixes` | list<string> |  | The IPv6 prefixes that are assigned to the network interface. |
| `NetworkInterfaceId` | string |  | The ID of the network interface. |

### `AssignPrivateIpAddresses`

- Assigns the specified secondary private IP addresses to the specified network interface.<br>You can specify specific secondary IP addresses, or you can specify the number of secondary IP addresses to be automatically assigned from the subnet's CIDR block range. The number of secondary IP addresses that you can assign to an instance varies by instance type. For more information about Elastic IP addresses, see [Elastic IP Addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html) in the Amazon EC2 User Guide.<br>When you move a secondary private IP address to another network interface, any Elastic IP address that is associated with the IP address is also moved.<br>Remapping an IP address is an asynchronous operation. When you move an IP address from one network interface to another, check `network/interfaces/macs/mac/local-ipv4s` in the instance metadata to confirm that the remapping is complete.<br>You must specify either the IP addresses or the IP address count in the request.<br>You can optionally use Prefix Delegation on the network interface. You must specify either the IPv4 Prefix Delegation prefixes, or the IPv4 Prefix Delegation count. For information, see [Assigning prefixes to network interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-prefix-eni.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=AssignPrivateIpAddresses`
- CLI: `aws ec2 assign-private-ip-addresses`
- boto3: `assign_private_ip_addresses` (client `ec2`)
- IAM actions: `ec2:AssignPrivateIpAddresses`

Request (`AssignPrivateIpAddressesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4Prefixes` | list<string> | no |  | One or more IPv4 prefixes assigned to the network interface. You can't use this option if you use the `Ipv4PrefixCount` option. |
| `Ipv4PrefixCount` | integer | no |  | The number of IPv4 prefixes that Amazon Web Services automatically assigns to the network interface. You can't use this option if you use the `Ipv4 Prefixes` option. |
| `NetworkInterfaceId` | string | yes |  | The ID of the network interface. |
| `PrivateIpAddresses` | list<string> | no |  | The IP addresses to be assigned as a secondary private IP address to the network interface. You can't specify this parameter when also specifying a number of secondary IP addresses.<br>If you don't specify an IP address, Amazon EC2 automatically selects an IP address within the subnet range. |
| `SecondaryPrivateIpAddressCount` | integer | no |  | The number of secondary IP addresses to assign to the network interface. You can't specify this parameter when also specifying private IP addresses. |
| `AllowReassignment` | boolean | no |  | Indicates whether to allow an IP address that is already assigned to another network interface or instance to be reassigned to the specified network interface. |

Response (`AssignPrivateIpAddressesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInterfaceId` | string |  | The ID of the network interface. |
| `AssignedPrivateIpAddresses` | list<[AssignedPrivateIpAddress](shapes-1.md#assignedprivateipaddress)> |  | The private IP addresses assigned to the network interface. |
| `AssignedIpv4Prefixes` | list<[Ipv4PrefixSpecification](shapes-6.md#ipv4prefixspecification)> |  | The IPv4 prefixes that are assigned to the network interface. |

Example from the model (`smithy.api#examples` of `AssignPrivateIpAddresses`, lines 8303-8312 of the model file, verbatim): To assign a specific secondary private IP address to an interface

```json
          {
            "title": "To assign a specific secondary private IP address to an interface",
            "documentation": "This example assigns the specified secondary private IP address to the specified network interface.",
            "input": {
              "NetworkInterfaceId": "eni-e5aa89a3",
              "PrivateIpAddresses": [
                "10.0.0.82"
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `AssignPrivateIpAddresses`, lines 8313-8320 of the model file, verbatim): To assign secondary private IP addresses that Amazon EC2 selects to an interface

```json
          {
            "title": "To assign secondary private IP addresses that Amazon EC2 selects to an interface",
            "documentation": "This example assigns two secondary private IP addresses to the specified network interface. Amazon EC2 automatically assigns these IP addresses from the available IP addresses in the CIDR block range of the subnet the network interface is associated with.",
            "input": {
              "NetworkInterfaceId": "eni-e5aa89a3",
              "SecondaryPrivateIpAddressCount": 2
            }
          }
```

### `AssignPrivateNatGatewayAddress`

- Assigns private IPv4 addresses to a private NAT gateway. For more information, see [Work with NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-working-with.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=AssignPrivateNatGatewayAddress`
- CLI: `aws ec2 assign-private-nat-gateway-address`
- boto3: `assign_private_nat_gateway_address` (client `ec2`)
- IAM actions: `ec2:AssignPrivateNatGatewayAddress`

Request (`AssignPrivateNatGatewayAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NatGatewayId` | string | yes |  | The ID of the NAT gateway. |
| `PrivateIpAddresses` | list<string> | no |  | The private IPv4 addresses you want to assign to the private NAT gateway. |
| `PrivateIpAddressCount` | integer | no | range 1..31 | The number of private IP addresses to assign to the NAT gateway. You can't specify this parameter when also specifying private IP addresses. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AssignPrivateNatGatewayAddressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NatGatewayId` | string |  | The ID of the NAT gateway. |
| `NatGatewayAddresses` | list<[NatGatewayAddress](shapes-7.md#natgatewayaddress)> |  | NAT gateway IP addresses. |

### `AssociateAddress`

- Associates an Elastic IP address, or carrier IP address (for instances that are in subnets in Wavelength Zones) with an instance or a network interface. Before you can use an Elastic IP address, you must allocate it to your account.<br>If the Elastic IP address is already associated with a different instance, it is disassociated from that instance and associated with the specified instance. If you associate an Elastic IP address with an instance that has an existing Elastic IP address, the existing address is disassociated from the instance, but remains allocated to your account.<br>[Subnets in Wavelength Zones] You can associate an IP address from the telecommunication carrier to the instance or network interface.<br>You cannot associate an Elastic IP address with an interface in a different network border group.<br>Important:<br>This is an idempotent operation. If you perform the operation more than once, Amazon EC2 doesn't return an error, and you may be charged for each time the Elastic IP address is remapped to the same instance. For more information, see the Elastic IP Addresses section of [Amazon EC2 Pricing](http://aws.amazon.com/ec2/pricing/).
- HTTP: `POST /` with `Action=AssociateAddress`
- CLI: `aws ec2 associate-address`
- boto3: `associate_address` (client `ec2`)
- IAM actions: `ec2:AssociateAddress`

Request (`AssociateAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationId` | string | no |  | The allocation ID. This is required. |
| `InstanceId` | string | no |  | The ID of the instance. The instance must have exactly one attached network interface. You can specify either the instance ID or the network interface ID, but not both. |
| `PublicIp` | string | no |  | Deprecated. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. If the instance has more than one network interface, you must specify a network interface ID.<br>You can specify either the instance ID or the network interface ID, but not both. |
| `PrivateIpAddress` | string | no |  | The primary or secondary private IP address to associate with the Elastic IP address. If no private IP address is specified, the Elastic IP address is associated with the primary private IP address. |
| `AllowReassociation` | boolean | no |  | Reassociation is automatic, but you can specify false to ensure the operation fails if the Elastic IP address is already associated with another resource. |

Response (`AssociateAddressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationId` | string |  | The ID that represents the association of the Elastic IP address with an instance. |

Example from the model (`smithy.api#examples` of `AssociateAddress`, lines 8519-8529 of the model file, verbatim): To associate an Elastic IP address

```json
          {
            "title": "To associate an Elastic IP address",
            "documentation": "This example associates the specified Elastic IP address with the specified instance.",
            "input": {
              "AllocationId": "eipalloc-64d5890a",
              "InstanceId": "i-0b263919b6498b123"
            },
            "output": {
              "AssociationId": "eipassoc-2bebb745"
            }
          },
```

Example from the model (`smithy.api#examples` of `AssociateAddress`, lines 8530-8540 of the model file, verbatim): To associate an Elastic IP address with a network interface

```json
          {
            "title": "To associate an Elastic IP address with a network interface",
            "documentation": "This example associates the specified Elastic IP address with the specified network interface.",
            "input": {
              "AllocationId": "eipalloc-64d5890a",
              "NetworkInterfaceId": "eni-1a2b3c4d"
            },
            "output": {
              "AssociationId": "eipassoc-2bebb745"
            }
          }
```

### `AssociateApplicationStatusCheck`

- Associates an application status check with instances or [tags](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html). Once you create an association, health monitoring automatically begins for the specified instances or for instances that match the specified tags. The following rules apply:<br>- You must specify either `TargetTagAssociations` or `InstanceIds`, but not both. Specifying both results in an `InvalidParameterCombination` error.<br>- You must own the application status check. The check must already exist in your account.<br>- You must not leave tag keys blank.<br>- You can create a maximum of 50 tag associations for each application status check.<br>- You can use `DisassociateApplicationStatusCheck` to remove associations.<br>- You can associate [tags](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) so that the application status check automatically monitors all current and future instances that have the specified tags.
- HTTP: `POST /` with `Action=AssociateApplicationStatusCheck`
- CLI: `aws ec2 associate-application-status-check`
- boto3: `associate_application_status_check` (client `ec2`)
- IAM actions: `ec2:AssociateApplicationStatusCheck`

Request (`AssociateApplicationStatusCheckRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationStatusCheckId` | string | yes |  | The ID of the application status check to associate. |
| `TargetTagAssociations` | list<[CustomTagKeyValueRequestPair](shapes-2.md#customtagkeyvaluerequestpair)> | no |  | The [tags](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) to associate the application status check with. Each tag is a key-value pair. When you associate tags, the application status check automatically monitors all instances that have the specified tags. |
| `InstanceIds` | list<string> | no |  | The IDs of the instances to associate with the application status check. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token, the service ignores the request but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AssociateApplicationStatusCheckResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuccessfulResults` | list<[SuccessfulAssociationResponseObject](shapes-10.md#successfulassociationresponseobject)> |  | The associations that were successfully created. |
| `UnsuccessfulResults` | list<[UnsuccessfulAssociationResponseObject](shapes-13.md#unsuccessfulassociationresponseobject)> |  | The associations that failed to be created. |

Example from the model (`smithy.api#examples` of `AssociateApplicationStatusCheck`, lines 8629-8651 of the model file, verbatim): To associate an application status check with tags

```json
          {
            "title": "To associate an application status check with tags",
            "documentation": "This example associates an application status check with instances matching the specified tag.",
            "input": {
              "ApplicationStatusCheckId": "asc-0123456789abcdef0",
              "TargetTagAssociations": [
                {
                  "Key": "env",
                  "Value": "prod"
                }
              ]
            },
            "output": {
              "SuccessfulResults": [
                {
                  "ApplicationStatusCheckId": "asc-0123456789abcdef0",
                  "AssociationType": "EC2TAG",
                  "AssociationValue": "env=prod"
                }
              ],
              "UnsuccessfulResults": []
            }
          }
```

### `AssociateCapacityReservationBillingOwner`

- Initiates a request to assign billing of the unused capacity of a shared Capacity Reservation to a consumer account that is consolidated under the same Amazon Web Services organizations payer account. For more information, see [Billing assignment for shared Amazon EC2 Capacity Reservations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/assign-billing.html).
- HTTP: `POST /` with `Action=AssociateCapacityReservationBillingOwner`
- CLI: `aws ec2 associate-capacity-reservation-billing-owner`
- boto3: `associate_capacity_reservation_billing_owner` (client `ec2`)
- IAM actions: `ec2:AssociateCapacityReservationBillingOwner`

Request (`AssociateCapacityReservationBillingOwnerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `CapacityReservationId` | string | yes |  | The ID of the Capacity Reservation. |
| `UnusedReservationBillingOwnerId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the consumer account to which to assign billing. |

Response (`AssociateCapacityReservationBillingOwnerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `AssociateClientVpnTargetNetwork`

- Associates a target network with a Client VPN endpoint. A target network is a subnet in a VPC. You can associate multiple subnets from the same VPC with a Client VPN endpoint. You can associate only one subnet in each Availability Zone. We recommend that you associate at least two subnets to provide Availability Zone redundancy.<br>If you specified a VPC when you created the Client VPN endpoint or if you have previous subnet associations, the specified subnet must be in the same VPC. To specify a subnet that's in a different VPC, you must first modify the Client VPN endpoint (ModifyClientVpnEndpoint) and change the VPC that's associated with it.
- HTTP: `POST /` with `Action=AssociateClientVpnTargetNetwork`
- CLI: `aws ec2 associate-client-vpn-target-network`
- boto3: `associate_client_vpn_target_network` (client `ec2`)
- IAM actions: `ec2:AssociateClientVpnTargetNetwork`

Request (`AssociateClientVpnTargetNetworkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint. |
| `SubnetId` | string | no |  | The ID of the subnet to associate with the Client VPN endpoint. Required for VPC-based endpoints. For Transit Gateway-based endpoints, use `AvailabilityZone` or `AvailabilityZoneId` instead. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `AvailabilityZone` | string | no |  | The Availability Zone name for the Transit Gateway association. Required if when associating an Availability Zone with a Client VPN endpoint that uses a Transit Gateway. You cannot specify both `SubnetId` and `AvailabilityZone`. |
| `AvailabilityZoneId` | string | no |  | The Availability Zone ID for the Transit Gateway association. Required if when associating an Availability Zone with a Client VPN endpoint that uses a Transit Gateway. You cannot specify both `AvailabilityZone` and `AvailabilityZoneId`. |

Response (`AssociateClientVpnTargetNetworkResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationId` | string |  | The unique ID of the target network association. |
| `Status` | [AssociationStatus](shapes-1.md#associationstatus) |  | The current state of the target network association. |

### `AssociateDhcpOptions`

- Associates a set of DHCP options (that you've previously created) with the specified VPC, or associates no DHCP options with the VPC.<br>After you associate the options with the VPC, any existing instances and all new instances that you launch in that VPC use the options. You don't need to restart or relaunch the instances. They automatically pick up the changes within a few hours, depending on how frequently the instance renews its DHCP lease. You can explicitly renew the lease using the operating system on the instance.<br>For more information, see [DHCP option sets](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_DHCP_Options.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=AssociateDhcpOptions`
- CLI: `aws ec2 associate-dhcp-options`
- boto3: `associate_dhcp_options` (client `ec2`)
- IAM actions: `ec2:AssociateDhcpOptions`

Request (`AssociateDhcpOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DhcpOptionsId` | string | yes |  | The ID of the DHCP options set, or `default` to associate no DHCP options with the VPC. |
| `VpcId` | string | yes |  | The ID of the VPC. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `AssociateDhcpOptions`, lines 8874-8881 of the model file, verbatim): To associate a DHCP options set with a VPC

```json
          {
            "title": "To associate a DHCP options set with a VPC",
            "documentation": "This example associates the specified DHCP options set with the specified VPC.",
            "input": {
              "DhcpOptionsId": "dopt-d9070ebb",
              "VpcId": "vpc-a01106c2"
            }
          },
```

Example from the model (`smithy.api#examples` of `AssociateDhcpOptions`, lines 8882-8889 of the model file, verbatim): To associate the default DHCP options set with a VPC

```json
          {
            "title": "To associate the default DHCP options set with a VPC",
            "documentation": "This example associates the default DHCP options set with the specified VPC.",
            "input": {
              "DhcpOptionsId": "default",
              "VpcId": "vpc-a01106c2"
            }
          }
```

### `AssociateEnclaveCertificateIamRole`

- Associates an Identity and Access Management (IAM) role with an Certificate Manager (ACM) certificate. This enables the certificate to be used by the ACM for Nitro Enclaves application inside an enclave. For more information, see [Certificate Manager for Nitro Enclaves](https://docs.aws.amazon.com/enclaves/latest/user/nitro-enclave-refapp.html) in the Amazon Web Services Nitro Enclaves User Guide.<br>When the IAM role is associated with the ACM certificate, the certificate, certificate chain, and encrypted private key are placed in an Amazon S3 location that only the associated IAM role can access. The private key of the certificate is encrypted with an Amazon Web Services managed key that has an attached attestation-based key policy.<br>To enable the IAM role to access the Amazon S3 object, you must grant it permission to call `s3:GetObject` on the Amazon S3 bucket returned by the command. To enable the IAM role to access the KMS key, you must grant it permission to call `kms:Decrypt` on the KMS key returned by the command. For more information, see [Grant the role permission to access the certificate and encryption key](https://docs.aws.amazon.com/enclaves/latest/user/nitro-enclave-refapp.html#add-policy) in the Amazon Web Services Nitro Enclaves User Guide.
- HTTP: `POST /` with `Action=AssociateEnclaveCertificateIamRole`
- CLI: `aws ec2 associate-enclave-certificate-iam-role`
- boto3: `associate_enclave_certificate_iam_role` (client `ec2`)
- IAM actions: `ec2:AssociateEnclaveCertificateIamRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3:GetObject`, `kms:Decrypt`

Request (`AssociateEnclaveCertificateIamRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes |  | The ARN of the ACM certificate with which to associate the IAM role. |
| `RoleArn` | string | yes |  | The ARN of the IAM role to associate with the ACM certificate. You can associate up to 16 IAM roles with an ACM certificate. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AssociateEnclaveCertificateIamRoleResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateS3BucketName` | string |  | The name of the Amazon S3 bucket to which the certificate was uploaded. |
| `CertificateS3ObjectKey` | string |  | The Amazon S3 object key where the certificate, certificate chain, and encrypted private key bundle are stored. The object key is formatted as follows: `role_arn`/`certificate_arn`. |
| `EncryptionKmsKeyId` | string |  | The ID of the KMS key used to encrypt the private key of the certificate. |

### `AssociateIamInstanceProfile`

- Associates an IAM instance profile with a running or stopped instance. You cannot associate more than one IAM instance profile with an instance.
- HTTP: `POST /` with `Action=AssociateIamInstanceProfile`
- CLI: `aws ec2 associate-iam-instance-profile`
- boto3: `associate_iam_instance_profile` (client `ec2`)
- IAM actions: `ec2:AssociateIamInstanceProfile`, `iam:PassRole`

Request (`AssociateIamInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamInstanceProfile` | [IamInstanceProfileSpecification](shapes-4.md#iaminstanceprofilespecification) | yes |  | The IAM instance profile. |
| `InstanceId` | string | yes |  | The ID of the instance. |

Response (`AssociateIamInstanceProfileResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IamInstanceProfileAssociation` | [IamInstanceProfileAssociation](shapes-4.md#iaminstanceprofileassociation) |  | Information about the IAM instance profile association. |

Example from the model (`smithy.api#examples` of `AssociateIamInstanceProfile`, lines 9010-9030 of the model file, verbatim): To associate an IAM instance profile with an instance

```json
          {
            "title": "To associate an IAM instance profile with an instance",
            "documentation": "This example associates an IAM instance profile named admin-role with the specified instance.",
            "input": {
              "IamInstanceProfile": {
                "Name": "admin-role"
              },
              "InstanceId": "i-123456789abcde123"
            },
            "output": {
              "IamInstanceProfileAssociation": {
                "InstanceId": "i-123456789abcde123",
                "State": "associating",
                "AssociationId": "iip-assoc-0e7736511a163c209",
                "IamInstanceProfile": {
                  "Id": "AIPAJBLK7RKJKWDXVHIEC",
                  "Arn": "arn:aws:iam::123456789012:instance-profile/admin-role"
                }
              }
            }
          }
```

### `AssociateInstanceEventWindow`

- Associates one or more targets with an event window. Only one type of target (instance IDs, Dedicated Host IDs, or tags) can be specified with an event window.<br>For more information, see [Define event windows for scheduled events](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/event-windows.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=AssociateInstanceEventWindow`
- CLI: `aws ec2 associate-instance-event-window`
- boto3: `associate_instance_event_window` (client `ec2`)
- IAM actions: `ec2:AssociateInstanceEventWindow`

Request (`AssociateInstanceEventWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceEventWindowId` | string | yes |  | The ID of the event window. |
| `AssociationTarget` | [InstanceEventWindowAssociationRequest](shapes-11.md#instanceeventwindowassociationrequest) | yes |  | One or more targets associated with the specified event window. |

Response (`AssociateInstanceEventWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceEventWindow` | [InstanceEventWindow](shapes-15.md#instanceeventwindow) |  | Information about the event window. |

### `AssociateIpamByoasn`

- Associates your Autonomous System Number (ASN) with a BYOIP CIDR that you own in the same Amazon Web Services Region. For more information, see [Tutorial: Bring your ASN to IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-byoasn.html) in the Amazon VPC IPAM guide.<br>After the association succeeds, the ASN is eligible for advertisement. You can view the association with [DescribeByoipCidrs](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeByoipCidrs.html). You can advertise the CIDR with [AdvertiseByoipCidr](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_AdvertiseByoipCidr.html).
- HTTP: `POST /` with `Action=AssociateIpamByoasn`
- CLI: `aws ec2 associate-ipam-byoasn`
- boto3: `associate_ipam_byoasn` (client `ec2`)
- IAM actions: `ec2:AssociateIpamByoasn`

Request (`AssociateIpamByoasnRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Asn` | string | yes |  | A public 2-byte or 4-byte ASN. |
| `Cidr` | string | yes |  | The BYOIP CIDR you want to associate with an ASN. |

Response (`AssociateIpamByoasnResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AsnAssociation` | [AsnAssociation](shapes-1.md#asnassociation) |  | The ASN and BYOIP CIDR association. |

### `AssociateIpamResourceDiscovery`

- Associates an IPAM resource discovery with an Amazon VPC IPAM. A resource discovery is an IPAM component that enables IPAM to manage and monitor resources that belong to the owning account.
- HTTP: `POST /` with `Action=AssociateIpamResourceDiscovery`
- CLI: `aws ec2 associate-ipam-resource-discovery`
- boto3: `associate_ipam_resource_discovery` (client `ec2`)
- IAM actions: `ec2:AssociateIpamResourceDiscovery`, `ec2:CreateTags`

Request (`AssociateIpamResourceDiscoveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamId` | string | yes |  | An IPAM ID. |
| `IpamResourceDiscoveryId` | string | yes |  | A resource discovery ID. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | Tag specifications. |
| `ClientToken` | string | no |  | A client token. |

Response (`AssociateIpamResourceDiscoveryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamResourceDiscoveryAssociation` | [IpamResourceDiscoveryAssociation](shapes-11.md#ipamresourcediscoveryassociation) |  | A resource discovery association. An associated resource discovery is a resource discovery that has been associated with an IPAM. |

### `AssociateKmsKeyId`

- Associates an additional KMS key with an encrypted Amazon EBS snapshot. With the associated key, you have a second, independent way to access the snapshot's data, in addition to the key the snapshot is already encrypted under. Associating a key doesn't re-encrypt the snapshot or grant access to its original key.<br>For more information, see [Associated KMS keys](https://docs.aws.amazon.com/ebs/latest/userguide/associated-kms-keys.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=AssociateKmsKeyId`
- CLI: `aws ec2 associate-kms-key-id`
- boto3: `associate_kms_key_id` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`AssociateKmsKeyIdRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | no |  | The ID of the Amazon EBS snapshot. |
| `KmsKeyId` | string | yes |  | The ID, alias, or ARN of the KMS key to associate with the snapshot. You can specify a key ID, key alias, key ARN, or alias ARN. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AssociateKmsKeyIdResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `AssociateNatGatewayAddress`

- Associates Elastic IP addresses (EIPs) and private IPv4 addresses with a public NAT gateway. For more information, see [Work with NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-working-with.html) in the Amazon VPC User Guide.<br>By default, you can associate up to 2 Elastic IP addresses per public NAT gateway. You can increase the limit by requesting a quota adjustment. For more information, see [Elastic IP address quotas](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html#vpc-limits-eips) in the Amazon VPC User Guide.<br>Important:<br>When you associate an EIP or secondary EIPs with a public NAT gateway, the network border group of the EIPs must match the network border group of the Availability Zone (AZ) that the public NAT gateway is in. If it's not the same, the EIP will fail to associate. You can see the network border group for the subnet's AZ by viewing the details of the subnet. Similarly, you can view the network border group of an EIP by viewing the details of the EIP address. For more information about network border groups and EIPs, see [Allocate an Elastic IP address](https://docs.aws.amazon.com/vpc/latest/userguide/WorkWithEIPs.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=AssociateNatGatewayAddress`
- CLI: `aws ec2 associate-nat-gateway-address`
- boto3: `associate_nat_gateway_address` (client `ec2`)
- IAM actions: `ec2:AssociateNatGatewayAddress`

Request (`AssociateNatGatewayAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NatGatewayId` | string | yes |  | The ID of the NAT gateway. |
| `AllocationIds` | list<string> | yes |  | The allocation IDs of EIPs that you want to associate with your NAT gateway. |
| `PrivateIpAddresses` | list<string> | no |  | The private IPv4 addresses that you want to assign to the NAT gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `AvailabilityZone` | string | no |  | For regional NAT gateways only: The Availability Zone where you want to associate an Elastic IP address (EIP). The regional NAT gateway uses a separate EIP in each AZ to handle outbound NAT traffic from that AZ.<br>A regional NAT gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing redundancy, scalability and availability across all the AZs in a Region. |
| `AvailabilityZoneId` | string | no |  | For regional NAT gateways only: The ID of the Availability Zone where you want to associate an Elastic IP address (EIP). The regional NAT gateway uses a separate EIP in each AZ to handle outbound NAT traffic from that AZ. Use this instead of AvailabilityZone for consistent identification of AZs across Amazon Web Services Regions.<br>A regional NAT gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing redundancy, scalability and availability across all the AZs in a Region. |

Response (`AssociateNatGatewayAddressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NatGatewayId` | string |  | The ID of the NAT gateway. |
| `NatGatewayAddresses` | list<[NatGatewayAddress](shapes-7.md#natgatewayaddress)> |  | The IP addresses. |

### `AssociateNetworkingFlexCostAllocationPolicy`

- Associates a flex cost allocation policy with one or more network resources. You can associate the policy directly with specific resources by resource ID, or you can associate it with a scope of resources in an account, Amazon VPC, or subnet.<br>The following limits apply:<br>- A request can associate up to 20 resources.<br>- A policy can have up to 100 active associations.<br>- A network resource can have only one active association, across all policies. If a resource is already associated, the response includes it in the failures with the code `ResourceAlreadyAssociated`.
- HTTP: `POST /` with `Action=AssociateNetworkingFlexCostAllocationPolicy`
- CLI: `aws ec2 associate-networking-flex-cost-allocation-policy`
- boto3: `associate_networking_flex_cost_allocation_policy` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`AssociateNetworkingFlexCostAllocationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FcaPolicyId` | string | yes | length 22..22; pattern `^fcap-[a-f0-9]{17}$` | The ID of the flex cost allocation policy to associate. This parameter is required. |
| `NetworkResourceIds` | list<string> | no | length 1..20 | The IDs of the network resources to associate with the policy. You can specify from 1 to 20 resource IDs.<br>You must specify `NetworkResourceIds`, `NetworkResourceScope`, or both. A request can include at most 20 distinct resources in total. |
| `NetworkResourceScope` | [FlexCostAllocationNetworkResourceScope](shapes-3.md#flexcostallocationnetworkresourcescope) | no |  | The scope of network resources to associate with the policy. Use a scope to associate the policy with the resources in an account, Amazon VPC, or subnet.<br>You must specify `NetworkResourceScope`, `NetworkResourceIds`, or both. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AssociateNetworkingFlexCostAllocationPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FcaPolicyAssociations` | list<[FlexCostAllocationPolicyAssociationDescription](shapes-7.md#flexcostallocationpolicyassociationdescription)> |  | Information about the policy associations that were created. |
| `FcaPolicyAssociationFailures` | list<[FlexCostAllocationOperationFailure](shapes-3.md#flexcostallocationoperationfailure)> |  | Information about the network resources that could not be associated with the policy. |

### `AssociateRouteServer`

- Associates a route server with a VPC to enable dynamic route updates.<br>A route server association is the connection established between a route server and a VPC.<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=AssociateRouteServer`
- CLI: `aws ec2 associate-route-server`
- boto3: `associate_route_server` (client `ec2`)
- IAM actions: `ec2:AssociateRouteServer`

Request (`AssociateRouteServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | yes |  | The unique identifier for the route server to be associated. |
| `VpcId` | string | yes |  | The ID of the VPC to associate with the route server. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AssociateRouteServerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServerAssociation` | [RouteServerAssociation](shapes-9.md#routeserverassociation) |  | Information about the association between the route server and the VPC. |

### `AssociateRouteTable`

- Associates a subnet in your VPC or an internet gateway or virtual private gateway attached to your VPC with a route table in your VPC. This association causes traffic from the subnet or gateway to be routed according to the routes in the route table. The action returns an association ID, which you need in order to disassociate the route table later. A route table can be associated with multiple subnets.<br>For more information, see [Route tables](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=AssociateRouteTable`
- CLI: `aws ec2 associate-route-table`
- boto3: `associate_route_table` (client `ec2`)
- IAM actions: `ec2:AssociateRouteTable`

Request (`AssociateRouteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayId` | string | no |  | The ID of the internet gateway or virtual private gateway. |
| `PublicIpv4Pool` | string | no |  | The ID of a public IPv4 pool. A public IPv4 pool is a pool of IPv4 addresses that you've brought to Amazon Web Services with BYOIP. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SubnetId` | string | no |  | The ID of the subnet. |
| `RouteTableId` | string | yes |  | The ID of the route table. |

Response (`AssociateRouteTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationId` | string |  | The route table association ID. This ID is required for disassociating the route table. |
| `AssociationState` | [RouteTableAssociationState](shapes-9.md#routetableassociationstate) |  | The state of the association. |

Example from the model (`smithy.api#examples` of `AssociateRouteTable`, lines 9550-9560 of the model file, verbatim): To associate a route table with a subnet

```json
          {
            "title": "To associate a route table with a subnet",
            "documentation": "This example associates the specified route table with the specified subnet.",
            "input": {
              "SubnetId": "subnet-9d4a7b6",
              "RouteTableId": "rtb-22574640"
            },
            "output": {
              "AssociationId": "rtbassoc-781d0d1a"
            }
          }
```

### `AssociateSecurityGroupVpc`

- Associates a security group with another VPC in the same Region. This enables you to use the same security group with network interfaces and instances in the specified VPC.<br>Note:<br>- The VPC you want to associate the security group with must be in the same Region.<br>- You can associate the security group with another VPC if your account owns the VPC or if the VPC was shared with you.<br>- You must own the security group.<br>- You cannot use this feature with default security groups.<br>- You cannot use this feature with the default VPC.
- HTTP: `POST /` with `Action=AssociateSecurityGroupVpc`
- CLI: `aws ec2 associate-security-group-vpc`
- boto3: `associate_security_group_vpc` (client `ec2`)
- IAM actions: `ec2:AssociateSecurityGroupVpc`

Request (`AssociateSecurityGroupVpcRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | yes |  | A security group ID. |
| `VpcId` | string | yes |  | A VPC ID. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AssociateSecurityGroupVpcResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `State` | [SecurityGroupVpcAssociationState](shapes-10.md#securitygroupvpcassociationstate) |  | The state of the association. |

### `AssociateSubnetCidrBlock`

- Associates a CIDR block with your subnet. You can only associate a single IPv6 CIDR block with your subnet.
- HTTP: `POST /` with `Action=AssociateSubnetCidrBlock`
- CLI: `aws ec2 associate-subnet-cidr-block`
- boto3: `associate_subnet_cidr_block` (client `ec2`)
- IAM actions: `ec2:AssociateSubnetCidrBlock`

Request (`AssociateSubnetCidrBlockRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6IpamPoolId` | string | no |  | An IPv6 IPAM pool ID. |
| `Ipv6NetmaskLength` | integer | no |  | An IPv6 netmask length. |
| `SubnetId` | string | yes |  | The ID of your subnet. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 CIDR block for your subnet. |

Response (`AssociateSubnetCidrBlockResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Ipv6CidrBlockAssociation` | [SubnetIpv6CidrBlockAssociation](shapes-10.md#subnetipv6cidrblockassociation) |  | Information about the IPv6 association. |
| `SubnetId` | string |  | The ID of the subnet. |

### `AssociateTransitGatewayMulticastDomain`

- Associates the specified subnets and transit gateway attachments with the specified transit gateway multicast domain.<br>The transit gateway attachment must be in the available state before you can add a resource. Use [DescribeTransitGatewayAttachments](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeTransitGatewayAttachments.html) to see the state of the attachment.
- HTTP: `POST /` with `Action=AssociateTransitGatewayMulticastDomain`
- CLI: `aws ec2 associate-transit-gateway-multicast-domain`
- boto3: `associate_transit_gateway_multicast_domain` (client `ec2`)
- IAM actions: `ec2:AssociateTransitGatewayMulticastDomain`

Request (`AssociateTransitGatewayMulticastDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | yes |  | The ID of the transit gateway multicast domain. |
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the transit gateway attachment to associate with the transit gateway multicast domain. |
| `SubnetIds` | list<string> | yes |  | The IDs of the subnets to associate with the transit gateway multicast domain. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AssociateTransitGatewayMulticastDomainResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Associations` | [TransitGatewayMulticastDomainAssociations](shapes-12.md#transitgatewaymulticastdomainassociations) |  | Information about the transit gateway multicast domain associations. |

### `AssociateTransitGatewayPolicyTable`

- Associates the specified transit gateway attachment with a transit gateway policy table.
- HTTP: `POST /` with `Action=AssociateTransitGatewayPolicyTable`
- CLI: `aws ec2 associate-transit-gateway-policy-table`
- boto3: `associate_transit_gateway_policy_table` (client `ec2`)
- IAM actions: `ec2:AssociateTransitGatewayPolicyTable`

Request (`AssociateTransitGatewayPolicyTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPolicyTableId` | string | yes |  | The ID of the transit gateway policy table to associate with the transit gateway attachment. |
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the transit gateway attachment to associate with the policy table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AssociateTransitGatewayPolicyTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Association` | [TransitGatewayPolicyTableAssociation](shapes-12.md#transitgatewaypolicytableassociation) |  | Describes the association of a transit gateway and a transit gateway policy table. |

### `AssociateTransitGatewayRouteTable`

- Associates the specified attachment with the specified transit gateway route table. You can associate only one route table with an attachment.
- HTTP: `POST /` with `Action=AssociateTransitGatewayRouteTable`
- CLI: `aws ec2 associate-transit-gateway-route-table`
- boto3: `associate_transit_gateway_route_table` (client `ec2`)
- IAM actions: `ec2:AssociateTransitGatewayRouteTable`

Request (`AssociateTransitGatewayRouteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the transit gateway route table. |
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AssociateTransitGatewayRouteTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Association` | [TransitGatewayAssociation](shapes-12.md#transitgatewayassociation) |  | The ID of the association. |

### `AssociateTrunkInterface`

- Associates a branch network interface with a trunk network interface.<br>Before you create the association, use [CreateNetworkInterface](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateNetworkInterface.html) command and set the interface type to `trunk`. You must also create a network interface for each branch network interface that you want to associate with the trunk network interface.
- HTTP: `POST /` with `Action=AssociateTrunkInterface`
- CLI: `aws ec2 associate-trunk-interface`
- boto3: `associate_trunk_interface` (client `ec2`)
- IAM actions: `ec2:AssociateTrunkInterface`

Request (`AssociateTrunkInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BranchInterfaceId` | string | yes |  | The ID of the branch network interface. |
| `TrunkInterfaceId` | string | yes |  | The ID of the trunk network interface. |
| `VlanId` | integer | no |  | The ID of the VLAN. This applies to the VLAN protocol. |
| `GreKey` | integer | no |  | The application key. This applies to the GRE protocol. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AssociateTrunkInterfaceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InterfaceAssociation` | [TrunkInterfaceAssociation](shapes-13.md#trunkinterfaceassociation) |  | Information about the association between the trunk network interface and branch network interface. |
| `ClientToken` | string |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

### `AssociateVpcCidrBlock`

- Associates a CIDR block with your VPC. You can associate a secondary IPv4 CIDR block, an Amazon-provided IPv6 CIDR block, or an IPv6 CIDR block from an IPv6 address pool that you provisioned through bring your own IP addresses ([BYOIP](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html)).<br>You must specify one of the following in the request: an IPv4 CIDR block, an IPv6 pool, or an Amazon-provided IPv6 CIDR block.<br>For more information about associating CIDR blocks with your VPC and applicable restrictions, see [IP addressing for your VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-ip-addressing.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=AssociateVpcCidrBlock`
- CLI: `aws ec2 associate-vpc-cidr-block`
- boto3: `associate_vpc_cidr_block` (client `ec2`)
- IAM actions: `ec2:AssociateVpcCidrBlock`

Request (`AssociateVpcCidrBlockRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrBlock` | string | no |  | An IPv4 CIDR block to associate with the VPC. |
| `Ipv6CidrBlockNetworkBorderGroup` | string | no |  | The name of the location from which we advertise the IPV6 CIDR block. Use this parameter to limit the CIDR block to this location.<br>You must set `AmazonProvidedIpv6CidrBlock` to `true` to use this parameter.<br>You can have one IPv6 CIDR block association per network border group. |
| `Ipv6Pool` | string | no |  | The ID of an IPv6 address pool from which to allocate the IPv6 CIDR block. |
| `Ipv6CidrBlock` | string | no |  | An IPv6 CIDR block from the IPv6 address pool. You must also specify `Ipv6Pool` in the request.<br>To let Amazon choose the IPv6 CIDR block for you, omit this parameter. |
| `Ipv4IpamPoolId` | string | no |  | Associate a CIDR allocated from an IPv4 IPAM pool to a VPC. For more information about Amazon VPC IP Address Manager (IPAM), see [What is IPAM?](https://docs.aws.amazon.com/vpc/latest/ipam/what-is-it-ipam.html) in the Amazon VPC IPAM User Guide. |
| `Ipv4NetmaskLength` | integer | no |  | The netmask length of the IPv4 CIDR you would like to associate from an Amazon VPC IP Address Manager (IPAM) pool. For more information about IPAM, see [What is IPAM?](https://docs.aws.amazon.com/vpc/latest/ipam/what-is-it-ipam.html) in the Amazon VPC IPAM User Guide. |
| `Ipv6IpamPoolId` | string | no |  | Associates a CIDR allocated from an IPv6 IPAM pool to a VPC. For more information about Amazon VPC IP Address Manager (IPAM), see [What is IPAM?](https://docs.aws.amazon.com/vpc/latest/ipam/what-is-it-ipam.html) in the Amazon VPC IPAM User Guide. |
| `Ipv6NetmaskLength` | integer | no |  | The netmask length of the IPv6 CIDR you would like to associate from an Amazon VPC IP Address Manager (IPAM) pool. For more information about IPAM, see [What is IPAM?](https://docs.aws.amazon.com/vpc/latest/ipam/what-is-it-ipam.html) in the Amazon VPC IPAM User Guide. |
| `VpcId` | string | yes |  | The ID of the VPC. |
| `AmazonProvidedIpv6CidrBlock` | boolean | no |  | Requests an Amazon-provided IPv6 CIDR block with a /56 prefix length for the VPC. You cannot specify the range of IPv6 addresses or the size of the CIDR block. |

Response (`AssociateVpcCidrBlockResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Ipv6CidrBlockAssociation` | [VpcIpv6CidrBlockAssociation](shapes-15.md#vpcipv6cidrblockassociation) |  | Information about the IPv6 CIDR block association. |
| `CidrBlockAssociation` | [VpcCidrBlockAssociation](shapes-15.md#vpccidrblockassociation) |  | Information about the IPv4 CIDR block association. |
| `VpcId` | string |  | The ID of the VPC. |

### `AttachClassicLinkVpc`

- Note:<br>This action is deprecated.<br>Links an EC2-Classic instance to a ClassicLink-enabled VPC through one or more of the VPC security groups. You cannot link an EC2-Classic instance to more than one VPC at a time. You can only link an instance that's in the `running` state. An instance is automatically unlinked from a VPC when it's stopped - you can link it to the VPC again when you restart it.<br>After you've linked an instance, you cannot change the VPC security groups that are associated with it. To change the security groups, you must first unlink the instance, and then link it again.<br>Linking your instance to a VPC is sometimes referred to as attaching your instance.
- HTTP: `POST /` with `Action=AttachClassicLinkVpc`
- CLI: `aws ec2 attach-classic-link-vpc`
- boto3: `attach_classic_link_vpc` (client `ec2`)
- IAM actions: `ec2:AttachClassicLinkVpc`

Request (`AttachClassicLinkVpcRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceId` | string | yes |  | The ID of the EC2-Classic instance. |
| `VpcId` | string | yes |  | The ID of the ClassicLink-enabled VPC. |
| `Groups` | list<string> | yes |  | The IDs of the security groups. You cannot specify security groups from a different VPC. |

Response (`AttachClassicLinkVpcResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `AttachImageWatermark`

- Attaches a watermark to a non-public AMI. The watermark is a structured identifier that automatically propagates to all derivative images created through [CreateImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateImage.html), and [CopyImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CopyImage.html).<br>Only the AMI owner can attach watermarks. Watermarks cannot be added to public AMIs.
- HTTP: `POST /` with `Action=AttachImageWatermark`
- CLI: `aws ec2 attach-image-watermark`
- boto3: `attach_image_watermark` (client `ec2`)
- IAM actions: `ec2:AttachImageWatermark`

Request (`AttachImageWatermarkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `WatermarkName` | string | yes | length 3..128 | The name for the watermark. Combined with the caller's account ID to form the `WatermarkKey` (`accountId:watermarkName`).<br>Constraints: 3-128 alphanumeric characters, parentheses (()), square brackets ([]), spaces ( ), periods (.), slashes (/), dashes (-), single quotes ('), at-signs (@), or underscores(\_) |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AttachImageWatermarkResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WatermarkKey` | string |  | The watermark identifier, in `accountId:watermarkName` format (for example, `123456789012:approvedAmi`). |

### `AttachInternetGateway`

- Attaches an internet gateway or a virtual private gateway to a VPC, enabling connectivity between the internet and the VPC. For more information, see [Internet gateways](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=AttachInternetGateway`
- CLI: `aws ec2 attach-internet-gateway`
- boto3: `attach_internet_gateway` (client `ec2`)
- IAM actions: `ec2:AttachInternetGateway`

Request (`AttachInternetGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InternetGatewayId` | string | yes |  | The ID of the internet gateway. |
| `VpcId` | string | yes |  | The ID of the VPC. |

Response: none

Example from the model (`smithy.api#examples` of `AttachInternetGateway`, lines 10556-10563 of the model file, verbatim): To attach an Internet gateway to a VPC

```json
          {
            "title": "To attach an Internet gateway to a VPC",
            "documentation": "This example attaches the specified Internet gateway to the specified VPC.",
            "input": {
              "InternetGatewayId": "igw-c0a643a9",
              "VpcId": "vpc-a01106c2"
            }
          }
```

### `AttachNetworkInterface`

- Attaches a network interface to an instance.
- HTTP: `POST /` with `Action=AttachNetworkInterface`
- CLI: `aws ec2 attach-network-interface`
- boto3: `attach_network_interface` (client `ec2`)
- IAM actions: `ec2:AttachNetworkInterface`

Request (`AttachNetworkInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkCardIndex` | integer | no |  | The index of the network card. Some instance types support multiple network cards. The primary network interface must be assigned to network card index 0. The default is network card index 0. |
| `EnaSrdSpecification` | [EnaSrdSpecification](shapes-3.md#enasrdspecification) | no |  | Configures ENA Express for the network interface that this action attaches to the instance. |
| `EnaQueueCount` | integer | no |  | The number of ENA queues to be created with the instance. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkInterfaceId` | string | yes |  | The ID of the network interface. |
| `InstanceId` | string | yes |  | The ID of the instance. |
| `DeviceIndex` | integer | yes |  | The index of the device for the network interface attachment. |

Response (`AttachNetworkInterfaceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AttachmentId` | string |  | The ID of the network interface attachment. |
| `NetworkCardIndex` | integer |  | The index of the network card. |

Example from the model (`smithy.api#examples` of `AttachNetworkInterface`, lines 10614-10625 of the model file, verbatim): To attach a network interface to an instance

```json
          {
            "title": "To attach a network interface to an instance",
            "documentation": "This example attaches the specified network interface to the specified instance.",
            "input": {
              "NetworkInterfaceId": "eni-e5aa89a3",
              "InstanceId": "i-1234567890abcdef0",
              "DeviceIndex": 1
            },
            "output": {
              "AttachmentId": "eni-attach-66c4350a"
            }
          }
```

### `AttachVerifiedAccessTrustProvider`

- Attaches the specified Amazon Web Services Verified Access trust provider to the specified Amazon Web Services Verified Access instance.
- HTTP: `POST /` with `Action=AttachVerifiedAccessTrustProvider`
- CLI: `aws ec2 attach-verified-access-trust-provider`
- boto3: `attach_verified_access_trust_provider` (client `ec2`)
- IAM actions: `ec2:AttachVerifiedAccessTrustProvider`

Request (`AttachVerifiedAccessTrustProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessInstanceId` | string | yes |  | The ID of the Verified Access instance. |
| `VerifiedAccessTrustProviderId` | string | yes |  | The ID of the Verified Access trust provider. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AttachVerifiedAccessTrustProviderResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessTrustProvider` | [VerifiedAccessTrustProvider](shapes-13.md#verifiedaccesstrustprovider) |  | Details about the Verified Access trust provider. |
| `VerifiedAccessInstance` | [VerifiedAccessInstance](shapes-13.md#verifiedaccessinstance) |  | Details about the Verified Access instance. |

### `AttachVolume`

- Attaches an Amazon EBS volume to a `running` or `stopped` instance, and exposes it to the instance with the specified device name.<br>Note:<br>The maximum number of Amazon EBS volumes that you can attach to an instance depends on the instance type. If you exceed the volume attachment limit for an instance type, the attachment request fails with the `AttachmentLimitExceeded` error. For more information, see [Instance volume limits](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/volume_limits.html).<br>After you attach an EBS volume, you must make it available for use. For more information, see [Make an EBS volume available for use](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-using-volumes.html).<br>If a volume has an Amazon Web Services Marketplace product code:<br>- The volume can be attached only to a stopped instance.<br>- Amazon Web Services Marketplace product codes are copied from the volume to the instance.<br>- You must be subscribed to the product.<br>- The instance type and operating system of the instance must support the product. For example, you can't detach a volume from a Windows instance and attach it to a Linux instance.<br>For more information, see [Attach an Amazon EBS volume to an instance](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-attaching-volume.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=AttachVolume`
- CLI: `aws ec2 attach-volume`
- boto3: `attach_volume` (client `ec2`)
- IAM actions: `ec2:AttachVolume`

Request (`AttachVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Device` | string | yes |  | The device name (for example, `/dev/sdh` or `xvdh`). |
| `InstanceId` | string | yes |  | The ID of the instance. |
| `VolumeId` | string | yes |  | The ID of the EBS volume. The volume and instance must be within the same Availability Zone. |
| `EbsCardIndex` | integer | no |  | The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`VolumeAttachment`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeleteOnTermination` | boolean |  | Indicates whether the EBS volume is deleted on instance termination. |
| `AssociatedResource` | string |  | The ARN of the Amazon Web Services-managed resource to which the volume is attached. |
| `InstanceOwningService` | string |  | The service principal of the Amazon Web Services service that owns the underlying resource to which the volume is attached.<br>This parameter is returned only for volumes that are attached to Amazon Web Services-managed resources. |
| `EbsCardIndex` | integer |  | The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0. |
| `AvailabilityZone` | string |  | The name of the Availability Zone of the attachment. For a Multi-Availability Zone volume, compare this value with the volume's `AvailabilityZone` (the active Availability Zone) and the standby Availability Zone in its `MultiAvailabilityZoneConfiguration` to determine whether the instance is in the active or the standby Availability Zone. |
| `AvailabilityZoneId` | string |  | The ID of the Availability Zone of the attachment. For a Multi-Availability Zone volume, compare this value with the volume's `AvailabilityZoneId` (the active Availability Zone) and the standby Availability Zone ID in its `MultiAvailabilityZoneConfiguration` to determine whether the instance is in the active or the standby Availability Zone. |
| `TrimState` | [TrimState](shapes-15.md#trimstate) |  | A read-only value that indicates whether the volume is reporting TRIM support to the operating system for this attachment. Amazon EBS sets this value from the volume's `TrimOnAttach` setting when the volume attaches, and the value doesn't change for the life of the attachment. You can't set `TrimState` directly. To change it, modify `TrimOnAttach`, then detach and reattach the volume. For volumes with Multi-Attach enabled, each attachment has its own `TrimState`. This value isn't returned for unattached volumes.<br>Valid values:<br>- `enabled`: The volume reports TRIM support to the operating system.<br>- `disabled`: The volume does not report TRIM support to the operating system. |
| `VolumeId` | string |  | The ID of the volume. |
| `InstanceId` | string |  | The ID of the instance.<br>If the volume is attached to an Amazon Web Services-managed resource, this parameter returns `null`. |
| `Device` | string |  | The device name.<br>If the volume is attached to an Amazon Web Services-managed resource, this parameter returns `null`. |
| `State` | [VolumeAttachmentState](shapes-14.md#volumeattachmentstate) |  | The attachment state of the volume. |
| `AttachTime` | timestamp |  | The time stamp when the attachment initiated. |

Example from the model (`smithy.api#examples` of `AttachVolume`, lines 10803-10818 of the model file, verbatim): To attach a volume to an instance

```json
          {
            "title": "To attach a volume to an instance",
            "documentation": "This example attaches a volume (``vol-1234567890abcdef0``) to an instance (``i-01474ef662b89480``) as ``/dev/sdf``.",
            "input": {
              "VolumeId": "vol-1234567890abcdef0",
              "InstanceId": "i-01474ef662b89480",
              "Device": "/dev/sdf"
            },
            "output": {
              "AttachTime": "2016-08-29T18:52:32.724Z",
              "InstanceId": "i-01474ef662b89480",
              "VolumeId": "vol-1234567890abcdef0",
              "State": "attaching",
              "Device": "/dev/sdf"
            }
          }
```

### `AttachVpnGateway`

- Attaches an available virtual private gateway to a VPC. You can attach one virtual private gateway to one VPC at a time.<br>For more information, see [Amazon Web Services Site-to-Site VPN](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html) in the Amazon Web Services Site-to-Site VPN User Guide.
- HTTP: `POST /` with `Action=AttachVpnGateway`
- CLI: `aws ec2 attach-vpn-gateway`
- boto3: `attach_vpn_gateway` (client `ec2`)
- IAM actions: `ec2:AttachVpnGateway`

Request (`AttachVpnGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes |  | The ID of the VPC. |
| `VpnGatewayId` | string | yes |  | The ID of the virtual private gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AttachVpnGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcAttachment` | [VpcAttachment](shapes-15.md#vpcattachment) |  | Information about the attachment. |

### `AuthorizeClientVpnIngress`

- Adds an ingress authorization rule to a Client VPN endpoint. Ingress authorization rules act as firewall rules that grant access to networks. You must configure ingress authorization rules to enable clients to access resources in Amazon Web Services or on-premises networks.
- HTTP: `POST /` with `Action=AuthorizeClientVpnIngress`
- CLI: `aws ec2 authorize-client-vpn-ingress`
- boto3: `authorize_client_vpn_ingress` (client `ec2`)
- IAM actions: `ec2:AuthorizeClientVpnIngress`

Request (`AuthorizeClientVpnIngressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint. |
| `TargetNetworkCidr` | string | yes |  | The IPv4 address range, in CIDR notation, of the network for which access is being authorized. |
| `AccessGroupId` | string | no |  | The ID of the group to grant access to, for example, the Active Directory group or identity provider (IdP) group. Required if `AuthorizeAllGroups` is `false` or not specified. |
| `AuthorizeAllGroups` | boolean | no |  | Indicates whether to grant access to all clients. Specify `true` to grant all clients who successfully establish a VPN connection access to the network. Must be set to `true` if `AccessGroupId` is not specified. |
| `Description` | string | no |  | A brief description of the authorization rule. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AuthorizeClientVpnIngressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ClientVpnAuthorizationRuleStatus](shapes-2.md#clientvpnauthorizationrulestatus) |  | The current state of the authorization rule. |

### `AuthorizeSecurityGroupEgress`

- Adds the specified outbound (egress) rules to a security group.<br>An outbound rule permits instances to send traffic to the specified IPv4 or IPv6 address ranges, the IP address ranges specified by a prefix list, or the instances that are associated with a source security group. For more information, see [Security group rules](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html).<br>You must specify exactly one of the following destinations: an IPv4 or IPv6 address range, a prefix list, or a security group. You must specify a protocol for each rule (for example, TCP). If the protocol is TCP or UDP, you must also specify a port or port range. If the protocol is ICMP or ICMPv6, you must also specify the ICMP type and code.<br>Rule changes are propagated to instances associated with the security group as quickly as possible. However, a small delay might occur.<br>For examples of rules that you can add to security groups for specific access scenarios, see [Security group rules for different use cases](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html) in the Amazon EC2 User Guide.<br>For information about security group quotas, see [Amazon VPC quotas](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=AuthorizeSecurityGroupEgress`
- CLI: `aws ec2 authorize-security-group-egress`
- boto3: `authorize_security_group_egress` (client `ec2`)
- IAM actions: `ec2:AuthorizeSecurityGroupEgress`, `ec2:CreateTags`

Request (`AuthorizeSecurityGroupEgressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags applied to the security group rule. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `GroupId` | string | yes |  | The ID of the security group. |
| `SourceSecurityGroupName` | string | no |  | Not supported. Use IP permissions instead. |
| `SourceSecurityGroupOwnerId` | string | no |  | Not supported. Use IP permissions instead. |
| `IpProtocol` | string | no |  | Not supported. Use IP permissions instead. |
| `FromPort` | integer | no |  | Not supported. Use IP permissions instead. |
| `ToPort` | integer | no |  | Not supported. Use IP permissions instead. |
| `CidrIp` | string | no |  | Not supported. Use IP permissions instead. |
| `IpPermissions` | list<[IpPermission](shapes-13.md#ippermission)> | no |  | The permissions for the security group rules. |

Response (`AuthorizeSecurityGroupEgressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, returns an error. |
| `SecurityGroupRules` | list<[SecurityGroupRule](shapes-11.md#securitygrouprule)> |  | Information about the outbound (egress) security group rules that were added. |

Example from the model (`smithy.api#examples` of `AuthorizeSecurityGroupEgress`, lines 11264-11283 of the model file, verbatim): To add a rule that allows outbound traffic to a specific address range

```json
          {
            "title": "To add a rule that allows outbound traffic to a specific address range",
            "documentation": "This example adds a rule that grants access to the specified address ranges on TCP port 80.",
            "input": {
              "GroupId": "sg-1a2b3c4d",
              "IpPermissions": [
                {
                  "IpProtocol": "tcp",
                  "FromPort": 80,
                  "ToPort": 80,
                  "IpRanges": [
                    {
                      "CidrIp": "10.0.0.0/16"
                    }
                  ]
                }
              ]
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `AuthorizeSecurityGroupEgress`, lines 11284-11303 of the model file, verbatim): To add a rule that allows outbound traffic to a specific security group

```json
          {
            "title": "To add a rule that allows outbound traffic to a specific security group",
            "documentation": "This example adds a rule that grants access to the specified security group on TCP port 80.",
            "input": {
              "GroupId": "sg-1a2b3c4d",
              "IpPermissions": [
                {
                  "IpProtocol": "tcp",
                  "FromPort": 80,
                  "ToPort": 80,
                  "UserIdGroupPairs": [
                    {
                      "GroupId": "sg-4b51a32f"
                    }
                  ]
                }
              ]
            },
            "output": {}
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `AssociateAddress`: the model description of `PublicIp` says "Deprecated.".
- Deprecated: the model description of the operation `AttachClassicLinkVpc` says "This action is deprecated.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

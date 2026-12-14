---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 15/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetNetworkingFlexCostAllocationPolicyVersions`

- Retrieves the versions of a flex cost allocation policy.
- HTTP: `POST /` with `Action=GetNetworkingFlexCostAllocationPolicyVersions`
- CLI: `aws ec2 get-networking-flex-cost-allocation-policy-versions`
- boto3: `get_networking_flex_cost_allocation_policy_versions` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetNetworkingFlexCostAllocationPolicyVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FcaPolicyId` | string | yes | length 22..22; pattern `^fcap-[a-f0-9]{17}$` | The ID of the flex cost allocation policy. This parameter is required. |
| `VersionsToInclude` | list<integer> | no | length 1..100 | The policy versions to include in the results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetNetworkingFlexCostAllocationPolicyVersionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FcaPolicyVersions` | list<[FlexCostAllocationPolicyVersion](shapes-8.md#flexcostallocationpolicyversion)> |  | Information about the policy versions. |

### `GetPasswordData`

- Retrieves the encrypted administrator password for a running Windows instance.<br>The Windows password is generated at boot by the `EC2Config` service or `EC2Launch` scripts (Windows Server 2016 and later). This usually only happens the first time an instance is launched. For more information, see [EC2Config](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/UsingConfig_WinAMI.html) and [EC2Launch](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2launch.html) in the Amazon EC2 User Guide.<br>For the `EC2Config` service, the password is not generated for rebundled AMIs unless `Ec2SetPassword` is enabled before bundling.<br>The password is encrypted using the key pair that you specified when you launched the instance. You must provide the corresponding key pair file.<br>When you launch an instance, password generation and encryption may take a few minutes. If you try to retrieve the password before it's available, the output returns an empty string. We recommend that you wait up to 15 minutes after launching an instance before trying to retrieve the generated password.
- HTTP: `POST /` with `Action=GetPasswordData`
- CLI: `aws ec2 get-password-data`
- boto3: `get_password_data` (client `ec2`)
- IAM actions: `ec2:GetPasswordData`

Request (`GetPasswordDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the Windows instance. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetPasswordDataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceId` | string |  | The ID of the Windows instance. |
| `Timestamp` | timestamp |  | The time the data was last updated. |
| `PasswordData` | string | sensitive | The password of the instance. Returns an empty string if the password is not available. |

### `GetReservedInstancesExchangeQuote`

- Returns a quote and exchange information for exchanging one or more specified Convertible Reserved Instances for a new Convertible Reserved Instance. If the exchange cannot be performed, the reason is returned in the response. Use AcceptReservedInstancesExchangeQuote to perform the exchange.
- HTTP: `POST /` with `Action=GetReservedInstancesExchangeQuote`
- CLI: `aws ec2 get-reserved-instances-exchange-quote`
- boto3: `get_reserved_instances_exchange_quote` (client `ec2`)
- IAM actions: `ec2:GetReservedInstancesExchangeQuote`

Request (`GetReservedInstancesExchangeQuoteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ReservedInstanceIds` | list<string> | yes |  | The IDs of the Convertible Reserved Instances to exchange. |
| `TargetConfigurations` | list<[TargetConfigurationRequest](shapes-12.md#targetconfigurationrequest)> | no |  | The configuration of the target Convertible Reserved Instance to exchange for your current Convertible Reserved Instances. |

Response (`GetReservedInstancesExchangeQuoteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CurrencyCode` | string |  | The currency of the transaction. |
| `IsValidExchange` | boolean |  | If `true`, the exchange is valid. If `false`, the exchange cannot be completed. |
| `OutputReservedInstancesWillExpireAt` | timestamp |  | The new end date of the reservation term. |
| `PaymentDue` | string |  | The total true upfront charge for the exchange. |
| `ReservedInstanceValueRollup` | [ReservationValue](shapes-9.md#reservationvalue) |  | The cost associated with the Reserved Instance. |
| `ReservedInstanceValueSet` | list<[ReservedInstanceReservationValue](shapes-9.md#reservedinstancereservationvalue)> |  | The configuration of your Convertible Reserved Instances. |
| `TargetConfigurationValueRollup` | [ReservationValue](shapes-9.md#reservationvalue) |  | The cost associated with the Reserved Instance. |
| `TargetConfigurationValueSet` | list<[TargetReservationValue](shapes-12.md#targetreservationvalue)> |  | The values of the target Convertible Reserved Instances. |
| `ValidationFailureReason` | string |  | Describes the reason why the exchange cannot be completed. |

### `GetRouteServerAssociations`

- Gets information about the associations for the specified route server.<br>A route server association is the connection established between a route server and a VPC.<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=GetRouteServerAssociations`
- CLI: `aws ec2 get-route-server-associations`
- boto3: `get_route_server_associations` (client `ec2`)
- IAM actions: `ec2:GetRouteServerAssociations`

Request (`GetRouteServerAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | yes |  | The ID of the route server for which to get association information. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetRouteServerAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServerAssociations` | list<[RouteServerAssociation](shapes-9.md#routeserverassociation)> |  | Information about the associations for the specified route server. |

### `GetRouteServerPropagations`

- Gets information about the route propagations for the specified route server.<br>When enabled, route server propagation installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and IPv6 route propagation.<br>Amazon VPC Route Server simplifies routing for traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases the manageability of VPC routing and interoperability with third-party workloads.<br>Route server supports the follow route table types:<br>- VPC route tables not associated with subnets<br>- Subnet route tables<br>- Internet gateway route tables<br>Route server does not support route tables associated with virtual private gateways. To propagate routes into a transit gateway route table, use [Transit Gateway Connect](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-connect.html).
- HTTP: `POST /` with `Action=GetRouteServerPropagations`
- CLI: `aws ec2 get-route-server-propagations`
- boto3: `get_route_server_propagations` (client `ec2`)
- IAM actions: `ec2:GetRouteServerPropagations`

Request (`GetRouteServerPropagationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | yes |  | The ID of the route server for which to get propagation information. |
| `RouteTableId` | string | no |  | The ID of the route table for which to get propagation information. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetRouteServerPropagationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServerPropagations` | list<[RouteServerPropagation](shapes-9.md#routeserverpropagation)> |  | Information about the route propagations for the specified route server. |

### `GetRouteServerRoutingDatabase`

- Gets the routing database for the specified route server. The [Routing Information Base (RIB)](https://en.wikipedia.org/wiki/Routing_table) serves as a database that stores all the routing information and network topology data collected by a router or routing system, such as routes learned from BGP peers. The RIB is constantly updated as new routing information is received or existing routes change. This ensures that the route server always has the most current view of the network topology and can make optimal routing decisions.<br>Amazon VPC Route Server simplifies routing for traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases the manageability of VPC routing and interoperability with third-party workloads.<br>Route server supports the follow route table types:<br>- VPC route tables not associated with subnets<br>- Subnet route tables<br>- Internet gateway route tables<br>Route server does not support route tables associated with virtual private gateways. To propagate routes into a transit gateway route table, use [Transit Gateway Connect](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-connect.html).
- HTTP: `POST /` with `Action=GetRouteServerRoutingDatabase`
- CLI: `aws ec2 get-route-server-routing-database`
- boto3: `get_route_server_routing_database` (client `ec2`)
- IAM actions: `ec2:GetRouteServerRoutingDatabase`

Request (`GetRouteServerRoutingDatabaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | yes |  | The ID of the route server for which to get the routing database. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of routing database entries to return in a single response. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | Filters to apply to the routing database query. |

Response (`GetRouteServerRoutingDatabaseResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AreRoutesPersisted` | boolean |  | Indicates whether routes are being persisted in the routing database. |
| `Routes` | list<[RouteServerRoute](shapes-9.md#routeserverroute)> |  | The collection of routes in the route server's routing database. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetSecurityGroupsForVpc`

- Gets security groups that can be associated by the Amazon Web Services account making the request with network interfaces in the specified VPC.
- HTTP: `POST /` with `Action=GetSecurityGroupsForVpc`
- CLI: `aws ec2 get-security-groups-for-vpc`
- boto3: `get_security_groups_for_vpc` (client `ec2`)
- IAM actions: `ec2:GetSecurityGroupsForVpc`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecurityGroupForVpcs`, pageSize `MaxResults`

Request (`GetSecurityGroupsForVpcRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes |  | The VPC ID where the security group can be used. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. If using multiple filters, the results include security groups which match all filters.<br>- `group-id`: The security group ID.<br>- `description`: The security group's description.<br>- `group-name`: The security group name.<br>- `owner-id`: The security group owner ID.<br>- `primary-vpc-id`: The VPC ID in which the security group was created. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetSecurityGroupsForVpcResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `SecurityGroupForVpcs` | list<[SecurityGroupForVpc](shapes-11.md#securitygroupforvpc)> |  | The security group that can be used by interfaces in the VPC. |

### `GetSerialConsoleAccessStatus`

- Retrieves the access status of your account to the EC2 serial console of all instances. By default, access to the EC2 serial console is disabled for your account. For more information, see [Manage account access to the EC2 serial console](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configure-access-to-serial-console.html#serial-console-account-access) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=GetSerialConsoleAccessStatus`
- CLI: `aws ec2 get-serial-console-access-status`
- boto3: `get_serial_console_access_status` (client `ec2`)
- IAM actions: `ec2:GetSerialConsoleAccessStatus`

Request (`GetSerialConsoleAccessStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetSerialConsoleAccessStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SerialConsoleAccessEnabled` | boolean |  | If `true`, access to the EC2 serial console of all instances is enabled for your account. If `false`, access to the EC2 serial console of all instances is disabled for your account. |
| `ManagedBy` | [ManagedBy](shapes-7.md#managedby) |  | The entity that manages access to the serial console. Possible values include:<br>- `account` - Access is managed by the account.<br>- `declarative-policy` - Access is managed by a declarative policy and can't be modified by the account. |

### `GetSnapshotBlockPublicAccessState`

- Gets the current state of block public access for snapshots setting for the account and Region.<br>For more information, see [Block public access for snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/block-public-access-snapshots.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=GetSnapshotBlockPublicAccessState`
- CLI: `aws ec2 get-snapshot-block-public-access-state`
- boto3: `get_snapshot_block_public_access_state` (client `ec2`)
- IAM actions: `ec2:GetSnapshotBlockPublicAccessState`

Request (`GetSnapshotBlockPublicAccessStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetSnapshotBlockPublicAccessStateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `State` | [SnapshotBlockPublicAccessState](shapes-10.md#snapshotblockpublicaccessstate) |  | The current state of block public access for snapshots. Possible values include:<br>- `block-all-sharing` - All public sharing of snapshots is blocked. Users in the account can't request new public sharing. Additionally, snapshots that were already publicly shared are treated as private and are not publicly available.<br>- `block-new-sharing` - Only new public sharing of snapshots is blocked. Users in the account can't request new public sharing. However, snapshots that were already publicly shared, remain publicly available.<br>- `unblocked` - Public sharing is not blocked. Users can publicly share snapshots. |
| `ManagedBy` | [ManagedBy](shapes-7.md#managedby) |  | The entity that manages the state for block public access for snapshots. Possible values include:<br>- `account` - The state is managed by the account.<br>- `declarative-policy` - The state is managed by a declarative policy and can't be modified by the account. |

### `GetSpotPlacementScores`

- Calculates the Spot placement score for a Region or Availability Zone based on the specified target capacity and compute requirements.<br>You can specify your compute requirements either by using `InstanceRequirementsWithMetadata` and letting Amazon EC2 choose the optimal instance types to fulfill your Spot request, or you can specify the instance types by using `InstanceTypes`.<br>For more information, see [Spot placement score](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-placement-score.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=GetSpotPlacementScores`
- CLI: `aws ec2 get-spot-placement-scores`
- boto3: `get_spot_placement_scores` (client `ec2`)
- IAM actions: `ec2:GetSpotPlacementScores`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SpotPlacementScores`, pageSize `MaxResults`

Request (`GetSpotPlacementScoresRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceTypes` | list<string> | no | length 0..1000 | The instance types. We recommend that you specify at least three instance types. If you specify one or two instance types, or specify variations of a single instance type (for example, an `m3.xlarge` with and without instance storage), the returned placement score will always be low.<br>If you specify `InstanceTypes`, you can't specify `InstanceRequirementsWithMetadata`. |
| `TargetCapacity` | integer | yes | range 1..2000000000 | The target capacity. |
| `TargetCapacityUnitType` | [TargetCapacityUnitType](shapes-12.md#targetcapacityunittype) | no |  | The unit for the target capacity. |
| `SingleAvailabilityZone` | boolean | no |  | Specify `true` so that the response returns a list of scored Availability Zones. Otherwise, the response returns a list of scored Regions.<br>A list of scored Availability Zones is useful if you want to launch all of your Spot capacity into a single Availability Zone. |
| `RegionNames` | list<string> | no | length 0..10 | The Regions used to narrow down the list of Regions to be scored. Enter the Region code, for example, `us-east-1`. |
| `InstanceRequirementsWithMetadata` | [InstanceRequirementsWithMetadataRequest](shapes-14.md#instancerequirementswithmetadatarequest) | no |  | The attributes for the instance types. When you specify instance attributes, Amazon EC2 will identify instance types with those attributes.<br>If you specify `InstanceRequirementsWithMetadata`, you can't specify `InstanceTypes`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `MaxResults` | integer | no | range 10..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `IncludeLocalZones` | boolean | no |  | Specify `true` so that the response returns scores that include Local Zones. Otherwise, the response ignores Local Zones.<br>When you request regional scores, Local Zone capacity counts toward its parent Region. |

Response (`GetSpotPlacementScoresResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SpotPlacementScores` | list<[SpotPlacementScore](shapes-10.md#spotplacementscore)> |  | The Spot placement score for the top 10 Regions or Availability Zones, scored on a scale from 1 to 10. Each score reflects how likely it is that each Region or Availability Zone will succeed at fulfilling the specified target capacity at the time of the Spot placement score request. A score of `10` means that your Spot capacity request is highly likely to succeed in that Region or Availability Zone.<br>If you request a Spot placement score for Regions, a high score assumes that your fleet request will be configured to use all Availability Zones and the `capacity-optimized` allocation strategy. If you request a Spot placement score for Availability Zones, a high score assumes that your fleet request will be configured to use a single Availability Zone and the `capacity-optimized` allocation strategy.<br>Different Regions or Availability Zones might return the same score.<br>Note:<br>The Spot placement score serves as a recommendation only. No score guarantees that your Spot request will be fully or partially fulfilled. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `GetSubnetCidrReservations`

- Gets information about the subnet CIDR reservations.
- HTTP: `POST /` with `Action=GetSubnetCidrReservations`
- CLI: `aws ec2 get-subnet-cidr-reservations`
- boto3: `get_subnet_cidr_reservations` (client `ec2`)
- IAM actions: `ec2:GetSubnetCidrReservations`

Request (`GetSubnetCidrReservationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `reservationType` - The type of reservation (`prefix` \| `explicit`).<br>- `subnet-id` - The ID of the subnet.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `SubnetId` | string | yes |  | The ID of the subnet. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |

Response (`GetSubnetCidrReservationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubnetIpv4CidrReservations` | list<[SubnetCidrReservation](shapes-12.md#subnetcidrreservation)> |  | Information about the IPv4 subnet CIDR reservations. |
| `SubnetIpv6CidrReservations` | list<[SubnetCidrReservation](shapes-12.md#subnetcidrreservation)> |  | Information about the IPv6 subnet CIDR reservations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetTransitGatewayAttachmentNatConfiguration`

- Describes the NAT configuration for the specified transit gateway attachment. Only the owner of the transit gateway can describe the NAT configuration.
- HTTP: `POST /` with `Action=GetTransitGatewayAttachmentNatConfiguration`
- CLI: `aws ec2 get-transit-gateway-attachment-nat-configuration`
- boto3: `get_transit_gateway_attachment_nat_configuration` (client `ec2`)
- IAM actions: `ec2:GetTransitGatewayAttachmentNatConfiguration`

Request (`GetTransitGatewayAttachmentNatConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the transit gateway attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetTransitGatewayAttachmentNatConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayAttachmentId` | string |  | The ID of the transit gateway attachment. |
| `NatGatewaySupport` | [TransitGatewayAttachmentNatGatewaySupportState](shapes-12.md#transitgatewayattachmentnatgatewaysupportstate) |  | The state of NAT gateway support for the attachment. |
| `NatSystemRouteSupport` | [TransitGatewayAttachmentNatSystemRouteSupportValue](shapes-12.md#transitgatewayattachmentnatsystemroutesupportvalue) |  | Specifies whether the transit gateway installs routes for the NAT CIDRs in the route tables to which the attachment propagates. |
| `NatGatewayRules` | list<[TransitGatewayNatRule](shapes-12.md#transitgatewaynatrule)> | length 0..50 | The NAT gateway rules for the attachment. |

### `GetTransitGatewayAttachmentPropagations`

- Lists the route tables to which the specified resource attachment propagates routes.
- HTTP: `POST /` with `Action=GetTransitGatewayAttachmentPropagations`
- CLI: `aws ec2 get-transit-gateway-attachment-propagations`
- boto3: `get_transit_gateway_attachment_propagations` (client `ec2`)
- IAM actions: `ec2:GetTransitGatewayAttachmentPropagations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayAttachmentPropagations`, pageSize `MaxResults`

Request (`GetTransitGatewayAttachmentPropagationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the attachment. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `transit-gateway-route-table-id` - The ID of the transit gateway route table. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetTransitGatewayAttachmentPropagationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayAttachmentPropagations` | list<[TransitGatewayAttachmentPropagation](shapes-12.md#transitgatewayattachmentpropagation)> |  | Information about the propagation route tables. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetTransitGatewayMeteringPolicyEntries`

- Retrieves the entries for a transit gateway metering policy.
- HTTP: `POST /` with `Action=GetTransitGatewayMeteringPolicyEntries`
- CLI: `aws ec2 get-transit-gateway-metering-policy-entries`
- boto3: `get_transit_gateway_metering_policy_entries` (client `ec2`)
- IAM actions: `ec2:GetTransitGatewayMeteringPolicyEntries`

Request (`GetTransitGatewayMeteringPolicyEntriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMeteringPolicyId` | string | yes |  | The ID of the transit gateway metering policy to retrieve entries for. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to apply when retrieving metering policy entries. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetTransitGatewayMeteringPolicyEntriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayMeteringPolicyEntries` | list<[TransitGatewayMeteringPolicyEntry](shapes-12.md#transitgatewaymeteringpolicyentry)> |  | Information about the transit gateway metering policy entries. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetTransitGatewayMulticastDomainAssociations`

- Gets information about the associations for the transit gateway multicast domain.
- HTTP: `POST /` with `Action=GetTransitGatewayMulticastDomainAssociations`
- CLI: `aws ec2 get-transit-gateway-multicast-domain-associations`
- boto3: `get_transit_gateway_multicast_domain_associations` (client `ec2`)
- IAM actions: `ec2:GetTransitGatewayMulticastDomainAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MulticastDomainAssociations`, pageSize `MaxResults`

Request (`GetTransitGatewayMulticastDomainAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | yes |  | The ID of the transit gateway multicast domain. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `resource-id` - The ID of the resource.<br>- `resource-type` - The type of resource. The valid value is: `vpc`.<br>- `state` - The state of the subnet association. Valid values are `associated` \| `associating` \| `disassociated` \| `disassociating`.<br>- `subnet-id` - The ID of the subnet.<br>- `transit-gateway-attachment-id` - The id of the transit gateway attachment. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetTransitGatewayMulticastDomainAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MulticastDomainAssociations` | list<[TransitGatewayMulticastDomainAssociation](shapes-12.md#transitgatewaymulticastdomainassociation)> |  | Information about the multicast domain associations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetTransitGatewayPolicyTableAssociations`

- Gets a list of the transit gateway policy table associations.
- HTTP: `POST /` with `Action=GetTransitGatewayPolicyTableAssociations`
- CLI: `aws ec2 get-transit-gateway-policy-table-associations`
- boto3: `get_transit_gateway_policy_table_associations` (client `ec2`)
- IAM actions: `ec2:GetTransitGatewayPolicyTableAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Associations`, pageSize `MaxResults`

Request (`GetTransitGatewayPolicyTableAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPolicyTableId` | string | yes |  | The ID of the transit gateway policy table. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters associated with the transit gateway policy table. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetTransitGatewayPolicyTableAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Associations` | list<[TransitGatewayPolicyTableAssociation](shapes-12.md#transitgatewaypolicytableassociation)> |  | Returns details about the transit gateway policy table association. |
| `NextToken` | string |  | The token for the next page of results. |

### `GetTransitGatewayPolicyTableEntries`

- Returns a list of transit gateway policy table entries.
- HTTP: `POST /` with `Action=GetTransitGatewayPolicyTableEntries`
- CLI: `aws ec2 get-transit-gateway-policy-table-entries`
- boto3: `get_transit_gateway_policy_table_entries` (client `ec2`)
- IAM actions: `ec2:GetTransitGatewayPolicyTableEntries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayPolicyTableEntries`, pageSize `MaxResults`

Request (`GetTransitGatewayPolicyTableEntriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPolicyTableId` | string | yes |  | The ID of the transit gateway policy table. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `policy-rule-number` - The rule number for the transit gateway policy table entry.<br>- `target-route-table-id` - The ID of the target route table.<br>- `policy-rule.source-ip` - The source CIDR block for the policy rule.<br>- `policy-rule.destination-ip` - The destination CIDR block for the policy rule.<br>- `policy-rule.source-port` - The source port or port range for the policy rule.<br>- `policy-rule.destination-port` - The destination port or port range for the policy rule.<br>- `policy-rule.protocol` - The protocol for the policy rule.<br>- `policy-rule.meta-data.key` - The metadata key for the policy rule.<br>- `policy-rule.meta-data.value` - The metadata value for the policy rule. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetTransitGatewayPolicyTableEntriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPolicyTableEntries` | list<[TransitGatewayPolicyTableEntry](shapes-12.md#transitgatewaypolicytableentry)> |  | The entries for the transit gateway policy table. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetTransitGatewayPrefixListReferences`

- Gets information about the prefix list references in a specified transit gateway route table.
- HTTP: `POST /` with `Action=GetTransitGatewayPrefixListReferences`
- CLI: `aws ec2 get-transit-gateway-prefix-list-references`
- boto3: `get_transit_gateway_prefix_list_references` (client `ec2`)
- IAM actions: `ec2:GetTransitGatewayPrefixListReferences`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayPrefixListReferences`, pageSize `MaxResults`

Request (`GetTransitGatewayPrefixListReferencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the transit gateway route table. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `attachment.resource-id` - The ID of the resource for the attachment.<br>- `attachment.resource-type` - The type of resource for the attachment. Valid values are `vpc` \| `vpn` \| `direct-connect-gateway` \| `peering`.<br>- `attachment.transit-gateway-attachment-id` - The ID of the attachment.<br>- `is-blackhole` - Whether traffic matching the route is blocked (`true` \| `false`).<br>- `prefix-list-id` - The ID of the prefix list.<br>- `prefix-list-owner-id` - The ID of the owner of the prefix list.<br>- `state` - The state of the prefix list reference (`pending` \| `available` \| `modifying` \| `deleting`). |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetTransitGatewayPrefixListReferencesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPrefixListReferences` | list<[TransitGatewayPrefixListReference](shapes-12.md#transitgatewayprefixlistreference)> |  | Information about the prefix list references. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetTransitGatewayRouteTableAssociations`

- Gets information about the associations for the specified transit gateway route table.
- HTTP: `POST /` with `Action=GetTransitGatewayRouteTableAssociations`
- CLI: `aws ec2 get-transit-gateway-route-table-associations`
- boto3: `get_transit_gateway_route_table_associations` (client `ec2`)
- IAM actions: `ec2:GetTransitGatewayRouteTableAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Associations`, pageSize `MaxResults`

Request (`GetTransitGatewayRouteTableAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the transit gateway route table. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `resource-id` - The ID of the resource.<br>- `resource-type` - The resource type. Valid values are `vpc` \| `vpn` \| `direct-connect-gateway` \| `peering` \| `connect`.<br>- `transit-gateway-attachment-id` - The ID of the attachment. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetTransitGatewayRouteTableAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Associations` | list<[TransitGatewayRouteTableAssociation](shapes-13.md#transitgatewayroutetableassociation)> |  | Information about the associations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetTransitGatewayRouteTablePropagations`

- Gets information about the route table propagations for the specified transit gateway route table.
- HTTP: `POST /` with `Action=GetTransitGatewayRouteTablePropagations`
- CLI: `aws ec2 get-transit-gateway-route-table-propagations`
- boto3: `get_transit_gateway_route_table_propagations` (client `ec2`)
- IAM actions: `ec2:GetTransitGatewayRouteTablePropagations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayRouteTablePropagations`, pageSize `MaxResults`

Request (`GetTransitGatewayRouteTablePropagationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the transit gateway route table. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `resource-id` - The ID of the resource.<br>- `resource-type` - The resource type. Valid values are `vpc` \| `vpn` \| `direct-connect-gateway` \| `peering` \| `connect`.<br>- `transit-gateway-attachment-id` - The ID of the attachment. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetTransitGatewayRouteTablePropagationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayRouteTablePropagations` | list<[TransitGatewayRouteTablePropagation](shapes-13.md#transitgatewayroutetablepropagation)> |  | Information about the route table propagations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetVerifiedAccessEndpointPolicy`

- Get the Verified Access policy associated with the endpoint.
- HTTP: `POST /` with `Action=GetVerifiedAccessEndpointPolicy`
- CLI: `aws ec2 get-verified-access-endpoint-policy`
- boto3: `get_verified_access_endpoint_policy` (client `ec2`)
- IAM actions: `ec2:GetVerifiedAccessEndpointPolicy`

Request (`GetVerifiedAccessEndpointPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessEndpointId` | string | yes |  | The ID of the Verified Access endpoint. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetVerifiedAccessEndpointPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyEnabled` | boolean |  | The status of the Verified Access policy. |
| `PolicyDocument` | string |  | The Verified Access policy document. |

### `GetVerifiedAccessEndpointTargets`

- Gets the targets for the specified network CIDR endpoint for Verified Access.
- HTTP: `POST /` with `Action=GetVerifiedAccessEndpointTargets`
- CLI: `aws ec2 get-verified-access-endpoint-targets`
- boto3: `get_verified_access_endpoint_targets` (client `ec2`)
- IAM actions: `ec2:GetVerifiedAccessEndpointTargets`

Request (`GetVerifiedAccessEndpointTargetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessEndpointId` | string | yes |  | The ID of the network CIDR endpoint. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetVerifiedAccessEndpointTargetsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessEndpointTargets` | list<[VerifiedAccessEndpointTarget](shapes-13.md#verifiedaccessendpointtarget)> |  | The Verified Access targets. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetVerifiedAccessGroupPolicy`

- Shows the contents of the Verified Access policy associated with the group.
- HTTP: `POST /` with `Action=GetVerifiedAccessGroupPolicy`
- CLI: `aws ec2 get-verified-access-group-policy`
- boto3: `get_verified_access_group_policy` (client `ec2`)
- IAM actions: `ec2:GetVerifiedAccessGroupPolicy`

Request (`GetVerifiedAccessGroupPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessGroupId` | string | yes |  | The ID of the Verified Access group. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetVerifiedAccessGroupPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyEnabled` | boolean |  | The status of the Verified Access policy. |
| `PolicyDocument` | string |  | The Verified Access policy document. |

### `GetVpcResourcesBlockingEncryptionEnforcement`

- Gets information about resources in a VPC that are blocking encryption enforcement.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=GetVpcResourcesBlockingEncryptionEnforcement`
- CLI: `aws ec2 get-vpc-resources-blocking-encryption-enforcement`
- boto3: `get_vpc_resources_blocking_encryption_enforcement` (client `ec2`)
- IAM actions: `ec2:GetVpcResourcesBlockingEncryptionEnforcement`

Request (`GetVpcResourcesBlockingEncryptionEnforcementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes |  | The ID of the VPC to check for resources blocking encryption enforcement. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetVpcResourcesBlockingEncryptionEnforcementResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NonCompliantResources` | list<[VpcEncryptionNonCompliantResource](shapes-15.md#vpcencryptionnoncompliantresource)> |  | Information about resources that are blocking encryption enforcement. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `GetVpnConnectionDeviceSampleConfiguration`

- Download an Amazon Web Services-provided sample configuration file to be used with the customer gateway device specified for your Site-to-Site VPN connection.
- HTTP: `POST /` with `Action=GetVpnConnectionDeviceSampleConfiguration`
- CLI: `aws ec2 get-vpn-connection-device-sample-configuration`
- boto3: `get_vpn_connection_device_sample_configuration` (client `ec2`)
- IAM actions: `ec2:GetVpnConnectionDeviceSampleConfiguration`

Request (`GetVpnConnectionDeviceSampleConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConnectionId` | string | yes |  | The `VpnConnectionId` specifies the Site-to-Site VPN connection used for the sample configuration. |
| `VpnConnectionDeviceTypeId` | string | yes |  | Device identifier provided by the `GetVpnConnectionDeviceTypes` API. |
| `InternetKeyExchangeVersion` | string | no |  | The IKE version to be used in the sample configuration file for your customer gateway device. You can specify one of the following versions: `ikev1` or `ikev2`. |
| `SampleType` | string | no |  | The type of sample configuration to generate. Valid values are "compatibility" (includes IKEv1) or "recommended" (throws UnsupportedOperationException for IKEv1). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetVpnConnectionDeviceSampleConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnConnectionDeviceSampleConfiguration` | string | sensitive | Sample configuration file for the specified customer gateway device. |

### `GetVpnConnectionDeviceTypes`

- Obtain a list of customer gateway devices for which sample configuration files can be provided. The request has no additional parameters. You can also see the list of device types with sample configuration files available under [Your customer gateway device](https://docs.aws.amazon.com/vpn/latest/s2svpn/your-cgw.html) in the Amazon Web Services Site-to-Site VPN User Guide.
- HTTP: `POST /` with `Action=GetVpnConnectionDeviceTypes`
- CLI: `aws ec2 get-vpn-connection-device-types`
- boto3: `get_vpn_connection_device_types` (client `ec2`)
- IAM actions: `ec2:GetVpnConnectionDeviceTypes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VpnConnectionDeviceTypes`, pageSize `MaxResults`

Request (`GetVpnConnectionDeviceTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 200..1000 | The maximum number of results returned by `GetVpnConnectionDeviceTypes` in paginated output. When this parameter is used, `GetVpnConnectionDeviceTypes` only returns `MaxResults` results in a single page along with a `NextToken` response element. The remaining results of the initial request can be seen by sending another `GetVpnConnectionDeviceTypes` request with the returned `NextToken` value. This value can be between 200 and 1000. If this parameter is not used, then `GetVpnConnectionDeviceTypes` returns all results. |
| `NextToken` | string | no |  | The `NextToken` value returned from a previous paginated `GetVpnConnectionDeviceTypes` request where `MaxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `NextToken` value. This value is null when there are no more results to return. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetVpnConnectionDeviceTypesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnConnectionDeviceTypes` | list<[VpnConnectionDeviceType](shapes-15.md#vpnconnectiondevicetype)> |  | List of customer gateway devices that have a sample configuration file available for use. |
| `NextToken` | string |  | The `NextToken` value to include in a future `GetVpnConnectionDeviceTypes` request. When the results of a `GetVpnConnectionDeviceTypes` request exceed `MaxResults`, this value can be used to retrieve the next page of results. This value is null when there are no more results to return. |

### `GetVpnTunnelReplacementStatus`

- Get details of available tunnel endpoint maintenance.
- HTTP: `POST /` with `Action=GetVpnTunnelReplacementStatus`
- CLI: `aws ec2 get-vpn-tunnel-replacement-status`
- boto3: `get_vpn_tunnel_replacement_status` (client `ec2`)
- IAM actions: `ec2:GetVpnTunnelReplacementStatus`

Request (`GetVpnTunnelReplacementStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConnectionId` | string | yes |  | The ID of the Site-to-Site VPN connection. |
| `VpnTunnelOutsideIpAddress` | string | yes |  | The external IP address of the VPN tunnel. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetVpnTunnelReplacementStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnConnectionId` | string |  | The ID of the Site-to-Site VPN connection. |
| `TransitGatewayId` | string |  | The ID of the transit gateway associated with the VPN connection. |
| `CustomerGatewayId` | string |  | The ID of the customer gateway. |
| `VpnGatewayId` | string |  | The ID of the virtual private gateway. |
| `VpnTunnelOutsideIpAddress` | string |  | The external IP address of the VPN tunnel. |
| `MaintenanceDetails` | [MaintenanceDetails](shapes-7.md#maintenancedetails) |  | Get details of pending tunnel endpoint maintenance. |

### `ImportClientVpnClientCertificateRevocationList`

- Uploads a client certificate revocation list to the specified Client VPN endpoint. Uploading a client certificate revocation list overwrites the existing client certificate revocation list.<br>Uploading a client certificate revocation list resets existing client connections.
- HTTP: `POST /` with `Action=ImportClientVpnClientCertificateRevocationList`
- CLI: `aws ec2 import-client-vpn-client-certificate-revocation-list`
- boto3: `import_client_vpn_client_certificate_revocation_list` (client `ec2`)
- IAM actions: `ec2:ImportClientVpnClientCertificateRevocationList`

Request (`ImportClientVpnClientCertificateRevocationListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint to which the client certificate revocation list applies. |
| `CertificateRevocationList` | string | yes |  | The client certificate revocation list file. For more information, see [Generate a Client Certificate Revocation List](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-certificates.html#cvpn-working-certificates-generate) in the Client VPN Administrator Guide. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ImportClientVpnClientCertificateRevocationListResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ImportImage`

- Note:<br>To import your virtual machines (VMs) with a console-based experience, you can use the Import virtual machine images to Amazon Web Services template in the [Migration Hub Orchestrator console](https://console.aws.amazon.com/migrationhub/orchestrator). For more information, see the [Migration Hub Orchestrator User Guide](https://docs.aws.amazon.com/migrationhub-orchestrator/latest/userguide/import-vm-images.html).<br>Import single or multi-volume disk images or EBS snapshots into an Amazon Machine Image (AMI).<br>Important:<br>Amazon Web Services VM Import/Export strongly recommends specifying a value for either the `--license-type` or `--usage-operation` parameter when you create a new VM Import task. This ensures your operating system is licensed appropriately and your billing is optimized.<br>For more information, see [Importing a VM as an image using VM Import/Export](https://docs.aws.amazon.com/vm-import/latest/userguide/vmimport-image-import.html) in the VM Import/Export User Guide.
- HTTP: `POST /` with `Action=ImportImage`
- CLI: `aws ec2 import-image`
- boto3: `import_image` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:ImportImage`

Request (`ImportImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Architecture` | string | no |  | The architecture of the virtual machine.<br>Valid values: `i386` \| `x86_64` |
| `ClientData` | [ClientData](shapes-2.md#clientdata) | no |  | The client-specific data. |
| `ClientToken` | string | no |  | The token to enable idempotency for VM import requests. |
| `Description` | string | no |  | A description string for the import image task. |
| `DiskContainers` | list<[ImageDiskContainer](shapes-13.md#imagediskcontainer)> | no |  | Information about the disk containers. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Encrypted` | boolean | no |  | Specifies whether the destination AMI of the imported image should be encrypted. The default KMS key for EBS is used unless you specify a non-default KMS key using `KmsKeyId`. For more information, see [Amazon EBS Encryption](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EBSEncryption.html) in the Amazon Elastic Compute Cloud User Guide. |
| `Hypervisor` | string | no |  | The target hypervisor platform.<br>Valid values: `xen` |
| `KmsKeyId` | string | no |  | An identifier for the symmetric KMS key to use when creating the encrypted AMI. This parameter is only required if you want to use a non-default KMS key; if this parameter is not specified, the default KMS key for EBS is used. If a `KmsKeyId` is specified, the `Encrypted` flag must also be set.<br>The KMS key identifier may be provided in any of the following formats:<br>- Key ID<br>- Key alias<br>- ARN using key ID. The ID ARN contains the `arn:aws:kms` namespace, followed by the Region of the key, the Amazon Web Services account ID of the key owner, the `key` namespace, and then the key ID. For example, arn:aws:kms:us-east-1:012345678910:key/abcd1234-a123-456a-a12b-a123b4cd56ef.<br>- ARN using key alias. The alias ARN contains the `arn:aws:kms` namespace, followed by the Region of the key, the Amazon Web Services account ID of the key owner, the `alias` namespace, and then the key alias. For example, arn:aws:kms:us-east-1:012345678910:alias/ExampleAlias.<br>Amazon Web Services parses `KmsKeyId` asynchronously, meaning that the action you call may appear to complete even though you provided an invalid identifier. This action will eventually report failure.<br>The specified KMS key must exist in the Region that the AMI is being copied to.<br>Amazon EBS does not support asymmetric KMS keys. |
| `LicenseType` | string | no |  | The license type to be used for the Amazon Machine Image (AMI) after importing.<br>Specify `AWS` to replace the source-system license with an Amazon Web Services license or `BYOL` to retain the source-system license. Leaving this parameter undefined is the same as choosing `AWS` when importing a Windows Server operating system, and the same as choosing `BYOL` when importing a Windows client operating system (such as Windows 10) or a Linux operating system.<br>To use `BYOL`, you must have existing licenses with rights to use these licenses in a third party cloud, such as Amazon Web Services. For more information, see [Prerequisites](https://docs.aws.amazon.com/vm-import/latest/userguide/vmimport-image-import.html#prerequisites-image) in the VM Import/Export User Guide. |
| `Platform` | string | no |  | The operating system of the virtual machine. If you import a VM that is compatible with Unified Extensible Firmware Interface (UEFI) using an EBS snapshot, you must specify a value for the platform.<br>Valid values: `Windows` \| `Linux` |
| `RoleName` | string | no |  | The name of the role to use when not using the default role, 'vmimport'. |
| `LicenseSpecifications` | list<[ImportImageLicenseConfigurationRequest](shapes-4.md#importimagelicenseconfigurationrequest)> | no |  | The ARNs of the license configurations. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the import image task during creation. |
| `UsageOperation` | string | no |  | The usage operation value. For more information, see [Licensing options](https://docs.aws.amazon.com/vm-import/latest/userguide/vmie_prereqs.html#prerequisites) in the VM Import/Export User Guide. |
| `BootMode` | [BootModeValues](shapes-1.md#bootmodevalues) | no |  | The boot mode of the virtual machine.<br>Note:<br>The `uefi-preferred` boot mode isn't supported for importing images. For more information, see [Boot modes](https://docs.aws.amazon.com/vm-import/latest/userguide/prerequisites.html#vmimport-boot-modes) in the VM Import/Export User Guide. |

Response (`ImportImageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Architecture` | string |  | The architecture of the virtual machine. |
| `Description` | string |  | A description of the import task. |
| `Encrypted` | boolean |  | Indicates whether the AMI is encrypted. |
| `Hypervisor` | string |  | The target hypervisor of the import task. |
| `ImageId` | string |  | The ID of the Amazon Machine Image (AMI) created by the import task. |
| `ImportTaskId` | string |  | The task ID of the import image task. |
| `KmsKeyId` | string |  | The identifier for the symmetric KMS key that was used to create the encrypted AMI. |
| `LicenseType` | string |  | The license type of the virtual machine. |
| `Platform` | string |  | The operating system of the virtual machine. |
| `Progress` | string |  | The progress of the task. |
| `SnapshotDetails` | list<[SnapshotDetail](shapes-13.md#snapshotdetail)> |  | Information about the snapshots. |
| `Status` | string |  | A brief status of the task. |
| `StatusMessage` | string |  | A detailed status message of the import task. |
| `LicenseSpecifications` | list<[ImportImageLicenseConfigurationResponse](shapes-4.md#importimagelicenseconfigurationresponse)> |  | The ARNs of the license configurations. |
| `Tags` | list<[Tag](shapes-10.md#tag)> |  | Any tags assigned to the import image task. |
| `UsageOperation` | string |  | The usage operation value. |

### `ImportInstance`

- Note:<br>We recommend that you use the [`ImportImage`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ImportImage.html) API instead. For more information, see [Importing a VM as an image using VM Import/Export](https://docs.aws.amazon.com/vm-import/latest/userguide/vmimport-image-import.html) in the VM Import/Export User Guide.<br>Creates an import instance task using metadata from the specified disk image.<br>This API action supports only single-volume VMs. To import multi-volume VMs, use ImportImage instead.<br>For information about the import manifest referenced by this API action, see [VM Import Manifest](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/manifest.html).<br>This API action is not supported by the Command Line Interface (CLI).
- HTTP: `POST /` with `Action=ImportInstance`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `import_instance` (client `ec2`)
- IAM actions: `ec2:ImportInstance`

Request (`ImportInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Description` | string | no |  | A description for the instance being imported. |
| `LaunchSpecification` | [ImportInstanceLaunchSpecification](shapes-13.md#importinstancelaunchspecification) | no |  | The launch specification. |
| `DiskImages` | list<[DiskImage](shapes-14.md#diskimage)> | no |  | The disk image. |
| `Platform` | [PlatformValues](shapes-8.md#platformvalues) | yes |  | The instance operating system. |

Response (`ImportInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConversionTask` | [ConversionTask](shapes-11.md#conversiontask) |  | Information about the conversion task. |

### `ImportKeyPair`

- Imports the public key from an RSA or ED25519 key pair that you created using a third-party tool. You give Amazon Web Services only the public key. The private key is never transferred between you and Amazon Web Services.<br>For more information about the requirements for importing a key pair, see [Create a key pair and import the public key to Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/create-key-pairs.html#how-to-generate-your-own-key-and-import-it-to-aws) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ImportKeyPair`
- CLI: `aws ec2 import-key-pair`
- boto3: `import_key_pair` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:ImportKeyPair`

Request (`ImportKeyPairRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the imported key pair. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `KeyName` | string | yes |  | A unique name for the key pair. |
| `PublicKeyMaterial` | blob | yes |  | The public key. |

Response (`ImportKeyPairResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyFingerprint` | string |  | - For RSA key pairs, the key fingerprint is the MD5 public key fingerprint as specified in section 4 of RFC 4716.<br>- For ED25519 key pairs, the key fingerprint is the base64-encoded SHA-256 digest, which is the default for OpenSSH, starting with [OpenSSH 6.8](http://www.openssh.com/txt/release-6.8). |
| `KeyName` | string |  | The key pair name that you provided. |
| `KeyPairId` | string |  | The ID of the resulting key pair. |
| `Tags` | list<[Tag](shapes-10.md#tag)> |  | The tags applied to the imported key pair. |

### `ImportSnapshot`

- Imports a disk into an EBS snapshot.<br>For more information, see [Importing a disk as a snapshot using VM Import/Export](https://docs.aws.amazon.com/vm-import/latest/userguide/vmimport-import-snapshot.html) in the VM Import/Export User Guide.
- HTTP: `POST /` with `Action=ImportSnapshot`
- CLI: `aws ec2 import-snapshot`
- boto3: `import_snapshot` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:ImportSnapshot`

Request (`ImportSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientData` | [ClientData](shapes-2.md#clientdata) | no |  | The client-specific data. |
| `ClientToken` | string | no |  | Token to enable idempotency for VM import requests. |
| `Description` | string | no |  | The description string for the import snapshot task. |
| `DiskContainer` | [SnapshotDiskContainer](shapes-13.md#snapshotdiskcontainer) | no |  | Information about the disk container. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Encrypted` | boolean | no |  | Specifies whether the destination snapshot of the imported image should be encrypted. The default KMS key for EBS is used unless you specify a non-default KMS key using `KmsKeyId`. For more information, see [Amazon EBS Encryption](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EBSEncryption.html) in the Amazon Elastic Compute Cloud User Guide. |
| `KmsKeyId` | string | no |  | An identifier for the symmetric KMS key to use when creating the encrypted snapshot. This parameter is only required if you want to use a non-default KMS key; if this parameter is not specified, the default KMS key for EBS is used. If a `KmsKeyId` is specified, the `Encrypted` flag must also be set.<br>The KMS key identifier may be provided in any of the following formats:<br>- Key ID<br>- Key alias<br>- ARN using key ID. The ID ARN contains the `arn:aws:kms` namespace, followed by the Region of the key, the Amazon Web Services account ID of the key owner, the `key` namespace, and then the key ID. For example, arn:aws:kms:us-east-1:012345678910:key/abcd1234-a123-456a-a12b-a123b4cd56ef.<br>- ARN using key alias. The alias ARN contains the `arn:aws:kms` namespace, followed by the Region of the key, the Amazon Web Services account ID of the key owner, the `alias` namespace, and then the key alias. For example, arn:aws:kms:us-east-1:012345678910:alias/ExampleAlias.<br>Amazon Web Services parses `KmsKeyId` asynchronously, meaning that the action you call may appear to complete even though you provided an invalid identifier. This action will eventually report failure.<br>The specified KMS key must exist in the Region that the snapshot is being copied to.<br>Amazon EBS does not support asymmetric KMS keys. |
| `RoleName` | string | no |  | The name of the role to use when not using the default role, 'vmimport'. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the import snapshot task during creation. |

Response (`ImportSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Description` | string |  | A description of the import snapshot task. |
| `ImportTaskId` | string |  | The ID of the import snapshot task. |
| `SnapshotTaskDetail` | [SnapshotTaskDetail](shapes-13.md#snapshottaskdetail) |  | Information about the import snapshot task. |
| `Tags` | list<[Tag](shapes-10.md#tag)> |  | Any tags assigned to the import snapshot task. |

### `ImportVolume`

- Note:<br>This API action supports only single-volume VMs. To import multi-volume VMs, use ImportImage instead. To import a disk to a snapshot, use ImportSnapshot instead.<br>Creates an import volume task using metadata from the specified disk image.<br>For information about the import manifest referenced by this API action, see [VM Import Manifest](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/manifest.html).<br>This API action is not supported by the Command Line Interface (CLI).
- HTTP: `POST /` with `Action=ImportVolume`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `import_volume` (client `ec2`)
- IAM actions: `ec2:ImportVolume`

Request (`ImportVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone for the resulting EBS volume.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified, but not both. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `AvailabilityZone` | string | no |  | The Availability Zone for the resulting EBS volume.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified, but not both. |
| `Image` | [DiskImageDetail](shapes-2.md#diskimagedetail) | yes |  | The disk image. |
| `Description` | string | no |  | A description of the volume. |
| `Volume` | [VolumeDetail](shapes-14.md#volumedetail) | yes |  | The volume size. |

Response (`ImportVolumeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConversionTask` | [ConversionTask](shapes-11.md#conversiontask) |  | Information about the conversion task. |

### `ListImagesInRecycleBin`

- Lists one or more AMIs that are currently in the Recycle Bin. For more information, see [Recycle Bin](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/recycle-bin.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ListImagesInRecycleBin`
- CLI: `aws ec2 list-images-in-recycle-bin`
- boto3: `list_images_in_recycle_bin` (client `ec2`)
- IAM actions: `ec2:ListImagesInRecycleBin`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Images`, pageSize `MaxResults`

Request (`ListImagesInRecycleBinRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageIds` | list<string> | no |  | The IDs of the AMIs to list. Omit this parameter to list all of the AMIs that are in the Recycle Bin. You can specify up to 20 IDs in a single request. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ListImagesInRecycleBinResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Images` | list<[ImageRecycleBinInfo](shapes-4.md#imagerecyclebininfo)> |  | Information about the AMIs. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `ListSnapshotsInRecycleBin`

- Lists one or more snapshots that are currently in the Recycle Bin.
- HTTP: `POST /` with `Action=ListSnapshotsInRecycleBin`
- CLI: `aws ec2 list-snapshots-in-recycle-bin`
- boto3: `list_snapshots_in_recycle_bin` (client `ec2`)
- IAM actions: `ec2:ListSnapshotsInRecycleBin`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Snapshots`, pageSize `MaxResults`

Request (`ListSnapshotsInRecycleBinRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `SnapshotIds` | list<string> | no |  | The IDs of the snapshots to list. Omit this parameter to list all of the snapshots that are in the Recycle Bin. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ListSnapshotsInRecycleBinResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshots` | list<[SnapshotRecycleBinInfo](shapes-10.md#snapshotrecyclebininfo)> |  | Information about the snapshots. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `ListVolumesInRecycleBin`

- Lists one or more volumes that are currently in the Recycle Bin.
- HTTP: `POST /` with `Action=ListVolumesInRecycleBin`
- CLI: `aws ec2 list-volumes-in-recycle-bin`
- boto3: `list_volumes_in_recycle_bin` (client `ec2`)
- IAM actions: `ec2:ListVolumesInRecycleBin`

Request (`ListVolumesInRecycleBinRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeIds` | list<string> | no |  | The IDs of the volumes to list. Omit this parameter to list all of the volumes that are in the Recycle Bin. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination).<br>Valid range: 5 - 500 |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |

Response (`ListVolumesInRecycleBinResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Volumes` | list<[VolumeRecycleBinInfo](shapes-15.md#volumerecyclebininfo)> |  | Information about the volumes. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `LockSnapshot`

- Locks an Amazon EBS snapshot in either governance or compliance mode to protect it against accidental or malicious deletions for a specific duration. A locked snapshot can't be deleted.<br>You can also use this action to modify the lock settings for a snapshot that is already locked. The allowed modifications depend on the lock mode and lock state:<br>- If the snapshot is locked in governance mode, you can modify the lock mode and the lock duration or lock expiration date.<br>- If the snapshot is locked in compliance mode and it is in the cooling-off period, you can modify the lock mode and the lock duration or lock expiration date.<br>- If the snapshot is locked in compliance mode and the cooling-off period has lapsed, you can only increase the lock duration or extend the lock expiration date.
- HTTP: `POST /` with `Action=LockSnapshot`
- CLI: `aws ec2 lock-snapshot`
- boto3: `lock_snapshot` (client `ec2`)
- IAM actions: `ec2:LockSnapshot`

Request (`LockSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | yes |  | The ID of the snapshot to lock. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `LockMode` | [LockMode](shapes-7.md#lockmode) | yes |  | The mode in which to lock the snapshot. Specify one of the following:<br>- `governance` - Locks the snapshot in governance mode. Snapshots locked in governance mode can't be deleted until one of the following conditions are met:<br>- The lock duration expires.<br>- The snapshot is unlocked by a user with the appropriate permissions.<br>Users with the appropriate IAM permissions can unlock the snapshot, increase or decrease the lock duration, and change the lock mode to `compliance` at any time.<br>If you lock a snapshot in `governance` mode, omit CoolOffPeriod.<br>- `compliance` - Locks the snapshot in compliance mode. Snapshots locked in compliance mode can't be unlocked by any user. They can be deleted only after the lock duration expires. Users can't decrease the lock duration or change the lock mode to `governance`. However, users with appropriate IAM permissions can increase the lock duration at any time.<br>If you lock a snapshot in `compliance` mode, you can optionally specify CoolOffPeriod. |
| `CoolOffPeriod` | integer | no | range 1..72 | The cooling-off period during which you can unlock the snapshot or modify the lock settings after locking the snapshot in compliance mode, in hours. After the cooling-off period expires, you can't unlock or delete the snapshot, decrease the lock duration, or change the lock mode. You can increase the lock duration after the cooling-off period expires.<br>The cooling-off period is optional when locking a snapshot in compliance mode. If you are locking the snapshot in governance mode, omit this parameter.<br>To lock the snapshot in compliance mode immediately without a cooling-off period, omit this parameter.<br>If you are extending the lock duration for a snapshot that is locked in compliance mode after the cooling-off period has expired, omit this parameter. If you specify a cooling-period in a such a request, the request fails.<br>Allowed values: Min 1, max 72. |
| `LockDuration` | integer | no | range 1..36500 | The period of time for which to lock the snapshot, in days. The snapshot lock will automatically expire after this period lapses.<br>You must specify either this parameter or ExpirationDate, but not both.<br>Allowed values: Min: 1, max 36500 |
| `ExpirationDate` | timestamp | no |  | The date and time at which the snapshot lock is to automatically expire, in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`).<br>You must specify either this parameter or LockDuration, but not both. |

Response (`LockSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotId` | string |  | The ID of the snapshot |
| `LockState` | [LockState](shapes-7.md#lockstate) |  | The state of the snapshot lock. Valid states include:<br>- `compliance-cooloff` - The snapshot has been locked in compliance mode but it is still within the cooling-off period. The snapshot can't be deleted, but it can be unlocked and the lock settings can be modified by users with appropriate permissions.<br>- `governance` - The snapshot is locked in governance mode. The snapshot can't be deleted, but it can be unlocked and the lock settings can be modified by users with appropriate permissions.<br>- `compliance` - The snapshot is locked in compliance mode and the cooling-off period has expired. The snapshot can't be unlocked or deleted. The lock duration can only be increased by users with appropriate permissions.<br>- `expired` - The snapshot was locked in compliance or governance mode but the lock duration has expired. The snapshot is not locked and can be deleted. |
| `LockDuration` | integer |  | The period of time for which the snapshot is locked, in days. |
| `CoolOffPeriod` | integer |  | The compliance mode cooling-off period, in hours. |
| `CoolOffPeriodExpiresOn` | timestamp |  | The date and time at which the compliance mode cooling-off period expires, in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). |
| `LockCreatedOn` | timestamp |  | The date and time at which the snapshot was locked, in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). |
| `LockExpiresOn` | timestamp |  | The date and time at which the lock will expire, in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). |
| `LockDurationStartTime` | timestamp |  | The date and time at which the lock duration started, in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). |

### `ModifyAccountVpcEncryptionControl`

- Modifies the account-level VPC Encryption Control configuration. This sets the encryption control mode and resource exclusions that apply to the VPCs in your account. VPC Encryption Control enables you to enforce encryption for all data in transit within and between VPCs to meet compliance requirements.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=ModifyAccountVpcEncryptionControl`
- CLI: `aws ec2 modify-account-vpc-encryption-control`
- boto3: `modify_account_vpc_encryption_control` (client `ec2`)
- IAM actions: `ec2:ModifyAccountVpcEncryptionControl`

Request (`ModifyAccountVpcEncryptionControlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Mode` | [AccountVpcEncryptionControlMode](shapes-1.md#accountvpcencryptioncontrolmode) | no |  | The encryption mode for the account encryption control configuration. |
| `InternetGateway` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude internet gateway resource from account-level encryption enforcement. |
| `EgressOnlyInternetGateway` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude egress-only internet gateway resource from account-level encryption enforcement. |
| `NatGateway` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude NAT gateway resource from account-level encryption enforcement. |
| `VirtualPrivateGateway` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude virtual private gateway resource from account-level encryption enforcement. |
| `VpcPeering` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude VPC peering connection resource from account-level encryption enforcement. |
| `Lambda` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude Lambda service from account-level encryption enforcement. |
| `VpcLattice` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude VPC Lattice service from account-level encryption enforcement. |
| `ElasticFileSystem` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude Elastic File System service from account-level encryption enforcement. |
| `GlobalAccelerator` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude Amazon Web Services Global Accelerator from account-level encryption enforcement. |
| `ApiGatewayV2` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude Amazon API Gateway V2 from account-level encryption enforcement. |

Response (`ModifyAccountVpcEncryptionControlResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountVpcEncryptionControl` | [AccountVpcEncryptionControl](shapes-15.md#accountvpcencryptioncontrol) |  | Information about the account-level VPC Encryption Control configuration. |

### `ModifyAddressAttribute`

- Modifies an attribute of the specified Elastic IP address. For requirements, see [Using reverse DNS for email applications](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html#Using_Elastic_Addressing_Reverse_DNS).
- HTTP: `POST /` with `Action=ModifyAddressAttribute`
- CLI: `aws ec2 modify-address-attribute`
- boto3: `modify_address_attribute` (client `ec2`)
- IAM actions: `ec2:ModifyAddressAttribute`

Request (`ModifyAddressAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationId` | string | yes |  | [EC2-VPC] The allocation ID. |
| `DomainName` | string | no |  | The domain name to modify for the IP address. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyAddressAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Address` | [AddressAttribute](shapes-8.md#addressattribute) |  | Information about the Elastic IP address. |

### `ModifyApplicationStatusCheck`

- Modifies an existing application status check. You can update the protocol, port, path, thresholds, and other configuration settings. The following rules apply:<br>- The application status check must exist and belong to your account.<br>- Changes take effect on the next health check interval.
- HTTP: `POST /` with `Action=ModifyApplicationStatusCheck`
- CLI: `aws ec2 modify-application-status-check`
- boto3: `modify_application_status_check` (client `ec2`)
- IAM actions: `ec2:ModifyApplicationStatusCheck`

Request (`ModifyApplicationStatusCheckRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationStatusCheckId` | string | yes |  | The ID of the application status check to modify. |
| `Aggregation` | [AggregationStatusEnum](shapes-1.md#aggregationstatusenum) | no |  | The aggregation setting for the application status check. When set to `included`, the result of this check contributes to the instance-level application status reported by `DescribeApplicationStatus`. When set to `excluded`, the check runs independently and does not affect the instance-level status. Valid values: `included` \| `excluded`. |
| `HealthCheckPaths` | list<[HealthCheckPathRequestObject](shapes-3.md#healthcheckpathrequestobject)> | no |  | The health check paths to use for the application status check. |
| `Protocol` | [NetworkProtocolEnum](shapes-8.md#networkprotocolenum) | no |  | The protocol to use for the health check. Valid values: `http` \| `https`. |
| `Port` | integer | no | range 1..65535 | The port to use for the health check. Valid values: 1 to 65535. |
| `Path` | string | no |  | The URL path to use for the health check HTTP request (for example, `/health` or `/status`). |
| `DeviceIndex` | integer | no |  | The index of the network device to use for the health check. The value must be greater than or equal to 0. |
| `IpVersion` | [IpVersionEnum](shapes-6.md#ipversionenum) | no |  | The IP version to use for the health check. Valid values: `ipv4` and `ipv6`. |
| `IpScope` | [IpScopeEnum](shapes-6.md#ipscopeenum) | no |  | The IP scope to use for the health check. Valid value: `private`. |
| `Interval` | integer | no |  | The interval, in seconds, between health checks. Valid value: 60. |
| `Timeout` | integer | no |  | The amount of time, in seconds, to wait for a health check response before considering it failed. Valid values: 1 to 30. The value must be less than `Interval`. |
| `FailureThreshold` | integer | no |  | The number of consecutive failed health checks before the application status is considered impaired. The value must be greater than 0. |
| `SuccessThreshold` | integer | no |  | The number of consecutive successful health checks before the application status is considered healthy. The value must be greater than 0. |
| `StatusCodeMatcher` | string | no |  | The HTTP status codes that indicate a successful health check response. Specify a comma-separated list of individual status codes or ranges, for example, `200,202,300-399`. For a range, the first value must be less than the second value. Maximum length: 64 characters. |
| `InitializationGracePeriodSeconds` | integer | no | range -1..600 | The number of seconds to wait before starting health checks after an instance is launched. Valid values: 1 to 600. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token, the service ignores the request but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyApplicationStatusCheckResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationStatusCheck` | [ApplicationStatusCheckResponseObject](shapes-11.md#applicationstatuscheckresponseobject) |  | Information about the modified application status check. |

Example from the model (`smithy.api#examples` of `ModifyApplicationStatusCheck`, lines 111042-111063 of the model file, verbatim): To modify an application status check

```json
          {
            "title": "To modify an application status check",
            "documentation": "This example modifies the port and path of an existing application status check.",
            "input": {
              "ApplicationStatusCheckId": "asc-0123456789abcdef0",
              "Port": 8080,
              "Path": "/healthv2"
            },
            "output": {
              "ApplicationStatusCheck": {
                "ApplicationStatusCheckId": "asc-0123456789abcdef0",
                "Protocol": "http",
                "Port": 8080,
                "Path": "/healthv2",
                "Aggregation": "included",
                "Interval": 60,
                "Timeout": 6,
                "FailureThreshold": 2,
                "SuccessThreshold": 2
              }
            }
          }
```

### `ModifyAvailabilityZoneGroup`

- Changes the opt-in status of the specified zone group for your account.
- HTTP: `POST /` with `Action=ModifyAvailabilityZoneGroup`
- CLI: `aws ec2 modify-availability-zone-group`
- boto3: `modify_availability_zone_group` (client `ec2`)
- IAM actions: `ec2:ModifyAvailabilityZoneGroup`

Request (`ModifyAvailabilityZoneGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes |  | The name of the Availability Zone group, Local Zone group, or Wavelength Zone group. |
| `OptInStatus` | [ModifyAvailabilityZoneOptInStatus](shapes-7.md#modifyavailabilityzoneoptinstatus) | yes |  | Indicates whether to opt in to the zone group. The only valid value is `opted-in`. You must contact Amazon Web Services Support to opt out of a Local Zone or Wavelength Zone group. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyAvailabilityZoneGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Is `true` if the request succeeds, and an error otherwise. |

### `ModifyCapacityReservation`

- Modifies a Capacity Reservation's capacity, instance eligibility, and the conditions under which it is to be released. You can't modify a Capacity Reservation's instance type, EBS optimization, platform, instance store settings, Availability Zone, or tenancy. If you need to modify any of these attributes, we recommend that you cancel the Capacity Reservation, and then create a new one with the required attributes. For more information, see [Modify an active Capacity Reservation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-modify.html).<br>The allowed modifications depend on the state of the Capacity Reservation:<br>- `assessing` or `scheduled` state - You can modify the tags only.<br>- `pending` state - You can't modify the Capacity Reservation in any way.<br>- `active` state but still within the commitment duration - You can't decrease the instance count or set an end date that is within the commitment duration. All other modifications are allowed.<br>- `active` state with no commitment duration or elapsed commitment duration - All modifications are allowed.<br>- `expired`, `cancelled`, `unsupported`, or `failed` state - You can't modify the Capacity Reservation in any way.<br>For a future-dated Capacity Reservation that has not yet been delivered, pushing out the start date requires a quote generated by `CreateCapacityReservationDateChangeQuote`. For more information, see [Modify an active Capacity Reservation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-modify.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyCapacityReservation`
- CLI: `aws ec2 modify-capacity-reservation`
- boto3: `modify_capacity_reservation` (client `ec2`)
- IAM actions: `ec2:ModifyCapacityReservation`

Request (`ModifyCapacityReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | yes |  | The ID of the Capacity Reservation. |
| `InstanceCount` | integer | no |  | The number of instances for which to reserve capacity. The number of instances can't be increased or decreased by more than `1000` in a single request. |
| `EndDate` | timestamp | no |  | The date and time at which the Capacity Reservation expires. When a Capacity Reservation expires, the reserved capacity is released and you can no longer launch instances into it. The Capacity Reservation's state changes to `expired` when it reaches its end date and time.<br>The Capacity Reservation is cancelled within an hour from the specified time. For example, if you specify 5/31/2019, 13:30:55, the Capacity Reservation is guaranteed to end between 13:30:55 and 14:30:55 on 5/31/2019.<br>You must provide an `EndDate` value if `EndDateType` is `limited`. Omit `EndDate` if `EndDateType` is `unlimited`. |
| `EndDateType` | [EndDateType](shapes-3.md#enddatetype) | no |  | Indicates the way in which the Capacity Reservation ends. A Capacity Reservation can have one of the following end types:<br>- `unlimited` - The Capacity Reservation remains active until you explicitly cancel it. Do not provide an `EndDate` value if `EndDateType` is `unlimited`.<br>- `limited` - The Capacity Reservation expires automatically at a specified date and time. You must provide an `EndDate` value if `EndDateType` is `limited`. |
| `Accept` | boolean | no |  | Reserved. Capacity Reservations you have created are accepted by default. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `AdditionalInfo` | string | no |  | Reserved for future use. |
| `InstanceMatchCriteria` | [InstanceMatchCriteria](shapes-4.md#instancematchcriteria) | no |  | The matching criteria (instance eligibility) that you want to use in the modified Capacity Reservation. If you change the instance eligibility of an existing Capacity Reservation from `targeted` to `open`, any running instances that match the attributes of the Capacity Reservation, have the `CapacityReservationPreference` set to `open`, and are not yet running in the Capacity Reservation, will automatically use the modified Capacity Reservation.<br>To modify the instance eligibility, the Capacity Reservation must be completely idle (zero usage). |
| `AcceptModificationTerms` | boolean | no |  | Indicates that you accept the modification terms of the quote identified by `QuoteId`. To apply a quoted modification, set this parameter to `true`. |
| `StartDate` | timestamp | no |  | The new start date for the Capacity Reservation, in the ISO8601 format in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). Applies to future-dated Capacity Reservations only. Requires a quote from `CreateCapacityReservationDateChangeQuote`; pass the quote ID in `QuoteId` with `AcceptModificationTerms` set to `true`. |
| `QuoteId` | string | no |  | The ID of the quote that describes the modification you want to apply. Generate a quote by using `CreateCapacityReservationDateChangeQuote`. The quote must be in the `active` state, and each quote can be used only once. |

Response (`ModifyCapacityReservationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |
| `AdjustmentStatus` | [CapacityReservationAdjustmentStatus](shapes-1.md#capacityreservationadjustmentstatus) |  | The status of the requested modification. For a description of each possible value, see the `adjustmentStatus` field of the `CapacityReservation` data type. |
| `AdjustmentDetails` | [CapacityReservationAdjustmentDetails](shapes-1.md#capacityreservationadjustmentdetails) |  | The configuration that the Capacity Reservation will have after the adjustment is applied. |

### `ModifyCapacityReservationFleet`

- Modifies a Capacity Reservation Fleet.<br>When you modify the total target capacity of a Capacity Reservation Fleet, the Fleet automatically creates new Capacity Reservations, or modifies or cancels existing Capacity Reservations in the Fleet to meet the new total target capacity. When you modify the end date for the Fleet, the end dates for all of the individual Capacity Reservations in the Fleet are updated accordingly.
- HTTP: `POST /` with `Action=ModifyCapacityReservationFleet`
- CLI: `aws ec2 modify-capacity-reservation-fleet`
- boto3: `modify_capacity_reservation_fleet` (client `ec2`)
- IAM actions: `ec2:ModifyCapacityReservationFleet`

Request (`ModifyCapacityReservationFleetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationFleetId` | string | yes |  | The ID of the Capacity Reservation Fleet to modify. |
| `TotalTargetCapacity` | integer | no |  | The total number of capacity units to be reserved by the Capacity Reservation Fleet. This value, together with the instance type weights that you assign to each instance type used by the Fleet determine the number of instances for which the Fleet reserves capacity. Both values are based on units that make sense for your workload. For more information, see [Total target capacity](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/crfleet-concepts.html#target-capacity) in the Amazon EC2 User Guide. |
| `EndDate` | timestamp | no |  | The date and time at which the Capacity Reservation Fleet expires. When the Capacity Reservation Fleet expires, its state changes to `expired` and all of the Capacity Reservations in the Fleet expire.<br>The Capacity Reservation Fleet expires within an hour after the specified time. For example, if you specify `5/31/2019`, `13:30:55`, the Capacity Reservation Fleet is guaranteed to expire between `13:30:55` and `14:30:55` on `5/31/2019`.<br>You can't specify EndDate and RemoveEndDate in the same request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `RemoveEndDate` | boolean | no |  | Indicates whether to remove the end date from the Capacity Reservation Fleet. If you remove the end date, the Capacity Reservation Fleet does not expire and it remains active until you explicitly cancel it using the CancelCapacityReservationFleet action.<br>You can't specify RemoveEndDate and EndDate in the same request. |

Response (`ModifyCapacityReservationFleetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ModifyClientVpnEndpoint`

- Modifies the specified Client VPN endpoint. Modifying the DNS server resets existing client connections.
- HTTP: `POST /` with `Action=ModifyClientVpnEndpoint`
- CLI: `aws ec2 modify-client-vpn-endpoint`
- boto3: `modify_client_vpn_endpoint` (client `ec2`)
- IAM actions: `ec2:ModifyClientVpnEndpoint`

Request (`ModifyClientVpnEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint to modify. |
| `ServerCertificateArn` | string | no |  | The ARN of the server certificate to be used. The server certificate must be provisioned in Certificate Manager (ACM). |
| `ConnectionLogOptions` | [ConnectionLogOptions](shapes-2.md#connectionlogoptions) | no |  | Information about the client connection logging options.<br>If you enable client connection logging, data about client connections is sent to a Cloudwatch Logs log stream. The following information is logged:<br>- Client connection requests<br>- Client connection results (successful and unsuccessful)<br>- Reasons for unsuccessful client connection requests<br>- Client connection termination time |
| `DnsServers` | [DnsServersOptionsModifyStructure](shapes-2.md#dnsserversoptionsmodifystructure) | no |  | Information about the DNS servers to be used by Client VPN connections. A Client VPN endpoint can have up to two DNS servers. |
| `VpnPort` | integer | no |  | The port number to assign to the Client VPN endpoint for TCP and UDP traffic.<br>Valid Values: `443` \| `1194`<br>Default Value: `443` |
| `Description` | string | no |  | A brief description of the Client VPN endpoint. |
| `SplitTunnel` | boolean | no |  | Indicates whether the VPN is split-tunnel.<br>For information about split-tunnel VPN endpoints, see [Split-tunnel Client VPN endpoint](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/split-tunnel-vpn.html) in the Client VPN Administrator Guide. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SecurityGroupIds` | list<string> | no |  | The IDs of one or more security groups to apply to the target network. |
| `VpcId` | string | no |  | The ID of the VPC to associate with the Client VPN endpoint. |
| `SelfServicePortal` | [SelfServicePortal](shapes-10.md#selfserviceportal) | no |  | Specify whether to enable the self-service portal for the Client VPN endpoint. |
| `ClientConnectOptions` | [ClientConnectOptions](shapes-2.md#clientconnectoptions) | no |  | The options for managing connection authorization for new client connections. |
| `SessionTimeoutHours` | integer | no |  | The maximum VPN session duration time in hours.<br>Valid values: `8 \| 10 \| 12 \| 24`<br>Default value: `24` |
| `ClientLoginBannerOptions` | [ClientLoginBannerOptions](shapes-2.md#clientloginbanneroptions) | no |  | Options for enabling a customizable text banner that will be displayed on Amazon Web Services provided clients when a VPN session is established. |
| `ClientRouteEnforcementOptions` | [ClientRouteEnforcementOptions](shapes-2.md#clientrouteenforcementoptions) | no |  | Client route enforcement is a feature of the Client VPN service that helps enforce administrator defined routes on devices connected through the VPN. T his feature helps improve your security posture by ensuring that network traffic originating from a connected client is not inadvertently sent outside the VPN tunnel.<br>Client route enforcement works by monitoring the route table of a connected device for routing policy changes to the VPN connection. If the feature detects any VPN routing policy modifications, it will automatically force an update to the route table, reverting it back to the expected route configurations. |
| `DisconnectOnSessionTimeout` | boolean | no |  | Indicates whether the client VPN session is disconnected after the maximum timeout specified in `sessionTimeoutHours` is reached. If `true`, users are prompted to reconnect client VPN. If `false`, client VPN attempts to reconnect automatically. The default value is `true`. |
| `TransitGatewayConfiguration` | [TransitGatewayConfigurationInputStructure](shapes-12.md#transitgatewayconfigurationinputstructure) | no |  | The Transit Gateway configuration for the Client VPN endpoint. This option is currently not supported. |
| `DevicePostureOptions` | [DevicePostureOptions](shapes-2.md#devicepostureoptions) | no |  | The device posture options for the Client VPN endpoint. Specifying this parameter replaces the entire device posture configuration for the endpoint. To disable device posture and remove all device trust providers, specify `false` for `Enabled`. |

Response (`ModifyClientVpnEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ModifyClientVpnEndpointAuthorizationPolicy`

- Creates or updates the authorization policy for a Client VPN endpoint. A Client VPN endpoint can have one authorization policy. If a policy already exists for the endpoint, the values that you specify replace the corresponding values in the existing policy, and values that you do not specify remain unchanged.
- HTTP: `POST /` with `Action=ModifyClientVpnEndpointAuthorizationPolicy`
- CLI: `aws ec2 modify-client-vpn-endpoint-authorization-policy`
- boto3: `modify_client_vpn_endpoint_authorization_policy` (client `ec2`)
- IAM actions: `ec2:ModifyClientVpnEndpointAuthorizationPolicy`

Request (`ModifyClientVpnEndpointAuthorizationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint. |
| `PolicyDocument` | string | no |  | The authorization policy document, written in the Cedar policy language. This parameter is required when you create the authorization policy for a Client VPN endpoint that does not already have one. |
| `Description` | string | no |  | A brief description of the authorization policy. |
| `ShadowMode` | [ClientVpnAuthorizationPolicyShadowMode](shapes-2.md#clientvpnauthorizationpolicyshadowmode) | no |  | Specifies whether the authorization policy is evaluated in shadow mode. Possible values include:<br>- `enabled` - The authorization policy is evaluated and the results are logged, but access is not enforced.<br>- `disabled` - The authorization policy is enforced.<br>The default value is `disabled`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyClientVpnEndpointAuthorizationPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ClientVpnAuthorizationPolicyStatus](shapes-2.md#clientvpnauthorizationpolicystatus) |  | The current state of the authorization policy. |

### `ModifyDefaultCreditSpecification`

- Modifies the default credit option for CPU usage of burstable performance instances. The default credit option is set at the account level per Amazon Web Services Region, and is specified per instance family. All new burstable performance instances in the account launch using the default credit option.<br>`ModifyDefaultCreditSpecification` is an asynchronous operation, which works at an Amazon Web Services Region level and modifies the credit option for each Availability Zone. All zones in a Region are updated within five minutes. But if instances are launched during this operation, they might not get the new credit option until the zone is updated. To verify whether the update has occurred, you can call `GetDefaultCreditSpecification` and check `DefaultCreditSpecification` for updates.<br>For more information, see [Burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyDefaultCreditSpecification`
- CLI: `aws ec2 modify-default-credit-specification`
- boto3: `modify_default_credit_specification` (client `ec2`)
- IAM actions: `ec2:ModifyDefaultCreditSpecification`

Request (`ModifyDefaultCreditSpecificationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceFamily` | [UnlimitedSupportedInstanceFamily](shapes-13.md#unlimitedsupportedinstancefamily) | yes |  | The instance family. |
| `CpuCredits` | string | yes |  | The credit option for CPU usage of the instance family.<br>Valid Values: `standard` \| `unlimited` |

Response (`ModifyDefaultCreditSpecificationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceFamilyCreditSpecification` | [InstanceFamilyCreditSpecification](shapes-13.md#instancefamilycreditspecification) |  | The default credit option for CPU usage of the instance family. |

### `ModifyEbsDefaultKmsKeyId`

- Changes the default KMS key for EBS encryption by default for your account in this Region.<br>Amazon Web Services creates a unique Amazon Web Services managed KMS key in each Region for use with encryption by default. If you change the default KMS key to a symmetric customer managed KMS key, it is used instead of the Amazon Web Services managed KMS key. Amazon EBS does not support asymmetric KMS keys.<br>If you delete or disable the customer managed KMS key that you specified for use with encryption by default, your instances will fail to launch.<br>For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=ModifyEbsDefaultKmsKeyId`
- CLI: `aws ec2 modify-ebs-default-kms-key-id`
- boto3: `modify_ebs_default_kms_key_id` (client `ec2`)
- IAM actions: `ec2:ModifyEbsDefaultKmsKeyId`

Request (`ModifyEbsDefaultKmsKeyIdRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | yes |  | The identifier of the KMS key to use for Amazon EBS encryption. If this parameter is not specified, your KMS key for Amazon EBS is used. If `KmsKeyId` is specified, the encrypted state must be `true`.<br>You can specify the KMS key using any of the following:<br>- Key ID. For example, 1234abcd-12ab-34cd-56ef-1234567890ab.<br>- Key alias. For example, alias/ExampleAlias.<br>- Key ARN. For example, arn:aws:kms:us-east-1:012345678910:key/1234abcd-12ab-34cd-56ef-1234567890ab.<br>- Alias ARN. For example, arn:aws:kms:us-east-1:012345678910:alias/ExampleAlias.<br>Amazon Web Services authenticates the KMS key asynchronously. Therefore, if you specify an ID, alias, or ARN that is not valid, the action can appear to complete, but eventually fails.<br>Amazon EBS does not support asymmetric KMS keys. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyEbsDefaultKmsKeyIdResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KmsKeyId` | string |  | The Amazon Resource Name (ARN) of the default KMS key for encryption by default. |

### `ModifyFleet`

- Modifies the specified EC2 Fleet.<br>You can only modify an EC2 Fleet request of type `maintain`.<br>While the EC2 Fleet is being modified, it is in the `modifying` state.<br>To scale up your EC2 Fleet, increase its target capacity. The EC2 Fleet launches the additional Spot Instances according to the allocation strategy for the EC2 Fleet request. If the allocation strategy is `lowest-price`, the EC2 Fleet launches instances using the Spot Instance pool with the lowest price. If the allocation strategy is `diversified`, the EC2 Fleet distributes the instances across the Spot Instance pools. If the allocation strategy is `capacity-optimized`, EC2 Fleet launches instances from Spot Instance pools with optimal capacity for the number of instances that are launching.<br>To scale down your EC2 Fleet, decrease its target capacity. First, the EC2 Fleet cancels any open requests that exceed the new target capacity. You can request that the EC2 Fleet terminate Spot Instances until the size of the fleet no longer exceeds the new target capacity. If the allocation strategy is `lowest-price`, the EC2 Fleet terminates the instances with the highest price per unit. If the allocation strategy is `capacity-optimized`, the EC2 Fleet terminates the instances in the Spot Instance pools that have the least available Spot Instance capacity. If the allocation strategy is `diversified`, the EC2 Fleet terminates instances across the Spot Instance pools. Alternatively, you can request that the EC2 Fleet keep the fleet at its current size, but not replace any Spot Instances that are interrupted or that you terminate manually.<br>If you are finished with your EC2 Fleet for now, but will use it again later, you can set the target capacity to 0.
- HTTP: `POST /` with `Action=ModifyFleet`
- CLI: `aws ec2 modify-fleet`
- boto3: `modify_fleet` (client `ec2`)
- IAM actions: `ec2:ModifyFleet`

Request (`ModifyFleetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ExcessCapacityTerminationPolicy` | [FleetExcessCapacityTerminationPolicy](shapes-3.md#fleetexcesscapacityterminationpolicy) | no |  | Indicates whether running instances should be terminated if the total target capacity of the EC2 Fleet is decreased below the current size of the EC2 Fleet.<br>Supported only for fleets of type `maintain`. |
| `LaunchTemplateConfigs` | list<[FleetLaunchTemplateConfigRequest](shapes-14.md#fleetlaunchtemplateconfigrequest)> | no | length 0..50 | The launch template and overrides. |
| `FleetId` | string | yes |  | The ID of the EC2 Fleet. |
| `TargetCapacitySpecification` | [TargetCapacitySpecificationRequest](shapes-12.md#targetcapacityspecificationrequest) | no |  | The size of the EC2 Fleet. |
| `Context` | string | no |  | Reserved. |

Response (`ModifyFleetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | If the request succeeds, the response returns `true`. If the request fails, no response is returned, and instead an error message is returned. |

### `ModifyFpgaImageAttribute`

- Modifies the specified attribute of the specified Amazon FPGA Image (AFI).
- HTTP: `POST /` with `Action=ModifyFpgaImageAttribute`
- CLI: `aws ec2 modify-fpga-image-attribute`
- boto3: `modify_fpga_image_attribute` (client `ec2`)
- IAM actions: `ec2:ModifyFpgaImageAttribute`

Request (`ModifyFpgaImageAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `FpgaImageId` | string | yes |  | The ID of the AFI. |
| `Attribute` | [FpgaImageAttributeName](shapes-3.md#fpgaimageattributename) | no |  | The name of the attribute. |
| `OperationType` | [OperationType](shapes-8.md#operationtype) | no |  | The operation type. |
| `UserIds` | list<string> | no |  | The Amazon Web Services account IDs. This parameter is valid only when modifying the `loadPermission` attribute. |
| `UserGroups` | list<string> | no |  | The user groups. This parameter is valid only when modifying the `loadPermission` attribute. |
| `ProductCodes` | list<string> | no |  | The product codes. After you add a product code to an AFI, it can't be removed. This parameter is valid only when modifying the `productCodes` attribute. |
| `LoadPermission` | [LoadPermissionModifications](shapes-8.md#loadpermissionmodifications) | no |  | The load permission for the AFI. |
| `Description` | string | no |  | A description for the AFI. |
| `Name` | string | no |  | A name for the AFI. |

Response (`ModifyFpgaImageAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FpgaImageAttribute` | [FpgaImageAttribute](shapes-8.md#fpgaimageattribute) |  | Information about the attribute. |

### `ModifyHosts`

- Modify the auto-placement setting of a Dedicated Host. When auto-placement is enabled, any instances that you launch with a tenancy of `host` but without a specific host ID are placed onto any available Dedicated Host in your account that has auto-placement enabled. When auto-placement is disabled, you need to provide a host ID to have the instance launch onto a specific host. If no host ID is provided, the instance is launched onto a suitable host with auto-placement enabled.<br>You can also use this API action to modify a Dedicated Host to support either multiple instance types in an instance family, or to support a specific instance type only.
- HTTP: `POST /` with `Action=ModifyHosts`
- CLI: `aws ec2 modify-hosts`
- boto3: `modify_hosts` (client `ec2`)
- IAM actions: `ec2:ModifyHosts`

Request (`ModifyHostsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostRecovery` | [HostRecovery](shapes-4.md#hostrecovery) | no |  | Indicates whether to enable or disable host recovery for the Dedicated Host. For more information, see [Host recovery](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-recovery.html) in the Amazon EC2 User Guide. |
| `InstanceType` | string | no |  | Specifies the instance type to be supported by the Dedicated Host. Specify this parameter to modify a Dedicated Host to support only a specific instance type.<br>If you want to modify a Dedicated Host to support multiple instance types in its current instance family, omit this parameter and specify InstanceFamily instead. You cannot specify InstanceType and InstanceFamily in the same request. |
| `InstanceFamily` | string | no |  | Specifies the instance family to be supported by the Dedicated Host. Specify this parameter to modify a Dedicated Host to support multiple instance types within its current instance family.<br>If you want to modify a Dedicated Host to support a specific instance type only, omit this parameter and specify InstanceType instead. You cannot specify InstanceFamily and InstanceType in the same request. |
| `HostMaintenance` | [HostMaintenance](shapes-4.md#hostmaintenance) | no |  | Indicates whether to enable or disable host maintenance for the Dedicated Host. For more information, see [Host maintenance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-maintenance.html) in the Amazon EC2 User Guide. |
| `HostIds` | list<string> | yes |  | The IDs of the Dedicated Hosts to modify. |
| `AutoPlacement` | [AutoPlacement](shapes-1.md#autoplacement) | no |  | Specify whether to enable or disable auto-placement. |

Response (`ModifyHostsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<string> |  | The IDs of the Dedicated Hosts that were successfully modified. |
| `Unsuccessful` | list<[UnsuccessfulItem](shapes-13.md#unsuccessfulitem)> |  | The IDs of the Dedicated Hosts that could not be modified. Check whether the setting you requested can be used. |

### `ModifyIdFormat`

- Modifies the ID format for the specified resource on a per-Region basis. You can specify that resources should receive longer IDs (17-character IDs) when they are created.<br>This request can only be used to modify longer ID settings for resource types that are within the opt-in period. Resources currently in their opt-in period include: `bundle` | `conversion-task` | `customer-gateway` | `dhcp-options` | `elastic-ip-allocation` | `elastic-ip-association` | `export-task` | `flow-log` | `image` | `import-task` | `internet-gateway` | `network-acl` | `network-acl-association` | `network-interface` | `network-interface-attachment` | `prefix-list` | `route-table` | `route-table-association` | `security-group` | `subnet` | `subnet-cidr-block-association` | `vpc` | `vpc-cidr-block-association` | `vpc-endpoint` | `vpc-peering-connection` | `vpn-connection` | `vpn-gateway`.<br>This setting applies to the IAM user who makes the request; it does not apply to the entire Amazon Web Services account. By default, an IAM user defaults to the same settings as the root user. If you're using this action as the root user, then these settings apply to the entire account, unless an IAM user explicitly overrides these settings for themselves. For more information, see [Resource IDs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/resource-ids.html) in the Amazon Elastic Compute Cloud User Guide.<br>Resources created with longer IDs are visible to all IAM roles and users, regardless of these settings and provided that they have permission to use the relevant `Describe` command for the resource type.
- HTTP: `POST /` with `Action=ModifyIdFormat`
- CLI: `aws ec2 modify-id-format`
- boto3: `modify_id_format` (client `ec2`)
- IAM actions: `ec2:ModifyIdFormat`

Request (`ModifyIdFormatRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resource` | string | yes |  | The type of resource: `bundle` \| `conversion-task` \| `customer-gateway` \| `dhcp-options` \| `elastic-ip-allocation` \| `elastic-ip-association` \| `export-task` \| `flow-log` \| `image` \| `import-task` \| `internet-gateway` \| `network-acl` \| `network-acl-association` \| `network-interface` \| `network-interface-attachment` \| `prefix-list` \| `route-table` \| `route-table-association` \| `security-group` \| `subnet` \| `subnet-cidr-block-association` \| `vpc` \| `vpc-cidr-block-association` \| `vpc-endpoint` \| `vpc-peering-connection` \| `vpn-connection` \| `vpn-gateway`.<br>Alternatively, use the `all-current` option to include all resource types that are currently within their opt-in period for longer IDs. |
| `UseLongIds` | boolean | yes |  | Indicate whether the resource should use longer IDs (17-character IDs). |

Response: none

### `ModifyIdentityIdFormat`

- Modifies the ID format of a resource for a specified IAM user, IAM role, or the root user for an account; or all IAM users, IAM roles, and the root user for an account. You can specify that resources should receive longer IDs (17-character IDs) when they are created.<br>This request can only be used to modify longer ID settings for resource types that are within the opt-in period. Resources currently in their opt-in period include: `bundle` | `conversion-task` | `customer-gateway` | `dhcp-options` | `elastic-ip-allocation` | `elastic-ip-association` | `export-task` | `flow-log` | `image` | `import-task` | `internet-gateway` | `network-acl` | `network-acl-association` | `network-interface` | `network-interface-attachment` | `prefix-list` | `route-table` | `route-table-association` | `security-group` | `subnet` | `subnet-cidr-block-association` | `vpc` | `vpc-cidr-block-association` | `vpc-endpoint` | `vpc-peering-connection` | `vpn-connection` | `vpn-gateway`.<br>For more information, see [Resource IDs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/resource-ids.html) in the Amazon Elastic Compute Cloud User Guide.<br>This setting applies to the principal specified in the request; it does not apply to the principal that makes the request.<br>Resources created with longer IDs are visible to all IAM roles and users, regardless of these settings and provided that they have permission to use the relevant `Describe` command for the resource type.
- HTTP: `POST /` with `Action=ModifyIdentityIdFormat`
- CLI: `aws ec2 modify-identity-id-format`
- boto3: `modify_identity_id_format` (client `ec2`)
- IAM actions: `ec2:ModifyIdentityIdFormat`

Request (`ModifyIdentityIdFormatRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resource` | string | yes |  | The type of resource: `bundle` \| `conversion-task` \| `customer-gateway` \| `dhcp-options` \| `elastic-ip-allocation` \| `elastic-ip-association` \| `export-task` \| `flow-log` \| `image` \| `import-task` \| `internet-gateway` \| `network-acl` \| `network-acl-association` \| `network-interface` \| `network-interface-attachment` \| `prefix-list` \| `route-table` \| `route-table-association` \| `security-group` \| `subnet` \| `subnet-cidr-block-association` \| `vpc` \| `vpc-cidr-block-association` \| `vpc-endpoint` \| `vpc-peering-connection` \| `vpn-connection` \| `vpn-gateway`.<br>Alternatively, use the `all-current` option to include all resource types that are currently within their opt-in period for longer IDs. |
| `UseLongIds` | boolean | yes |  | Indicates whether the resource should use longer IDs (17-character IDs) |
| `PrincipalArn` | string | yes |  | The ARN of the principal, which can be an IAM user, IAM role, or the root user. Specify `all` to modify the ID format for all IAM users, IAM roles, and the root user of the account. |

Response: none

### `ModifyImageAttribute`

- Modifies the specified attribute of the specified AMI. You can specify only one attribute at a time.<br>To specify the attribute, you can use the `Attribute` parameter, or one of the following parameters: `Description`, `ImdsSupport`, or `LaunchPermission`.<br>Images with an Amazon Web Services Marketplace product code cannot be made public.<br>To enable the SriovNetSupport enhanced networking attribute of an image, enable SriovNetSupport on an instance and create an AMI from the instance.
- HTTP: `POST /` with `Action=ModifyImageAttribute`
- CLI: `aws ec2 modify-image-attribute`
- boto3: `modify_image_attribute` (client `ec2`)
- IAM actions: `ec2:ModifyImageAttribute`

Request (`ModifyImageAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | string | no |  | The name of the attribute to modify.<br>Valid values: `description` \| `imdsSupport` \| `launchPermission` |
| `Description` | [AttributeValue](shapes-1.md#attributevalue) | no |  | A new description for the AMI. |
| `ImageId` | string | yes |  | The ID of the AMI. |
| `LaunchPermission` | [LaunchPermissionModifications](shapes-8.md#launchpermissionmodifications) | no |  | A new launch permission for the AMI. |
| `OperationType` | [OperationType](shapes-8.md#operationtype) | no |  | The operation type. This parameter can be used only when the `Attribute` parameter is `launchPermission`. |
| `ProductCodes` | list<string> | no |  | Not supported. |
| `UserGroups` | list<string> | no |  | The user groups. This parameter can be used only when the `Attribute` parameter is `launchPermission`. |
| `UserIds` | list<string> | no |  | The Amazon Web Services account IDs. This parameter can be used only when the `Attribute` parameter is `launchPermission`. |
| `Value` | string | no |  | The value of the attribute being modified. This parameter can be used only when the `Attribute` parameter is `description` or `imdsSupport`. |
| `OrganizationArns` | list<string> | no |  | The Amazon Resource Name (ARN) of an organization. This parameter can be used only when the `Attribute` parameter is `launchPermission`. |
| `OrganizationalUnitArns` | list<string> | no |  | The Amazon Resource Name (ARN) of an organizational unit (OU). This parameter can be used only when the `Attribute` parameter is `launchPermission`. |
| `ImdsSupport` | [AttributeValue](shapes-1.md#attributevalue) | no |  | Set to `v2.0` to indicate that IMDSv2 is specified in the AMI. Instances launched from this AMI will have `HttpTokens` automatically set to `required` so that, by default, the instance requires that IMDSv2 is used when requesting instance metadata. In addition, `HttpPutResponseHopLimit` is set to `2`. For more information, see [Configure the AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-new-instances.html#configure-IMDS-new-instances-ami-configuration) in the Amazon EC2 User Guide.<br>Important:<br>Do not use this parameter unless your AMI software supports IMDSv2. After you set the value to `v2.0`, you can't undo it. The only way to “reset” your AMI is to create a new AMI from the underlying snapshot. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `ModifyImageAttribute`, lines 112149-112163 of the model file, verbatim): To grant launch permissions

```json
          {
            "title": "To grant launch permissions",
            "documentation": "This example grants launch permissions for the specified AMI to the specified AWS account.",
            "input": {
              "ImageId": "ami-5731123e",
              "LaunchPermission": {
                "Add": [
                  {
                    "UserId": "123456789012"
                  }
                ]
              }
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `ModifyImageAttribute`, lines 112164-112178 of the model file, verbatim): To make an AMI public

```json
          {
            "title": "To make an AMI public",
            "documentation": "This example makes the specified AMI public.",
            "input": {
              "ImageId": "ami-5731123e",
              "LaunchPermission": {
                "Add": [
                  {
                    "Group": "all"
                  }
                ]
              }
            },
            "output": {}
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

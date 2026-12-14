---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 10/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeRegions`

- Describes the Regions that are enabled for your account, or all Regions.<br>For a list of the Regions supported by Amazon EC2, see [Amazon EC2 service endpoints](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-endpoints.html).<br>For information about enabling and disabling Regions for your account, see [Specify which Amazon Web Services Regions your account can use](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-regions.html) in the Amazon Web Services Account Management Reference Guide.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeRegions`
- CLI: `aws ec2 describe-regions`
- boto3: `describe_regions` (client `ec2`)
- IAM actions: `ec2:DescribeRegions`

Request (`DescribeRegionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionNames` | list<string> | no |  | The names of the Regions. You can specify any Regions, whether they are enabled and disabled for your account. |
| `AllRegions` | boolean | no |  | Indicates whether to display all Regions, including Regions that are disabled for your account. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `endpoint` - The endpoint of the Region (for example, `ec2.us-east-1.amazonaws.com`).<br>- `opt-in-status` - The opt-in status of the Region (`opt-in-not-required` \| `opted-in` \| `not-opted-in`).<br>- `region-name` - The name of the Region (for example, `us-east-1`). |

Response (`DescribeRegionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Regions` | list<[Region](shapes-9.md#region)> |  | Information about the Regions. |

Example from the model (`smithy.api#examples` of `DescribeRegions`, lines 52265-52316 of the model file, verbatim): To describe your regions

```json
          {
            "title": "To describe your regions",
            "documentation": "This example describes all the regions that are available to you.",
            "output": {
              "Regions": [
                {
                  "Endpoint": "ec2.ap-south-1.amazonaws.com",
                  "RegionName": "ap-south-1"
                },
                {
                  "Endpoint": "ec2.eu-west-1.amazonaws.com",
                  "RegionName": "eu-west-1"
                },
                {
                  "Endpoint": "ec2.ap-southeast-1.amazonaws.com",
                  "RegionName": "ap-southeast-1"
                },
                {
                  "Endpoint": "ec2.ap-southeast-2.amazonaws.com",
                  "RegionName": "ap-southeast-2"
                },
                {
                  "Endpoint": "ec2.eu-central-1.amazonaws.com",
                  "RegionName": "eu-central-1"
                },
                {
                  "Endpoint": "ec2.ap-northeast-2.amazonaws.com",
                  "RegionName": "ap-northeast-2"
                },
                {
                  "Endpoint": "ec2.ap-northeast-1.amazonaws.com",
                  "RegionName": "ap-northeast-1"
                },
                {
                  "Endpoint": "ec2.us-east-1.amazonaws.com",
                  "RegionName": "us-east-1"
                },
                {
                  "Endpoint": "ec2.sa-east-1.amazonaws.com",
                  "RegionName": "sa-east-1"
                },
                {
                  "Endpoint": "ec2.us-west-1.amazonaws.com",
                  "RegionName": "us-west-1"
                },
                {
                  "Endpoint": "ec2.us-west-2.amazonaws.com",
                  "RegionName": "us-west-2"
                }
              ]
            }
          }
```

### `DescribeReplaceRootVolumeTasks`

- Describes a root volume replacement task. For more information, see [Replace a root volume](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/replace-root.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeReplaceRootVolumeTasks`
- CLI: `aws ec2 describe-replace-root-volume-tasks`
- boto3: `describe_replace_root_volume_tasks` (client `ec2`)
- IAM actions: `ec2:DescribeReplaceRootVolumeTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ReplaceRootVolumeTasks`, pageSize `MaxResults`

Request (`DescribeReplaceRootVolumeTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplaceRootVolumeTaskIds` | list<string> | no |  | The ID of the root volume replacement task to view. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | Filter to use:<br>- `instance-id` - The ID of the instance for which the root volume replacement task was created. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeReplaceRootVolumeTasksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplaceRootVolumeTasks` | list<[ReplaceRootVolumeTask](shapes-11.md#replacerootvolumetask)> |  | Information about the root volume replacement task. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeReservedInstances`

- Describes one or more of the Reserved Instances that you purchased.<br>For more information about Reserved Instances, see [Reserved Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts-on-demand-reserved-instances.html) in the Amazon EC2 User Guide.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeReservedInstances`
- CLI: `aws ec2 describe-reserved-instances`
- boto3: `describe_reserved_instances` (client `ec2`)
- IAM actions: `ec2:DescribeReservedInstances`

Request (`DescribeReservedInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OfferingClass` | [OfferingClassType](shapes-8.md#offeringclasstype) | no |  | Describes whether the Reserved Instance is Standard or Convertible. |
| `ReservedInstancesIds` | list<string> | no |  | One or more Reserved Instance IDs.<br>Default: Describes all your Reserved Instances, or only those otherwise specified. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `availability-zone` - The Availability Zone where the Reserved Instance can be used.<br>- `availability-zone-id` - The ID of the Availability Zone where the Reserved Instance can be used.<br>- `duration` - The duration of the Reserved Instance (one year or three years), in seconds (`31536000` \| `94608000`).<br>- `end` - The time when the Reserved Instance expires (for example, 2015-08-07T11:54:42.000Z).<br>- `fixed-price` - The purchase price of the Reserved Instance (for example, 9800.0).<br>- `instance-type` - The instance type that is covered by the reservation.<br>- `scope` - The scope of the Reserved Instance (`Region` or `Availability Zone`).<br>- `product-description` - The Reserved Instance product platform description (`Linux/UNIX` \| `Linux with SQL Server Standard` \| `Linux with SQL Server Web` \| `Linux with SQL Server Enterprise` \| `SUSE Linux` \| `Red Hat Enterprise Linux` \| `Red Hat Enterprise Linux with HA` \| `Windows` \| `Windows with SQL Server Standard` \| `Windows with SQL Server Web` \| `Windows with SQL Server Enterprise`).<br>- `reserved-instances-id` - The ID of the Reserved Instance.<br>- `start` - The time at which the Reserved Instance purchase request was placed (for example, 2014-08-07T11:54:42.000Z).<br>- `state` - The state of the Reserved Instance (`payment-pending` \| `active` \| `payment-failed` \| `retired`).<br>- `tag:<key>` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `usage-price` - The usage price of the Reserved Instance, per hour (for example, 0.84). |
| `OfferingType` | [OfferingTypeValues](shapes-8.md#offeringtypevalues) | no |  | The Reserved Instance offering type. If you are using tools that predate the 2011-11-01 API version, you only have access to the `Medium Utilization` Reserved Instance offering type. |

Response (`DescribeReservedInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservedInstances` | list<[ReservedInstances](shapes-15.md#reservedinstances)> |  | A list of Reserved Instances. |

### `DescribeReservedInstancesListings`

- Describes your account's Reserved Instance listings in the Reserved Instance Marketplace.<br>The Reserved Instance Marketplace matches sellers who want to resell Reserved Instance capacity that they no longer need with buyers who want to purchase additional capacity. Reserved Instances bought and sold through the Reserved Instance Marketplace work like any other Reserved Instances.<br>As a seller, you choose to list some or all of your Reserved Instances, and you specify the upfront price to receive for them. Your Reserved Instances are then listed in the Reserved Instance Marketplace and are available for purchase.<br>As a buyer, you specify the configuration of the Reserved Instance to purchase, and the Marketplace matches what you're searching for with what's available. The Marketplace first sells the lowest priced Reserved Instances to you, and continues to sell available Reserved Instance listings to you until your demand is met. You are charged based on the total price of all of the listings that you purchase.<br>For more information, see [Sell in the Reserved Instance Marketplace](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-general.html) in the Amazon EC2 User Guide.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeReservedInstancesListings`
- CLI: `aws ec2 describe-reserved-instances-listings`
- boto3: `describe_reserved_instances_listings` (client `ec2`)
- IAM actions: `ec2:DescribeReservedInstancesListings`

Request (`DescribeReservedInstancesListingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedInstancesId` | string | no |  | One or more Reserved Instance IDs. |
| `ReservedInstancesListingId` | string | no |  | One or more Reserved Instance listing IDs. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `reserved-instances-id` - The ID of the Reserved Instances.<br>- `reserved-instances-listing-id` - The ID of the Reserved Instances listing.<br>- `status` - The status of the Reserved Instance listing (`pending` \| `active` \| `cancelled` \| `closed`).<br>- `status-message` - The reason for the status. |

Response (`DescribeReservedInstancesListingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservedInstancesListings` | list<[ReservedInstancesListing](shapes-11.md#reservedinstanceslisting)> |  | Information about the Reserved Instance listing. |

### `DescribeReservedInstancesModifications`

- Describes the modifications made to your Reserved Instances. If no parameter is specified, information about all your Reserved Instances modification requests is returned. If a modification ID is specified, only information about the specific modification is returned.<br>For more information, see [Modify Reserved Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-modifying.html) in the Amazon EC2 User Guide.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeReservedInstancesModifications`
- CLI: `aws ec2 describe-reserved-instances-modifications`
- boto3: `describe_reserved_instances_modifications` (client `ec2`)
- IAM actions: `ec2:DescribeReservedInstancesModifications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ReservedInstancesModifications`

Request (`DescribeReservedInstancesModificationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedInstancesModificationIds` | list<string> | no |  | IDs for the submitted modification request. |
| `NextToken` | string | no |  | The token to retrieve the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `client-token` - The idempotency token for the modification request.<br>- `create-date` - The time when the modification request was created.<br>- `effective-date` - The time when the modification becomes effective.<br>- `modification-result.reserved-instances-id` - The ID for the Reserved Instances created as part of the modification request. This ID is only available when the status of the modification is `fulfilled`.<br>- `modification-result.target-configuration.availability-zone` - The Availability Zone for the new Reserved Instances.<br>- `modification-result.target-configuration.availability-zone-id` - The ID of the Availability Zone for the new Reserved Instances.<br>- `modification-result.target-configuration.instance-count` - The number of new Reserved Instances.<br>- `modification-result.target-configuration.instance-type` - The instance type of the new Reserved Instances.<br>- `reserved-instances-id` - The ID of the Reserved Instances modified.<br>- `reserved-instances-modification-id` - The ID of the modification request.<br>- `status` - The status of the Reserved Instances modification request (`processing` \| `fulfilled` \| `failed`).<br>- `status-message` - The reason for the status.<br>- `update-date` - The time when the modification request was last updated. |

Response (`DescribeReservedInstancesModificationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `ReservedInstancesModifications` | list<[ReservedInstancesModification](shapes-15.md#reservedinstancesmodification)> |  | The Reserved Instance modification information. |

### `DescribeReservedInstancesOfferings`

- Describes Reserved Instance offerings that are available for purchase. With Reserved Instances, you purchase the right to launch instances for a period of time. During that time period, you do not receive insufficient capacity errors, and you pay a lower usage rate than the rate charged for On-Demand instances for the actual time used.<br>If you have listed your own Reserved Instances for sale in the Reserved Instance Marketplace, they will be excluded from these results. This is to ensure that you do not purchase your own Reserved Instances.<br>For more information, see [Sell in the Reserved Instance Marketplace](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-general.html) in the Amazon EC2 User Guide.<br>Note:<br>The order of the elements in the response, including those within nested structures, might vary. Applications should not assume the elements appear in a particular order.
- HTTP: `POST /` with `Action=DescribeReservedInstancesOfferings`
- CLI: `aws ec2 describe-reserved-instances-offerings`
- boto3: `describe_reserved_instances_offerings` (client `ec2`)
- IAM actions: `ec2:DescribeReservedInstancesOfferings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ReservedInstancesOfferings`, pageSize `MaxResults`

Request (`DescribeReservedInstancesOfferingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone in which the Reserved Instance can be used.<br>Either `AvailabilityZone` or `AvailabilityZoneId` can be specified, but not both. |
| `IncludeMarketplace` | boolean | no |  | Include Reserved Instance Marketplace offerings in the response. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type that the reservation will cover (for example, `m1.small`). For more information, see [Amazon EC2 instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html) in the Amazon EC2 User Guide. |
| `MaxDuration` | long | no |  | The maximum duration (in seconds) to filter when searching for offerings.<br>Default: 94608000 (3 years) |
| `MaxInstanceCount` | integer | no |  | The maximum number of instances to filter when searching for offerings.<br>Default: 20 |
| `MinDuration` | long | no |  | The minimum duration (in seconds) to filter when searching for offerings.<br>Default: 2592000 (1 month) |
| `OfferingClass` | [OfferingClassType](shapes-8.md#offeringclasstype) | no |  | The offering class of the Reserved Instance. Can be `standard` or `convertible`. |
| `ProductDescription` | [RIProductDescription](shapes-8.md#riproductdescription) | no |  | The Reserved Instance product platform description. Instances that include `(Amazon VPC)` in the description are for use with Amazon VPC. |
| `ReservedInstancesOfferingIds` | list<string> | no |  | One or more Reserved Instances offering IDs. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone.<br>Either `AvailabilityZone` or `AvailabilityZoneId` can be specified, but not both. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `availability-zone` - The Availability Zone where the Reserved Instance can be used.<br>- `availability-zone-id` - The ID of the Availability Zone where the Reserved Instance can be used.<br>- `duration` - The duration of the Reserved Instance (for example, one year or three years), in seconds (`31536000` \| `94608000`).<br>- `fixed-price` - The purchase price of the Reserved Instance (for example, 9800.0).<br>- `instance-type` - The instance type that is covered by the reservation.<br>- `marketplace` - Set to `true` to show only Reserved Instance Marketplace offerings. When this filter is not used, which is the default behavior, all offerings from both Amazon Web Services and the Reserved Instance Marketplace are listed.<br>- `product-description` - The Reserved Instance product platform description (`Linux/UNIX` \| `Linux with SQL Server Standard` \| `Linux with SQL Server Web` \| `Linux with SQL Server Enterprise` \| `SUSE Linux` \| `Red Hat Enterprise Linux` \| `Red Hat Enterprise Linux with HA` \| `Windows` \| `Windows with SQL Server Standard` \| `Windows with SQL Server Web` \| `Windows with SQL Server Enterprise`).<br>- `reserved-instances-offering-id` - The Reserved Instances offering ID.<br>- `scope` - The scope of the Reserved Instance (`Availability Zone` or `Region`).<br>- `usage-price` - The usage price of the Reserved Instance, per hour (for example, 0.84). |
| `InstanceTenancy` | [Tenancy](shapes-12.md#tenancy) | no |  | The tenancy of the instances covered by the reservation. A Reserved Instance with a tenancy of `dedicated` is applied to instances that run in a VPC on single-tenant hardware (i.e., Dedicated Instances).<br>Important: The `host` value cannot be used with this parameter. Use the `default` or `dedicated` values only.<br>Default: `default` |
| `OfferingType` | [OfferingTypeValues](shapes-8.md#offeringtypevalues) | no |  | The Reserved Instance offering type. If you are using tools that predate the 2011-11-01 API version, you only have access to the `Medium Utilization` Reserved Instance offering type. |
| `NextToken` | string | no |  | The token to retrieve the next page of results. |
| `MaxResults` | integer | no |  | The maximum number of results to return for the request in a single page. The remaining results of the initial request can be seen by sending another request with the returned `NextToken` value. The maximum is 100.<br>Default: 100 |

Response (`DescribeReservedInstancesOfferingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `ReservedInstancesOfferings` | list<[ReservedInstancesOffering](shapes-15.md#reservedinstancesoffering)> |  | A list of Reserved Instances offerings. |

### `DescribeRouteServerEndpoints`

- Describes one or more route server endpoints.<br>A route server endpoint is an Amazon Web Services-managed component inside a subnet that facilitates [BGP (Border Gateway Protocol)](https://en.wikipedia.org/wiki/Border_Gateway_Protocol) connections between your route server and your BGP peers.<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DescribeRouteServerEndpoints`
- CLI: `aws ec2 describe-route-server-endpoints`
- boto3: `describe_route_server_endpoints` (client `ec2`)
- IAM actions: `ec2:DescribeRouteServerEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RouteServerEndpoints`, pageSize `MaxResults`

Request (`DescribeRouteServerEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerEndpointIds` | list<string> | no |  | The IDs of the route server endpoints to describe. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to apply to the describe request. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeRouteServerEndpointsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServerEndpoints` | list<[RouteServerEndpoint](shapes-11.md#routeserverendpoint)> |  | Information about the described route server endpoints. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeRouteServerPeers`

- Describes one or more route server peers.<br>A route server peer is a session between a route server endpoint and the device deployed in Amazon Web Services (such as a firewall appliance or other network security function running on an EC2 instance). The device must meet these requirements:<br>- Have an elastic network interface in the VPC<br>- Support BGP (Border Gateway Protocol)<br>- Can initiate BGP sessions<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DescribeRouteServerPeers`
- CLI: `aws ec2 describe-route-server-peers`
- boto3: `describe_route_server_peers` (client `ec2`)
- IAM actions: `ec2:DescribeRouteServerPeers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RouteServerPeers`, pageSize `MaxResults`

Request (`DescribeRouteServerPeersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerPeerIds` | list<string> | no |  | The IDs of the route server peers to describe. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to apply to the describe request. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeRouteServerPeersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServerPeers` | list<[RouteServerPeer](shapes-11.md#routeserverpeer)> |  | Information about the described route server peers. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeRouteServers`

- Describes one or more route servers.<br>Amazon VPC Route Server simplifies routing for traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases the manageability of VPC routing and interoperability with third-party workloads.<br>Route server supports the follow route table types:<br>- VPC route tables not associated with subnets<br>- Subnet route tables<br>- Internet gateway route tables<br>Route server does not support route tables associated with virtual private gateways. To propagate routes into a transit gateway route table, use [Transit Gateway Connect](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-connect.html).<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DescribeRouteServers`
- CLI: `aws ec2 describe-route-servers`
- boto3: `describe_route_servers` (client `ec2`)
- IAM actions: `ec2:DescribeRouteServers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RouteServers`, pageSize `MaxResults`

Request (`DescribeRouteServersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerIds` | list<string> | no |  | The IDs of the route servers to describe. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to apply to the describe request. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeRouteServersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServers` | list<[RouteServer](shapes-11.md#routeserver)> |  | Information about the described route servers. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeRouteTables`

- Describes your route tables. The default is to describe all your route tables. Alternatively, you can specify specific route table IDs or filter the results to include only the route tables that match specific criteria.<br>Each subnet in your VPC must be associated with a route table. If a subnet is not explicitly associated with any route table, it is implicitly associated with the main route table. This command does not return the subnet ID for implicit associations.<br>For more information, see [Route tables](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DescribeRouteTables`
- CLI: `aws ec2 describe-route-tables`
- boto3: `describe_route_tables` (client `ec2`)
- IAM actions: `ec2:DescribeRouteTables`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RouteTables`, pageSize `MaxResults`

Request (`DescribeRouteTablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..100 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `RouteTableIds` | list<string> | no |  | The IDs of the route tables. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `association.gateway-id` - The ID of the gateway involved in the association.<br>- `association.route-table-association-id` - The ID of an association ID for the route table.<br>- `association.route-table-id` - The ID of the route table involved in the association.<br>- `association.subnet-id` - The ID of the subnet involved in the association.<br>- `association.main` - Indicates whether the route table is the main route table for the VPC (`true` \| `false`). Route tables that do not have an association ID are not returned in the response.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the route table.<br>- `route-table-id` - The ID of the route table.<br>- `route.destination-cidr-block` - The IPv4 CIDR range specified in a route in the table.<br>- `route.destination-ipv6-cidr-block` - The IPv6 CIDR range specified in a route in the route table.<br>- `route.destination-prefix-list-id` - The ID (prefix) of the Amazon Web Services service specified in a route in the table.<br>- `route.egress-only-internet-gateway-id` - The ID of an egress-only Internet gateway specified in a route in the route table.<br>- `route.gateway-id` - The ID of a gateway specified in a route in the table.<br>- `route.instance-id` - The ID of an instance specified in a route in the table.<br>- `route.nat-gateway-id` - The ID of a NAT gateway.<br>- `route.transit-gateway-id` - The ID of a transit gateway.<br>- `route.origin` - Describes how the route was created. `CreateRouteTable` indicates that the route was automatically created when the route table was created; `CreateRoute` indicates that the route was manually added to the route table; `EnableVgwRoutePropagation` indicates that the route was propagated by route propagation.<br>- `route.state` - The state of a route in the route table (`active` \| `blackhole`). The blackhole state indicates that the route's target isn't available (for example, the specified gateway isn't attached to the VPC, the specified NAT instance has been terminated, and so on).<br>- `route.vpc-peering-connection-id` - The ID of a VPC peering connection specified in a route in the table.<br>- `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `vpc-id` - The ID of the VPC for the route table. |

Response (`DescribeRouteTablesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteTables` | list<[RouteTable](shapes-11.md#routetable)> |  | Information about the route tables. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

Example from the model (`smithy.api#examples` of `DescribeRouteTables`, lines 53101-53133 of the model file, verbatim): To describe a route table

```json
          {
            "title": "To describe a route table",
            "documentation": "This example describes the specified route table.",
            "input": {
              "RouteTableIds": [
                "rtb-1f382e7d"
              ]
            },
            "output": {
              "RouteTables": [
                {
                  "Associations": [
                    {
                      "RouteTableAssociationId": "rtbassoc-d8ccddba",
                      "Main": true,
                      "RouteTableId": "rtb-1f382e7d"
                    }
                  ],
                  "RouteTableId": "rtb-1f382e7d",
                  "VpcId": "vpc-a01106c2",
                  "PropagatingVgws": [],
                  "Tags": [],
                  "Routes": [
                    {
                      "GatewayId": "local",
                      "DestinationCidrBlock": "10.0.0.0/16",
                      "State": "active"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeScheduledInstanceAvailability`

- Finds available schedules that meet the specified criteria.<br>You can search for an available schedule no more than 3 months in advance. You must meet the minimum required duration of 1,200 hours per year. For example, the minimum daily schedule is 4 hours, the minimum weekly schedule is 24 hours, and the minimum monthly schedule is 100 hours.<br>After you find a schedule that meets your needs, call PurchaseScheduledInstances to purchase Scheduled Instances with that schedule.
- HTTP: `POST /` with `Action=DescribeScheduledInstanceAvailability`
- CLI: `aws ec2 describe-scheduled-instance-availability`
- boto3: `describe_scheduled_instance_availability` (client `ec2`)
- IAM actions: `ec2:DescribeScheduledInstanceAvailability`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScheduledInstanceAvailabilitySet`, pageSize `MaxResults`

Request (`DescribeScheduledInstanceAvailabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `availability-zone` - The Availability Zone (for example, `us-west-2a`).<br>- `instance-type` - The instance type (for example, `c4.large`).<br>- `platform` - The platform (`Linux/UNIX` or `Windows`). |
| `FirstSlotStartTimeRange` | [SlotDateTimeRangeRequest](shapes-10.md#slotdatetimerangerequest) | yes |  | The time period for the first schedule to start. |
| `MaxResults` | integer | no | range 5..300 | The maximum number of results to return in a single call. This value can be between 5 and 300. The default value is 300. To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `MaxSlotDurationInHours` | integer | no |  | The maximum available duration, in hours. This value must be greater than `MinSlotDurationInHours` and less than 1,720. |
| `MinSlotDurationInHours` | integer | no |  | The minimum available duration, in hours. The minimum required duration is 1,200 hours per year. For example, the minimum daily schedule is 4 hours, the minimum weekly schedule is 24 hours, and the minimum monthly schedule is 100 hours. |
| `NextToken` | string | no |  | The token for the next set of results. |
| `Recurrence` | [ScheduledInstanceRecurrenceRequest](shapes-9.md#scheduledinstancerecurrencerequest) | yes |  | The schedule recurrence. |

Response (`DescribeScheduledInstanceAvailabilityResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token required to retrieve the next set of results. This value is `null` when there are no more results to return. |
| `ScheduledInstanceAvailabilitySet` | list<[ScheduledInstanceAvailability](shapes-9.md#scheduledinstanceavailability)> |  | Information about the available Scheduled Instances. |

### `DescribeScheduledInstances`

- Describes the specified Scheduled Instances or all your Scheduled Instances.
- HTTP: `POST /` with `Action=DescribeScheduledInstances`
- CLI: `aws ec2 describe-scheduled-instances`
- boto3: `describe_scheduled_instances` (client `ec2`)
- IAM actions: `ec2:DescribeScheduledInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScheduledInstanceSet`, pageSize `MaxResults`

Request (`DescribeScheduledInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `availability-zone` - The Availability Zone (for example, `us-west-2a`).<br>- `instance-type` - The instance type (for example, `c4.large`).<br>- `platform` - The platform (`Linux/UNIX` or `Windows`). |
| `MaxResults` | integer | no |  | The maximum number of results to return in a single call. This value can be between 5 and 300. The default value is 100. To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `NextToken` | string | no |  | The token for the next set of results. |
| `ScheduledInstanceIds` | list<string> | no |  | The Scheduled Instance IDs. |
| `SlotStartTimeRange` | [SlotStartTimeRangeRequest](shapes-10.md#slotstarttimerangerequest) | no |  | The time period for the first schedule to start. |

Response (`DescribeScheduledInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token required to retrieve the next set of results. This value is `null` when there are no more results to return. |
| `ScheduledInstanceSet` | list<[ScheduledInstance](shapes-9.md#scheduledinstance)> |  | Information about the Scheduled Instances. |

### `DescribeSecondaryInterfaces`

- Describes one or more of your secondary interfaces.
- HTTP: `POST /` with `Action=DescribeSecondaryInterfaces`
- CLI: `aws ec2 describe-secondary-interfaces`
- boto3: `describe_secondary_interfaces` (client `ec2`)
- IAM actions: `ec2:DescribeSecondaryInterfaces`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecondaryInterfaces`, pageSize `MaxResults`

Request (`DescribeSecondaryInterfacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `attachment.attachment-id` – The ID of the secondary interface attachment.<br>- `attachment.ena-queue-count` – The number of ENA queues for the secondary interface.<br>- `attachment.instance-id` – The ID of the instance to which the secondary interface is attached.<br>- `attachment.instance-owner-id` – The ID of the Amazon Web Services account that owns the instance to which the secondary interface is attached.<br>- `attachment.status` – The attachment status (`attaching` \| `attached` \| `detaching` \| `detached`).<br>- `ipv6-addresses.ipv6-address` – An IPv6 address associated with the secondary interface.<br>- `private-ipv4-addresses.private-ip-address` – The private IPv4 address associated with the secondary interface.<br>- `owner-id` – The ID of the Amazon Web Services account that owns the secondary interface.<br>- `secondary-interface-arn` – The ARN of the secondary interface.<br>- `secondary-interface-id` – The ID of the secondary interface.<br>- `secondary-interface-type` – The type of secondary interface (`secondary`).<br>- `secondary-network-id` – The ID of the secondary network.<br>- `secondary-network-type` – The type of the secondary network (`rdma` \| `virtual-edge`).<br>- `secondary-subnet-id` – The ID of the secondary subnet.<br>- `status` – The status of the secondary interface (`available` \| `in-use`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` – The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `vlan-mode` – The VLAN mode of the secondary interface (`access`). |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `SecondaryInterfaceIds` | list<string> | no |  | The IDs of the secondary interfaces. |

Response (`DescribeSecondaryInterfacesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryInterfaces` | list<[SecondaryInterface](shapes-11.md#secondaryinterface)> |  | Information about the secondary interfaces. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeSecondaryInterfaces`, lines 53434-53476 of the model file, verbatim): To describe all secondary interfaces

```json
          {
            "title": "To describe all secondary interfaces",
            "documentation": "This example describes all secondary interfaces in the current Region.",
            "output": {
              "SecondaryInterfaces": [
                {
                  "SecondaryInterfaceId": "si-0123456789abcdef0",
                  "SecondaryInterfaceArn": "arn:aws:ec2:us-east-2:123456789012:secondary-interface/si-0123456789abcdef0",
                  "OwnerId": "123456789012",
                  "SecondarySubnetId": "ss-0123456789abcdef0",
                  "SecondaryNetworkId": "sn-0123456789abcdef0",
                  "SecondaryNetworkType": "rdma",
                  "AvailabilityZoneId": "use2-az1",
                  "AvailabilityZone": "us-east-2a",
                  "MacAddress": "02:2f:8f:b0:cf:75",
                  "SourceDestCheck": true,
                  "Status": "in-use",
                  "SecondaryInterfaceType": "secondary",
                  "PrivateIpv4Addresses": [
                    {
                      "PrivateIpAddress": "10.0.1.17"
                    }
                  ],
                  "Attachment": {
                    "Status": "attached",
                    "DeviceIndex": 0,
                    "NetworkCardIndex": 1,
                    "InstanceId": "i-1234567890abcdef0",
                    "DeleteOnTermination": true,
                    "AttachmentId": "si-attach-0123456789abcdef0",
                    "InstanceOwnerId": "123456789012",
                    "AttachTime": "2026-02-28T23:35:33.000Z"
                  },
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Prod Secondary Interface"
                    }
                  ]
                }
              ]
            }
          },
```

### `DescribeSecondaryNetworkAclAssociations`

- Describes one or more secondary network ACL associations.
- HTTP: `POST /` with `Action=DescribeSecondaryNetworkAclAssociations`
- CLI: `aws ec2 describe-secondary-network-acl-associations`
- boto3: `describe_secondary_network_acl_associations` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecondaryNetworkAclAssociations`, pageSize `MaxResults`

Request (`DescribeSecondaryNetworkAclAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `owner-id` – The ID of the Amazon Web Services account that owns the association.<br>- `secondary-network-acl-association-arn` – The ARN of the association.<br>- `secondary-network-acl-association-id` – The ID of the association.<br>- `secondary-network-acl-id` – The ID of the secondary network ACL.<br>- `secondary-subnet-id` – The ID of the secondary subnet.<br>- `state` – The state of the association (`create-in-progress` \| `create-complete` \| `create-failed` \| `update-in-progress` \| `update-complete` \| `update-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` – The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `SecondaryNetworkAclAssociationIds` | list<string> | no |  | The IDs of the secondary network ACL associations. |

Response (`DescribeSecondaryNetworkAclAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryNetworkAclAssociations` | list<[SecondaryNetworkAclAssociation](shapes-11.md#secondarynetworkaclassociation)> |  | Information about the secondary network ACL associations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeSecondaryNetworkAclAssociations`, lines 53625-53670 of the model file, verbatim): To describe specified secondary network ACL associations

```json
          {
            "title": "To describe specified secondary network ACL associations",
            "documentation": "This example describes the specified secondary network ACL associations.",
            "input": {
              "SecondaryNetworkAclAssociationIds": [
                "snacl-assoc-1234567890abcdef0",
                "snacl-assoc-1234567890abcdef1"
              ]
            },
            "output": {
              "SecondaryNetworkAclAssociations": [
                {
                  "SecondaryNetworkAclAssociationId": "snacl-assoc-1234567890abcdef0",
                  "SecondaryNetworkAclAssociationArn": "arn:aws:ec2:us-east-1:111122223333:secondary-network-acl-association/snacl-assoc-1234567890abcdef0",
                  "SecondaryNetworkAclId": "snacl-1234567890abcdef0",
                  "SecondarySubnetId": "ss-1234567890abcdef0",
                  "OwnerId": "111122223333",
                  "AvailabilityZoneId": "use1-az1",
                  "AvailabilityZone": "us-east-1a",
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Prod Network ACL Association"
                    }
                  ]
                },
                {
                  "SecondaryNetworkAclAssociationId": "snacl-assoc-1234567890abcdef1",
                  "SecondaryNetworkAclAssociationArn": "arn:aws:ec2:us-east-1:111122223333:secondary-network-acl-association/snacl-assoc-1234567890abcdef1",
                  "SecondaryNetworkAclId": "snacl-1234567890abcdef0",
                  "SecondarySubnetId": "ss-1234567890abcdef1",
                  "OwnerId": "111122223333",
                  "AvailabilityZoneId": "use1-az1",
                  "AvailabilityZone": "us-east-1a",
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Dev Network ACL Association"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeSecondaryNetworkAclEntries`

- Describes the entries in your secondary network ACLs.
- HTTP: `POST /` with `Action=DescribeSecondaryNetworkAclEntries`
- CLI: `aws ec2 describe-secondary-network-acl-entries`
- boto3: `describe_secondary_network_acl_entries` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecondaryNetworkAclEntries`, pageSize `MaxResults`

Request (`DescribeSecondaryNetworkAclEntriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `action` – The action for the entry (`allow` \| `deny`).<br>- `direction` – The direction of traffic for the entry (`ingress` \| `egress`).<br>- `ipv4-cidr-block` – The IPv4 CIDR block of the entry.<br>- `ipv6-cidr-block` – The IPv6 CIDR block of the entry.<br>- `owner-id` – The ID of the Amazon Web Services account that owns the secondary network ACL.<br>- `port-range.from` – The first port in the port range of the entry.<br>- `port-range.to` – The last port in the port range of the entry.<br>- `protocol` – The protocol number of the entry.<br>- `rule-number` – The rule number of the entry.<br>- `secondary-network-acl-id` – The ID of the secondary network ACL. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeSecondaryNetworkAclEntriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryNetworkAclEntries` | list<[SecondaryNetworkAclEntry](shapes-10.md#secondarynetworkaclentry)> |  | Information about the secondary network ACL entries. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeSecondaryNetworkAclEntries`, lines 53825-53868 of the model file, verbatim): To describe the entries in a secondary network ACL

```json
          {
            "title": "To describe the entries in a secondary network ACL",
            "documentation": "This example describes the entries in the specified secondary network ACL.",
            "input": {
              "Filters": [
                {
                  "Name": "secondary-network-acl-id",
                  "Values": [
                    "snacl-1234567890abcdef0"
                  ]
                }
              ]
            },
            "output": {
              "SecondaryNetworkAclEntries": [
                {
                  "SecondaryNetworkAclId": "snacl-1234567890abcdef0",
                  "RuleNumber": 100,
                  "Protocol": 6,
                  "PortRange": {
                    "From": 443,
                    "To": 443
                  },
                  "Ipv4CidrBlock": "0.0.0.0/0",
                  "Direction": "ingress",
                  "Action": "allow",
                  "OwnerId": "111122223333"
                },
                {
                  "SecondaryNetworkAclId": "snacl-1234567890abcdef0",
                  "RuleNumber": 110,
                  "Protocol": 6,
                  "PortRange": {
                    "From": 179,
                    "To": 179
                  },
                  "Ipv4CidrBlock": "10.0.0.0/24",
                  "Direction": "ingress",
                  "Action": "allow",
                  "OwnerId": "111122223333"
                }
              ]
            }
          }
```

### `DescribeSecondaryNetworkAcls`

- Describes one or more secondary network ACLs.
- HTTP: `POST /` with `Action=DescribeSecondaryNetworkAcls`
- CLI: `aws ec2 describe-secondary-network-acls`
- boto3: `describe_secondary_network_acls` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecondaryNetworkAcls`, pageSize `MaxResults`

Request (`DescribeSecondaryNetworkAclsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `address-type` – The address family of the secondary network ACL (`ipv4` \| `ipv6`).<br>- `owner-id` – The ID of the Amazon Web Services account that owns the secondary network ACL.<br>- `secondary-network-acl-arn` – The ARN of the secondary network ACL.<br>- `secondary-network-acl-id` – The ID of the secondary network ACL.<br>- `secondary-network-id` – The ID of the secondary network.<br>- `state` – The state of the secondary network ACL (`create-in-progress` \| `create-complete` \| `create-failed` \| `update-in-progress` \| `update-complete` \| `update-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` – The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `SecondaryNetworkAclIds` | list<string> | no |  | The IDs of the secondary network ACLs. |

Response (`DescribeSecondaryNetworkAclsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryNetworkAcls` | list<[SecondaryNetworkAcl](shapes-11.md#secondarynetworkacl)> |  | Information about the secondary network ACLs. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeSecondaryNetworkAcls`, lines 53955-54000 of the model file, verbatim): To describe specified secondary network ACLs

```json
          {
            "title": "To describe specified secondary network ACLs",
            "documentation": "This example describes the specified secondary network ACLs.",
            "input": {
              "SecondaryNetworkAclIds": [
                "snacl-1234567890abcdef0",
                "snacl-1234567890abcdef1"
              ]
            },
            "output": {
              "SecondaryNetworkAcls": [
                {
                  "SecondaryNetworkAclId": "snacl-1234567890abcdef0",
                  "SecondaryNetworkAclArn": "arn:aws:ec2:us-east-1:111122223333:secondary-network-acl/snacl-1234567890abcdef0",
                  "SecondaryNetworkId": "sn-1234567890abcdef0",
                  "OwnerId": "111122223333",
                  "AvailabilityZoneId": "use1-az1",
                  "AvailabilityZone": "us-east-1a",
                  "AddressType": "ipv4",
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Prod Network ACL"
                    }
                  ]
                },
                {
                  "SecondaryNetworkAclId": "snacl-1234567890abcdef1",
                  "SecondaryNetworkAclArn": "arn:aws:ec2:us-east-1:111122223333:secondary-network-acl/snacl-1234567890abcdef1",
                  "SecondaryNetworkId": "sn-1234567890abcdef0",
                  "OwnerId": "111122223333",
                  "AvailabilityZoneId": "use1-az1",
                  "AvailabilityZone": "us-east-1a",
                  "AddressType": "ipv4",
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Dev Network ACL"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeSecondaryNetworks`

- Describes one or more secondary networks.
- HTTP: `POST /` with `Action=DescribeSecondaryNetworks`
- CLI: `aws ec2 describe-secondary-networks`
- boto3: `describe_secondary_networks` (client `ec2`)
- IAM actions: `ec2:DescribeSecondaryNetworks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecondaryNetworks`, pageSize `MaxResults`

Request (`DescribeSecondaryNetworksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `availability-zone` – The Availability Zone of the secondary network.<br>- `availability-zone-id` – The ID of the Availability Zone of the secondary network.<br>- `default-native-vlan` – The default native VLAN ID of the secondary network.<br>- `ipv4-cidr-block-association.association-id` – The association ID for an IPv4 CIDR block associated with the secondary network.<br>- `ipv4-cidr-block-association.cidr-block` – An IPv4 CIDR block associated with the secondary network.<br>- `ipv4-cidr-block-association.state` – The state of an IPv4 CIDR block associated with the secondary network.<br>- `owner-id` – The ID of the Amazon Web Services account that owns the secondary network.<br>- `secondary-network-id` – The ID of the secondary network.<br>- `secondary-network-arn` – The ARN of the secondary network.<br>- `state` – The state of the secondary network (`create-in-progress` \| `create-complete` \| `create-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` – The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `type` – The type of the secondary network (`rdma` \| `virtual-edge`).<br>- `vlan-mode` – The VLAN mode of the secondary network (`access`). |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `SecondaryNetworkIds` | list<string> | no |  | The IDs of the secondary networks. |

Response (`DescribeSecondaryNetworksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryNetworks` | list<[SecondaryNetwork](shapes-11.md#secondarynetwork)> |  | Information about the secondary networks. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeSecondaryNetworks`, lines 54155-54208 of the model file, verbatim): To describe specified secondary networks

```json
          {
            "title": "To describe specified secondary networks",
            "documentation": "This example describes the specified secondary networks.",
            "input": {
              "SecondaryNetworkIds": [
                "sn-0123456789abcdef0",
                "sn-0987654321fedcba0"
              ]
            },
            "output": {
              "SecondaryNetworks": [
                {
                  "SecondaryNetworkId": "sn-0123456789abcdef0",
                  "SecondaryNetworkArn": "arn:aws:ec2:us-east-2:123456789012:secondary-network/sn-0123456789abcdef0",
                  "OwnerId": "123456789012",
                  "Type": "rdma",
                  "State": "create-complete",
                  "Ipv4CidrBlockAssociations": [
                    {
                      "AssociationId": "sn-cidr-assoc-56789901234abcdef0",
                      "CidrBlock": "10.0.0.0/16",
                      "State": "associated"
                    }
                  ],
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Prod Secondary Network"
                    }
                  ]
                },
                {
                  "SecondaryNetworkId": "sn-0987654321fedcba0",
                  "SecondaryNetworkArn": "arn:aws:ec2:us-east-2:123456789012:secondary-network/sn-0987654321fedcba0",
                  "OwnerId": "123456789012",
                  "Type": "rdma",
                  "State": "create-complete",
                  "Ipv4CidrBlockAssociations": [
                    {
                      "AssociationId": "sn-cidr-assoc-09876543210fedcba0",
                      "CidrBlock": "10.1.0.0/16",
                      "State": "associated"
                    }
                  ],
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Dev Secondary Network"
                    }
                  ]
                }
              ]
            }
          },
```

### `DescribeSecondarySubnets`

- Describes one or more of your secondary subnets.
- HTTP: `POST /` with `Action=DescribeSecondarySubnets`
- CLI: `aws ec2 describe-secondary-subnets`
- boto3: `describe_secondary_subnets` (client `ec2`)
- IAM actions: `ec2:DescribeSecondarySubnets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecondarySubnets`, pageSize `MaxResults`

Request (`DescribeSecondarySubnetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- `ipv4-cidr-block-association.association-id` – The association ID for an IPv4 CIDR block associated with the secondary subnet.<br>- `ipv4-cidr-block-association.cidr-block` – An IPv4 CIDR block associated with the secondary subnet.<br>- `ipv4-cidr-block-association.state` – The state of an IPv4 CIDR block associated with the secondary subnet.<br>- `ipv6-cidr-block-association.association-id` – The association ID for an IPv6 CIDR block associated with the secondary subnet.<br>- `ipv6-cidr-block-association.ipv6-cidr-block` – An IPv6 CIDR block associated with the secondary subnet.<br>- `ipv6-cidr-block-association.state` – The state of an IPv6 CIDR block associated with the secondary subnet.<br>- `owner-id` – The ID of the Amazon Web Services account that owns the secondary subnet.<br>- `secondary-network-id` – The ID of the secondary network.<br>- `secondary-network-type` – The type of the secondary network (`rdma` \| `virtual-edge`).<br>- `secondary-subnet-id` – The ID of the secondary subnet.<br>- `secondary-subnet-arn` – The ARN of the secondary subnet.<br>- `state` – The state of the secondary subnet (`create-in-progress` \| `create-complete` \| `create-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` – The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `SecondarySubnetIds` | list<string> | no |  | The IDs of the secondary subnets. |

Response (`DescribeSecondarySubnetsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondarySubnets` | list<[SecondarySubnet](shapes-11.md#secondarysubnet)> |  | Information about the secondary subnets. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeSecondarySubnets`, lines 54409-54468 of the model file, verbatim): To describe specified secondary subnets

```json
          {
            "title": "To describe specified secondary subnets",
            "documentation": "This example describes the specified secondary subnets.",
            "input": {
              "SecondarySubnetIds": [
                "ss-0123456789abcdef0",
                "ss-0987654321fedcba0"
              ]
            },
            "output": {
              "SecondarySubnets": [
                {
                  "SecondarySubnetId": "ss-0123456789abcdef0",
                  "SecondarySubnetArn": "arn:aws:ec2:us-east-2:123456789012:secondary-subnet/ss-0123456789abcdef0",
                  "SecondaryNetworkId": "sn-0123456789abcdef0",
                  "SecondaryNetworkType": "rdma",
                  "OwnerId": "123456789012",
                  "AvailabilityZoneId": "use2-az1",
                  "AvailabilityZone": "us-east-2a",
                  "Ipv4CidrBlockAssociations": [
                    {
                      "AssociationId": "ss-cidr-assoc-56789901234abcdef0",
                      "CidrBlock": "10.0.0.0/24",
                      "State": "associated"
                    }
                  ],
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Prod Secondary Subnet"
                    }
                  ]
                },
                {
                  "SecondarySubnetId": "ss-0987654321fedcba0",
                  "SecondarySubnetArn": "arn:aws:ec2:us-east-2:123456789012:secondary-subnet/ss-0987654321fedcba0",
                  "SecondaryNetworkId": "sn-0123456789abcdef0",
                  "SecondaryNetworkType": "rdma",
                  "OwnerId": "123456789012",
                  "AvailabilityZoneId": "use2-az1",
                  "AvailabilityZone": "us-east-2a",
                  "Ipv4CidrBlockAssociations": [
                    {
                      "AssociationId": "ss-cidr-assoc-09876543210fedcba0",
                      "CidrBlock": "10.0.1.0/24",
                      "State": "associated"
                    }
                  ],
                  "State": "create-complete",
                  "Tags": [
                    {
                      "Key": "Name",
                      "Value": "Dev Secondary Subnet"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeSecurityGroupReferences`

- Describes the VPCs on the other side of a VPC peering or Transit Gateway connection that are referencing the security groups you've specified in this request.
- HTTP: `POST /` with `Action=DescribeSecurityGroupReferences`
- CLI: `aws ec2 describe-security-group-references`
- boto3: `describe_security_group_references` (client `ec2`)
- IAM actions: `ec2:DescribeSecurityGroupReferences`

Request (`DescribeSecurityGroupReferencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `GroupId` | list<string> | yes |  | The IDs of the security groups in your account. |

Response (`DescribeSecurityGroupReferencesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecurityGroupReferenceSet` | list<[SecurityGroupReference](shapes-10.md#securitygroupreference)> |  | Information about the VPCs with the referencing security groups. |

Example from the model (`smithy.api#examples` of `DescribeSecurityGroupReferences`, lines 54633-54650 of the model file, verbatim): To describe security group references

```json
          {
            "title": "To describe security group references",
            "documentation": "This example describes the security group references for the specified security group.",
            "input": {
              "GroupId": [
                "sg-903004f8"
              ]
            },
            "output": {
              "SecurityGroupReferenceSet": [
                {
                  "ReferencingVpcId": "vpc-1a2b3c4d",
                  "GroupId": "sg-903004f8",
                  "VpcPeeringConnectionId": "pcx-b04deed9"
                }
              ]
            }
          }
```

### `DescribeSecurityGroupRules`

- Describes one or more of your security group rules.
- HTTP: `POST /` with `Action=DescribeSecurityGroupRules`
- CLI: `aws ec2 describe-security-group-rules`
- boto3: `describe_security_group_rules` (client `ec2`)
- IAM actions: `ec2:DescribeSecurityGroupRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecurityGroupRules`, pageSize `MaxResults`

Request (`DescribeSecurityGroupRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `group-id` - The ID of the security group.<br>- `security-group-rule-id` - The ID of the security group rule.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |
| `SecurityGroupRuleIds` | list<string> | no |  | The IDs of the security group rules. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. This value can be between 5 and 1000. If this parameter is not specified, then all items are returned. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeSecurityGroupRulesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecurityGroupRules` | list<[SecurityGroupRule](shapes-11.md#securitygrouprule)> |  | Information about security group rules. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeSecurityGroupVpcAssociations`

- Describes security group VPC associations made with [AssociateSecurityGroupVpc](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_AssociateSecurityGroupVpc.html).
- HTTP: `POST /` with `Action=DescribeSecurityGroupVpcAssociations`
- CLI: `aws ec2 describe-security-group-vpc-associations`
- boto3: `describe_security_group_vpc_associations` (client `ec2`)
- IAM actions: `ec2:DescribeSecurityGroupVpcAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecurityGroupVpcAssociations`, pageSize `MaxResults`

Request (`DescribeSecurityGroupVpcAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | Security group VPC association filters.<br>- `group-id`: The security group ID.<br>- `group-owner-id`: The group owner ID.<br>- `state`: The state of the association.<br>- `vpc-id`: The ID of the associated VPC.<br>- `vpc-owner-id`: The account ID of the VPC owner. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeSecurityGroupVpcAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecurityGroupVpcAssociations` | list<[SecurityGroupVpcAssociation](shapes-10.md#securitygroupvpcassociation)> |  | The security group VPC associations. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeSecurityGroups`

- Describes the specified security groups or all of your security groups.
- HTTP: `POST /` with `Action=DescribeSecurityGroups`
- CLI: `aws ec2 describe-security-groups`
- boto3: `describe_security_groups` (client `ec2`)
- IAM actions: `ec2:DescribeSecurityGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecurityGroups`, pageSize `MaxResults`

Request (`DescribeSecurityGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupIds` | list<string> | no |  | The IDs of the security groups. Required for security groups in a nondefault VPC.<br>Default: Describes all of your security groups. |
| `GroupNames` | list<string> | no |  | [Default VPC] The names of the security groups. You can specify either the security group name or the security group ID.<br>Default: Describes all of your security groups. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. This value can be between 5 and 1000. If this parameter is not specified, then all items are returned. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. If using multiple filters for rules, the results include security groups for which any combination of rules - not necessarily a single rule - match all filters.<br>- `description` - The description of the security group.<br>- `egress.ip-permission.cidr` - An IPv4 CIDR block for an outbound security group rule.<br>- `egress.ip-permission.from-port` - For an outbound rule, the start of port range for the TCP and UDP protocols, or an ICMP type number.<br>- `egress.ip-permission.group-id` - The ID of a security group that has been referenced in an outbound security group rule.<br>- `egress.ip-permission.group-name` - The name of a security group that is referenced in an outbound security group rule.<br>- `egress.ip-permission.ipv6-cidr` - An IPv6 CIDR block for an outbound security group rule.<br>- `egress.ip-permission.prefix-list-id` - The ID of a prefix list to which a security group rule allows outbound access.<br>- `egress.ip-permission.protocol` - The IP protocol for an outbound security group rule (`tcp` \| `udp` \| `icmp`, a protocol number, or -1 for all protocols).<br>- `egress.ip-permission.to-port` - For an outbound rule, the end of port range for the TCP and UDP protocols, or an ICMP code.<br>- `egress.ip-permission.user-id` - The ID of an Amazon Web Services account that has been referenced in an outbound security group rule.<br>- `group-id` - The ID of the security group.<br>- `group-name` - The name of the security group.<br>- `ip-permission.cidr` - An IPv4 CIDR block for an inbound security group rule.<br>- `ip-permission.from-port` - For an inbound rule, the start of port range for the TCP and UDP protocols, or an ICMP type number.<br>- `ip-permission.group-id` - The ID of a security group that has been referenced in an inbound security group rule.<br>- `ip-permission.group-name` - The name of a security group that is referenced in an inbound security group rule.<br>- `ip-permission.ipv6-cidr` - An IPv6 CIDR block for an inbound security group rule.<br>- `ip-permission.prefix-list-id` - The ID of a prefix list from which a security group rule allows inbound access.<br>- `ip-permission.protocol` - The IP protocol for an inbound security group rule (`tcp` \| `udp` \| `icmp`, a protocol number, or -1 for all protocols).<br>- `ip-permission.to-port` - For an inbound rule, the end of port range for the TCP and UDP protocols, or an ICMP code.<br>- `ip-permission.user-id` - The ID of an Amazon Web Services account that has been referenced in an inbound security group rule.<br>- `owner-id` - The Amazon Web Services account ID of the owner of the security group.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `vpc-id` - The ID of the VPC specified when the security group was created. |

Response (`DescribeSecurityGroupsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `SecurityGroups` | list<[SecurityGroup](shapes-13.md#securitygroup)> |  | Information about the security groups. |

Example from the model (`smithy.api#examples` of `DescribeSecurityGroups`, lines 54960-54969 of the model file, verbatim): To describe a security group

```json
          {
            "title": "To describe a security group",
            "documentation": "This example describes the specified security group.",
            "input": {
              "GroupIds": [
                "sg-903004f8"
              ]
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `DescribeSecurityGroups`, lines 54970-54984 of the model file, verbatim): To describe a tagged security group

```json
          {
            "title": "To describe a tagged security group",
            "documentation": "This example describes the security groups that include the specified tag (Purpose=test).",
            "input": {
              "Filters": [
                {
                  "Name": "tag:Purpose",
                  "Values": [
                    "test"
                  ]
                }
              ]
            },
            "output": {}
          }
```

### `DescribeServiceLinkVirtualInterfaces`

- Describes the Outpost service link virtual interfaces.
- HTTP: `POST /` with `Action=DescribeServiceLinkVirtualInterfaces`
- CLI: `aws ec2 describe-service-link-virtual-interfaces`
- boto3: `describe_service_link_virtual_interfaces` (client `ec2`)
- IAM actions: `ec2:DescribeServiceLinkVirtualInterfaces`

Request (`DescribeServiceLinkVirtualInterfacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceLinkVirtualInterfaceIds` | list<string> | no |  | The IDs of the service link virtual interfaces. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters to use for narrowing down the request. The following filters are supported:<br>- `outpost-lag-id` - The ID of the Outpost LAG.<br>- `outpost-arn` - The Outpost ARN.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the service link virtual interface.<br>- `state` - The state of the Outpost LAG.<br>- `vlan` - The ID of the address pool.<br>- `service-link-virtual-interface-id` - The ID of the service link virtual interface.<br>- `local-gateway-virtual-interface-id` - The ID of the local gateway virtual interface. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeServiceLinkVirtualInterfacesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceLinkVirtualInterfaces` | list<[ServiceLinkVirtualInterface](shapes-11.md#servicelinkvirtualinterface)> |  | Describes the service link virtual interfaces. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeSnapshotAttribute`

- Describes the specified attribute of the specified snapshot. You can specify only one attribute at a time.<br>For more information about EBS snapshots, see [Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=DescribeSnapshotAttribute`
- CLI: `aws ec2 describe-snapshot-attribute`
- boto3: `describe_snapshot_attribute` (client `ec2`)
- IAM actions: `ec2:DescribeSnapshotAttribute`

Request (`DescribeSnapshotAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [SnapshotAttributeName](shapes-10.md#snapshotattributename) | yes |  | The snapshot attribute you would like to view. |
| `SnapshotId` | string | yes |  | The ID of the EBS snapshot. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeSnapshotAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProductCodes` | list<[ProductCode](shapes-8.md#productcode)> |  | The product codes. |
| `SnapshotId` | string |  | The ID of the EBS snapshot. |
| `CreateVolumePermissions` | list<[CreateVolumePermission](shapes-8.md#createvolumepermission)> |  | The users and groups that have the permissions for creating volumes from the snapshot. |

Example from the model (`smithy.api#examples` of `DescribeSnapshotAttribute`, lines 55189-55200 of the model file, verbatim): To describe snapshot attributes

```json
          {
            "title": "To describe snapshot attributes",
            "documentation": "This example describes the ``createVolumePermission`` attribute on a snapshot with the snapshot ID of ``snap-066877671789bd71b``.",
            "input": {
              "SnapshotId": "snap-066877671789bd71b",
              "Attribute": "createVolumePermission"
            },
            "output": {
              "SnapshotId": "snap-066877671789bd71b",
              "CreateVolumePermissions": []
            }
          }
```

### `DescribeSnapshotTierStatus`

- Describes the storage tier status of one or more Amazon EBS snapshots.
- HTTP: `POST /` with `Action=DescribeSnapshotTierStatus`
- CLI: `aws ec2 describe-snapshot-tier-status`
- boto3: `describe_snapshot_tier_status` (client `ec2`)
- IAM actions: `ec2:DescribeSnapshotTierStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SnapshotTierStatuses`, pageSize `MaxResults`

Request (`DescribeSnapshotTierStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `snapshot-id` - The snapshot ID.<br>- `volume-id` - The ID of the volume the snapshot is for.<br>- `last-tiering-operation` - The state of the last archive or restore action. (`archival-in-progress` \| `archival-completed` \| `archival-failed` \| `permanent-restore-in-progress` \| `permanent-restore-completed` \| `permanent-restore-failed` \| `temporary-restore-in-progress` \| `temporary-restore-completed` \| `temporary-restore-failed`) |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeSnapshotTierStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotTierStatuses` | list<[SnapshotTierStatus](shapes-12.md#snapshottierstatus)> |  | Information about the snapshot's storage tier. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeSnapshots`

- Describes the specified EBS snapshots available to you or all of the EBS snapshots available to you.<br>The snapshots available to you include public snapshots, private snapshots that you own, and private snapshots owned by other Amazon Web Services accounts for which you have explicit create volume permissions.<br>The create volume permissions fall into the following categories:<br>- public: The owner of the snapshot granted create volume permissions for the snapshot to the `all` group. All Amazon Web Services accounts have create volume permissions for these snapshots.<br>- explicit: The owner of the snapshot granted create volume permissions to a specific Amazon Web Services account.<br>- implicit: An Amazon Web Services account has implicit create volume permissions for all snapshots it owns.<br>The list of snapshots returned can be filtered by specifying snapshot IDs, snapshot owners, or Amazon Web Services accounts with create volume permissions. If no options are specified, Amazon EC2 returns all snapshots for which you have create volume permissions.<br>If you specify one or more snapshot IDs, only snapshots that have the specified IDs are returned. If you specify an invalid snapshot ID, an error is returned. If you specify a snapshot ID for which you do not have access, it is not included in the returned results.<br>If you specify one or more snapshot owners using the `OwnerIds` option, only snapshots from the specified owners and for which you have access are returned. The results can include the Amazon Web Services account IDs of the specified owners, `amazon` for snapshots owned by Amazon, or `self` for snapshots that you own.<br>If you specify a list of restorable users, only snapshots with create snapshot permissions for those users are returned. You can specify Amazon Web Services account IDs (if you own the snapshots), `self` for snapshots for which you own or have explicit permissions, or `all` for public snapshots.<br>If you are describing a long list of snapshots, we recommend that you paginate the output to make the list more manageable. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination).<br>For more information about EBS snapshots, see [Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html) in the Amazon EBS User Guide.<br>Important:<br>We strongly recommend using only paginated requests. Unpaginated requests are susceptible to throttling and timeouts.
- HTTP: `POST /` with `Action=DescribeSnapshots`
- CLI: `aws ec2 describe-snapshots`
- boto3: `describe_snapshots` (client `ec2`)
- IAM actions: `ec2:DescribeSnapshots`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Snapshots`, pageSize `MaxResults`

Request (`DescribeSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `OwnerIds` | list<string> | no |  | Scopes the results to snapshots with the specified owners. You can specify a combination of Amazon Web Services account IDs, `self`, and `amazon`. |
| `RestorableByUserIds` | list<string> | no |  | The IDs of the Amazon Web Services accounts that can create volumes from the snapshot. |
| `SnapshotIds` | list<string> | no |  | The snapshot IDs.<br>Default: Describes the snapshots for which you have create volume permissions. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `description` - A description of the snapshot.<br>- `encrypted` - Indicates whether the snapshot is encrypted (`true` \| `false`)<br>- `owner-alias` - The owner alias, from an Amazon-maintained list (`amazon`). This is not the user-configured Amazon Web Services account alias set using the IAM console. We recommend that you use the related parameter instead of this filter.<br>- `owner-id` - The Amazon Web Services account ID of the owner. We recommend that you use the related parameter instead of this filter.<br>- `progress` - The progress of the snapshot, as a percentage (for example, 80%).<br>- `snapshot-id` - The snapshot ID.<br>- `start-time` - The time stamp when the snapshot was initiated.<br>- `status` - The status of the snapshot (`pending` \| `completed` \| `error`).<br>- `storage-tier` - The storage tier of the snapshot (`archive` \| `standard`).<br>- `transfer-type` - The type of operation used to create the snapshot (`time-based` \| `standard`).<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `volume-id` - The ID of the volume the snapshot is for.<br>- `volume-size` - The size of the volume, in GiB. |

Response (`DescribeSnapshotsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `Snapshots` | list<[Snapshot](shapes-12.md#snapshot)> |  | Information about the snapshots. |

Example from the model (`smithy.api#examples` of `DescribeSnapshots`, lines 55357-55380 of the model file, verbatim): To describe a snapshot

```json
          {
            "title": "To describe a snapshot",
            "documentation": "This example describes a snapshot with the snapshot ID of ``snap-1234567890abcdef0``.",
            "input": {
              "SnapshotIds": [
                "snap-1234567890abcdef0"
              ]
            },
            "output": {
              "Snapshots": [
                {
                  "Description": "This is my snapshot.",
                  "VolumeId": "vol-049df61146c4d7901",
                  "State": "completed",
                  "VolumeSize": 8,
                  "Progress": "100%",
                  "StartTime": "2014-02-28T21:28:32.000Z",
                  "SnapshotId": "snap-1234567890abcdef0",
                  "OwnerId": "012345678910"
                }
              ],
              "NextToken": ""
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeSnapshots`, lines 55381-55412 of the model file, verbatim): To describe snapshots using filters

```json
          {
            "title": "To describe snapshots using filters",
            "documentation": "This example describes all snapshots owned by the ID 012345678910 that are in the ``pending`` status.",
            "input": {
              "OwnerIds": [
                "012345678910"
              ],
              "Filters": [
                {
                  "Values": [
                    "pending"
                  ],
                  "Name": "status"
                }
              ]
            },
            "output": {
              "Snapshots": [
                {
                  "Description": "This is my copied snapshot.",
                  "VolumeId": "vol-1234567890abcdef0",
                  "State": "pending",
                  "VolumeSize": 8,
                  "Progress": "87%",
                  "StartTime": "2014-02-28T21:37:27.000Z",
                  "SnapshotId": "snap-066877671789bd71b",
                  "OwnerId": "012345678910"
                }
              ],
              "NextToken": ""
            }
          }
```

### `DescribeSpotDatafeedSubscription`

- Describes the data feed for Spot Instances. For more information, see [Spot Instance data feed](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-data-feeds.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeSpotDatafeedSubscription`
- CLI: `aws ec2 describe-spot-datafeed-subscription`
- boto3: `describe_spot_datafeed_subscription` (client `ec2`)
- IAM actions: `ec2:DescribeSpotDatafeedSubscription`

Request (`DescribeSpotDatafeedSubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeSpotDatafeedSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SpotDatafeedSubscription` | [SpotDatafeedSubscription](shapes-10.md#spotdatafeedsubscription) |  | The Spot Instance data feed subscription. |

Example from the model (`smithy.api#examples` of `DescribeSpotDatafeedSubscription`, lines 55540-55551 of the model file, verbatim): To describe the datafeed for your AWS account

```json
          {
            "title": "To describe the datafeed for your AWS account",
            "documentation": "This example describes the Spot Instance datafeed subscription for your AWS account.",
            "output": {
              "SpotDatafeedSubscription": {
                "OwnerId": "123456789012",
                "Prefix": "spotdata",
                "Bucket": "my-s3-bucket",
                "State": "Active"
              }
            }
          }
```

### `DescribeSpotFleetInstances`

- Describes the running instances for the specified Spot Fleet.
- HTTP: `POST /` with `Action=DescribeSpotFleetInstances`
- CLI: `aws ec2 describe-spot-fleet-instances`
- boto3: `describe_spot_fleet_instances` (client `ec2`)
- IAM actions: `ec2:DescribeSpotFleetInstances`

Request (`DescribeSpotFleetInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SpotFleetRequestId` | string | yes |  | The ID of the Spot Fleet request. |
| `NextToken` | string | no |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeSpotFleetInstancesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ActiveInstances` | list<[ActiveInstance](shapes-4.md#activeinstance)> |  | The running instances. This list is refreshed periodically and might be out of date. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `SpotFleetRequestId` | string |  | The ID of the Spot Fleet request. |

Example from the model (`smithy.api#examples` of `DescribeSpotFleetInstances`, lines 55600-55616 of the model file, verbatim): To describe the Spot Instances associated with a Spot fleet

```json
          {
            "title": "To describe the Spot Instances associated with a Spot fleet",
            "documentation": "This example lists the Spot Instances associated with the specified Spot fleet.",
            "input": {
              "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE"
            },
            "output": {
              "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE",
              "ActiveInstances": [
                {
                  "InstanceId": "i-1234567890abcdef0",
                  "InstanceType": "m3.medium",
                  "SpotInstanceRequestId": "sir-08b93456"
                }
              ]
            }
          }
```

### `DescribeSpotFleetRequestHistory`

- Describes the events for the specified Spot Fleet request during the specified time.<br>Spot Fleet events are delayed by up to 30 seconds before they can be described. This ensures that you can query by the last evaluated time and not miss a recorded event. Spot Fleet events are available for 48 hours.<br>For more information, see [Monitor fleet events using Amazon EventBridge](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/fleet-monitor.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeSpotFleetRequestHistory`
- CLI: `aws ec2 describe-spot-fleet-request-history`
- boto3: `describe_spot_fleet_request_history` (client `ec2`)
- IAM actions: `ec2:DescribeSpotFleetRequestHistory`

Request (`DescribeSpotFleetRequestHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SpotFleetRequestId` | string | yes |  | The ID of the Spot Fleet request. |
| `EventType` | [EventType](shapes-3.md#eventtype) | no |  | The type of events to describe. By default, all events are described. |
| `StartTime` | timestamp | yes |  | The starting date and time for the events, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). |
| `NextToken` | string | no |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeSpotFleetRequestHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HistoryRecords` | list<[HistoryRecord](shapes-3.md#historyrecord)> |  | Information about the events in the history of the Spot Fleet request. |
| `LastEvaluatedTime` | timestamp |  | The last date and time for the events, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). All records up to this time were retrieved.<br>If `nextToken` indicates that there are more items, this value is not present. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `SpotFleetRequestId` | string |  | The ID of the Spot Fleet request. |
| `StartTime` | timestamp |  | The starting date and time for the events, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). |

Example from the model (`smithy.api#examples` of `DescribeSpotFleetRequestHistory`, lines 55716-55760 of the model file, verbatim): To describe Spot fleet history

```json
          {
            "title": "To describe Spot fleet history",
            "documentation": "This example returns the history for the specified Spot fleet starting at the specified time.",
            "input": {
              "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE",
              "StartTime": "2015-05-26T00:00:00Z"
            },
            "output": {
              "HistoryRecords": [
                {
                  "Timestamp": "2015-05-26T23:17:20.697Z",
                  "EventInformation": {
                    "EventSubType": "submitted"
                  },
                  "EventType": "fleetRequestChange"
                },
                {
                  "Timestamp": "2015-05-26T23:17:20.873Z",
                  "EventInformation": {
                    "EventSubType": "active"
                  },
                  "EventType": "fleetRequestChange"
                },
                {
                  "Timestamp": "2015-05-26T23:21:21.712Z",
                  "EventInformation": {
                    "InstanceId": "i-1234567890abcdef0",
                    "EventSubType": "launched"
                  },
                  "EventType": "instanceChange"
                },
                {
                  "Timestamp": "2015-05-26T23:21:21.816Z",
                  "EventInformation": {
                    "InstanceId": "i-1234567890abcdef1",
                    "EventSubType": "launched"
                  },
                  "EventType": "instanceChange"
                }
              ],
              "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE",
              "StartTime": "2015-05-26T00:00:00Z",
              "NextToken": "CpHNsscimcV5oH7bSbub03CI2Qms5+ypNpNm+53MNlR0YcXAkp0xFlfKf91yVxSExmbtma3awYxMFzNA663ZskT0AHtJ6TCb2Z8bQC2EnZgyELbymtWPfpZ1ZbauVg+P+TfGlWxWWB/Vr5dk5d4LfdgA/DRAHUrYgxzrEXAMPLE="
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- 2 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

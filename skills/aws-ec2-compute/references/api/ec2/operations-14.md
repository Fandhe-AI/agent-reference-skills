---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 14/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetActiveVpnTunnelStatus`

- Returns the currently negotiated security parameters for an active VPN tunnel, including IKE version, DH groups, encryption algorithms, and integrity algorithms.
- HTTP: `POST /` with `Action=GetActiveVpnTunnelStatus`
- CLI: `aws ec2 get-active-vpn-tunnel-status`
- boto3: `get_active_vpn_tunnel_status` (client `ec2`)
- IAM actions: `ec2:GetActiveVpnTunnelStatus`

Request (`GetActiveVpnTunnelStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConnectionId` | string | yes |  | The ID of the VPN connection for which to retrieve the active tunnel status. |
| `VpnTunnelOutsideIpAddress` | string | yes |  | The external IP address of the VPN tunnel for which to retrieve the active status. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request. |

Response (`GetActiveVpnTunnelStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ActiveVpnTunnelStatus` | [ActiveVpnTunnelStatus](shapes-15.md#activevpntunnelstatus) |  | Information about the current security configuration of the VPN tunnel. |

### `GetAllowedImagesSettings`

- Gets the current state of the Allowed AMIs setting and the list of Allowed AMIs criteria at the account level in the specified Region.<br>Note:<br>The Allowed AMIs feature does not restrict the AMIs owned by your account. Regardless of the criteria you set, the AMIs created by your account will always be discoverable and usable by users in your account.<br>For more information, see [Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-allowed-amis.html) in Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=GetAllowedImagesSettings`
- CLI: `aws ec2 get-allowed-images-settings`
- boto3: `get_allowed_images_settings` (client `ec2`)
- IAM actions: `ec2:GetAllowedImagesSettings`

Request (`GetAllowedImagesSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetAllowedImagesSettingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `State` | string |  | The current state of the Allowed AMIs setting at the account level in the specified Amazon Web Services Region.<br>Possible values:<br>- `disabled`: All AMIs are allowed.<br>- `audit-mode`: All AMIs are allowed, but the `ImageAllowed` field is set to `true` if the AMI would be allowed with the current list of criteria if allowed AMIs was enabled.<br>- `enabled`: Only AMIs matching the image criteria are discoverable and available for use. |
| `ImageCriteria` | list<[ImageCriterion](shapes-10.md#imagecriterion)> |  | The list of criteria for images that are discoverable and usable in the account in the specified Amazon Web Services Region. |
| `ManagedBy` | [ManagedBy](shapes-7.md#managedby) |  | The entity that manages the Allowed AMIs settings. Possible values include:<br>- `account` - The Allowed AMIs settings is managed by the account.<br>- `declarative-policy` - The Allowed AMIs settings is managed by a declarative policy and can't be modified by the account. |

### `GetAssociatedEnclaveCertificateIamRoles`

- Returns the IAM roles that are associated with the specified ACM (ACM) certificate. It also returns the name of the Amazon S3 bucket and the Amazon S3 object key where the certificate, certificate chain, and encrypted private key bundle are stored, and the ARN of the KMS key that's used to encrypt the private key.
- HTTP: `POST /` with `Action=GetAssociatedEnclaveCertificateIamRoles`
- CLI: `aws ec2 get-associated-enclave-certificate-iam-roles`
- boto3: `get_associated_enclave_certificate_iam_roles` (client `ec2`)
- IAM actions: `ec2:GetAssociatedEnclaveCertificateIamRoles`

Request (`GetAssociatedEnclaveCertificateIamRolesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes |  | The ARN of the ACM certificate for which to view the associated IAM roles, encryption keys, and Amazon S3 object information. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetAssociatedEnclaveCertificateIamRolesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociatedRoles` | list<[AssociatedRole](shapes-1.md#associatedrole)> |  | Information about the associated IAM roles. |

### `GetAssociatedIpv6PoolCidrs`

- Gets information about the IPv6 CIDR block associations for a specified IPv6 address pool.
- HTTP: `POST /` with `Action=GetAssociatedIpv6PoolCidrs`
- CLI: `aws ec2 get-associated-ipv6-pool-cidrs`
- boto3: `get_associated_ipv6_pool_cidrs` (client `ec2`)
- IAM actions: `ec2:GetAssociatedIpv6PoolCidrs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Ipv6CidrAssociations`, pageSize `MaxResults`

Request (`GetAssociatedIpv6PoolCidrsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolId` | string | yes |  | The ID of the IPv6 address pool. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetAssociatedIpv6PoolCidrsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Ipv6CidrAssociations` | list<[Ipv6CidrAssociation](shapes-6.md#ipv6cidrassociation)> |  | Information about the IPv6 CIDR block associations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetAwsNetworkPerformanceData`

- Gets network performance data.
- HTTP: `POST /` with `Action=GetAwsNetworkPerformanceData`
- CLI: `aws ec2 get-aws-network-performance-data`
- boto3: `get_aws_network_performance_data` (client `ec2`)
- IAM actions: `ec2:GetAwsNetworkPerformanceData`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataResponses`, pageSize `MaxResults`

Request (`GetAwsNetworkPerformanceDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataQueries` | list<[DataQuery](shapes-10.md#dataquery)> | no |  | A list of network performance data queries. |
| `StartTime` | timestamp | no |  | The starting time for the performance data request. The starting time must be formatted as `yyyy-mm-ddThh:mm:ss`. For example, `2022-06-10T12:00:00.000Z`. |
| `EndTime` | timestamp | no |  | The ending time for the performance data request. The end time must be formatted as `yyyy-mm-ddThh:mm:ss`. For example, `2022-06-12T12:00:00.000Z`. |
| `MaxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetAwsNetworkPerformanceDataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataResponses` | list<[DataResponse](shapes-10.md#dataresponse)> |  | The list of data responses. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetCapacityManagerAttributes`

- Retrieves the current configuration and status of EC2 Capacity Manager for your account, including enablement status, Organizations access settings, and data ingestion status.
- HTTP: `POST /` with `Action=GetCapacityManagerAttributes`
- CLI: `aws ec2 get-capacity-manager-attributes`
- boto3: `get_capacity_manager_attributes` (client `ec2`)
- IAM actions: `ec2:GetCapacityManagerAttributes`

Request (`GetCapacityManagerAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetCapacityManagerAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityManagerStatus` | [CapacityManagerStatus](shapes-1.md#capacitymanagerstatus) |  | The current status of Capacity Manager. |
| `OrganizationsAccess` | boolean |  | Indicates whether Organizations access is enabled for cross-account data aggregation. |
| `DataExportCount` | integer |  | The number of active data export configurations for this account. This count includes all data exports regardless of their current delivery status. |
| `IngestionStatus` | [IngestionStatus](shapes-4.md#ingestionstatus) |  | The current data ingestion status. Initial ingestion may take several hours after enabling Capacity Manager. |
| `IngestionStatusMessage` | string |  | A descriptive message providing additional details about the current ingestion status. This may include error information if ingestion has failed or progress details during initial setup. |
| `EarliestDatapointTimestamp` | timestamp |  | The timestamp of the earliest data point available in Capacity Manager, in milliseconds since epoch. This indicates how far back historical data is available for queries. |
| `LatestDatapointTimestamp` | timestamp |  | The timestamp of the most recent data point ingested by Capacity Manager, in milliseconds since epoch. This indicates how current your capacity data is. |

### `GetCapacityManagerMetricData`

- Retrieves capacity usage metrics for your EC2 resources. Returns time-series data for metrics like unused capacity, utilization rates, and costs across On-Demand, Spot, and Capacity Reservations. Data can be grouped and filtered by various dimensions such as region, account, and instance family.
- HTTP: `POST /` with `Action=GetCapacityManagerMetricData`
- CLI: `aws ec2 get-capacity-manager-metric-data`
- boto3: `get_capacity_manager_metric_data` (client `ec2`)
- IAM actions: `ec2:GetCapacityManagerMetricData`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MetricDataResults`, pageSize `MaxResults`

Request (`GetCapacityManagerMetricDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricNames` | list<[Metric](shapes-7.md#metric)> | yes | length 0..40 | The names of the metrics to retrieve. Maximum of 10 metrics per request. |
| `StartTime` | timestamp | yes |  | The start time for the metric data query, in ISO 8601 format. The time range (end time - start time) must be a multiple of the specified period. |
| `EndTime` | timestamp | yes |  | The end time for the metric data query, in ISO 8601 format. If the end time is beyond the latest ingested data, it will be automatically adjusted to the latest available data point. |
| `Period` | integer | yes | range 3600.. | The granularity, in seconds, of the returned data points. |
| `GroupBy` | list<[GroupBy](shapes-3.md#groupby)> | no | length 0..20 | The dimensions by which to group the metric data. This determines how the data is aggregated and returned. |
| `FilterBy` | list<[CapacityManagerCondition](shapes-3.md#capacitymanagercondition)> | no | length 0..20 | Conditions to filter the metric data. Each filter specifies a dimension, comparison operator ('equals', 'in'), and values to match against. |
| `MaxResults` | integer | no |  | The maximum number of data points to return. Valid range is 1 to 100,000. Use with NextToken for pagination of large result sets. |
| `NextToken` | string | no |  | The token for the next page of results. Use this value in a subsequent call to retrieve additional data points. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetCapacityManagerMetricDataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MetricDataResults` | list<[MetricDataResult](shapes-9.md#metricdataresult)> |  | The metric data points returned by the query. Each result contains dimension values, timestamp, and metric values with their associated statistics. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

### `GetCapacityManagerMetricDimensions`

- Retrieves the available dimension values for capacity metrics within a specified time range. This is useful for discovering what accounts, regions, instance families, and other dimensions have data available for filtering and grouping.
- HTTP: `POST /` with `Action=GetCapacityManagerMetricDimensions`
- CLI: `aws ec2 get-capacity-manager-metric-dimensions`
- boto3: `get_capacity_manager_metric_dimensions` (client `ec2`)
- IAM actions: `ec2:GetCapacityManagerMetricDimensions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MetricDimensionResults`, pageSize `MaxResults`

Request (`GetCapacityManagerMetricDimensionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupBy` | list<[GroupBy](shapes-3.md#groupby)> | yes | length 0..20 | The dimensions to group by when retrieving available dimension values. This determines which dimension combinations are returned. Required parameter. |
| `FilterBy` | list<[CapacityManagerCondition](shapes-3.md#capacitymanagercondition)> | no | length 0..20 | Conditions to filter which dimension values are returned. Each filter specifies a dimension, comparison operator, and values to match against. |
| `StartTime` | timestamp | yes |  | The start time for the dimension query, in ISO 8601 format. Only dimensions with data in this time range will be returned. |
| `EndTime` | timestamp | yes |  | The end time for the dimension query, in ISO 8601 format. Only dimensions with data in this time range will be returned. |
| `MetricNames` | list<[Metric](shapes-7.md#metric)> | yes | length 0..40 | The metric names to use as an additional filter when retrieving dimensions. Only dimensions that have data for these metrics will be returned. Required parameter with maximum size of 1 for v1. |
| `MaxResults` | integer | no |  | The maximum number of dimension combinations to return. Valid range is 1 to 1000. Use with NextToken for pagination. |
| `NextToken` | string | no |  | The token for the next page of results. Use this value in a subsequent call to retrieve additional dimension values. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetCapacityManagerMetricDimensionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MetricDimensionResults` | list<[CapacityManagerDimension](shapes-9.md#capacitymanagerdimension)> |  | The available dimension combinations that have data within the specified time range and filters. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

### `GetCapacityManagerMonitoredTagKeys`

- Retrieves the tag keys that are currently being monitored by EC2 Capacity Manager. Monitored tag keys are included as dimensions in capacity metric data, enabling you to group and filter metrics by tag values.
- HTTP: `POST /` with `Action=GetCapacityManagerMonitoredTagKeys`
- CLI: `aws ec2 get-capacity-manager-monitored-tag-keys`
- boto3: `get_capacity_manager_monitored_tag_keys` (client `ec2`)
- IAM actions: `ec2:GetCapacityManagerMonitoredTagKeys`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityManagerTagKeys`, pageSize `MaxResults`

Request (`GetCapacityManagerMonitoredTagKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. If not specified, up to 1000 results are returned. |
| `NextToken` | string | no |  | The token for the next page of results. Use the value returned from a previous call to retrieve additional results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetCapacityManagerMonitoredTagKeysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityManagerTagKeys` | list<[CapacityManagerMonitoredTagKey](shapes-1.md#capacitymanagermonitoredtagkey)> |  | The list of tag keys being monitored by Capacity Manager, including their current status and metadata. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

### `GetCapacityManagerSupportabilityScores`

- Scores how well each instance type and Availability Zone combination can support a capacity request, based on current Amazon EC2 capacity. The response includes a score for each combination and an aggregate score for all combinations in the request. This action doesn't launch or reserve instances, and a score doesn't guarantee that a later launch will succeed.<br>Call this action in the Region where you turned on Capacity Manager. A single request can include Availability Zones in any Region. Real-time supportability checks are available only to Amazon Web Services Support customers on the Unified Operations plan.<br>For more information, see [Check supportability](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-manager-supportability.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=GetCapacityManagerSupportabilityScores`
- CLI: `aws ec2 get-capacity-manager-supportability-scores`
- boto3: `get_capacity_manager_supportability_scores` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetCapacityManagerSupportabilityScoresRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MarketType` | [SupportabilityMarketType](shapes-10.md#supportabilitymarkettype) | yes |  | The capacity market to score. |
| `CapacityAmount` | integer | yes | range 1.. | The amount of capacity that you need, in the unit that you specify for `CapacityUnit`. Each score is relative to this amount. |
| `CapacityUnit` | [CapacityUnit](shapes-2.md#capacityunit) | yes |  | The unit for `CapacityAmount`. |
| `CapacityAvailabilityZoneIds` | list<string> | yes | length 0..10 | The IDs of the Availability Zones to score, such as `use1-az1`. You can specify Availability Zones in different Regions. You can specify up to 10 Availability Zones. |
| `InstanceTypes` | list<string> | no | length 0..50 | The instance types to score. You can specify up to 50 instance types.<br>Specify either `InstanceTypes` or `InstanceRequirementsWithMetadata`, but not both. |
| `InstanceRequirementsWithMetadata` | [InstanceRequirementsWithMetadataRequest](shapes-14.md#instancerequirementswithmetadatarequest) | no |  | The attributes that the instance types must have, such as vCPU and memory ranges. Capacity Manager resolves the attributes into matching instance types and scores each one.<br>Specify either `InstanceTypes` or `InstanceRequirementsWithMetadata`, but not both. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetCapacityManagerSupportabilityScoresResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AggregateScore` | [SupportabilityScore](shapes-10.md#supportabilityscore) |  | The score for all instance type and Availability Zone combinations in the request together. A `high` aggregate score with lower individual scores means that no single combination can support the full request, but the combinations together can. |
| `CapacityManagerSupportabilityScores` | list<[CapacityManagerSupportabilityScore](shapes-10.md#capacitymanagersupportabilityscore)> |  | The score for each instance type and Availability Zone combination in the request. |

### `GetCapacityReservationUsage`

- Gets usage information about a Capacity Reservation. If the Capacity Reservation is shared, it shows usage information for the Capacity Reservation owner and each Amazon Web Services account that is currently using the shared capacity. If the Capacity Reservation is not shared, it shows only the Capacity Reservation owner's usage.
- HTTP: `POST /` with `Action=GetCapacityReservationUsage`
- CLI: `aws ec2 get-capacity-reservation-usage`
- boto3: `get_capacity_reservation_usage` (client `ec2`)
- IAM actions: `ec2:GetCapacityReservationUsage`

Request (`GetCapacityReservationUsageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | yes |  | The ID of the Capacity Reservation. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetCapacityReservationUsageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `CapacityReservationId` | string |  | The ID of the Capacity Reservation. |
| `InstanceType` | string |  | The type of instance for which the Capacity Reservation reserves capacity. |
| `TotalInstanceCount` | integer |  | The number of instances for which the Capacity Reservation reserves capacity. |
| `AvailableInstanceCount` | integer |  | The remaining capacity. Indicates the number of instances that can be launched in the Capacity Reservation. |
| `State` | [CapacityReservationState](shapes-2.md#capacityreservationstate) |  | The current state of the Capacity Reservation. A Capacity Reservation can be in one of the following states:<br>- `active` - The capacity is available for use.<br>- `expired` - The Capacity Reservation expired automatically at the date and time specified in your reservation request. The reserved capacity is no longer available for your use.<br>- `cancelled` - The Capacity Reservation was canceled. The reserved capacity is no longer available for your use.<br>- `pending` - The Capacity Reservation request was successful but the capacity provisioning is still pending.<br>- `failed` - The Capacity Reservation request has failed. A request can fail due to request parameters that are not valid, capacity constraints, or instance limit constraints. You can view a failed request for 60 minutes.<br>- `scheduled` - (Future-dated Capacity Reservations) The future-dated Capacity Reservation request was approved and the Capacity Reservation is scheduled for delivery on the requested start date.<br>- `payment-pending` - (Capacity Blocks) The upfront payment has not been processed yet.<br>- `payment-failed` - (Capacity Blocks) The upfront payment was not processed in the 12-hour time frame. Your Capacity Block was released.<br>- `assessing` - (Future-dated Capacity Reservations) Amazon EC2 is assessing your request for a future-dated Capacity Reservation.<br>- `delayed` - (Future-dated Capacity Reservations) Amazon EC2 encountered a delay in provisioning the requested future-dated Capacity Reservation. Amazon EC2 is unable to deliver the requested capacity by the requested start date and time.<br>- `unsupported` - (Future-dated Capacity Reservations) Amazon EC2 can't support the future-dated Capacity Reservation request due to capacity constraints. You can view unsupported requests for 30 days. The Capacity Reservation will not be delivered.<br>- `cancelling` - (Future-dated Capacity Reservations) The Capacity Reservation is being cancelled. Capacity has been released but charges continue for the commitment wind-down period. The reservation transitions to `cancelled` when the wind-down completes. |
| `InstanceUsages` | list<[InstanceUsage](shapes-6.md#instanceusage)> |  | Information about the Capacity Reservation usage. |
| `Interruptible` | boolean |  | Indicates whether the Capacity Reservation is interruptible, meaning instances may be terminated when the owner reclaims capacity. |
| `InterruptibleCapacityAllocation` | [InterruptibleCapacityAllocation](shapes-15.md#interruptiblecapacityallocation) |  | Information about the capacity allocated to the interruptible Capacity Reservation, including instance counts and allocation status. |
| `InterruptionInfo` | [InterruptionInfo](shapes-6.md#interruptioninfo) |  | Details about the interruption configuration and source reservation for interruptible Capacity Reservations. |

### `GetClientVpnEndpointAuthorizationPolicy`

- Describes the authorization policy for a Client VPN endpoint.
- HTTP: `POST /` with `Action=GetClientVpnEndpointAuthorizationPolicy`
- CLI: `aws ec2 get-client-vpn-endpoint-authorization-policy`
- boto3: `get_client_vpn_endpoint_authorization_policy` (client `ec2`)
- IAM actions: `ec2:GetClientVpnEndpointAuthorizationPolicy`

Request (`GetClientVpnEndpointAuthorizationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetClientVpnEndpointAuthorizationPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientVpnEndpointId` | string |  | The ID of the Client VPN endpoint. |
| `PolicyDocument` | string |  | The authorization policy document, written in the Cedar policy language. |
| `Description` | string |  | A brief description of the authorization policy. |
| `ShadowMode` | [ClientVpnAuthorizationPolicyShadowMode](shapes-2.md#clientvpnauthorizationpolicyshadowmode) |  | Specifies whether the authorization policy is evaluated in shadow mode. Possible values include:<br>- `enabled` - The authorization policy is evaluated and the results are logged, but access is not enforced.<br>- `disabled` - The authorization policy is enforced. |
| `Status` | [ClientVpnAuthorizationPolicyStatus](shapes-2.md#clientvpnauthorizationpolicystatus) |  | The current state of the authorization policy. |

### `GetCoipPoolUsage`

- Describes the allocations from the specified customer-owned address pool.
- HTTP: `POST /` with `Action=GetCoipPoolUsage`
- CLI: `aws ec2 get-coip-pool-usage`
- boto3: `get_coip_pool_usage` (client `ec2`)
- IAM actions: `ec2:GetCoipPoolUsage`

Request (`GetCoipPoolUsageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolId` | string | yes |  | The ID of the address pool. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `coip-address-usage.allocation-id` - The allocation ID of the address.<br>- `coip-address-usage.aws-account-id` - The ID of the Amazon Web Services account that is using the customer-owned IP address.<br>- `coip-address-usage.aws-service` - The Amazon Web Services service that is using the customer-owned IP address.<br>- `coip-address-usage.co-ip` - The customer-owned IP address. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetCoipPoolUsageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CoipPoolId` | string |  | The ID of the customer-owned address pool. |
| `CoipAddressUsages` | list<[CoipAddressUsage](shapes-2.md#coipaddressusage)> |  | Information about the address usage. |
| `LocalGatewayRouteTableId` | string |  | The ID of the local gateway route table. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetConsoleOutput`

- Gets the console output for the specified instance. For Linux instances, the instance console output displays the exact console output that would normally be displayed on a physical monitor attached to a computer. For Windows instances, the instance console output includes the last three system event log errors.<br>For more information, see [Instance console output](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-console.html#instance-console-console-output) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=GetConsoleOutput`
- CLI: `aws ec2 get-console-output`
- boto3: `get_console_output` (client `ec2`)
- IAM actions: `ec2:GetConsoleOutput`

Request (`GetConsoleOutputRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance. |
| `Latest` | boolean | no |  | When enabled, retrieves the latest console output for the instance.<br>Default: disabled (`false`) |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetConsoleOutputResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceId` | string |  | The ID of the instance. |
| `Timestamp` | timestamp |  | The time at which the output was last updated. |
| `Output` | string |  | The console output, base64-encoded. If you are using a command line tool, the tool decodes the output for you. |

Example from the model (`smithy.api#examples` of `GetConsoleOutput`, lines 75338-75349 of the model file, verbatim): To get the console output

```json
          {
            "title": "To get the console output",
            "documentation": "This example gets the console output for the specified instance.",
            "input": {
              "InstanceId": "i-1234567890abcdef0"
            },
            "output": {
              "InstanceId": "i-1234567890abcdef0",
              "Output": "...",
              "Timestamp": "2018-05-25T21:23:53.000Z"
            }
          }
```

### `GetConsoleScreenshot`

- Retrieve a JPG-format screenshot of a running instance to help with troubleshooting.<br>The returned content is Base64-encoded.<br>For more information, see [Instance console output](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/troubleshoot-unreachable-instance.html#instance-console-console-output) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=GetConsoleScreenshot`
- CLI: `aws ec2 get-console-screenshot`
- boto3: `get_console_screenshot` (client `ec2`)
- IAM actions: `ec2:GetConsoleScreenshot`

Request (`GetConsoleScreenshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceId` | string | yes |  | The ID of the instance. |
| `WakeUp` | boolean | no |  | When set to `true`, acts as keystroke input and wakes up an instance that's in standby or "sleep" mode. |

Response (`GetConsoleScreenshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageData` | string |  | The data that comprises the image. |
| `InstanceId` | string |  | The ID of the instance. |

### `GetDeclarativePoliciesReportSummary`

- Retrieves a summary of the account status report.<br>To view the full report, download it from the Amazon S3 bucket where it was saved. Reports are accessible only when they have the `complete` status. Reports with other statuses (`running`, `cancelled`, or `error`) are not available in the S3 bucket. For more information about downloading objects from an S3 bucket, see [Downloading objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.html) in the Amazon Simple Storage Service User Guide.<br>For more information, see [Generating the account status report for declarative policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative_status-report.html) in the Amazon Web Services Organizations User Guide.
- HTTP: `POST /` with `Action=GetDeclarativePoliciesReportSummary`
- CLI: `aws ec2 get-declarative-policies-report-summary`
- boto3: `get_declarative_policies_report_summary` (client `ec2`)
- IAM actions: `ec2:GetDeclarativePoliciesReportSummary`

Request (`GetDeclarativePoliciesReportSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ReportId` | string | yes |  | The ID of the report. |

Response (`GetDeclarativePoliciesReportSummaryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReportId` | string |  | The ID of the report. |
| `S3Bucket` | string |  | The name of the Amazon S3 bucket where the report is located. |
| `S3Prefix` | string |  | The prefix for your S3 object. |
| `TargetId` | string |  | The root ID, organizational unit ID, or account ID.<br>Format:<br>- For root: `r-ab12`<br>- For OU: `ou-ab12-cdef1234`<br>- For account: `123456789012` |
| `StartTime` | timestamp |  | The time when the report generation started. |
| `EndTime` | timestamp |  | The time when the report generation ended. |
| `NumberOfAccounts` | integer |  | The total number of accounts associated with the specified `targetId`. |
| `NumberOfFailedAccounts` | integer |  | The number of accounts where attributes could not be retrieved in any Region. |
| `AttributeSummaries` | list<[AttributeSummary](shapes-9.md#attributesummary)> |  | The attributes described in the report. |

### `GetDefaultCreditSpecification`

- Describes the default credit option for CPU usage of a burstable performance instance family.<br>For more information, see [Burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=GetDefaultCreditSpecification`
- CLI: `aws ec2 get-default-credit-specification`
- boto3: `get_default_credit_specification` (client `ec2`)
- IAM actions: `ec2:GetDefaultCreditSpecification`

Request (`GetDefaultCreditSpecificationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceFamily` | [UnlimitedSupportedInstanceFamily](shapes-13.md#unlimitedsupportedinstancefamily) | yes |  | The instance family. |

Response (`GetDefaultCreditSpecificationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceFamilyCreditSpecification` | [InstanceFamilyCreditSpecification](shapes-13.md#instancefamilycreditspecification) |  | The default credit option for CPU usage of the instance family. |

### `GetEbsDefaultKmsKeyId`

- Describes the default KMS key for EBS encryption by default for your account in this Region.<br>For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=GetEbsDefaultKmsKeyId`
- CLI: `aws ec2 get-ebs-default-kms-key-id`
- boto3: `get_ebs_default_kms_key_id` (client `ec2`)
- IAM actions: `ec2:GetEbsDefaultKmsKeyId`

Request (`GetEbsDefaultKmsKeyIdRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetEbsDefaultKmsKeyIdResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KmsKeyId` | string |  | The Amazon Resource Name (ARN) of the default KMS key for encryption by default. |

### `GetEbsEncryptionByDefault`

- Describes whether EBS encryption by default is enabled for your account in the current Region.<br>For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=GetEbsEncryptionByDefault`
- CLI: `aws ec2 get-ebs-encryption-by-default`
- boto3: `get_ebs_encryption_by_default` (client `ec2`)
- IAM actions: `ec2:GetEbsEncryptionByDefault`

Request (`GetEbsEncryptionByDefaultRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetEbsEncryptionByDefaultResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EbsEncryptionByDefault` | boolean |  | Indicates whether encryption by default is enabled. |
| `SseType` | [SSEType](shapes-9.md#ssetype) |  | Reserved for future use. |

### `GetEnabledIpamPolicy`

- Gets the enabled IPAM policy.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations.
- HTTP: `POST /` with `Action=GetEnabledIpamPolicy`
- CLI: `aws ec2 get-enabled-ipam-policy`
- boto3: `get_enabled_ipam_policy` (client `ec2`)
- IAM actions: `ec2:GetEnabledIpamPolicy`

Request (`GetEnabledIpamPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetEnabledIpamPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPolicyEnabled` | boolean |  | Indicates whether the IPAM policy is enabled. |
| `IpamPolicyId` | string |  | The ID of the enabled IPAM policy. |
| `ManagedBy` | [IpamPolicyManagedBy](shapes-6.md#ipampolicymanagedby) |  | The entity that manages the IPAM policy. |

### `GetFlowLogsIntegrationTemplate`

- Generates a CloudFormation template that streamlines and automates the integration of VPC flow logs with Amazon Athena. This make it easier for you to query and gain insights from VPC flow logs data. Based on the information that you provide, we configure resources in the template to do the following:<br>- Create a table in Athena that maps fields to a custom log format<br>- Create a Lambda function that updates the table with new partitions on a daily, weekly, or monthly basis<br>- Create a table partitioned between two timestamps in the past<br>- Create a set of named queries in Athena that you can use to get started quickly<br>Note:<br>`GetFlowLogsIntegrationTemplate` does not support integration between Amazon Web Services Transit Gateway Flow Logs or Amazon Web Services Cloud WAN Flow Logs and Amazon Athena.
- HTTP: `POST /` with `Action=GetFlowLogsIntegrationTemplate`
- CLI: `aws ec2 get-flow-logs-integration-template`
- boto3: `get_flow_logs_integration_template` (client `ec2`)
- IAM actions: `ec2:GetFlowLogsIntegrationTemplate`

Request (`GetFlowLogsIntegrationTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `FlowLogId` | string | yes |  | The ID of the flow log. |
| `ConfigDeliveryS3DestinationArn` | string | yes |  | To store the CloudFormation template in Amazon S3, specify the location in Amazon S3. |
| `IntegrateServices` | [IntegrateServices](shapes-8.md#integrateservices) | yes |  | Information about the service integration. |

Response (`GetFlowLogsIntegrationTemplateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Result` | string |  | The generated CloudFormation template. |

### `GetGroupsForCapacityReservation`

- Lists the resource groups to which a Capacity Reservation has been added.
- HTTP: `POST /` with `Action=GetGroupsForCapacityReservation`
- CLI: `aws ec2 get-groups-for-capacity-reservation`
- boto3: `get_groups_for_capacity_reservation` (client `ec2`)
- IAM actions: `ec2:GetGroupsForCapacityReservation`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CapacityReservationGroups`, pageSize `MaxResults`

Request (`GetGroupsForCapacityReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | yes |  | The ID of the Capacity Reservation. If you specify a Capacity Reservation that is shared with you, the operation returns only Capacity Reservation groups that you own. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetGroupsForCapacityReservationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `CapacityReservationGroups` | list<[CapacityReservationGroup](shapes-1.md#capacityreservationgroup)> |  | Information about the resource groups to which the Capacity Reservation has been added. |

### `GetHostReservationPurchasePreview`

- Preview a reservation purchase with configurations that match those of your Dedicated Host. You must have active Dedicated Hosts in your account before you purchase a reservation.<br>This is a preview of the PurchaseHostReservation action and does not result in the offering being purchased.
- HTTP: `POST /` with `Action=GetHostReservationPurchasePreview`
- CLI: `aws ec2 get-host-reservation-purchase-preview`
- boto3: `get_host_reservation_purchase_preview` (client `ec2`)
- IAM actions: `ec2:GetHostReservationPurchasePreview`

Request (`GetHostReservationPurchasePreviewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostIdSet` | list<string> | yes |  | The IDs of the Dedicated Hosts with which the reservation is associated. |
| `OfferingId` | string | yes |  | The offering ID of the reservation. |

Response (`GetHostReservationPurchasePreviewResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CurrencyCode` | [CurrencyCodeValues](shapes-2.md#currencycodevalues) |  | The currency in which the `totalUpfrontPrice` and `totalHourlyPrice` amounts are specified. At this time, the only supported currency is `USD`. |
| `Purchase` | list<[Purchase](shapes-8.md#purchase)> |  | The purchase information of the Dedicated Host reservation and the Dedicated Hosts associated with it. |
| `TotalHourlyPrice` | string |  | The potential total hourly price of the reservation per hour. |
| `TotalUpfrontPrice` | string |  | The potential total upfront price. This is billed immediately. |

### `GetImageAncestry`

- Retrieves the ancestry chain of the specified AMI, tracing its lineage back to the root AMI. For more information, see [AMI ancestry](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-ancestry.html) in Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=GetImageAncestry`
- CLI: `aws ec2 get-image-ancestry`
- boto3: `get_image_ancestry` (client `ec2`)
- IAM actions: `ec2:GetImageAncestry`

Request (`GetImageAncestryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI whose ancestry you want to trace. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetImageAncestryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageAncestryEntries` | list<[ImageAncestryEntry](shapes-4.md#imageancestryentry)> |  | A list of entries in the AMI ancestry chain, from the specified AMI to the root AMI. |

### `GetImageBlockPublicAccessState`

- Gets the current state of block public access for AMIs at the account level in the specified Amazon Web Services Region.<br>For more information, see [Block public access to your AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-public-access-to-amis.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=GetImageBlockPublicAccessState`
- CLI: `aws ec2 get-image-block-public-access-state`
- boto3: `get_image_block_public_access_state` (client `ec2`)
- IAM actions: `ec2:GetImageBlockPublicAccessState`

Request (`GetImageBlockPublicAccessStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetImageBlockPublicAccessStateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageBlockPublicAccessState` | string |  | The current state of block public access for AMIs at the account level in the specified Amazon Web Services Region.<br>Possible values:<br>- `block-new-sharing` - Any attempt to publicly share your AMIs in the specified Region is blocked.<br>- `unblocked` - Your AMIs in the specified Region can be publicly shared. |
| `ManagedBy` | [ManagedBy](shapes-7.md#managedby) |  | The entity that manages the state for block public access for AMIs. Possible values include:<br>- `account` - The state is managed by the account.<br>- `declarative-policy` - The state is managed by a declarative policy and can't be modified by the account. |

### `GetImageFindings`

- Describes the Amazon Inspector vulnerability findings for the specified AMI.<br>You can get findings for AMIs that you own, AMIs that are shared with you, and public AMIs. Amazon Inspector returns findings only for AMIs that it has scanned.
- HTTP: `POST /` with `Action=GetImageFindings`
- CLI: `aws ec2 get-image-findings`
- boto3: `get_image_findings` (client `ec2`)
- IAM actions: `ec2:GetImageFindings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ImageFindings`, pageSize `MaxResults`

Request (`GetImageFindingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetImageFindingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageFindings` | list<[ImageFinding](shapes-10.md#imagefinding)> |  | The Amazon Inspector findings for the AMI. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `GetInstanceMetadataDefaults`

- Gets the default instance metadata service (IMDS) settings that are set at the account level in the specified Amazon Web Services Region.<br>For more information, see [Order of precedence for instance metadata options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html#instance-metadata-options-order-of-precedence) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=GetInstanceMetadataDefaults`
- CLI: `aws ec2 get-instance-metadata-defaults`
- boto3: `get_instance_metadata_defaults` (client `ec2`)
- IAM actions: `ec2:GetInstanceMetadataDefaults`

Request (`GetInstanceMetadataDefaultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetInstanceMetadataDefaultsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountLevel` | [InstanceMetadataDefaultsResponse](shapes-7.md#instancemetadatadefaultsresponse) |  | The account-level default IMDS settings. |

### `GetInstanceTpmEkPub`

- Gets the public endorsement key associated with the Nitro Trusted Platform Module (NitroTPM) for the specified instance.
- HTTP: `POST /` with `Action=GetInstanceTpmEkPub`
- CLI: `aws ec2 get-instance-tpm-ek-pub`
- boto3: `get_instance_tpm_ek_pub` (client `ec2`)
- IAM actions: `ec2:GetInstanceTpmEkPub`

Request (`GetInstanceTpmEkPubRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance for which to get the public endorsement key. |
| `KeyType` | [EkPubKeyType](shapes-3.md#ekpubkeytype) | yes |  | The required public endorsement key type. |
| `KeyFormat` | [EkPubKeyFormat](shapes-3.md#ekpubkeyformat) | yes |  | The required public endorsement key format. Specify `der` for a DER-encoded public key that is compatible with OpenSSL. Specify `tpmt` for a TPM 2.0 format that is compatible with tpm2-tools. The returned key is base64 encoded. |
| `DryRun` | boolean | no |  | Specify this parameter to verify whether the request will succeed, without actually making the request. If the request will succeed, the response is `DryRunOperation`. Otherwise, the response is `UnauthorizedOperation`. |

Response (`GetInstanceTpmEkPubResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceId` | string |  | The ID of the instance. |
| `KeyType` | [EkPubKeyType](shapes-3.md#ekpubkeytype) |  | The public endorsement key type. |
| `KeyFormat` | [EkPubKeyFormat](shapes-3.md#ekpubkeyformat) |  | The public endorsement key format. |
| `KeyValue` | string | sensitive | The public endorsement key material. |

### `GetInstanceTypesFromInstanceRequirements`

- Returns a list of instance types with the specified instance attributes. You can use the response to preview the instance types without launching instances. Note that the response does not consider capacity.<br>When you specify multiple parameters, you get instance types that satisfy all of the specified parameters. If you specify multiple values for a parameter, you get instance types that satisfy any of the specified values.<br>For more information, see [Preview instance types with specified attributes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-attribute-based-instance-type-selection.html#ec2fleet-get-instance-types-from-instance-requirements), [Specify attributes for instance type selection for EC2 Fleet or Spot Fleet](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-attribute-based-instance-type-selection.html), and [Spot placement score](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-placement-score.html) in the Amazon EC2 User Guide, and [Creating mixed instance groups using attribute-based instance type selection](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-asg-instance-type-requirements.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=GetInstanceTypesFromInstanceRequirements`
- CLI: `aws ec2 get-instance-types-from-instance-requirements`
- boto3: `get_instance_types_from_instance_requirements` (client `ec2`)
- IAM actions: `ec2:GetInstanceTypesFromInstanceRequirements`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstanceTypes`, pageSize `MaxResults`

Request (`GetInstanceTypesFromInstanceRequirementsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ArchitectureTypes` | list<[ArchitectureType](shapes-1.md#architecturetype)> | yes | length 0..3 | The processor architecture type. |
| `VirtualizationTypes` | list<[VirtualizationType](shapes-14.md#virtualizationtype)> | yes | length 0..2 | The virtualization type. |
| `InstanceRequirements` | [InstanceRequirementsRequest](shapes-13.md#instancerequirementsrequest) | yes |  | The attributes required for the instance types. |
| `MaxResults` | integer | no |  | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `Context` | string | no |  | Reserved. |

Response (`GetInstanceTypesFromInstanceRequirementsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceTypes` | list<[InstanceTypeInfoFromInstanceRequirements](shapes-6.md#instancetypeinfofrominstancerequirements)> |  | The instance types with the specified instance attributes. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `GetInstanceUefiData`

- A binary representation of the UEFI variable store. Only non-volatile variables are stored. This is a base64 encoded and zlib compressed binary value that must be properly encoded.<br>When you use [register-image](https://docs.aws.amazon.com/cli/latest/reference/ec2/register-image.html) to create an AMI, you can create an exact copy of your variable store by passing the UEFI data in the `UefiData` parameter. You can modify the UEFI data by using the [python-uefivars tool](https://github.com/awslabs/python-uefivars) on GitHub. You can use the tool to convert the UEFI data into a human-readable format (JSON), which you can inspect and modify, and then convert back into the binary format to use with register-image.<br>For more information, see [UEFI Secure Boot](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/uefi-secure-boot.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=GetInstanceUefiData`
- CLI: `aws ec2 get-instance-uefi-data`
- boto3: `get_instance_uefi_data` (client `ec2`)
- IAM actions: `ec2:GetInstanceUefiData`

Request (`GetInstanceUefiDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance from which to retrieve the UEFI data. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetInstanceUefiDataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceId` | string |  | The ID of the instance from which to retrieve the UEFI data. |
| `UefiData` | string | sensitive | Base64 representation of the non-volatile UEFI variable store. |

### `GetIpamAddressHistory`

- Retrieve historical information about a CIDR within an IPAM scope. For more information, see [View the history of IP addresses](https://docs.aws.amazon.com/vpc/latest/ipam/view-history-cidr-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=GetIpamAddressHistory`
- CLI: `aws ec2 get-ipam-address-history`
- boto3: `get_ipam_address_history` (client `ec2`)
- IAM actions: `ec2:GetIpamAddressHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `HistoryRecords`, pageSize `MaxResults`

Request (`GetIpamAddressHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Cidr` | string | yes |  | The CIDR you want the history of. The CIDR can be an IPv4 or IPv6 IP address range. If you enter a /16 IPv4 CIDR, you will get records that match it exactly. You will not get records for any subnets within the /16 CIDR. |
| `IpamScopeId` | string | yes |  | The ID of the IPAM scope that the CIDR is in. |
| `VpcId` | string | no |  | The ID of the VPC you want your history records filtered by. |
| `StartTime` | timestamp | no |  | The start of the time period for which you are looking for history. If you omit this option, it will default to the value of EndTime. |
| `EndTime` | timestamp | no |  | The end of the time period for which you are looking for history. If you omit this option, it will default to the current time. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of historical results you would like returned per page. Defaults to 100. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`GetIpamAddressHistoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HistoryRecords` | list<[IpamAddressHistoryRecord](shapes-6.md#ipamaddresshistoryrecord)> |  | A historical record for a CIDR within an IPAM scope. If the CIDR is associated with an EC2 instance, you will see an object in the response for the instance and one for the network interface. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetIpamDiscoveredAccounts`

- Gets IPAM discovered accounts. A discovered account is an Amazon Web Services account that is monitored under a resource discovery. If you have integrated IPAM with Amazon Web Services Organizations, all accounts in the organization are discovered accounts. Only the IPAM account can get all discovered accounts in the organization.
- HTTP: `POST /` with `Action=GetIpamDiscoveredAccounts`
- CLI: `aws ec2 get-ipam-discovered-accounts`
- boto3: `get_ipam_discovered_accounts` (client `ec2`)
- IAM actions: `ec2:GetIpamDiscoveredAccounts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamDiscoveredAccounts`, pageSize `MaxResults`

Request (`GetIpamDiscoveredAccountsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamResourceDiscoveryId` | string | yes |  | A resource discovery ID. |
| `DiscoveryRegion` | string | yes |  | The Amazon Web Services Region that the account information is returned from. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | Discovered account filters. |
| `NextToken` | string | no |  | Specify the pagination token from a previous request to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of discovered accounts to return in one page of results. |

Response (`GetIpamDiscoveredAccountsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamDiscoveredAccounts` | list<[IpamDiscoveredAccount](shapes-6.md#ipamdiscoveredaccount)> |  | Discovered accounts. |
| `NextToken` | string |  | Specify the pagination token from a previous request to retrieve the next page of results. |

### `GetIpamDiscoveredPublicAddresses`

- Gets the public IP addresses that have been discovered by IPAM.
- HTTP: `POST /` with `Action=GetIpamDiscoveredPublicAddresses`
- CLI: `aws ec2 get-ipam-discovered-public-addresses`
- boto3: `get_ipam_discovered_public_addresses` (client `ec2`)
- IAM actions: `ec2:GetIpamDiscoveredPublicAddresses`

Request (`GetIpamDiscoveredPublicAddressesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamResourceDiscoveryId` | string | yes |  | An IPAM resource discovery ID. |
| `AddressRegion` | string | yes |  | The Amazon Web Services Region for the IP address. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | Filters. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of IPAM discovered public addresses to return in one page of results. |

Response (`GetIpamDiscoveredPublicAddressesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamDiscoveredPublicAddresses` | list<[IpamDiscoveredPublicAddress](shapes-6.md#ipamdiscoveredpublicaddress)> |  | IPAM discovered public addresses. |
| `OldestSampleTime` | timestamp |  | The oldest successful resource discovery time. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetIpamDiscoveredResourceCidrs`

- Returns the resource CIDRs that are monitored as part of a resource discovery. A discovered resource is a resource CIDR monitored under a resource discovery. The following resources can be discovered: VPCs, Public IPv4 pools, VPC subnets, and Elastic IP addresses.
- HTTP: `POST /` with `Action=GetIpamDiscoveredResourceCidrs`
- CLI: `aws ec2 get-ipam-discovered-resource-cidrs`
- boto3: `get_ipam_discovered_resource_cidrs` (client `ec2`)
- IAM actions: `ec2:GetIpamDiscoveredResourceCidrs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamDiscoveredResourceCidrs`, pageSize `MaxResults`

Request (`GetIpamDiscoveredResourceCidrsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamResourceDiscoveryId` | string | yes |  | A resource discovery ID. |
| `ResourceRegion` | string | yes |  | A resource Region. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | Filters. |
| `NextToken` | string | no |  | Specify the pagination token from a previous request to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of discovered resource CIDRs to return in one page of results. |

Response (`GetIpamDiscoveredResourceCidrsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamDiscoveredResourceCidrs` | list<[IpamDiscoveredResourceCidr](shapes-6.md#ipamdiscoveredresourcecidr)> |  | Discovered resource CIDRs. |
| `NextToken` | string |  | Specify the pagination token from a previous request to retrieve the next page of results. |

### `GetIpamDiscoveredRoutes`

- Retrieves Border Gateway Protocol (BGP) routes discovered by IPAM resource discovery for a specified Region. Use this operation to view the Bring Your Own IP (BYOIP) address ranges that are currently advertised through BGP. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `Action=GetIpamDiscoveredRoutes`
- CLI: `aws ec2 get-ipam-discovered-routes`
- boto3: `get_ipam_discovered_routes` (client `ec2`)
- IAM actions: `ec2:GetIpamDiscoveredRoutes`

Request (`GetIpamDiscoveredRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamResourceDiscoveryId` | string | yes |  | The ID of the IPAM resource discovery. |
| `ResourceRegion` | string | yes |  | The Amazon Web Services Region to retrieve discovered routes for. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to apply to the results. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. If not specified, all available results are returned. To retrieve the remaining results, make another call with the returned `nextToken` value. |

Response (`GetIpamDiscoveredRoutesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamDiscoveredRoutes` | list<[IpamDiscoveredRoute](shapes-6.md#ipamdiscoveredroute)> |  | The discovered BGP routes. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. |

### `GetIpamInternetRegistryAssociationAsns`

- Retrieves Autonomous System Numbers (ASNs) registered with an internet registry for an IPAM internet registry association. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `Action=GetIpamInternetRegistryAssociationAsns`
- CLI: `aws ec2 get-ipam-internet-registry-association-asns`
- boto3: `get_ipam_internet_registry_association_asns` (client `ec2`)
- IAM actions: `ec2:GetIpamInternetRegistryAssociationAsns`

Request (`GetIpamInternetRegistryAssociationAsnsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamInternetRegistryAssociationId` | string | yes |  | The ID of the IPAM internet registry association. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. If not specified, all available results are returned. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to apply to the results. |

Response (`GetIpamInternetRegistryAssociationAsnsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. |
| `IpamInternetRegistryAssociationAsns` | list<[IpamInternetRegistryAssociationAsn](shapes-6.md#ipaminternetregistryassociationasn)> |  | The ASNs registered with the internet registry. |

### `GetIpamInternetRegistryAssociationCidrs`

- Retrieves IP address CIDRs registered with an internet registry for an IPAM internet registry association. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `Action=GetIpamInternetRegistryAssociationCidrs`
- CLI: `aws ec2 get-ipam-internet-registry-association-cidrs`
- boto3: `get_ipam_internet_registry_association_cidrs` (client `ec2`)
- IAM actions: `ec2:GetIpamInternetRegistryAssociationCidrs`

Request (`GetIpamInternetRegistryAssociationCidrsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamInternetRegistryAssociationId` | string | yes |  | The ID of the IPAM internet registry association. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. If not specified, all available results are returned. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to apply to the results. |

Response (`GetIpamInternetRegistryAssociationCidrsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. |
| `IpamInternetRegistryAssociationCidrs` | list<[IpamInternetRegistryAssociationCidr](shapes-6.md#ipaminternetregistryassociationcidr)> |  | The CIDRs registered with the internet registry. |

### `GetIpamPolicyAllocationRules`

- Gets the allocation rules for an IPAM policy.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations.<br>Allocation rules are optional configurations within an IPAM policy that map Amazon Web Services resource types to specific IPAM pools. If no rules are defined, the resource types default to using Amazon-provided IP addresses.
- HTTP: `POST /` with `Action=GetIpamPolicyAllocationRules`
- CLI: `aws ec2 get-ipam-policy-allocation-rules`
- boto3: `get_ipam_policy_allocation_rules` (client `ec2`)
- IAM actions: `ec2:GetIpamPolicyAllocationRules`

Request (`GetIpamPolicyAllocationRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPolicyId` | string | yes |  | The ID of the IPAM policy for which to get allocation rules. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters for the allocation rules. |
| `Locale` | string | no |  | The locale for which to get the allocation rules. |
| `ResourceType` | [IpamPolicyResourceType](shapes-6.md#ipampolicyresourcetype) | no |  | The resource type for which to get the allocation rules.<br>The Amazon Web Services service or resource type that can use IP addresses through IPAM policies. Supported services and resource types include:<br>- Elastic IP addresses<br>- Application Load Balancers<br>- Amazon RDS<br>- NAT gateways in regional availability mode<br>- Lambda Network Connector<br>- Automated Internet Firewall |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`GetIpamPolicyAllocationRulesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPolicyDocuments` | list<[IpamPolicyDocument](shapes-6.md#ipampolicydocument)> |  | The IPAM policy documents containing the allocation rules.<br>Allocation rules are optional configurations within an IPAM policy that map Amazon Web Services resource types to specific IPAM pools. If no rules are defined, the resource types default to using Amazon-provided IP addresses. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. |

### `GetIpamPolicyOrganizationTargets`

- Gets the Amazon Web Services Organizations targets for an IPAM policy.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations.<br>A target can be an individual Amazon Web Services account or an entity within an Amazon Web Services Organization to which an IPAM policy can be applied.
- HTTP: `POST /` with `Action=GetIpamPolicyOrganizationTargets`
- CLI: `aws ec2 get-ipam-policy-organization-targets`
- boto3: `get_ipam_policy_organization_targets` (client `ec2`)
- IAM actions: `ec2:GetIpamPolicyOrganizationTargets`

Request (`GetIpamPolicyOrganizationTargetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `IpamPolicyId` | string | yes |  | The ID of the IPAM policy for which to get Amazon Web Services Organizations targets. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters for the Amazon Web Services Organizations targets. |

Response (`GetIpamPolicyOrganizationTargetsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationTargets` | list<[IpamPolicyOrganizationTarget](shapes-6.md#ipampolicyorganizationtarget)> |  | The IDs of the Amazon Web Services Organizations targets.<br>A target can be an individual Amazon Web Services account or an entity within an Amazon Web Services Organization to which an IPAM policy can be applied. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. |

### `GetIpamPoolAllocations`

- Get a list of all the CIDR allocations in an IPAM pool. The Region you use should be the IPAM pool locale. The locale is the Amazon Web Services Region where this IPAM pool is available for allocations.<br>Note:<br>If you use this action after [AllocateIpamPoolCidr](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_AllocateIpamPoolCidr.html) or [ReleaseIpamPoolAllocation](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ReleaseIpamPoolAllocation.html), note that all EC2 API actions follow an [eventual consistency](https://docs.aws.amazon.com/ec2/latest/devguide/eventual-consistency.html) model.
- HTTP: `POST /` with `Action=GetIpamPoolAllocations`
- CLI: `aws ec2 get-ipam-pool-allocations`
- boto3: `get_ipam_pool_allocations` (client `ec2`)
- IAM actions: `ec2:GetIpamPoolAllocations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamPoolAllocations`, pageSize `MaxResults`

Request (`GetIpamPoolAllocationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPoolId` | string | yes |  | The ID of the IPAM pool you want to see the allocations for. |
| `IpamPoolAllocationId` | string | no |  | The ID of the allocation. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters for the request. For more information about filtering, see [Filtering CLI output](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-filter.html). |
| `MaxResults` | integer | no | range 1000..100000 | The maximum number of results you would like returned per page. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`GetIpamPoolAllocationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPoolAllocations` | list<[IpamPoolAllocation](shapes-11.md#ipampoolallocation)> |  | The IPAM pool allocations you want information on. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetIpamPoolCidrs`

- Get the CIDRs provisioned to an IPAM pool.
- HTTP: `POST /` with `Action=GetIpamPoolCidrs`
- CLI: `aws ec2 get-ipam-pool-cidrs`
- boto3: `get_ipam_pool_cidrs` (client `ec2`)
- IAM actions: `ec2:GetIpamPoolCidrs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamPoolCidrs`, pageSize `MaxResults`

Request (`GetIpamPoolCidrsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPoolId` | string | yes |  | The ID of the IPAM pool you want the CIDR for. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters for the request. For more information about filtering, see [Filtering CLI output](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-filter.html). |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`GetIpamPoolCidrsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPoolCidrs` | list<[IpamPoolCidr](shapes-6.md#ipampoolcidr)> |  | Information about the CIDRs provisioned to an IPAM pool. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetIpamPrefixListResolverRules`

- Retrieves the CIDR selection rules for an IPAM prefix list resolver. Use this operation to view the business logic that determines which CIDRs are selected for synchronization with prefix lists.
- HTTP: `POST /` with `Action=GetIpamPrefixListResolverRules`
- CLI: `aws ec2 get-ipam-prefix-list-resolver-rules`
- boto3: `get_ipam_prefix_list_resolver_rules` (client `ec2`)
- IAM actions: `ec2:GetIpamPrefixListResolverRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Rules`, pageSize `MaxResults`

Request (`GetIpamPrefixListResolverRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPrefixListResolverId` | string | yes |  | The ID of the IPAM prefix list resolver whose rules you want to retrieve. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to limit the results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`GetIpamPrefixListResolverRulesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rules` | list<[IpamPrefixListResolverRule](shapes-6.md#ipamprefixlistresolverrule)> |  | The CIDR selection rules for the IPAM prefix list resolver. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetIpamPrefixListResolverVersionEntries`

- Retrieves the CIDR entries for a specific version of an IPAM prefix list resolver. This shows the actual CIDRs that were selected and synchronized at a particular point in time.
- HTTP: `POST /` with `Action=GetIpamPrefixListResolverVersionEntries`
- CLI: `aws ec2 get-ipam-prefix-list-resolver-version-entries`
- boto3: `get_ipam_prefix_list_resolver_version_entries` (client `ec2`)
- IAM actions: `ec2:GetIpamPrefixListResolverVersionEntries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Entries`, pageSize `MaxResults`

Request (`GetIpamPrefixListResolverVersionEntriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPrefixListResolverId` | string | yes |  | The ID of the IPAM prefix list resolver whose version entries you want to retrieve. |
| `IpamPrefixListResolverVersion` | long | yes |  | The version number of the resolver for which to retrieve CIDR entries. If not specified, the latest version is used. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`GetIpamPrefixListResolverVersionEntriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Entries` | list<[IpamPrefixListResolverVersionEntry](shapes-6.md#ipamprefixlistresolverversionentry)> |  | The CIDR entries for the specified resolver version. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetIpamPrefixListResolverVersions`

- Retrieves version information for an IPAM prefix list resolver.<br>Each version is a snapshot of what CIDRs matched your rules at that moment in time. The version number increments every time the CIDR list changes due to infrastructure changes.<br>Version example:<br>Initial State (Version 1)<br>Production environment:<br>- vpc-prod-web (10.1.0.0/16) - tagged env=prod<br>- vpc-prod-db (10.2.0.0/16) - tagged env=prod<br>Resolver rule: Include all VPCs tagged env=prod<br>Version 1 CIDRs: 10.1.0.0/16, 10.2.0.0/16<br>Infrastructure Change (Version 2)<br>New VPC added:<br>- vpc-prod-api (10.3.0.0/16) - tagged env=prod<br>IPAM automatically detects the change and creates a new version.<br>Version 2 CIDRs: 10.1.0.0/16, 10.2.0.0/16, 10.3.0.0/16
- HTTP: `POST /` with `Action=GetIpamPrefixListResolverVersions`
- CLI: `aws ec2 get-ipam-prefix-list-resolver-versions`
- boto3: `get_ipam_prefix_list_resolver_versions` (client `ec2`)
- IAM actions: `ec2:GetIpamPrefixListResolverVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamPrefixListResolverVersions`, pageSize `MaxResults`

Request (`GetIpamPrefixListResolverVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPrefixListResolverId` | string | yes |  | The ID of the IPAM prefix list resolver whose versions you want to retrieve. |
| `IpamPrefixListResolverVersions` | list<long> | no |  | Specific version numbers to retrieve. If not specified, all versions are returned. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to limit the results. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`GetIpamPrefixListResolverVersionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPrefixListResolverVersions` | list<[IpamPrefixListResolverVersion](shapes-6.md#ipamprefixlistresolverversion)> |  | Information about the IPAM prefix list resolver versions. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetIpamResourceCidrs`

- Returns resource CIDRs managed by IPAM in a given scope. If an IPAM is associated with more than one resource discovery, the resource CIDRs across all of the resource discoveries is returned. A resource discovery is an IPAM component that enables IPAM to manage and monitor resources that belong to the owning account.
- HTTP: `POST /` with `Action=GetIpamResourceCidrs`
- CLI: `aws ec2 get-ipam-resource-cidrs`
- boto3: `get_ipam_resource_cidrs` (client `ec2`)
- IAM actions: `ec2:GetIpamResourceCidrs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamResourceCidrs`, pageSize `MaxResults`

Request (`GetIpamResourceCidrsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters for the request. For more information about filtering, see [Filtering CLI output](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-filter.html). |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token for the next page of results. |
| `IpamScopeId` | string | yes |  | The ID of the scope that the resource is in. |
| `IpamPoolId` | string | no |  | The ID of the IPAM pool that the resource is in. |
| `ResourceId` | string | no |  | The ID of the resource. |
| `ResourceType` | [IpamResourceType](shapes-6.md#ipamresourcetype) | no |  | The resource type. |
| `ResourceTag` | [RequestIpamResourceTag](shapes-9.md#requestipamresourcetag) | no |  | The resource tag. |
| `ResourceOwner` | string | no |  | The ID of the Amazon Web Services account that owns the resource. |

Response (`GetIpamResourceCidrsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `IpamResourceCidrs` | list<[IpamResourceCidr](shapes-6.md#ipamresourcecidr)> |  | The resource CIDRs. |

### `GetIpamRouteOriginAuthorizations`

- Retrieves the current Route Origin Authorizations (ROAs) published to the RPKI for an IPAM internet registry association. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `Action=GetIpamRouteOriginAuthorizations`
- CLI: `aws ec2 get-ipam-route-origin-authorizations`
- boto3: `get_ipam_route_origin_authorizations` (client `ec2`)
- IAM actions: `ec2:GetIpamRouteOriginAuthorizations`

Request (`GetIpamRouteOriginAuthorizationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamInternetRegistryAssociationId` | string | yes |  | The ID of the IPAM internet registry association. |
| `Cidr` | string | no |  | Filter results to a specific CIDR prefix. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. If not specified, all available results are returned. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`GetIpamRouteOriginAuthorizationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamRouteOriginAuthorizations` | list<[IpamRouteOriginAuthorizationInfo](shapes-6.md#ipamrouteoriginauthorizationinfo)> |  | The Route Origin Authorizations published to the RPKI. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. |

### `GetIpamRouteProtectionFindings`

- Retrieves route protection findings for an IPAM. Route protection findings show the Resource Public Key Infrastructure (RPKI) validation status of your Bring Your Own IP (BYOIP) routes. Findings identify routes that have valid, invalid, or unknown validation states. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `Action=GetIpamRouteProtectionFindings`
- CLI: `aws ec2 get-ipam-route-protection-findings`
- boto3: `get_ipam_route_protection_findings` (client `ec2`)
- IAM actions: `ec2:GetIpamRouteProtectionFindings`

Request (`GetIpamRouteProtectionFindingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamId` | string | yes |  | The ID of the IPAM to retrieve route protection findings for. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to apply to the results. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. If not specified, all available results are returned. To retrieve the remaining results, make another call with the returned `nextToken` value. |

Response (`GetIpamRouteProtectionFindingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamId` | string |  | The ID of the IPAM. |
| `RouteProtectionFindings` | list<[IpamRouteProtectionFinding](shapes-6.md#ipamrouteprotectionfinding)> |  | The route protection findings. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. |

### `GetIpamRoutingPolicyRegistrationDeltas`

- Retrieves the history of routing policy registration changes for an IPAM internet registry association. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `Action=GetIpamRoutingPolicyRegistrationDeltas`
- CLI: `aws ec2 get-ipam-routing-policy-registration-deltas`
- boto3: `get_ipam_routing_policy_registration_deltas` (client `ec2`)
- IAM actions: `ec2:GetIpamRoutingPolicyRegistrationDeltas`

Request (`GetIpamRoutingPolicyRegistrationDeltasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamInternetRegistryAssociationId` | string | yes |  | The ID of the IPAM internet registry association. |
| `DeltaId` | string | no |  | Filter results to a specific delta ID. |
| `StartTime` | timestamp | no |  | The start of the time range to filter deltas by. |
| `EndTime` | timestamp | no |  | The end of the time range to filter deltas by. |
| `ChronologicalOrder` | [ChronologicalOrder](shapes-2.md#chronologicalorder) | no |  | The chronological order to return results in. Valid values: `forward` \| `reverse`. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. If not specified, all available results are returned. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`GetIpamRoutingPolicyRegistrationDeltasResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamRoutingPolicyRegistrationDeltas` | list<[IpamRoutingPolicyRegistrationDelta](shapes-6.md#ipamroutingpolicyregistrationdelta)> |  | The routing policy registration deltas. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. |

### `GetIpamRoutingPolicyRegistrations`

- Retrieves routing policy registrations for an IPAM internet registry association. Each registration represents a Route Origin Authorization (ROA) that has been created or is pending publication to the RPKI. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `Action=GetIpamRoutingPolicyRegistrations`
- CLI: `aws ec2 get-ipam-routing-policy-registrations`
- boto3: `get_ipam_routing_policy_registrations` (client `ec2`)
- IAM actions: `ec2:GetIpamRoutingPolicyRegistrations`

Request (`GetIpamRoutingPolicyRegistrationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamInternetRegistryAssociationId` | string | yes |  | The ID of the IPAM internet registry association. |
| `Cidr` | string | no |  | Filter results to a specific CIDR prefix. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. If not specified, all available results are returned. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`GetIpamRoutingPolicyRegistrationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamRoutingPolicyRegistrations` | list<[IpamRoutingPolicyRegistration](shapes-6.md#ipamroutingpolicyregistration)> |  | The routing policy registrations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. |

### `GetLaunchTemplateData`

- Retrieves the configuration data of the specified instance. You can use this data to create a launch template.<br>This action calls on other describe actions to get instance information. Depending on your instance configuration, you may need to allow the following actions in your IAM policy: `DescribeSpotInstanceRequests`, `DescribeInstanceCreditSpecifications`, `DescribeVolumes`, and `DescribeInstanceAttribute`. Or, you can allow `describe*` depending on your instance requirements.
- HTTP: `POST /` with `Action=GetLaunchTemplateData`
- CLI: `aws ec2 get-launch-template-data`
- boto3: `get_launch_template_data` (client `ec2`)
- IAM actions: `ec2:GetLaunchTemplateData`

Request (`GetLaunchTemplateDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceId` | string | yes |  | The ID of the instance. |

Response (`GetLaunchTemplateDataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LaunchTemplateData` | [ResponseLaunchTemplateData](shapes-14.md#responselaunchtemplatedata) |  | The instance data. |

Example from the model (`smithy.api#examples` of `GetLaunchTemplateData`, lines 78182-78238 of the model file, verbatim): To get the launch template data for an instance 

```json
          {
            "title": "To get the launch template data for an instance ",
            "documentation": "This example gets the launch template data for the specified instance.",
            "input": {
              "InstanceId": "0123d646e8048babc"
            },
            "output": {
              "LaunchTemplateData": {
                "NetworkInterfaces": [
                  {
                    "DeviceIndex": 0,
                    "Groups": [
                      "sg-d14e1bb4"
                    ],
                    "Ipv6Addresses": [],
                    "AssociatePublicIpAddress": false,
                    "NetworkInterfaceId": "eni-4338b5a9",
                    "DeleteOnTermination": true,
                    "Description": "",
                    "PrivateIpAddress": "10.0.3.233",
                    "SubnetId": "subnet-5264e837",
                    "PrivateIpAddresses": [
                      {
                        "PrivateIpAddress": "10.0.3.233",
                        "Primary": true
                      }
                    ]
                  }
                ],
                "Placement": {
                  "GroupName": "",
                  "Tenancy": "default",
                  "AvailabilityZone": "us-east-2b"
                },
                "InstanceType": "t2.medium",
                "EbsOptimized": false,
                "BlockDeviceMappings": [
                  {
                    "Ebs": {
                      "VolumeType": "gp2",
                      "Encrypted": false,
                      "Iops": 100,
                      "VolumeSize": 8,
                      "SnapshotId": "snap-02594938353ef77d3",
                      "DeleteOnTermination": true
                    },
                    "DeviceName": "/dev/xvda"
                  }
                ],
                "KeyName": "my-key-pair",
                "ImageId": "ami-32cf7b4a",
                "Monitoring": {
                  "Enabled": false
                }
              }
            }
          }
```

### `GetManagedPrefixListAssociations`

- Gets information about the resources that are associated with the specified managed prefix list.
- HTTP: `POST /` with `Action=GetManagedPrefixListAssociations`
- CLI: `aws ec2 get-managed-prefix-list-associations`
- boto3: `get_managed_prefix_list_associations` (client `ec2`)
- IAM actions: `ec2:GetManagedPrefixListAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PrefixListAssociations`, pageSize `MaxResults`

Request (`GetManagedPrefixListAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PrefixListId` | string | yes |  | The ID of the prefix list. |
| `MaxResults` | integer | no | range 5..255 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`GetManagedPrefixListAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PrefixListAssociations` | list<[PrefixListAssociation](shapes-8.md#prefixlistassociation)> |  | Information about the associations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetManagedPrefixListEntries`

- Gets information about the entries for a specified managed prefix list.
- HTTP: `POST /` with `Action=GetManagedPrefixListEntries`
- CLI: `aws ec2 get-managed-prefix-list-entries`
- boto3: `get_managed_prefix_list_entries` (client `ec2`)
- IAM actions: `ec2:GetManagedPrefixListEntries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Entries`, pageSize `MaxResults`

Request (`GetManagedPrefixListEntriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PrefixListId` | string | yes |  | The ID of the prefix list. |
| `TargetVersion` | long | no |  | The version of the prefix list for which to return the entries. The default is the current version. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`GetManagedPrefixListEntriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Entries` | list<[PrefixListEntry](shapes-8.md#prefixlistentry)> |  | Information about the prefix list entries. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetManagedResourceVisibility`

- Retrieves the managed resource visibility configuration for the account. The response indicates whether managed resources are hidden or visible by default.
- HTTP: `POST /` with `Action=GetManagedResourceVisibility`
- CLI: `aws ec2 get-managed-resource-visibility`
- boto3: `get_managed_resource_visibility` (client `ec2`)
- IAM actions: `ec2:GetManagedResourceVisibility`

Request (`GetManagedResourceVisibilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetManagedResourceVisibilityResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Visibility` | [ManagedResourceVisibilitySettings](shapes-7.md#managedresourcevisibilitysettings) |  | The managed resource visibility settings for the account. |

### `GetNetworkInsightsAccessScopeAnalysisFindings`

- Gets the findings for the specified Network Access Scope analysis.
- HTTP: `POST /` with `Action=GetNetworkInsightsAccessScopeAnalysisFindings`
- CLI: `aws ec2 get-network-insights-access-scope-analysis-findings`
- boto3: `get_network_insights_access_scope_analysis_findings` (client `ec2`)
- IAM actions: `ec2:GetNetworkInsightsAccessScopeAnalysisFindings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AnalysisFindings`, pageSize `MaxResults`

Request (`GetNetworkInsightsAccessScopeAnalysisFindingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsAccessScopeAnalysisId` | string | yes |  | The ID of the Network Access Scope analysis. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetNetworkInsightsAccessScopeAnalysisFindingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsAccessScopeAnalysisId` | string |  | The ID of the Network Access Scope analysis. |
| `AnalysisStatus` | [AnalysisStatus](shapes-1.md#analysisstatus) |  | The status of Network Access Scope Analysis. |
| `AnalysisFindings` | list<[AccessScopeAnalysisFinding](shapes-13.md#accessscopeanalysisfinding)> |  | The findings associated with Network Access Scope Analysis. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `GetNetworkInsightsAccessScopeContent`

- Gets the content for the specified Network Access Scope.
- HTTP: `POST /` with `Action=GetNetworkInsightsAccessScopeContent`
- CLI: `aws ec2 get-network-insights-access-scope-content`
- boto3: `get_network_insights_access_scope_content` (client `ec2`)
- IAM actions: `ec2:GetNetworkInsightsAccessScopeContent`

Request (`GetNetworkInsightsAccessScopeContentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsAccessScopeId` | string | yes |  | The ID of the Network Access Scope. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetNetworkInsightsAccessScopeContentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsAccessScopeContent` | [NetworkInsightsAccessScopeContent](shapes-12.md#networkinsightsaccessscopecontent) |  | The Network Access Scope content. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/direct-connect/service/2012-10-25/direct-connect-2012-10-25.json
---

# AWS Direct Connect operations (direct-connect) (part 2/2)

## Signature / Usage

Operations of `direct-connect` (sdkId `Direct Connect`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DescribeHostedConnections`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: OvertureService.DescribeHostedConnections
```

## Options / Props

### `DescribeHostedConnections`

- Lists the hosted connections that have been provisioned on the specified interconnect or link aggregation group (LAG).<br>Note:<br>Intended for use by Direct Connect Partners only.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeHostedConnections`
- CLI: `aws directconnect describe-hosted-connections`
- boto3: `describe_hosted_connections` (client `directconnect`)
- IAM actions: `directconnect:DescribeHostedConnections`

Request (`DescribeHostedConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the interconnect or LAG. |
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token for the next page of results. |

Response (`Connections`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connections` | list<[Connection](shapes-1.md#connection)> |  | The connections. |
| `nextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeInterconnectLoa`

- Deprecated
- Note:<br>Deprecated. Use DescribeLoa instead.<br>Gets the LOA-CFA for the specified interconnect.<br>The Letter of Authorization - Connecting Facility Assignment (LOA-CFA) is a document that is used when establishing your cross connect to Amazon Web Services at the colocation facility. For more information, see [Requesting Cross Connects at Direct Connect Locations](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Colocation.html) in the Direct Connect User Guide.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeInterconnectLoa`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_interconnect_loa` (client `directconnect`)
- IAM actions: `directconnect:DescribeInterconnectLoa`

Request (`DescribeInterconnectLoaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `interconnectId` | string | yes |  | The ID of the interconnect. |
| `providerName` | string | no |  | The name of the service provider who establishes connectivity on your behalf. If you supply this parameter, the LOA-CFA lists the provider name alongside your company name as the requester of the cross connect. |
| `loaContentType` | [LoaContentType](shapes-1.md#loacontenttype) | no |  | The standard media type for the LOA-CFA document. The only supported value is application/pdf. |

Response (`DescribeInterconnectLoaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `loa` | [Loa](shapes-1.md#loa) |  | The Letter of Authorization - Connecting Facility Assignment (LOA-CFA). |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeInterconnects`

- Lists the interconnects owned by the Amazon Web Services account or only the specified interconnect.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeInterconnects`
- CLI: `aws directconnect describe-interconnects`
- boto3: `describe_interconnects` (client `directconnect`)
- IAM actions: `directconnect:DescribeInterconnects`

Request (`DescribeInterconnectsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `interconnectId` | string | no |  | The ID of the interconnect. |
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token for the next page of results. |

Response (`Interconnects`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `interconnects` | list<[Interconnect](shapes-1.md#interconnect)> |  | The interconnects. |
| `nextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeLags`

- Describes all your link aggregation groups (LAG) or the specified LAG.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeLags`
- CLI: `aws directconnect describe-lags`
- boto3: `describe_lags` (client `directconnect`)
- IAM actions: `directconnect:DescribeLags`

Request (`DescribeLagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lagId` | string | no |  | The ID of the LAG. |
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token for the next page of results. |

Response (`Lags`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `lags` | list<[Lag](shapes-1.md#lag)> |  | The LAGs. |
| `nextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeLoa`

- Gets the LOA-CFA for a connection, interconnect, or link aggregation group (LAG).<br>The Letter of Authorization - Connecting Facility Assignment (LOA-CFA) is a document that is used when establishing your cross connect to Amazon Web Services at the colocation facility. For more information, see [Requesting Cross Connects at Direct Connect Locations](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Colocation.html) in the Direct Connect User Guide.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeLoa`
- CLI: `aws directconnect describe-loa`
- boto3: `describe_loa` (client `directconnect`)
- IAM actions: `directconnect:DescribeLoa`

Request (`DescribeLoaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of a connection, LAG, or interconnect. |
| `providerName` | string | no |  | The name of the service provider who establishes connectivity on your behalf. If you specify this parameter, the LOA-CFA lists the provider name alongside your company name as the requester of the cross connect. |
| `loaContentType` | [LoaContentType](shapes-1.md#loacontenttype) | no |  | The standard media type for the LOA-CFA document. The only supported value is application/pdf. |

Response (`Loa`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `loaContent` | blob |  | The binary contents of the LOA-CFA document. |
| `loaContentType` | [LoaContentType](shapes-1.md#loacontenttype) |  | The standard media type for the LOA-CFA document. The only supported value is application/pdf. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeLocations`

- Lists the Direct Connect locations in the current Amazon Web Services Region. These are the locations that can be selected when calling CreateConnection or CreateInterconnect.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeLocations`
- CLI: `aws directconnect describe-locations`
- boto3: `describe_locations` (client `directconnect`)
- IAM actions: `directconnect:DescribeLocations`

Request: none

Response (`Locations`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `locations` | list<[Location](shapes-1.md#location)> |  | The locations. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeRouterConfiguration`

- Details about the router.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeRouterConfiguration`
- CLI: `aws directconnect describe-router-configuration`
- boto3: `describe_router_configuration` (client `directconnect`)
- IAM actions: `directconnect:DescribeRouterConfiguration`

Request (`DescribeRouterConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceId` | string | yes |  | The ID of the virtual interface. |
| `routerTypeIdentifier` | string | no |  | Identifies the router by a combination of vendor, platform, and software version. For example, `CiscoSystemsInc-2900SeriesRouters-IOS124`. |

Response (`DescribeRouterConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `customerRouterConfig` | string |  | The customer router configuration. |
| `router` | [RouterType](shapes-1.md#routertype) |  | The details about the router. |
| `virtualInterfaceId` | string |  | The ID assigned to the virtual interface. |
| `virtualInterfaceName` | string |  | Provides the details about a virtual interface's router. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeTags`

- Describes the tags associated with the specified Direct Connect resources.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeTags`
- CLI: `aws directconnect describe-tags`
- boto3: `describe_tags` (client `directconnect`)
- IAM actions: `directconnect:DescribeTags`

Request (`DescribeTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArns` | list<string> | yes |  | The Amazon Resource Names (ARNs) of the resources. |

Response (`DescribeTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> |  | Information about the tags. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeVirtualGateways`

- Note:<br>Deprecated. Use `DescribeVpnGateways` instead. See [DescribeVPNGateways](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeVpnGateways.html) in the Amazon Elastic Compute Cloud API Reference.<br>Lists the virtual private gateways owned by the Amazon Web Services account.<br>You can create one or more Direct Connect private virtual interfaces linked to a virtual private gateway.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeVirtualGateways`
- CLI: `aws directconnect describe-virtual-gateways`
- boto3: `describe_virtual_gateways` (client `directconnect`)
- IAM actions: `directconnect:DescribeVirtualGateways`

Request: none

Response (`VirtualGateways`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualGateways` | list<[VirtualGateway](shapes-1.md#virtualgateway)> |  | The virtual private gateways. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeVirtualInterfaces`

- Displays all virtual interfaces for an Amazon Web Services account. Virtual interfaces deleted fewer than 15 minutes before you make the request are also returned. If you specify a connection ID, only the virtual interfaces associated with the connection are returned. If you specify a virtual interface ID, then only a single virtual interface is returned.<br>A virtual interface (VLAN) transmits the traffic between the Direct Connect location and the customer network.<br>- If you're using an `asn`, the response includes the ASN value in both the `asn` and `asnLong` fields.<br>- If you're using `asnLong`, the response returns a value of `0` (zero) for the `asn` attribute because it exceeds the highest ASN value of 2,147,483,647 that it can support
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeVirtualInterfaces`
- CLI: `aws directconnect describe-virtual-interfaces`
- boto3: `describe_virtual_interfaces` (client `directconnect`)
- IAM actions: `directconnect:DescribeVirtualInterfaces`

Request (`DescribeVirtualInterfacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | no |  | The ID of the connection. |
| `virtualInterfaceId` | string | no |  | The ID of the virtual interface. |
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token for the next page of results. |

Response (`VirtualInterfaces`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterfaces` | list<[VirtualInterface](shapes-1.md#virtualinterface)> |  | The virtual interfaces |
| `nextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DisassociateConnectionFromLag`

- Disassociates a connection from a link aggregation group (LAG). The connection is interrupted and re-established as a standalone connection (the connection is not deleted; to delete the connection, use the DeleteConnection request). If the LAG has associated virtual interfaces or hosted connections, they remain associated with the LAG. A disassociated connection owned by an Direct Connect Partner is automatically converted to an interconnect.<br>If disassociating the connection would cause the LAG to fall below its setting for minimum number of operational connections, the request fails, except when it's the last member of the LAG. If all connections are disassociated, the LAG continues to exist as an empty LAG with no physical connections.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DisassociateConnectionFromLag`
- CLI: `aws directconnect disassociate-connection-from-lag`
- boto3: `disassociate_connection_from_lag` (client `directconnect`)
- IAM actions: `directconnect:DisassociateConnectionFromLag`

Request (`DisassociateConnectionFromLagRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the connection. |
| `lagId` | string | yes |  | The ID of the LAG. |

Response (`Connection`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ownerAccount` | string |  | The ID of the Amazon Web Services account that owns the connection. |
| `connectionId` | string |  | The ID of the connection. |
| `connectionName` | string |  | The name of the connection. |
| `connectionState` | [ConnectionState](shapes-1.md#connectionstate) |  | The state of the connection. The following are the possible values:<br>- `ordering`: The initial state of a hosted connection provisioned on an interconnect. The connection stays in the ordering state until the owner of the hosted connection confirms or declines the connection order.<br>- `requested`: The initial state of a standard connection. The connection stays in the requested state until the Letter of Authorization (LOA) is sent to the customer.<br>- `pending`: The connection has been approved and is being initialized.<br>- `available`: The network link is up and the connection is ready for use.<br>- `down`: The network link is down.<br>- `deleting`: The connection is being deleted.<br>- `deleted`: The connection has been deleted.<br>- `rejected`: A hosted connection in the `ordering` state enters the `rejected` state if it is deleted by the customer.<br>- `unknown`: The state of the connection is not available. |
| `region` | string |  | The Amazon Web Services Region where the connection is located. |
| `location` | string |  | The location of the connection. |
| `bandwidth` | string |  | The bandwidth of the connection. |
| `vlan` | integer | model default `0` | The ID of the VLAN. |
| `partnerName` | string |  | The name of the Direct Connect service provider associated with the connection. |
| `loaIssueTime` | timestamp |  | The time of the most recent call to DescribeLoa for this connection. |
| `lagId` | string |  | The ID of the LAG. |
| `awsDevice` | string |  | The Direct Connect endpoint on which the physical connection terminates. |
| `jumboFrameCapable` | boolean |  | Indicates whether jumbo frames are supported. |
| `awsDeviceV2` | string |  | The Direct Connect endpoint that terminates the physical connection. |
| `awsLogicalDeviceId` | string |  | The Direct Connect endpoint that terminates the logical connection. This device might be different than the device that terminates the physical connection. |
| `hasLogicalRedundancy` | [HasLogicalRedundancy](shapes-1.md#haslogicalredundancy) |  | Indicates whether the connection supports a secondary BGP peer in the same address family (IPv4/IPv6). |
| `tags` | list<[Tag](shapes-1.md#tag)> | length 1.. | The tags associated with the connection. |
| `providerName` | string |  | The name of the service provider associated with the connection. |
| `macSecCapable` | boolean |  | Indicates whether the connection supports MAC Security (MACsec). |
| `portEncryptionStatus` | string |  | The MAC Security (MACsec) port link status of the connection.<br>The valid values are `Encryption Up`, which means that there is an active Connection Key Name, or `Encryption Down`. |
| `encryptionMode` | string |  | The MAC Security (MACsec) connection encryption mode.<br>The valid values are `no_encrypt`, `should_encrypt`, and `must_encrypt`. |
| `macSecKeys` | list<[MacSecKey](shapes-1.md#macseckey)> |  | The MAC Security (MACsec) security keys associated with the connection. |
| `rateLimiterStatus` | [RateLimiterStatus](shapes-1.md#ratelimiterstatus) |  | The rate limiter status for the connection, including how many rate limiters are in use and the maximum allowed. |
| `partnerInterconnectMacSecCapable` | boolean |  | Indicates whether the interconnect hosting this connection supports MAC Security (MACsec). |
| `prefixPoolSizeIpv4` | integer | range 0.. | The total number of inbound IPv4 route prefixes you can allocate across the virtual interfaces on the connection. Not applicable to hosted connections or interconnects. |
| `prefixPoolSizeIpv6` | integer | range 0.. | The total number of inbound IPv6 route prefixes you can allocate across the virtual interfaces on the connection. Not applicable to hosted connections or interconnects. |
| `prefixPoolUnallocatedCountIpv4` | integer | range 0.. | The number of inbound IPv4 route prefixes in the connection prefix pool not yet allocated to a virtual interface. Not applicable to hosted connections or interconnects. |
| `prefixPoolUnallocatedCountIpv6` | integer | range 0.. | The number of inbound IPv6 route prefixes in the connection prefix pool not yet allocated to a virtual interface. Not applicable to hosted connections or interconnects. |
| `billingMode` | [BillingMode](shapes-1.md#billingmode) |  | The billing mode of the connection. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DisassociateConnectionsFromResiliencyGroup`

- Disassociates one or more connections from the specified resiliency group. This operation is atomic: either all of the specified connections are disassociated, or the operation fails and no changes are made.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DisassociateConnectionsFromResiliencyGroup`
- CLI: `aws directconnect disassociate-connections-from-resiliency-group`
- boto3: `disassociate_connections_from_resiliency_group` (client `directconnect`)
- IAM actions: `directconnect:DisassociateConnectionsFromResiliencyGroup`

Request (`DisassociateConnectionsFromResiliencyGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionIdentifiers` | list<string> | yes | length 1..50 | The IDs or ARNs of the connections to disassociate from the resiliency group. |
| `resiliencyGroupId` | string | yes | length 22..22; pattern `^(dxrg\|DXRG)-[0-9a-zA-Z]{17}$` | The ID of the resiliency group. |
| `clientToken` | string | no | length 1..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`DisassociateConnectionsFromResiliencyGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resiliencyGroupAssociations` | list<[ResiliencyGroupAssociation](shapes-1.md#resiliencygroupassociation)> |  | The connection associations for the resiliency group. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DisassociateMacSecKey`

- Removes the association between a MAC Security (MACsec) security key and a Direct Connect connection.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DisassociateMacSecKey`
- CLI: `aws directconnect disassociate-mac-sec-key`
- boto3: `disassociate_mac_sec_key` (client `directconnect`)
- IAM actions: `directconnect:DisassociateMacSecKey`

Request (`DisassociateMacSecKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the dedicated connection (dxcon-xxxx), interconnect (dxcon-xxxx), or LAG (dxlag-xxxx).<br>You can use DescribeConnections, DescribeInterconnects, or DescribeLags to retrieve connection ID. |
| `secretARN` | string | yes |  | The Amazon Resource Name (ARN) of the MAC Security (MACsec) secret key.<br>You can use DescribeConnections to retrieve the ARN of the MAC Security (MACsec) secret key. |

Response (`DisassociateMacSecKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connectionId` | string |  | The ID of the dedicated connection (dxcon-xxxx), interconnect (dxcon-xxxx), or LAG (dxlag-xxxx). |
| `macSecKeys` | list<[MacSecKey](shapes-1.md#macseckey)> |  | The MAC Security (MACsec) security keys no longer associated with the connection. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `GetResiliencyGroup`

- Gets information about the specified resiliency group.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.GetResiliencyGroup`
- CLI: `aws directconnect get-resiliency-group`
- boto3: `get_resiliency_group` (client `directconnect`)
- IAM actions: `directconnect:GetResiliencyGroup`

Request (`GetResiliencyGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resiliencyGroupId` | string | yes | length 22..22; pattern `^(dxrg\|DXRG)-[0-9a-zA-Z]{17}$` | The ID of the resiliency group. |

Response (`GetResiliencyGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resiliencyGroup` | [ResiliencyGroup](shapes-1.md#resiliencygroup) |  | Information about the resiliency group. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `ListResiliencyGroupAssociations`

- Lists the connection associations for the specified resiliency group.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.ListResiliencyGroupAssociations`
- CLI: `aws directconnect list-resiliency-group-associations`
- boto3: `list_resiliency_group_associations` (client `directconnect`)
- IAM actions: `directconnect:ListResiliencyGroupAssociations`

Request (`ListResiliencyGroupAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resiliencyGroupId` | string | yes | length 22..22; pattern `^(dxrg\|DXRG)-[0-9a-zA-Z]{17}$` | The ID of the resiliency group. |
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token for the next page of results. |

Response (`ListResiliencyGroupAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[ResiliencyGroupAssociation](shapes-1.md#resiliencygroupassociation)> |  | The connection associations for the resiliency group. |
| `nextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `ListResiliencyGroups`

- Lists the resiliency groups owned by your Amazon Web Services account in the current Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.ListResiliencyGroups`
- CLI: `aws directconnect list-resiliency-groups`
- boto3: `list_resiliency_groups` (client `directconnect`)
- IAM actions: `directconnect:ListResiliencyGroups`

Request (`ListResiliencyGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token for the next page of results. |

Response (`ListResiliencyGroupsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[ResiliencyGroupSummary](shapes-1.md#resiliencygroupsummary)> |  | Summary information about the resiliency groups. |
| `nextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `ListVirtualInterfaceRoutes`

- Lists the routes for the specified virtual interface.<br>Use the `routeDirection` filter to control which routes are returned:<br>- `accepted`: routes received from the customer network over the virtual interface.<br>- `advertised`: routes advertised to the customer network over the virtual interface.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.ListVirtualInterfaceRoutes`
- CLI: `aws directconnect list-virtual-interface-routes`
- boto3: `list_virtual_interface_routes` (client `directconnect`)
- IAM actions: `directconnect:ListVirtualInterfaceRoutes`

Request (`ListVirtualInterfaceRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceId` | string | no |  | The ID of the virtual interface. |
| `filters` | [RouteFilters](shapes-1.md#routefilters) | no |  | The filters to apply to the routes returned. |
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token for the next page of results. |

Response (`ListVirtualInterfaceRoutesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterfaceId` | string |  | The ID of the virtual interface. |
| `routes` | list<[Route](shapes-1.md#route)> |  | The routes for the virtual interface. |
| `nextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `ListVirtualInterfaceTestHistory`

- Lists the virtual interface failover test history.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.ListVirtualInterfaceTestHistory`
- CLI: `aws directconnect list-virtual-interface-test-history`
- boto3: `list_virtual_interface_test_history` (client `directconnect`)
- IAM actions: `directconnect:ListVirtualInterfaceTestHistory`

Request (`ListVirtualInterfaceTestHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testId` | string | no |  | The ID of the virtual interface failover test. |
| `virtualInterfaceId` | string | no |  | The ID of the virtual interface that was tested. |
| `bgpPeers` | list<string> | no |  | The BGP peers that were placed in the DOWN state during the virtual interface failover test. |
| `status` | string | no |  | The status of the virtual interface failover test. |
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token for the next page of results. |

Response (`ListVirtualInterfaceTestHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterfaceTestHistory` | list<[VirtualInterfaceTestHistory](shapes-1.md#virtualinterfacetesthistory)> |  | The ID of the tested virtual interface. |
| `nextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `StartBgpFailoverTest`

- Starts the virtual interface failover test that verifies your configuration meets your resiliency requirements by placing the BGP peering session in the DOWN state. You can then send traffic to verify that there are no outages.<br>You can run the test on public, private, transit, and hosted virtual interfaces.<br>You can use [ListVirtualInterfaceTestHistory](https://docs.aws.amazon.com/directconnect/latest/APIReference/API_ListVirtualInterfaceTestHistory.html) to view the virtual interface test history.<br>If you need to stop the test before the test interval completes, use [StopBgpFailoverTest](https://docs.aws.amazon.com/directconnect/latest/APIReference/API_StopBgpFailoverTest.html).
- HTTP: `POST /` with `X-Amz-Target: OvertureService.StartBgpFailoverTest`
- CLI: `aws directconnect start-bgp-failover-test`
- boto3: `start_bgp_failover_test` (client `directconnect`)
- IAM actions: `directconnect:StartBgpFailoverTest`

Request (`StartBgpFailoverTestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceId` | string | yes |  | The ID of the virtual interface you want to test. |
| `bgpPeers` | list<string> | no |  | The BGP peers to place in the DOWN state. |
| `testDurationInMinutes` | integer | no |  | The time in minutes that the virtual interface failover test will last.<br>Maximum value: 4,320 minutes (72 hours).<br>Default: 180 minutes (3 hours). |

Response (`StartBgpFailoverTestResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterfaceTest` | [VirtualInterfaceTestHistory](shapes-1.md#virtualinterfacetesthistory) |  | Information about the virtual interface failover test. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `StopBgpFailoverTest`

- Stops the virtual interface failover test.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.StopBgpFailoverTest`
- CLI: `aws directconnect stop-bgp-failover-test`
- boto3: `stop_bgp_failover_test` (client `directconnect`)
- IAM actions: `directconnect:StopBgpFailoverTest`

Request (`StopBgpFailoverTestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceId` | string | yes |  | The ID of the virtual interface you no longer want to test. |

Response (`StopBgpFailoverTestResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterfaceTest` | [VirtualInterfaceTestHistory](shapes-1.md#virtualinterfacetesthistory) |  | Information about the virtual interface failover test. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `TagResource`

- Adds the specified tags to the specified Direct Connect resource. Each resource can have a maximum of 50 tags.<br>Each tag consists of a key and an optional value. If a tag with the same key is already associated with the resource, this action updates its value.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.TagResource`
- CLI: `aws directconnect tag-resource`
- boto3: `tag_resource` (client `directconnect`)
- IAM actions: `directconnect:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource. |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length 1.. | The tags to add. |

Response (`TagResourceResponse`):

(no members)

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UntagResource`

- Removes one or more tags from the specified Direct Connect resource.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.UntagResource`
- CLI: `aws directconnect untag-resource`
- boto3: `untag_resource` (client `directconnect`)
- IAM actions: `directconnect:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource. |
| `tagKeys` | list<string> | yes |  | The tag keys of the tags to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `UpdateConnection`

- Updates the Direct Connect connection configuration.<br>You can update the following parameters for a connection:<br>- The connection name<br>- The connection's MAC Security (MACsec) encryption mode.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.UpdateConnection`
- CLI: `aws directconnect update-connection`
- boto3: `update_connection` (client `directconnect`)
- IAM actions: `directconnect:UpdateConnection`

Request (`UpdateConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the connection.<br>You can use DescribeConnections to retrieve the connection ID. |
| `connectionName` | string | no |  | The name of the connection. |
| `encryptionMode` | string | no |  | The connection MAC Security (MACsec) encryption mode.<br>The valid values are `no_encrypt`, `should_encrypt`, and `must_encrypt`. |

Response (`Connection`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ownerAccount` | string |  | The ID of the Amazon Web Services account that owns the connection. |
| `connectionId` | string |  | The ID of the connection. |
| `connectionName` | string |  | The name of the connection. |
| `connectionState` | [ConnectionState](shapes-1.md#connectionstate) |  | The state of the connection. The following are the possible values:<br>- `ordering`: The initial state of a hosted connection provisioned on an interconnect. The connection stays in the ordering state until the owner of the hosted connection confirms or declines the connection order.<br>- `requested`: The initial state of a standard connection. The connection stays in the requested state until the Letter of Authorization (LOA) is sent to the customer.<br>- `pending`: The connection has been approved and is being initialized.<br>- `available`: The network link is up and the connection is ready for use.<br>- `down`: The network link is down.<br>- `deleting`: The connection is being deleted.<br>- `deleted`: The connection has been deleted.<br>- `rejected`: A hosted connection in the `ordering` state enters the `rejected` state if it is deleted by the customer.<br>- `unknown`: The state of the connection is not available. |
| `region` | string |  | The Amazon Web Services Region where the connection is located. |
| `location` | string |  | The location of the connection. |
| `bandwidth` | string |  | The bandwidth of the connection. |
| `vlan` | integer | model default `0` | The ID of the VLAN. |
| `partnerName` | string |  | The name of the Direct Connect service provider associated with the connection. |
| `loaIssueTime` | timestamp |  | The time of the most recent call to DescribeLoa for this connection. |
| `lagId` | string |  | The ID of the LAG. |
| `awsDevice` | string |  | The Direct Connect endpoint on which the physical connection terminates. |
| `jumboFrameCapable` | boolean |  | Indicates whether jumbo frames are supported. |
| `awsDeviceV2` | string |  | The Direct Connect endpoint that terminates the physical connection. |
| `awsLogicalDeviceId` | string |  | The Direct Connect endpoint that terminates the logical connection. This device might be different than the device that terminates the physical connection. |
| `hasLogicalRedundancy` | [HasLogicalRedundancy](shapes-1.md#haslogicalredundancy) |  | Indicates whether the connection supports a secondary BGP peer in the same address family (IPv4/IPv6). |
| `tags` | list<[Tag](shapes-1.md#tag)> | length 1.. | The tags associated with the connection. |
| `providerName` | string |  | The name of the service provider associated with the connection. |
| `macSecCapable` | boolean |  | Indicates whether the connection supports MAC Security (MACsec). |
| `portEncryptionStatus` | string |  | The MAC Security (MACsec) port link status of the connection.<br>The valid values are `Encryption Up`, which means that there is an active Connection Key Name, or `Encryption Down`. |
| `encryptionMode` | string |  | The MAC Security (MACsec) connection encryption mode.<br>The valid values are `no_encrypt`, `should_encrypt`, and `must_encrypt`. |
| `macSecKeys` | list<[MacSecKey](shapes-1.md#macseckey)> |  | The MAC Security (MACsec) security keys associated with the connection. |
| `rateLimiterStatus` | [RateLimiterStatus](shapes-1.md#ratelimiterstatus) |  | The rate limiter status for the connection, including how many rate limiters are in use and the maximum allowed. |
| `partnerInterconnectMacSecCapable` | boolean |  | Indicates whether the interconnect hosting this connection supports MAC Security (MACsec). |
| `prefixPoolSizeIpv4` | integer | range 0.. | The total number of inbound IPv4 route prefixes you can allocate across the virtual interfaces on the connection. Not applicable to hosted connections or interconnects. |
| `prefixPoolSizeIpv6` | integer | range 0.. | The total number of inbound IPv6 route prefixes you can allocate across the virtual interfaces on the connection. Not applicable to hosted connections or interconnects. |
| `prefixPoolUnallocatedCountIpv4` | integer | range 0.. | The number of inbound IPv4 route prefixes in the connection prefix pool not yet allocated to a virtual interface. Not applicable to hosted connections or interconnects. |
| `prefixPoolUnallocatedCountIpv6` | integer | range 0.. | The number of inbound IPv6 route prefixes in the connection prefix pool not yet allocated to a virtual interface. Not applicable to hosted connections or interconnects. |
| `billingMode` | [BillingMode](shapes-1.md#billingmode) |  | The billing mode of the connection. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `UpdateConnectionsBillingMode`

- Updates the billing mode for the specified Direct Connect connections. You can update the billing mode for up to 200 connections in a single request.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.UpdateConnectionsBillingMode`
- CLI: `aws directconnect update-connections-billing-mode`
- boto3: `update_connections_billing_mode` (client `directconnect`)
- IAM actions: `directconnect:UpdateConnectionsBillingMode`

Request (`UpdateConnectionsBillingModeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionIds` | list<string> | yes | length 1..200 | The IDs of the connections to update. You can specify from 1 to 200 connections. |
| `billingMode` | [RequestBillingMode](shapes-1.md#requestbillingmode) | yes |  | The billing mode to apply to the specified connections. The valid values are `PayAsYouGo`, `FlatRateTier1`, `FlatRateTier2`, `FlatRateTier3`, `FlatRateTier4`, and `FlatRateTier5`. |

Response (`UpdateConnectionsBillingModeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `billingMode` | [BillingMode](shapes-1.md#billingmode) |  | The billing mode applied to the connections. |
| `connections` | list<[Connection](shapes-1.md#connection)> |  | The connections with the updated billing mode. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `UpdateDirectConnectGateway`

- Updates the name of a current Direct Connect gateway.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.UpdateDirectConnectGateway`
- CLI: `aws directconnect update-direct-connect-gateway`
- boto3: `update_direct_connect_gateway` (client `directconnect`)
- IAM actions: `directconnect:UpdateDirectConnectGateway`

Request (`UpdateDirectConnectGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGatewayId` | string | yes |  | The ID of the Direct Connect gateway to update. |
| `newDirectConnectGatewayName` | string | yes |  | The new name for the Direct Connect gateway. |

Response (`UpdateDirectConnectGatewayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGateway` | [DirectConnectGateway](shapes-1.md#directconnectgateway) |  | Informaiton about a Direct Connect gateway, which enables you to connect virtual interfaces and virtual private gateways or transit gateways. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `UpdateDirectConnectGatewayAssociation`

- Updates the specified attributes of the Direct Connect gateway association.<br>Add or remove prefixes from the association.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.UpdateDirectConnectGatewayAssociation`
- CLI: `aws directconnect update-direct-connect-gateway-association`
- boto3: `update_direct_connect_gateway_association` (client `directconnect`)
- IAM actions: `directconnect:UpdateDirectConnectGatewayAssociation`

Request (`UpdateDirectConnectGatewayAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `associationId` | string | no |  | The ID of the Direct Connect gateway association. |
| `addAllowedPrefixesToDirectConnectGateway` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> | no |  | The Amazon VPC prefixes to advertise to the Direct Connect gateway. |
| `removeAllowedPrefixesToDirectConnectGateway` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> | no |  | The Amazon VPC prefixes to no longer advertise to the Direct Connect gateway. |

Response (`UpdateDirectConnectGatewayAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGatewayAssociation` | [DirectConnectGatewayAssociation](shapes-1.md#directconnectgatewayassociation) |  | Information about an association between a Direct Connect gateway and a virtual private gateway or transit gateway. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `UpdateLag`

- Updates the attributes of the specified link aggregation group (LAG).<br>You can update the following LAG attributes:<br>- The name of the LAG.<br>- The value for the minimum number of connections that must be operational for the LAG itself to be operational.<br>- The LAG's MACsec encryption mode.<br>Amazon Web Services assigns this value to each connection which is part of the LAG.<br>- The tags<br>Note:<br>If you adjust the threshold value for the minimum number of operational connections, ensure that the new value does not cause the LAG to fall below the threshold and become non-operational.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.UpdateLag`
- CLI: `aws directconnect update-lag`
- boto3: `update_lag` (client `directconnect`)
- IAM actions: `directconnect:UpdateLag`

Request (`UpdateLagRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lagId` | string | yes |  | The ID of the LAG. |
| `lagName` | string | no |  | The name of the LAG. |
| `minimumLinks` | integer | no | model default `0` | The minimum number of physical connections that must be operational for the LAG itself to be operational. |
| `encryptionMode` | string | no |  | The LAG MAC Security (MACsec) encryption mode.<br>Amazon Web Services applies the value to all connections which are part of the LAG. |

Response (`Lag`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connectionsBandwidth` | string |  | The individual bandwidth of the physical connections bundled by the LAG. The possible values are 1Gbps, 10Gbps, 100Gbps, or 400 Gbps.. |
| `numberOfConnections` | integer | model default `0` | The number of physical dedicated connections initially provisioned and bundled by the LAG. You can have a maximum of four connections when the port speed is 1 Gbps or 10 Gbps, or two when the port speed is 100 Gbps or 400 Gbps. |
| `lagId` | string |  | The ID of the LAG. |
| `ownerAccount` | string |  | The ID of the Amazon Web Services account that owns the LAG. |
| `lagName` | string |  | The name of the LAG. |
| `lagState` | [LagState](shapes-1.md#lagstate) |  | The state of the LAG. The following are the possible values:<br>- `requested`: The initial state of a LAG. The LAG stays in the requested state until the Letter of Authorization (LOA) is available.<br>- `pending`: The LAG has been approved and is being initialized.<br>- `available`: The network link is established and the LAG is ready for use.<br>- `down`: The network link is down.<br>- `deleting`: The LAG is being deleted.<br>- `deleted`: The LAG is deleted.<br>- `unknown`: The state of the LAG is not available. |
| `location` | string |  | The location of the LAG. |
| `region` | string |  | The Amazon Web Services Region where the connection is located. |
| `minimumLinks` | integer | model default `0` | The minimum number of physical dedicated connections that must be operational for the LAG itself to be operational. |
| `awsDevice` | string |  | The Direct Connect endpoint that hosts the LAG. |
| `awsDeviceV2` | string |  | The Direct Connect endpoint that hosts the LAG. |
| `awsLogicalDeviceId` | string |  | The Direct Connect endpoint that terminates the logical connection. This device might be different than the device that terminates the physical connection. |
| `connections` | list<[Connection](shapes-1.md#connection)> |  | The connections bundled by the LAG. |
| `allowsHostedConnections` | boolean | model default `false` | Indicates whether the LAG can host other connections. |
| `jumboFrameCapable` | boolean |  | Indicates whether jumbo frames are supported. |
| `hasLogicalRedundancy` | [HasLogicalRedundancy](shapes-1.md#haslogicalredundancy) |  | Indicates whether the LAG supports a secondary BGP peer in the same address family (IPv4/IPv6). |
| `tags` | list<[Tag](shapes-1.md#tag)> | length 1.. | The tags associated with the LAG. |
| `providerName` | string |  | The name of the service provider associated with the LAG. |
| `macSecCapable` | boolean |  | Indicates whether the LAG supports MAC Security (MACsec). |
| `encryptionMode` | string |  | The LAG MAC Security (MACsec) encryption mode.<br>The valid values are `no_encrypt`, `should_encrypt`, and `must_encrypt`. |
| `macSecKeys` | list<[MacSecKey](shapes-1.md#macseckey)> |  | The MAC Security (MACsec) security keys associated with the LAG. |
| `prefixPoolSizeIpv4` | integer | range 0.. | The total number of inbound IPv4 route prefixes you can allocate across the virtual interfaces on the LAG. Not applicable to LAGs that are interconnects and support hosted connections. |
| `prefixPoolSizeIpv6` | integer | range 0.. | The total number of inbound IPv6 route prefixes you can allocate across the virtual interfaces on the LAG. Not applicable to LAGs that are interconnects and support hosted connections. |
| `prefixPoolUnallocatedCountIpv4` | integer | range 0.. | The number of inbound IPv4 route prefixes in the LAG prefix pool not yet allocated to a virtual interface. Not applicable to LAGs that are interconnects and support hosted connections. |
| `prefixPoolUnallocatedCountIpv6` | integer | range 0.. | The number of inbound IPv6 route prefixes in the LAG prefix pool not yet allocated to a virtual interface. Not applicable to LAGs that are interconnects and support hosted connections. |
| `rateLimiterStatus` | [RateLimiterStatus](shapes-1.md#ratelimiterstatus) |  | The rate limiter status for the LAG, including how many rate limiters are in use and the maximum allowed. |
| `billingMode` | [BillingMode](shapes-1.md#billingmode) |  | The billing mode of the LAG. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `UpdateResiliencyGroup`

- Updates the name of the specified resiliency group.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.UpdateResiliencyGroup`
- CLI: `aws directconnect update-resiliency-group`
- boto3: `update_resiliency_group` (client `directconnect`)
- IAM actions: `directconnect:UpdateResiliencyGroup`

Request (`UpdateResiliencyGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resiliencyGroupId` | string | yes | length 22..22; pattern `^(dxrg\|DXRG)-[0-9a-zA-Z]{17}$` | The ID of the resiliency group. |
| `resiliencyGroupName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_\-]+$` | The new name of the resiliency group. |
| `clientToken` | string | no | length 1..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateResiliencyGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resiliencyGroup` | [ResiliencyGroup](shapes-1.md#resiliencygroup) |  | Information about the resiliency group. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `UpdateVirtualInterfaceAttributes`

- Updates the specified attributes of the specified virtual private interface.<br>Setting the MTU of a virtual interface to 8500 (jumbo frames) can cause an update to the underlying physical connection if it wasn't updated to support jumbo frames. Updating the connection disrupts network connectivity for all virtual interfaces associated with the connection for up to 30 seconds. To check whether your connection supports jumbo frames, call DescribeConnections. To check whether your virtual interface supports jumbo frames, call DescribeVirtualInterfaces.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.UpdateVirtualInterfaceAttributes`
- CLI: `aws directconnect update-virtual-interface-attributes`
- boto3: `update_virtual_interface_attributes` (client `directconnect`)
- IAM actions: `directconnect:UpdateVirtualInterfaceAttributes`

Request (`UpdateVirtualInterfaceAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceId` | string | yes |  | The ID of the virtual private interface. |
| `mtu` | integer | no |  | The maximum transmission unit (MTU), in bytes. The supported values are 1500 and 8500. The default value is 1500. |
| `enableSiteLink` | boolean | no |  | Indicates whether to enable or disable SiteLink. |
| `virtualInterfaceName` | string | no |  | The name of the virtual private interface. |
| `prefixPoolAllocatedCountIpv4` | integer | no | range 0.. | The number of inbound IPv4 route prefixes to allocate to the virtual interface. Not applicable to public virtual interfaces. |
| `prefixPoolAllocatedCountIpv6` | integer | no | range 0.. | The number of inbound IPv6 route prefixes to allocate to the virtual interface. Not applicable to public virtual interfaces. |
| `rateLimit` | string | no |  | The rate limit (bandwidth allocation) to apply to the virtual interface. Use this to update the bandwidth allocation on an existing virtual interface. |

Response (`VirtualInterface`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ownerAccount` | string |  | The ID of the Amazon Web Services account that owns the virtual interface. |
| `virtualInterfaceId` | string |  | The ID of the virtual interface. |
| `location` | string |  | The location of the connection. |
| `connectionId` | string |  | The ID of the connection. |
| `virtualInterfaceType` | string |  | The type of virtual interface. The possible values are `private`, `public` and `transit`. |
| `virtualInterfaceName` | string |  | The name of the virtual interface assigned by the customer network. The name has a maximum of 100 characters. The following are valid characters: a-z, 0-9 and a hyphen (-). |
| `vlan` | integer | model default `0` | The ID of the VLAN. |
| `asn` | integer | model default `0` | The autonomous system number (ASN). The valid range is from 1 to 2147483646 for Border Gateway Protocol (BGP) configuration. If you provide a number greater than the maximum, an error is returned. Use `asnLong` instead.<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`.<br>- If you enter a 4-byte ASN for the `asn` parameter, the API returns an error.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields. |
| `asnLong` | long |  | The long ASN for the virtual interface. The valid range is from 1 to 4294967294 for BGP configuration.<br>Note the following limitations when using `asnLong`:<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- `asnLong` accepts any valid ASN value, regardless if it's 2-byte or 4-byte.<br>- When using a 4-byte `asnLong`, the API response returns `0` for the legacy `asn` attribute since 4-byte ASN values exceed the maximum supported value of 2,147,483,647.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`. |
| `amazonSideAsn` | long |  | The autonomous system number (AS) for the Amazon side of the connection. |
| `authKey` | string |  | The authentication key for BGP configuration. This string has a minimum length of 6 characters and and a maximun lenth of 80 characters. |
| `amazonAddress` | string |  | The IP address assigned to the Amazon interface. |
| `customerAddress` | string |  | The IP address assigned to the customer interface. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) |  | The address family for the BGP peer. |
| `virtualInterfaceState` | [VirtualInterfaceState](shapes-1.md#virtualinterfacestate) |  | The state of the virtual interface. The following are the possible values:<br>- `confirming`: The creation of the virtual interface is pending confirmation from the virtual interface owner. If the owner of the virtual interface is different from the owner of the connection on which it is provisioned, then the virtual interface will remain in this state until it is confirmed by the virtual interface owner.<br>- `verifying`: This state only applies to public virtual interfaces. Each public virtual interface needs validation before the virtual interface can be created.<br>- `pending`: A virtual interface is in this state from the time that it is created until the virtual interface is ready to forward traffic.<br>- `available`: A virtual interface that is able to forward traffic.<br>- `down`: A virtual interface that is BGP down.<br>- `testing`: A virtual interface is in this state immediately after calling StartBgpFailoverTest and remains in this state during the duration of the test.<br>- `deleting`: A virtual interface is in this state immediately after calling DeleteVirtualInterface until it can no longer forward traffic.<br>- `deleted`: A virtual interface that cannot forward traffic.<br>- `rejected`: The virtual interface owner has declined creation of the virtual interface. If a virtual interface in the `Confirming` state is deleted by the virtual interface owner, the virtual interface enters the `Rejected` state.<br>- `unknown`: The state of the virtual interface is not available. |
| `customerRouterConfig` | string |  | The customer router configuration. |
| `mtu` | integer |  | The maximum transmission unit (MTU), in bytes. The supported values are 1500 and 8500. The default value is 1500 |
| `jumboFrameCapable` | boolean |  | Indicates whether jumbo frames are supported. |
| `virtualGatewayId` | string |  | The ID of the virtual private gateway. Applies only to private virtual interfaces. |
| `directConnectGatewayId` | string |  | The ID of the Direct Connect gateway. |
| `routeFilterPrefixes` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> |  | The routes to be advertised to the Amazon Web Services network in this Region. Applies to public virtual interfaces. |
| `bgpPeers` | list<[BGPPeer](shapes-1.md#bgppeer)> |  | The BGP peers configured on this virtual interface. |
| `region` | string |  | The Amazon Web Services Region where the virtual interface is located. |
| `awsDeviceV2` | string |  | The Direct Connect endpoint that terminates the physical connection. |
| `awsLogicalDeviceId` | string |  | The Direct Connect endpoint that terminates the logical connection. This device might be different than the device that terminates the physical connection. |
| `tags` | list<[Tag](shapes-1.md#tag)> | length 1.. | The tags associated with the virtual interface. |
| `siteLinkEnabled` | boolean |  | Indicates whether SiteLink is enabled. |
| `prefixPoolAllocatedCountIpv4` | integer | range 0.. | The number of inbound IPv4 route prefixes allocated to the virtual interface. Not applicable to public virtual interfaces. |
| `prefixPoolAllocatedCountIpv6` | integer | range 0.. | The number of inbound IPv6 route prefixes allocated to the virtual interface. Not applicable to public virtual interfaces. |
| `rateLimit` | string |  | The rate limit (bandwidth allocation) applied to the virtual interface. The value must be one of the supported bandwidth values and cannot exceed the bandwidth of the parent connection or LAG. Supported values: `50Mbps`, `100Mbps`, `200Mbps`, `300Mbps`, `400Mbps`, `500Mbps`, `600Mbps`, `700Mbps`, `800Mbps`, `900Mbps`, `1Gbps`, `1.2Gbps`, `1.5Gbps`, `1.8Gbps`, `2Gbps`, `2.1Gbps`, `2.4Gbps`, `2.7Gbps`, `3Gbps`, `3.2Gbps`, `3.6Gbps`, `4Gbps`, `5Gbps`, `6Gbps`, `7Gbps`, `8Gbps`, `9Gbps`, `10Gbps`, `12Gbps`, `15Gbps`, `18Gbps`, `20Gbps`, `21Gbps`, `24Gbps`, `27Gbps`, `30Gbps`, `32Gbps`, `36Gbps`, `40Gbps`, `50Gbps`, `60Gbps`, `70Gbps`, `80Gbps`, `100Gbps`, `120Gbps`, `150Gbps`, `180Gbps`, `200Gbps`, `210Gbps`, `240Gbps`, `270Gbps`, `300Gbps`, `320Gbps`, `360Gbps`, `400Gbps`, `450Gbps`, `480Gbps`, `500Gbps`, `540Gbps`, `600Gbps`, `700Gbps`, `800Gbps`, `900Gbps`, `1Tbps`, `1.1Tbps`, `1.2Tbps`, `1.3Tbps`, `1.4Tbps`, `1.5Tbps`, `1.6Tbps`. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/direct-connect/service/2012-10-25/direct-connect-2012-10-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `DescribeInterconnectLoa` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Deprecated: the model description of the operation `DescribeVirtualGateways` says "Deprecated. Use DescribeVpnGateways instead. See DescribeVPNGateways in the Amazon Elastic Compute Cloud API Reference.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_directconnect.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/directconnect/2012-10-25/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/directconnect/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json
---

# AWS Network Manager operations (networkmanager) (part 2/3)

## Signature / Usage

Operations of `networkmanager` (sdkId `NetworkManager`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetContextVersion`

- Returns the current version of the context entries of a context store. The context store must be in the `AVAILABLE` state.
- HTTP: `GET /context-stores/{ContextStoreId}/context-version` (success 200)
- CLI: `aws networkmanager get-context-version`
- boto3: `get_context_version` (client `networkmanager`)
- IAM actions: `networkmanager:GetContextVersion`

Request (`GetContextVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContextStoreId` | string | uri | yes | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store. |

Response (`GetContextVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VersionId` | string | body | length 0..256; pattern `^[\s\S]*$` | The current version of the context entries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCoreNetwork`

- Returns information about the LIVE policy for a core network.
- HTTP: `GET /core-networks/{CoreNetworkId}` (success 200)
- CLI: `aws networkmanager get-core-network`
- boto3: `get_core_network` (client `networkmanager`)
- IAM actions: `networkmanager:GetCoreNetwork`

Request (`GetCoreNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |

Response (`GetCoreNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetwork` | [CoreNetwork](shapes-1.md#corenetwork) | body |  | Details about a core network. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCoreNetworkChangeEvents`

- Returns information about a core network change event.
- HTTP: `GET /core-networks/{CoreNetworkId}/core-network-change-events/{PolicyVersionId}` (success 200)
- CLI: `aws networkmanager get-core-network-change-events`
- boto3: `get_core_network_change_events` (client `networkmanager`)
- IAM actions: `networkmanager:GetCoreNetworkChangeEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CoreNetworkChangeEvents`, pageSize `MaxResults`

Request (`GetCoreNetworkChangeEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `PolicyVersionId` | integer | uri | yes |  | The ID of the policy version. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetCoreNetworkChangeEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkChangeEvents` | list<[CoreNetworkChangeEvent](shapes-1.md#corenetworkchangeevent)> | body |  | The response to `GetCoreNetworkChangeEventsRequest`. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCoreNetworkChangeSet`

- Returns a change set between the LIVE core network policy and a submitted policy.
- HTTP: `GET /core-networks/{CoreNetworkId}/core-network-change-sets/{PolicyVersionId}` (success 200)
- CLI: `aws networkmanager get-core-network-change-set`
- boto3: `get_core_network_change_set` (client `networkmanager`)
- IAM actions: `networkmanager:GetCoreNetworkChangeSet`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CoreNetworkChanges`, pageSize `MaxResults`

Request (`GetCoreNetworkChangeSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `PolicyVersionId` | integer | uri | yes |  | The ID of the policy version. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetCoreNetworkChangeSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkChanges` | list<[CoreNetworkChange](shapes-2.md#corenetworkchange)> | body |  | Describes a core network changes. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCoreNetworkPolicy`

- Returns details about a core network policy. You can get details about your current live policy or any previous policy version.
- HTTP: `GET /core-networks/{CoreNetworkId}/core-network-policy` (success 200)
- CLI: `aws networkmanager get-core-network-policy`
- boto3: `get_core_network_policy` (client `networkmanager`)
- IAM actions: `networkmanager:GetCoreNetworkPolicy`

Request (`GetCoreNetworkPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `PolicyVersionId` | integer | query `policyVersionId` | no |  | The ID of a core network policy version. |
| `Alias` | [CoreNetworkPolicyAlias](shapes-1.md#corenetworkpolicyalias) | query `alias` | no |  | The alias of a core network policy |

Response (`GetCoreNetworkPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkPolicy` | [CoreNetworkPolicy](shapes-1.md#corenetworkpolicy) | body |  | The details about a core network policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCustomerGatewayAssociations`

- Gets the association information for customer gateways that are associated with devices and links in your global network.
- HTTP: `GET /global-networks/{GlobalNetworkId}/customer-gateway-associations` (success 200)
- CLI: `aws networkmanager get-customer-gateway-associations`
- boto3: `get_customer_gateway_associations` (client `networkmanager`)
- IAM actions: `networkmanager:GetCustomerGatewayAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CustomerGatewayAssociations`, pageSize `MaxResults`

Request (`GetCustomerGatewayAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `CustomerGatewayArns` | list<string> | query `customerGatewayArns` | no |  | One or more customer gateway Amazon Resource Names (ARNs). The maximum is 10. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetCustomerGatewayAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CustomerGatewayAssociations` | list<[CustomerGatewayAssociation](shapes-1.md#customergatewayassociation)> | body |  | The customer gateway associations. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDevices`

- Gets information about one or more of your devices in a global network.
- HTTP: `GET /global-networks/{GlobalNetworkId}/devices` (success 200)
- CLI: `aws networkmanager get-devices`
- boto3: `get_devices` (client `networkmanager`)
- IAM actions: `networkmanager:GetDevices`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Devices`, pageSize `MaxResults`

Request (`GetDevicesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceIds` | list<string> | query `deviceIds` | no |  | One or more device IDs. The maximum is 10. |
| `SiteId` | string | query `siteId` | no | length 0..50; pattern `^[\s\S]*$` | The ID of the site. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetDevicesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Devices` | list<[Device](shapes-2.md#device)> | body |  | The devices. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDirectConnectGatewayAttachment`

- Returns information about a specific Amazon Web Services Direct Connect gateway attachment.
- HTTP: `GET /direct-connect-gateway-attachments/{AttachmentId}` (success 200)
- CLI: `aws networkmanager get-direct-connect-gateway-attachment`
- boto3: `get_direct_connect_gateway_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:GetDirectConnectGatewayAttachment`

Request (`GetDirectConnectGatewayAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the Direct Connect gateway attachment that you want to see details about. |

Response (`GetDirectConnectGatewayAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectConnectGatewayAttachment` | [DirectConnectGatewayAttachment](shapes-2.md#directconnectgatewayattachment) | body |  | Shows details about the Direct Connect gateway attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetLinkAssociations`

- Gets the link associations for a device or a link. Either the device ID or the link ID must be specified.
- HTTP: `GET /global-networks/{GlobalNetworkId}/link-associations` (success 200)
- CLI: `aws networkmanager get-link-associations`
- boto3: `get_link_associations` (client `networkmanager`)
- IAM actions: `networkmanager:GetLinkAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LinkAssociations`, pageSize `MaxResults`

Request (`GetLinkAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | query `deviceId` | no | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |
| `LinkId` | string | query `linkId` | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetLinkAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LinkAssociations` | list<[LinkAssociation](shapes-1.md#linkassociation)> | body |  | The link associations. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetLinks`

- Gets information about one or more links in a specified global network.<br>If you specify the site ID, you cannot specify the type or provider in the same request. You can specify the type and provider in the same request.
- HTTP: `GET /global-networks/{GlobalNetworkId}/links` (success 200)
- CLI: `aws networkmanager get-links`
- boto3: `get_links` (client `networkmanager`)
- IAM actions: `networkmanager:GetLinks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Links`, pageSize `MaxResults`

Request (`GetLinksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `LinkIds` | list<string> | query `linkIds` | no |  | One or more link IDs. The maximum is 10. |
| `SiteId` | string | query `siteId` | no | length 0..50; pattern `^[\s\S]*$` | The ID of the site. |
| `Type` | string | query `type` | no | length 0..256; pattern `^[\s\S]*$` | The link type. |
| `Provider` | string | query `provider` | no | length 0..256; pattern `^[\s\S]*$` | The link provider. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetLinksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Links` | list<[Link](shapes-2.md#link)> | body |  | The links. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetNetworkResourceCounts`

- Gets the count of network resources, by resource type, for the specified global network.
- HTTP: `GET /global-networks/{GlobalNetworkId}/network-resource-count` (success 200)
- CLI: `aws networkmanager get-network-resource-counts`
- boto3: `get_network_resource_counts` (client `networkmanager`)
- IAM actions: `networkmanager:GetNetworkResourceCounts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkResourceCounts`, pageSize `MaxResults`

Request (`GetNetworkResourceCountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `ResourceType` | string | query `resourceType` | no | length 0..256; pattern `^[\s\S]*$` | The resource type.<br>The following are the supported resource types for Direct Connect:<br>- `dxcon`<br>- `dx-gateway`<br>- `dx-vif`<br>The following are the supported resource types for Network Manager:<br>- `attachment`<br>- `connect-peer`<br>- `connection`<br>- `core-network`<br>- `device`<br>- `link`<br>- `peering`<br>- `site`<br>The following are the supported resource types for Amazon VPC:<br>- `customer-gateway`<br>- `transit-gateway`<br>- `transit-gateway-attachment`<br>- `transit-gateway-connect-peer`<br>- `transit-gateway-route-table`<br>- `vpn-connection` |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetNetworkResourceCountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkResourceCounts` | list<[NetworkResourceCount](shapes-1.md#networkresourcecount)> | body |  | The count of resources. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetNetworkResourceRelationships`

- Gets the network resource relationships for the specified global network.
- HTTP: `GET /global-networks/{GlobalNetworkId}/network-resource-relationships` (success 200)
- CLI: `aws networkmanager get-network-resource-relationships`
- boto3: `get_network_resource_relationships` (client `networkmanager`)
- IAM actions: `networkmanager:GetNetworkResourceRelationships`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Relationships`, pageSize `MaxResults`

Request (`GetNetworkResourceRelationshipsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `CoreNetworkId` | string | query `coreNetworkId` | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `RegisteredGatewayArn` | string | query `registeredGatewayArn` | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the registered gateway. |
| `AwsRegion` | string | query `awsRegion` | no | length 1..63; pattern `^[\s\S]*$` | The Amazon Web Services Region. |
| `AccountId` | string | query `accountId` | no | length 12..12; pattern `^[\s\S]*$` | The Amazon Web Services account ID. |
| `ResourceType` | string | query `resourceType` | no | length 0..256; pattern `^[\s\S]*$` | The resource type.<br>The following are the supported resource types for Direct Connect:<br>- `dxcon`<br>- `dx-gateway`<br>- `dx-vif`<br>The following are the supported resource types for Network Manager:<br>- `attachment`<br>- `connect-peer`<br>- `connection`<br>- `core-network`<br>- `device`<br>- `link`<br>- `peering`<br>- `site`<br>The following are the supported resource types for Amazon VPC:<br>- `customer-gateway`<br>- `transit-gateway`<br>- `transit-gateway-attachment`<br>- `transit-gateway-connect-peer`<br>- `transit-gateway-route-table`<br>- `vpn-connection` |
| `ResourceArn` | string | query `resourceArn` | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the gateway. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetNetworkResourceRelationshipsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Relationships` | list<[Relationship](shapes-1.md#relationship)> | body |  | The resource relationships. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetNetworkResources`

- Describes the network resources for the specified global network.<br>The results include information from the corresponding Describe call for the resource, minus any sensitive information such as pre-shared keys.
- HTTP: `GET /global-networks/{GlobalNetworkId}/network-resources` (success 200)
- CLI: `aws networkmanager get-network-resources`
- boto3: `get_network_resources` (client `networkmanager`)
- IAM actions: `networkmanager:GetNetworkResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkResources`, pageSize `MaxResults`

Request (`GetNetworkResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `CoreNetworkId` | string | query `coreNetworkId` | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `RegisteredGatewayArn` | string | query `registeredGatewayArn` | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the gateway. |
| `AwsRegion` | string | query `awsRegion` | no | length 1..63; pattern `^[\s\S]*$` | The Amazon Web Services Region. |
| `AccountId` | string | query `accountId` | no | length 12..12; pattern `^[\s\S]*$` | The Amazon Web Services account ID. |
| `ResourceType` | string | query `resourceType` | no | length 0..256; pattern `^[\s\S]*$` | The resource type.<br>The following are the supported resource types for Direct Connect:<br>- `dxcon`<br>- `dx-gateway`<br>- `dx-vif`<br>The following are the supported resource types for Network Manager:<br>- `attachment`<br>- `connect-peer`<br>- `connection`<br>- `core-network`<br>- `device`<br>- `link`<br>- `peering`<br>- `site`<br>The following are the supported resource types for Amazon VPC:<br>- `customer-gateway`<br>- `transit-gateway`<br>- `transit-gateway-attachment`<br>- `transit-gateway-connect-peer`<br>- `transit-gateway-route-table`<br>- `vpn-connection` |
| `ResourceArn` | string | query `resourceArn` | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the resource. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetNetworkResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkResources` | list<[NetworkResource](shapes-2.md#networkresource)> | body |  | The network resources. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetNetworkRoutes`

- Gets the network routes of the specified global network.
- HTTP: `POST /global-networks/{GlobalNetworkId}/network-routes` (success 200)
- CLI: `aws networkmanager get-network-routes`
- boto3: `get_network_routes` (client `networkmanager`)
- IAM actions: `networkmanager:GetNetworkRoutes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkRoutes`, pageSize `MaxResults`

Request (`GetNetworkRoutesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `RouteTableIdentifier` | [RouteTableIdentifier](shapes-1.md#routetableidentifier) | body | yes |  | The ID of the route table. |
| `ExactCidrMatches` | list<string> | body | no |  | An exact CIDR block. |
| `LongestPrefixMatches` | list<string> | body | no |  | The most specific route that matches the traffic (longest prefix match). |
| `SubnetOfMatches` | list<string> | body | no |  | The routes with a subnet that match the specified CIDR filter. |
| `SupernetOfMatches` | list<string> | body | no |  | The routes with a CIDR that encompasses the CIDR filter. Example: If you specify 10.0.1.0/30, then the result returns 10.0.1.0/29. |
| `PrefixListIds` | list<string> | body | no |  | The IDs of the prefix lists. |
| `States` | list<[RouteState](shapes-1.md#routestate)> | body | no |  | The route states. |
| `Types` | list<[RouteType](shapes-1.md#routetype)> | body | no |  | The route types. |
| `DestinationFilters` | map<string, list<string>> | body | no |  | Filter by route table destination. Possible Values: TRANSIT_GATEWAY_ATTACHMENT_ID, RESOURCE_ID, or RESOURCE_TYPE. |
| `MaxResults` | integer | body | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | body | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetNetworkRoutesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RouteTableArn` | string | body | length 0..1500; pattern `^[\s\S]*$` | The ARN of the route table. |
| `CoreNetworkSegmentEdge` | [CoreNetworkSegmentEdgeIdentifier](shapes-1.md#corenetworksegmentedgeidentifier) | body |  | Describes a core network segment edge. |
| `CoreNetworkNetworkFunctionGroup` | [CoreNetworkNetworkFunctionGroupIdentifier](shapes-1.md#corenetworknetworkfunctiongroupidentifier) | body |  | Describes the network function group route table that the routes are from. This field is present only when you specify `CoreNetworkNetworkFunctionGroup` in `RouteTableIdentifier`. |
| `RouteTableType` | [RouteTableType](shapes-1.md#routetabletype) | body |  | The route table type. |
| `RouteTableTimestamp` | timestamp | body |  | The time when Network Manager last collected the routes in the route table. |
| `NetworkRoutes` | list<[NetworkRoute](shapes-1.md#networkroute)> | body |  | The network routes. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetNetworkTelemetry`

- Gets the network telemetry of the specified global network.
- HTTP: `GET /global-networks/{GlobalNetworkId}/network-telemetry` (success 200)
- CLI: `aws networkmanager get-network-telemetry`
- boto3: `get_network_telemetry` (client `networkmanager`)
- IAM actions: `networkmanager:GetNetworkTelemetry`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkTelemetry`, pageSize `MaxResults`

Request (`GetNetworkTelemetryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `CoreNetworkId` | string | query `coreNetworkId` | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `RegisteredGatewayArn` | string | query `registeredGatewayArn` | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the gateway. |
| `AwsRegion` | string | query `awsRegion` | no | length 1..63; pattern `^[\s\S]*$` | The Amazon Web Services Region. |
| `AccountId` | string | query `accountId` | no | length 12..12; pattern `^[\s\S]*$` | The Amazon Web Services account ID. |
| `ResourceType` | string | query `resourceType` | no | length 0..256; pattern `^[\s\S]*$` | The resource type. The following are the supported resource types:<br>- `connect-peer`<br>- `transit-gateway-connect-peer`<br>- `vpn-connection` |
| `ResourceArn` | string | query `resourceArn` | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the resource. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetNetworkTelemetryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkTelemetry` | list<[NetworkTelemetry](shapes-1.md#networktelemetry)> | body |  | The network telemetry. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetResourcePolicy`

- Returns information about a resource policy.
- HTTP: `GET /resource-policy/{ResourceArn}` (success 200)
- CLI: `aws networkmanager get-resource-policy`
- boto3: `get_resource_policy` (client `networkmanager`)
- IAM actions: `networkmanager:GetResourcePolicy`

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..1500; pattern `^[\s\S]*$` | The ARN of the resource. |

Response (`GetResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyDocument` | string | body | length 0..10000000; pattern `^[\s\S]*$` | The resource policy document. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetRouteAnalysis`

- Gets information about the specified route analysis.
- HTTP: `GET /global-networks/{GlobalNetworkId}/route-analyses/{RouteAnalysisId}` (success 200)
- CLI: `aws networkmanager get-route-analysis`
- boto3: `get_route_analysis` (client `networkmanager`)
- IAM actions: `networkmanager:GetRouteAnalysis`

Request (`GetRouteAnalysisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `RouteAnalysisId` | string | uri | yes | length 0..256; pattern `^[\s\S]*$` | The ID of the route analysis. |

Response (`GetRouteAnalysisResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RouteAnalysis` | [RouteAnalysis](shapes-1.md#routeanalysis) | body |  | The route analysis. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetSiteToSiteVpnAttachment`

- Returns information about a site-to-site VPN attachment.
- HTTP: `GET /site-to-site-vpn-attachments/{AttachmentId}` (success 200)
- CLI: `aws networkmanager get-site-to-site-vpn-attachment`
- boto3: `get_site_to_site_vpn_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:GetSiteToSiteVpnAttachment`

Request (`GetSiteToSiteVpnAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |

Response (`GetSiteToSiteVpnAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SiteToSiteVpnAttachment` | [SiteToSiteVpnAttachment](shapes-2.md#sitetositevpnattachment) | body |  | Describes the site-to-site attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetSites`

- Gets information about one or more of your sites in a global network.
- HTTP: `GET /global-networks/{GlobalNetworkId}/sites` (success 200)
- CLI: `aws networkmanager get-sites`
- boto3: `get_sites` (client `networkmanager`)
- IAM actions: `networkmanager:GetSites`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Sites`, pageSize `MaxResults`

Request (`GetSitesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `SiteIds` | list<string> | query `siteIds` | no |  | One or more site IDs. The maximum is 10. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetSitesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Sites` | list<[Site](shapes-2.md#site)> | body |  | The sites. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetSseConnect`

- Returns information about an SSE connect, including its state, link status, Regions, and peer health.
- HTTP: `GET /sse-connects/{SseConnectId}` (success 200)
- CLI: `aws networkmanager get-sse-connect`
- boto3: `get_sse_connect` (client `networkmanager`)
- IAM actions: `networkmanager:GetSseConnect`, `networkmanager:ListTagsForResource`

Request (`GetSseConnectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SseConnectId` | string | uri | yes | length 1..50; pattern `^sse-connect-[0-9a-f]{8,17}$` | The ID of the SSE connect. |

Response (`GetSseConnectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SseConnect` | [SseConnect](shapes-2.md#sseconnect) | body |  | Information about the SSE connect. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetSseConnect`, lines 10286-10317 of the model file, verbatim): To get an SSE connect

```json
          {
            "title": "To get an SSE connect",
            "documentation": "The following example returns an SSE connect that is linked to the SSE provider and has an attachment in aa-example-1.",
            "input": {
              "SseConnectId": "sse-connect-1234567890abcdef0"
            },
            "output": {
              "SseConnect": {
                "SseConnectId": "sse-connect-1234567890abcdef0",
                "SseConnectArn": "arn:aws:networkmanager::111122223333:sse-connect/sse-connect-1234567890abcdef0",
                "Description": "Branch internet egress",
                "SseRegions": [
                  {
                    "RegionName": "aa-example-1",
                    "PeerHealthStatus": "HEALTHY"
                  },
                  {
                    "RegionName": "aa-example-2",
                    "PeerHealthStatus": "HEALTHY"
                  }
                ],
                "AttachmentRegions": [
                  {
                    "RegionName": "aa-example-1"
                  }
                ],
                "SseVendor": "PALO_ALTO",
                "State": "AVAILABLE",
                "PartnerLinkStatus": "LINKED"
              }
            }
          }
```

### `GetSseConnectAttachment`

- Returns information about an attachment between an SSE connect and a Cloud WAN core network.
- HTTP: `GET /sse-connect-attachments/{AttachmentId}` (success 200)
- CLI: `aws networkmanager get-sse-connect-attachment`
- boto3: `get_sse_connect_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:GetSseConnectAttachment`

Request (`GetSseConnectAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |

Response (`GetSseConnectAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SseConnectAttachment` | [SseConnectAttachment](shapes-2.md#sseconnectattachment) | body |  | Information about the SSE connect core network attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetSseConnectAttachment`, lines 10354-10371 of the model file, verbatim): To get an SSE connect core network attachment

```json
          {
            "title": "To get an SSE connect core network attachment",
            "documentation": "The following example returns an attachment between an SSE connect and a Cloud WAN core network.",
            "input": {
              "AttachmentId": "attachment-1234567890abcdef0"
            },
            "output": {
              "SseConnectAttachment": {
                "Attachment": {
                  "CoreNetworkId": "core-network-1234567890abcdef0",
                  "AttachmentId": "attachment-1234567890abcdef0",
                  "OwnerAccountId": "111122223333",
                  "State": "AVAILABLE"
                },
                "SseConnectArn": "arn:aws:networkmanager::111122223333:sse-connect/sse-connect-1234567890abcdef0"
              }
            }
          }
```

### `GetSseConnectRoutes`

- Lists the routes of an SSE connect in a Region. You can filter the routes by destination CIDR block or by route destination. Results are paginated. Use the `NextToken` parameter to retrieve additional results.
- HTTP: `POST /sse-connects/{SseConnectId}/routes` (success 200)
- CLI: `aws networkmanager get-sse-connect-routes`
- boto3: `get_sse_connect_routes` (client `networkmanager`)
- IAM actions: `networkmanager:GetSseConnectRoutes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Routes`, pageSize `MaxResults`

Request (`GetSseConnectRoutesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SseConnectId` | string | uri | yes | length 1..50; pattern `^sse-connect-[0-9a-f]{8,17}$` | The ID of the SSE connect. |
| `RegionName` | string | body | yes | length 1..63; pattern `^[\s\S]*$` | The Region to return routes for. The Region must be one of the Regions of the SSE connect or a Region where the SSE connect has an attachment. |
| `MaxResults` | integer | body | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | body | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |
| `DestinationFilters` | map<string, list<string>> | body | no | length 0..20 | Filters the routes by route destination. A route matches a filter if any of its destinations has one of the filter values. If you specify more than one filter, a route must match all of them. The following filters are supported:<br>- `sse-connect-transit-gateway-attachment-id` – The ID of an SSE connect transit gateway attachment.<br>- `sse-connect-core-network-attachment-id` – The ID of an SSE connect core network attachment.<br>- `sse-region` – The Region of the SSE provider destination.<br>- `sse-vendor` – The SSE provider of the destination.<br>- `sse-route-type` – The type of SSE provider route, `DEFAULT` or `SNAT`. |
| `ExactCidrMatches` | list<string> | body | no | length 0..10 | Returns only the routes whose destination CIDR block exactly matches one of these CIDR blocks. |

Response (`GetSseConnectRoutesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Routes` | list<[SseConnectRoute](shapes-1.md#sseconnectroute)> | body |  | The routes. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetSseConnectRoutes`, lines 10468-10503 of the model file, verbatim): To get the routes of an SSE connect

```json
          {
            "title": "To get the routes of an SSE connect",
            "documentation": "The following example returns the routes of an SSE connect in aa-example-1. Traffic from the attached network uses the default route to reach the SSE provider. Traffic from the SSE provider uses the 10.0.0.0/16 route to reach the attached transit gateway.",
            "input": {
              "SseConnectId": "sse-connect-1234567890abcdef0",
              "RegionName": "aa-example-1"
            },
            "output": {
              "Routes": [
                {
                  "DestinationCidrBlock": "0.0.0.0/0",
                  "Destinations": [
                    {
                      "SseDestination": {
                        "SseRegion": "aa-example-1",
                        "SseVendor": "PALO_ALTO",
                        "SseRouteType": "DEFAULT"
                      }
                    }
                  ],
                  "Source": "ATTACHED_NETWORK"
                },
                {
                  "DestinationCidrBlock": "10.0.0.0/16",
                  "Destinations": [
                    {
                      "TransitGatewayDestination": {
                        "SseConnectTransitGatewayAttachmentId": "sse-connect-tgw-attach-1234567890abcdef0"
                      }
                    }
                  ],
                  "Source": "SSE"
                }
              ]
            }
          }
```

### `GetSseConnectTransitGatewayAttachment`

- Returns information about an SSE connect transit gateway attachment, including the ID of the underlying transit gateway attachment.
- HTTP: `GET /sse-connect-tgw-attachments/{SseConnectTransitGatewayAttachmentId}` (success 200)
- CLI: `aws networkmanager get-sse-connect-transit-gateway-attachment`
- boto3: `get_sse_connect_transit_gateway_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:GetSseConnectTransitGatewayAttachment`, `networkmanager:ListTagsForResource`

Request (`GetSseConnectTransitGatewayAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SseConnectTransitGatewayAttachmentId` | string | uri | yes | length 1..50; pattern `^sse-connect-tgw-attach-[0-9a-f]{17}$` | The ID of the SSE connect transit gateway attachment. |

Response (`GetSseConnectTransitGatewayAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SseConnectTransitGatewayAttachment` | [SseConnectTransitGatewayAttachment](shapes-2.md#sseconnecttransitgatewayattachment) | body |  | Information about the SSE connect transit gateway attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetSseConnectTransitGatewayAttachment`, lines 10614-10631 of the model file, verbatim): To get an SSE connect transit gateway attachment

```json
          {
            "title": "To get an SSE connect transit gateway attachment",
            "documentation": "The following example returns an SSE connect transit gateway attachment that is waiting for the transit gateway owner to accept it.",
            "input": {
              "SseConnectTransitGatewayAttachmentId": "sse-connect-tgw-attach-1234567890abcdef0"
            },
            "output": {
              "SseConnectTransitGatewayAttachment": {
                "SseConnectTransitGatewayAttachmentId": "sse-connect-tgw-attach-1234567890abcdef0",
                "SseConnectTransitGatewayAttachmentArn": "arn:aws:networkmanager::111122223333:sse-connect-tgw-attachment/sse-connect-tgw-attach-1234567890abcdef0",
                "SseConnectId": "sse-connect-1234567890abcdef0",
                "OwnerAccountId": "111122223333",
                "TransitGatewayArn": "arn:aws:ec2:aa-example-1:444455556666:transit-gateway/tgw-1234567890abcdef0",
                "TransitGatewayAttachmentId": "tgw-attach-1234567890abcdef0",
                "State": "PENDING_ATTACHMENT_ACCEPTANCE"
              }
            }
          }
```

### `GetTransitGatewayConnectPeerAssociations`

- Gets information about one or more of your transit gateway Connect peer associations in a global network.
- HTTP: `GET /global-networks/{GlobalNetworkId}/transit-gateway-connect-peer-associations` (success 200)
- CLI: `aws networkmanager get-transit-gateway-connect-peer-associations`
- boto3: `get_transit_gateway_connect_peer_associations` (client `networkmanager`)
- IAM actions: `networkmanager:GetTransitGatewayConnectPeerAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayConnectPeerAssociations`, pageSize `MaxResults`

Request (`GetTransitGatewayConnectPeerAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `TransitGatewayConnectPeerArns` | list<string> | query `transitGatewayConnectPeerArns` | no |  | One or more transit gateway Connect peer Amazon Resource Names (ARNs). |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetTransitGatewayConnectPeerAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayConnectPeerAssociations` | list<[TransitGatewayConnectPeerAssociation](shapes-2.md#transitgatewayconnectpeerassociation)> | body |  | Information about the transit gateway Connect peer associations. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token to use for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetTransitGatewayPeering`

- Returns information about a transit gateway peer.
- HTTP: `GET /transit-gateway-peerings/{PeeringId}` (success 200)
- CLI: `aws networkmanager get-transit-gateway-peering`
- boto3: `get_transit_gateway_peering` (client `networkmanager`)
- IAM actions: `networkmanager:GetTransitGatewayPeering`

Request (`GetTransitGatewayPeeringRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PeeringId` | string | uri | yes | length 0..50; pattern `^peering-([0-9a-f]{8,17})$` | The ID of the peering request. |

Response (`GetTransitGatewayPeeringResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPeering` | [TransitGatewayPeering](shapes-2.md#transitgatewaypeering) | body |  | Returns information about a transit gateway peering. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetTransitGatewayRegistrations`

- Gets information about the transit gateway registrations in a specified global network.
- HTTP: `GET /global-networks/{GlobalNetworkId}/transit-gateway-registrations` (success 200)
- CLI: `aws networkmanager get-transit-gateway-registrations`
- boto3: `get_transit_gateway_registrations` (client `networkmanager`)
- IAM actions: `networkmanager:GetTransitGatewayRegistrations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TransitGatewayRegistrations`, pageSize `MaxResults`

Request (`GetTransitGatewayRegistrationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `TransitGatewayArns` | list<string> | query `transitGatewayArns` | no |  | The Amazon Resource Names (ARNs) of one or more transit gateways. The maximum is 10. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetTransitGatewayRegistrationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRegistrations` | list<[TransitGatewayRegistration](shapes-2.md#transitgatewayregistration)> | body |  | The transit gateway registrations. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetTransitGatewayRouteTableAttachment`

- Returns information about a transit gateway route table attachment.
- HTTP: `GET /transit-gateway-route-table-attachments/{AttachmentId}` (success 200)
- CLI: `aws networkmanager get-transit-gateway-route-table-attachment`
- boto3: `get_transit_gateway_route_table_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:GetTransitGatewayRouteTableAttachment`

Request (`GetTransitGatewayRouteTableAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the transit gateway route table attachment. |

Response (`GetTransitGatewayRouteTableAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableAttachment` | [TransitGatewayRouteTableAttachment](shapes-2.md#transitgatewayroutetableattachment) | body |  | Returns information about the transit gateway route table attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetVpcAttachment`

- Returns information about a VPC attachment.
- HTTP: `GET /vpc-attachments/{AttachmentId}` (success 200)
- CLI: `aws networkmanager get-vpc-attachment`
- boto3: `get_vpc_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:GetVpcAttachment`

Request (`GetVpcAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |

Response (`GetVpcAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcAttachment` | [VpcAttachment](shapes-2.md#vpcattachment) | body |  | Returns details about a VPC attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAttachmentNatConfigurations`

- Returns the NAT configurations of core network attachments. You must specify either a core network ID or an attachment ID. Only the core network owner can list NAT configurations.
- HTTP: `POST /nat-configurations` (success 200)
- CLI: `aws networkmanager list-attachment-nat-configurations`
- boto3: `list_attachment_nat_configurations` (client `networkmanager`)
- IAM actions: `networkmanager:ListAttachmentNatConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AttachmentNatConfigurations`, pageSize `MaxResults`

Request (`ListAttachmentNatConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | body | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. Returns the NAT configurations of attachments in the core network that support NAT. |
| `AttachmentId` | string | body | no | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of an attachment. Returns the NAT configuration of the specified attachment. If you specify both an attachment ID and a core network ID, the attachment ID is used. |
| `Filters` | map<string, list<string>> | body | no |  | The filters to apply to the results. Values for the same filter are joined with OR, and different filters are joined with AND. You can specify up to 10 filter values in total. The following filters are supported:<br>- `nat-gateway-support`: The state of NAT gateway support on the attachment, for example `ENABLED`.<br>- `nat-system-route-support`: Whether system routes are installed for the attachment, `true` or `false`.<br>- `rule-number`: The rule number of a NAT rule.<br>- `match-source-cidr`: The source CIDR block of a NAT rule. The value must exactly match the CIDR block of the rule.<br>- `nat-cidr`: The NAT CIDR block of a NAT rule. The value must exactly match the CIDR block of the rule.<br>- `nat-rule-state`: The state of a NAT rule, for example `ACTIVATED`. |
| `MaxResults` | integer | body | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | body | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListAttachmentNatConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AttachmentNatConfigurations` | list<[AttachmentNatConfiguration](shapes-1.md#attachmentnatconfiguration)> | body | length 0..500 | The NAT configurations of the attachments. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAttachmentRoutingPolicyAssociations`

- Lists the routing policy associations for attachments in a core network.
- HTTP: `GET /routing-policy-label/core-network/{CoreNetworkId}` (success 200)
- CLI: `aws networkmanager list-attachment-routing-policy-associations`
- boto3: `list_attachment_routing_policy_associations` (client `networkmanager`)
- IAM actions: `networkmanager:ListAttachmentRoutingPolicyAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AttachmentRoutingPolicyAssociations`, pageSize `MaxResults`

Request (`ListAttachmentRoutingPolicyAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network to list attachment routing policy associations for. |
| `AttachmentId` | string | query `attachmentId` | no | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of a specific attachment to filter the routing policy associations. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return in a single page. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListAttachmentRoutingPolicyAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AttachmentRoutingPolicyAssociations` | list<[AttachmentRoutingPolicyAssociationSummary](shapes-1.md#attachmentroutingpolicyassociationsummary)> | body |  | The list of attachment routing policy associations. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAttachments`

- Returns a list of core network attachments.
- HTTP: `GET /attachments` (success 200)
- CLI: `aws networkmanager list-attachments`
- boto3: `list_attachments` (client `networkmanager`)
- IAM actions: `networkmanager:ListAttachments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Attachments`, pageSize `MaxResults`

Request (`ListAttachmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | query `coreNetworkId` | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `AttachmentType` | [AttachmentType](shapes-1.md#attachmenttype) | query `attachmentType` | no |  | The type of attachment. |
| `EdgeLocation` | string | query `edgeLocation` | no | length 1..63; pattern `^[\s\S]*$` | The Region where the edge is located. |
| `State` | [AttachmentState](shapes-1.md#attachmentstate) | query `state` | no |  | The state of the attachment. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListAttachmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Attachments` | list<[Attachment](shapes-2.md#attachment)> | body |  | Describes the list of attachments. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListConnectPeers`

- Returns a list of core network Connect peers.
- HTTP: `GET /connect-peers` (success 200)
- CLI: `aws networkmanager list-connect-peers`
- boto3: `list_connect_peers` (client `networkmanager`)
- IAM actions: `networkmanager:ListConnectPeers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConnectPeers`, pageSize `MaxResults`

Request (`ListConnectPeersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | query `coreNetworkId` | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `ConnectAttachmentId` | string | query `connectAttachmentId` | no | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListConnectPeersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectPeers` | list<[ConnectPeerSummary](shapes-1.md#connectpeersummary)> | body |  | Describes the Connect peers. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListContextChanges`

- Returns the context entries that were added to or removed from a context store after the specified version. The context store must be in the `AVAILABLE` state.
- HTTP: `GET /context-stores/{ContextStoreId}/context-changes` (success 200)
- CLI: `aws networkmanager list-context-changes`
- boto3: `list_context_changes` (client `networkmanager`)
- IAM actions: `networkmanager:ListContextChanges`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ContextChanges`, pageSize `MaxResults`

Request (`ListContextChangesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContextStoreId` | string | uri | yes | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store. |
| `FromVersionId` | string | query `fromVersionId` | yes | length 0..256; pattern `^[\s\S]*$` | The version to return changes from. Specify a version returned by `ListContexts`, `GetContextVersion`, or the `ToVersionId` of a previous `ListContextChanges` request. If the version is no longer available, the request fails, and you must call `ListContexts` to get the current context entries. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListContextChangesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContextChanges` | list<[ContextChange](shapes-1.md#contextchange)> | body |  | The context entries that were added or removed. |
| `FromVersionId` | string | body | length 0..256; pattern `^[\s\S]*$` | The version that the changes start from. |
| `ToVersionId` | string | body | length 0..256; pattern `^[\s\S]*$` | The version that the changes bring the context entries up to. To get later changes, specify this value as `FromVersionId` in your next request. All pages of the same request return the same version. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListContextStoreAssociations`

- Returns the transit gateway associations of a context store.
- HTTP: `GET /context-stores/{ContextStoreId}/associations` (success 200)
- CLI: `aws networkmanager list-context-store-associations`
- boto3: `list_context_store_associations` (client `networkmanager`)
- IAM actions: `networkmanager:ListContextStoreAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ContextStoreAssociations`, pageSize `MaxResults`

Request (`ListContextStoreAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContextStoreId` | string | uri | yes | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListContextStoreAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContextStoreAssociations` | list<[ContextStoreAssociation](shapes-1.md#contextstoreassociation)> | body |  | The context store associations. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListContextStores`

- Returns the context stores in your account. You can optionally return only the context stores in a specific global network.
- HTTP: `GET /context-stores` (success 200)
- CLI: `aws networkmanager list-context-stores`
- boto3: `list_context_stores` (client `networkmanager`)
- IAM actions: `networkmanager:ListContextStores`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ContextStores`, pageSize `MaxResults`

Request (`ListContextStoresRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | query `globalNetworkId` | no | length 0..50; pattern `^[\s\S]*$` | The ID of a global network. If you specify this parameter, only the context stores in the global network are returned. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListContextStoresResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContextStores` | list<[ContextStore](shapes-1.md#contextstore)> | body |  | The context stores. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListContexts`

- Returns the context entries of a context store, and the version of the context entries. To get the context entries that were added or removed after this version, specify the returned `VersionId` in a `ListContextChanges` request. The context store must be in the `AVAILABLE` state.
- HTTP: `GET /context-stores/{ContextStoreId}/contexts` (success 200)
- CLI: `aws networkmanager list-contexts`
- boto3: `list_contexts` (client `networkmanager`)
- IAM actions: `networkmanager:ListContexts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Contexts`, pageSize `MaxResults`

Request (`ListContextsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContextStoreId` | string | uri | yes | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListContextsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Contexts` | list<[ContextEntry](shapes-1.md#contextentry)> | body |  | The context entries. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |
| `VersionId` | string | body | length 0..256; pattern `^[\s\S]*$` | The version of the returned context entries. All pages of the same request return the same version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCoreNetworkPolicyVersions`

- Returns a list of core network policy versions.
- HTTP: `GET /core-networks/{CoreNetworkId}/core-network-policy-versions` (success 200)
- CLI: `aws networkmanager list-core-network-policy-versions`
- boto3: `list_core_network_policy_versions` (client `networkmanager`)
- IAM actions: `networkmanager:ListCoreNetworkPolicyVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CoreNetworkPolicyVersions`, pageSize `MaxResults`

Request (`ListCoreNetworkPolicyVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListCoreNetworkPolicyVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkPolicyVersions` | list<[CoreNetworkPolicyVersion](shapes-1.md#corenetworkpolicyversion)> | body |  | Describes core network policy versions. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCoreNetworkPrefixListAssociations`

- Lists the prefix list associations for a core network.
- HTTP: `GET /prefix-list/core-network/{CoreNetworkId}` (success 200)
- CLI: `aws networkmanager list-core-network-prefix-list-associations`
- boto3: `list_core_network_prefix_list_associations` (client `networkmanager`)
- IAM actions: `networkmanager:ListCoreNetworkPrefixListAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PrefixListAssociations`, pageSize `MaxResults`

Request (`ListCoreNetworkPrefixListAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network to list prefix list associations for. |
| `PrefixListArn` | string | query `prefixListArn` | no | length 0..500; pattern `^[\s\S]*$` | The ARN of a specific prefix list to filter the associations. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return in a single page. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListCoreNetworkPrefixListAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PrefixListAssociations` | list<[PrefixListAssociation](shapes-1.md#prefixlistassociation)> | body |  | The list of prefix list associations for the core network. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCoreNetworkRoutingInformation`

- Lists routing information for a core network, including routes and their attributes.
- HTTP: `POST /core-networks/{CoreNetworkId}/core-network-routing-information` (success 200)
- CLI: `aws networkmanager list-core-network-routing-information`
- boto3: `list_core_network_routing_information` (client `networkmanager`)
- IAM actions: `networkmanager:ListCoreNetworkRoutingInformation`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CoreNetworkRoutingInformation`, pageSize `MaxResults`

Request (`ListCoreNetworkRoutingInformationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network to retrieve routing information for. |
| `SegmentName` | string | body | yes | length 0..256; pattern `^[\s\S]*$` | The name of the segment to filter routing information by. |
| `EdgeLocation` | string | body | yes | length 1..63; pattern `^[\s\S]*$` | The edge location to filter routing information by. |
| `NextHopFilters` | map<string, list<string>> | body | no |  | Filters to apply based on next hop information. Each filter value must exactly match the corresponding next hop value. Values for the same filter are joined with OR, and different filters are joined with AND. The following filters are supported:<br>- `core-network-attachment-id`: The ID of the core network attachment for the next hop, for example `attachment-0123456789abcdef0`.<br>- `segment-name`: The name of the segment for the next hop.<br>- `edge-location`: The edge location for the next hop, for example `us-east-1`.<br>- `resource-id`: The ID of the resource for the next hop.<br>- `resource-type`: The type of resource for the next hop. The possible values are `vpc`, `vpn`, `connect-peer`, `direct-connect-gateway`, `transit-gateway-route-table`, `attachment`, and `blackhole`.<br>- `ip-address`: The IP address of the next hop. For a Site-to-Site VPN next hop, this is the outside IP address of the AWS side of the VPN tunnel. For a Connect peer next hop, this is the core network BGP address of the Connect peer. The value must be a single IPv4 or IPv6 address.<br>You can specify up to 10 filter values in total across `NextHopFilters` and the other match parameters in the request. Each filter value can be up to 256 characters. |
| `ExactPrefixMatches` | list<string> | body | no |  | Exact prefix values to match when filtering routing information. |
| `LongestPrefixMatches` | list<string> | body | no |  | Filters routing information based on the longest prefix that matches each provided IP address. |
| `SubnetOfMatches` | list<string> | body | no |  | Prefix values to filter routing information whose prefix is a subnet of the prefixes provided. |
| `SupernetOfMatches` | list<string> | body | no |  | Prefix values to filter routing information whose prefix is a supernet of the prefixes provided. |
| `LocalPreferenceMatches` | list<string> | body | no |  | Local preference values to match when filtering routing information. |
| `ExactAsPathMatches` | list<string> | body | no |  | Exact AS path values to match when filtering routing information. |
| `MedMatches` | list<string> | body | no |  | Multi-Exit Discriminator (MED) values to match when filtering routing information. |
| `CommunityMatches` | list<string> | body | no |  | BGP community values to match when filtering routing information. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of routing information entries to return in a single page. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListCoreNetworkRoutingInformationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkRoutingInformation` | list<[CoreNetworkRoutingInformation](shapes-1.md#corenetworkroutinginformation)> | body |  | The list of routing information for the core network. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCoreNetworks`

- Returns a list of owned and shared core networks.
- HTTP: `GET /core-networks` (success 200)
- CLI: `aws networkmanager list-core-networks`
- boto3: `list_core_networks` (client `networkmanager`)
- IAM actions: `networkmanager:ListCoreNetworks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CoreNetworks`, pageSize `MaxResults`

Request (`ListCoreNetworksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListCoreNetworksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworks` | list<[CoreNetworkSummary](shapes-1.md#corenetworksummary)> | body |  | Describes the list of core networks. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListOrganizationServiceAccessStatus`

- Gets the status of the Service Linked Role (SLR) deployment for the accounts in a given Amazon Web Services Organization.
- HTTP: `GET /organizations/service-access` (success 200)
- CLI: `aws networkmanager list-organization-service-access-status`
- boto3: `list_organization_service_access_status` (client `networkmanager`)
- IAM actions: `networkmanager:ListOrganizationServiceAccessStatus`

Request (`ListOrganizationServiceAccessStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListOrganizationServiceAccessStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OrganizationStatus` | [OrganizationStatus](shapes-1.md#organizationstatus) | body |  | Displays the status of an Amazon Web Services Organization. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

### `ListPeerings`

- Lists the peerings for a core network.
- HTTP: `GET /peerings` (success 200)
- CLI: `aws networkmanager list-peerings`
- boto3: `list_peerings` (client `networkmanager`)
- IAM actions: `networkmanager:ListPeerings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Peerings`, pageSize `MaxResults`

Request (`ListPeeringsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | query `coreNetworkId` | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `PeeringType` | [PeeringType](shapes-1.md#peeringtype) | query `peeringType` | no |  | Returns a list of a peering requests. |
| `EdgeLocation` | string | query `edgeLocation` | no | length 1..63; pattern `^[\s\S]*$` | Returns a list edge locations for the |
| `State` | [PeeringState](shapes-1.md#peeringstate) | query `state` | no |  | Returns a list of the peering request states. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListPeeringsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Peerings` | list<[Peering](shapes-2.md#peering)> | body |  | Lists the transit gateway peerings for the `ListPeerings` request. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSSERegions`

- Lists the Regions where an SSE provider is available. You can specify these Regions when you create or update an SSE connect. Results are paginated. Use the `NextToken` parameter to retrieve additional results.
- HTTP: `GET /sse-regions` (success 200)
- CLI: `aws networkmanager list-sse-regions`
- boto3: `list_sse_regions` (client `networkmanager`)
- IAM actions: `networkmanager:ListSSERegions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Regions`, pageSize `MaxResults`

Request (`ListSSERegionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SseVendor` | string | query `sseVendor` | yes | length 1..64 | The SSE provider. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListSSERegionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Regions` | list<string> | body |  | The Regions where the SSE provider is available. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListSSERegions`, lines 13260-13273 of the model file, verbatim): To list the Regions where an SSE provider is available

```json
          {
            "title": "To list the Regions where an SSE provider is available",
            "documentation": "The following example lists where an SSE provider is available.",
            "input": {
              "SseVendor": "PALO_ALTO"
            },
            "output": {
              "Regions": [
                "aa-example-3",
                "aa-example-1",
                "aa-example-2"
              ]
            }
          }
```

### `ListSseConnectTransitGatewayAttachments`

- Lists the SSE connect transit gateway attachments in your account. You can return only the attachments of a specific SSE connect. Results are paginated. Use the `NextToken` parameter to retrieve additional results.
- HTTP: `GET /sse-connect-tgw-attachments` (success 200)
- CLI: `aws networkmanager list-sse-connect-transit-gateway-attachments`
- boto3: `list_sse_connect_transit_gateway_attachments` (client `networkmanager`)
- IAM actions: `networkmanager:ListSseConnectTransitGatewayAttachments`, `networkmanager:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SseConnectTransitGatewayAttachments`, pageSize `MaxResults`

Request (`ListSseConnectTransitGatewayAttachmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SseConnectId` | string | query `sseConnectId` | no | length 1..50; pattern `^sse-connect-[0-9a-f]{8,17}$` | The ID of an SSE connect. If you specify this parameter, only the attachments of this SSE connect are returned. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListSseConnectTransitGatewayAttachmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SseConnectTransitGatewayAttachments` | list<[SseConnectTransitGatewayAttachment](shapes-2.md#sseconnecttransitgatewayattachment)> | body |  | The SSE connect transit gateway attachments. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListSseConnectTransitGatewayAttachments`, lines 13367-13386 of the model file, verbatim): To list the transit gateway attachments of an SSE connect

```json
          {
            "title": "To list the transit gateway attachments of an SSE connect",
            "documentation": "The following example lists the transit gateway attachments of an SSE connect.",
            "input": {
              "SseConnectId": "sse-connect-1234567890abcdef0"
            },
            "output": {
              "SseConnectTransitGatewayAttachments": [
                {
                  "SseConnectTransitGatewayAttachmentId": "sse-connect-tgw-attach-1234567890abcdef0",
                  "SseConnectTransitGatewayAttachmentArn": "arn:aws:networkmanager::111122223333:sse-connect-tgw-attachment/sse-connect-tgw-attach-1234567890abcdef0",
                  "SseConnectId": "sse-connect-1234567890abcdef0",
                  "OwnerAccountId": "111122223333",
                  "TransitGatewayArn": "arn:aws:ec2:aa-example-1:111122223333:transit-gateway/tgw-1234567890abcdef0",
                  "TransitGatewayAttachmentId": "tgw-attach-1234567890abcdef0",
                  "State": "AVAILABLE"
                }
              ]
            }
          }
```

### `ListSseConnects`

- Lists the SSE connects in your account. Results are paginated. Use the `NextToken` parameter to retrieve additional results.
- HTTP: `GET /sse-connects` (success 200)
- CLI: `aws networkmanager list-sse-connects`
- boto3: `list_sse_connects` (client `networkmanager`)
- IAM actions: `networkmanager:ListSseConnects`, `networkmanager:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SseConnects`, pageSize `MaxResults`

Request (`ListSseConnectsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListSseConnectsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SseConnects` | list<[SseConnect](shapes-2.md#sseconnect)> | body |  | The SSE connects. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListSseConnects`, lines 13476-13491 of the model file, verbatim): To list SSE connects

```json
          {
            "title": "To list SSE connects",
            "documentation": "The following example lists the SSE connects in your account.",
            "output": {
              "SseConnects": [
                {
                  "SseConnectId": "sse-connect-1234567890abcdef0",
                  "SseConnectArn": "arn:aws:networkmanager::111122223333:sse-connect/sse-connect-1234567890abcdef0",
                  "Description": "Branch internet egress",
                  "SseVendor": "PALO_ALTO",
                  "State": "AVAILABLE",
                  "PartnerLinkStatus": "LINKED"
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Lists the tags for a specified resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws networkmanager list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `networkmanager`)
- IAM actions: `networkmanager:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..1500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TagList` | list<[Tag](shapes-1.md#tag)> | body |  | The list of tags. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutAttachmentRoutingPolicyLabel`

- Applies a routing policy label to an attachment for traffic routing decisions.
- HTTP: `POST /routing-policy-label` (success 200)
- CLI: `aws networkmanager put-attachment-routing-policy-label`
- boto3: `put_attachment_routing_policy_label` (client `networkmanager`)
- IAM actions: `networkmanager:PutAttachmentRoutingPolicyLabel`

Request (`PutAttachmentRoutingPolicyLabelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | body | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network containing the attachment. |
| `AttachmentId` | string | body | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment to apply the routing policy label to. |
| `RoutingPolicyLabel` | string | body | yes | length 0..256; pattern `^[\s\S]*$` | The routing policy label to apply to the attachment. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`PutAttachmentRoutingPolicyLabelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | body | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network containing the attachment. |
| `AttachmentId` | string | body | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment that received the routing policy label. |
| `RoutingPolicyLabel` | string | body | length 0..256; pattern `^[\s\S]*$` | The routing policy label that was applied to the attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutCoreNetworkPolicy`

- Creates a new, immutable version of a core network policy. A subsequent change set is created showing the differences between the LIVE policy and the submitted policy.
- HTTP: `POST /core-networks/{CoreNetworkId}/core-network-policy` (success 200)
- CLI: `aws networkmanager put-core-network-policy`
- boto3: `put_core_network_policy` (client `networkmanager`)
- IAM actions: `networkmanager:PutCoreNetworkPolicy`

Request (`PutCoreNetworkPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `PolicyDocument` | string | body | yes | length 0..10000000; pattern `^[\s\S]*$` | The policy document. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | a core network policy description. |
| `LatestVersionId` | integer | body | no |  | The ID of a core network policy. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The client token associated with the request. |

Response (`PutCoreNetworkPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkPolicy` | [CoreNetworkPolicy](shapes-1.md#corenetworkpolicy) | body |  | Describes the changed core network policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`CoreNetworkPolicyException`](shapes-1.md#corenetworkpolicyexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmanager.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/networkmanager/2019-07-05/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/networkmanager/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

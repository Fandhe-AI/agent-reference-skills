---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json
---

# AWS Network Manager operations (networkmanager) (part 3/3)

## Signature / Usage

Operations of `networkmanager` (sdkId `NetworkManager`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `PutResourcePolicy`

- Creates or updates a resource policy.
- HTTP: `POST /resource-policy/{ResourceArn}` (success 200)
- CLI: `aws networkmanager put-resource-policy`
- boto3: `put_resource_policy` (client `networkmanager`)
- IAM actions: `networkmanager:PutResourcePolicy`

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyDocument` | string | body | yes | length 0..10000000; pattern `^[\s\S]*$` | The JSON resource policy document. |
| `ResourceArn` | string | uri | yes | length 0..1500; pattern `^[\s\S]*$` | The ARN of the resource policy. |

Response (`PutResourcePolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RegisterTransitGateway`

- Registers a transit gateway in your global network. Not all Regions support transit gateways for global networks. For a list of the supported Regions, see [Region Availability](https://docs.aws.amazon.com/network-manager/latest/tgwnm/what-are-global-networks.html#nm-available-regions) in the Amazon Web Services Transit Gateways for Global Networks User Guide. The transit gateway can be in any of the supported Amazon Web Services Regions, but it must be owned by the same Amazon Web Services account that owns the global network. You cannot register a transit gateway in more than one global network.
- HTTP: `POST /global-networks/{GlobalNetworkId}/transit-gateway-registrations` (success 200)
- CLI: `aws networkmanager register-transit-gateway`
- boto3: `register_transit_gateway` (client `networkmanager`)
- IAM actions: `networkmanager:RegisterTransitGateway`

Request (`RegisterTransitGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `TransitGatewayArn` | string | body | yes | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the transit gateway. |

Response (`RegisterTransitGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRegistration` | [TransitGatewayRegistration](shapes-2.md#transitgatewayregistration) | body |  | Information about the transit gateway registration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RejectAttachment`

- Rejects a core network attachment request.
- HTTP: `POST /attachments/{AttachmentId}/reject` (success 200)
- CLI: `aws networkmanager reject-attachment`
- boto3: `reject_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:RejectAttachment`

Request (`RejectAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |

Response (`RejectAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [Attachment](shapes-2.md#attachment) | body |  | Describes the rejected attachment request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RemoveAttachmentRoutingPolicyLabel`

- Removes a routing policy label from an attachment.
- HTTP: `DELETE /routing-policy-label/core-network/{CoreNetworkId}/attachment/{AttachmentId}` (success 200)
- CLI: `aws networkmanager remove-attachment-routing-policy-label`
- boto3: `remove_attachment_routing_policy_label` (client `networkmanager`)
- IAM actions: `networkmanager:RemoveAttachmentRoutingPolicyLabel`

Request (`RemoveAttachmentRoutingPolicyLabelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network containing the attachment. |
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment to remove the routing policy label from. |

Response (`RemoveAttachmentRoutingPolicyLabelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | body | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network containing the attachment. |
| `AttachmentId` | string | body | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment from which the routing policy label was removed. |
| `RoutingPolicyLabel` | string | body | length 0..256; pattern `^[\s\S]*$` | The routing policy label that was removed from the attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RestoreCoreNetworkPolicyVersion`

- Restores a previous policy version as a new, immutable version of a core network policy. A subsequent change set is created showing the differences between the LIVE policy and restored policy.
- HTTP: `POST /core-networks/{CoreNetworkId}/core-network-policy-versions/{PolicyVersionId}/restore` (success 200)
- CLI: `aws networkmanager restore-core-network-policy-version`
- boto3: `restore_core_network_policy_version` (client `networkmanager`)
- IAM actions: `networkmanager:RestoreCoreNetworkPolicyVersion`

Request (`RestoreCoreNetworkPolicyVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `PolicyVersionId` | integer | uri | yes |  | The ID of the policy version to restore. |

Response (`RestoreCoreNetworkPolicyVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkPolicy` | [CoreNetworkPolicy](shapes-1.md#corenetworkpolicy) | body |  | Describes the restored core network policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartOrganizationServiceAccessUpdate`

- Enables the Network Manager service for an Amazon Web Services Organization. This can only be called by a management account within the organization.
- HTTP: `POST /organizations/service-access` (success 200)
- CLI: `aws networkmanager start-organization-service-access-update`
- boto3: `start_organization_service_access_update` (client `networkmanager`)
- IAM actions: `networkmanager:StartOrganizationServiceAccessUpdate`

Request (`StartOrganizationServiceAccessUpdateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Action` | string | body | yes | length 0..50 | The action to take for the update request. This can be either `ENABLE` or `DISABLE`. |

Response (`StartOrganizationServiceAccessUpdateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OrganizationStatus` | [OrganizationStatus](shapes-1.md#organizationstatus) | body |  | The status of the service access update request for an Amazon Web Services Organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartRouteAnalysis`

- Starts analyzing the routing path between the specified source and destination. For more information, see [Route Analyzer](https://docs.aws.amazon.com/vpc/latest/tgw/route-analyzer.html).
- HTTP: `POST /global-networks/{GlobalNetworkId}/route-analyses` (success 200)
- CLI: `aws networkmanager start-route-analysis`
- boto3: `start_route_analysis` (client `networkmanager`)
- IAM actions: `networkmanager:StartRouteAnalysis`

Request (`StartRouteAnalysisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `Source` | [RouteAnalysisEndpointOptionsSpecification](shapes-1.md#routeanalysisendpointoptionsspecification) | body | yes |  | The source from which traffic originates. |
| `Destination` | [RouteAnalysisEndpointOptionsSpecification](shapes-1.md#routeanalysisendpointoptionsspecification) | body | yes |  | The destination. |
| `IncludeReturnPath` | boolean | body | no | model default `false` | Indicates whether to analyze the return path. The default is `false`. |
| `UseMiddleboxes` | boolean | body | no | model default `false` | Indicates whether to include the location of middlebox appliances in the route analysis. The default is `false`. |

Response (`StartRouteAnalysisResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RouteAnalysis` | [RouteAnalysis](shapes-1.md#routeanalysis) | body |  | The route analysis. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Tags a specified resource.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws networkmanager tag-resource`
- boto3: `tag_resource` (client `networkmanager`)
- IAM actions: `networkmanager:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..1500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the resource. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | yes |  | The tags to apply to the specified resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- Removes tags from a specified resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws networkmanager untag-resource`
- boto3: `untag_resource` (client `networkmanager`)
- IAM actions: `networkmanager:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..1500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the resource. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | The tag keys to remove from the specified resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAttachmentNatConfiguration`

- Updates the NAT configuration of a core network attachment. You can enable or disable NAT gateway support, specify whether the core network installs system routes for the NAT CIDR blocks, and replace the NAT rules of the attachment. Specify at least one of `NatGatewaySupport`, `NatSystemRouteSupport`, or `NatGatewayRules`.<br>Only the core network owner can update the NAT configuration of an attachment. The attachment must be in the `AVAILABLE`, `PENDING_ATTACHMENT_ACCEPTANCE`, or `PENDING_TAG_ACCEPTANCE` state. Changes are applied asynchronously, and the attachment is in the `UPDATING` state while they are applied. If the attachment is pending acceptance, the NAT configuration is stored and is applied after the attachment is accepted.
- HTTP: `PATCH /attachments/{AttachmentId}/nat-configuration` (success 200)
- CLI: `aws networkmanager update-attachment-nat-configuration`
- boto3: `update_attachment_nat_configuration` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateAttachmentNatConfiguration`

Request (`UpdateAttachmentNatConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment to update the NAT configuration for. |
| `NatGatewaySupport` | [NatGatewaySupportValue](shapes-1.md#natgatewaysupportvalue) | body | no |  | Specifies whether to enable or disable NAT gateway support on the attachment. When you disable NAT gateway support, the attachment keeps its NAT rules but doesn't apply them. To enable NAT gateway support, the attachment must have at least one NAT rule, either specified in this request or already configured on the attachment. If you omit this parameter, NAT gateway support is unchanged. |
| `NatSystemRouteSupport` | boolean | body | no |  | Specifies whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules. System routes have a route type of `SYSTEM`. NAT is applied to traffic whether or not this option is enabled. If you omit this parameter, the current value is unchanged. |
| `NatGatewayRules` | list<[NatRuleRequest](shapes-1.md#natrulerequest)> | body | no | length 0..50 | The complete set of NAT rules for the attachment, up to 50 rules. The rules that you specify replace the existing rules of the attachment, matched by rule number. Existing rules that aren't included in the request are deleted. To delete all NAT rules, specify an empty list. You can delete all NAT rules only when NAT gateway support is disabled, or when you disable it in the same request. If you omit this parameter, the existing rules are unchanged. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The client token associated with the request. |

Response (`UpdateAttachmentNatConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AttachmentId` | string | body | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |
| `NatGatewaySupport` | [NatGatewaySupportState](shapes-1.md#natgatewaysupportstate) | body |  | The state of NAT gateway support on the attachment. The transitional states `ENABLING` and `DISABLING` change to `ENABLED` or `DISABLED` after the update is applied. The state is `PENDING_ATTACHMENT_ACCEPTANCE` when NAT gateway support is enabled on an attachment that is pending acceptance. |
| `NatSystemRouteSupport` | boolean | body |  | Indicates whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules. |
| `NatGatewayRules` | list<[NatRule](shapes-1.md#natrule)> | body | length 0..50 | The NAT rules of the attachment, including rules that are being deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateConnection`

- Updates the information for an existing connection. To remove information for any of the parameters, specify an empty string.
- HTTP: `PATCH /global-networks/{GlobalNetworkId}/connections/{ConnectionId}` (success 200)
- CLI: `aws networkmanager update-connection`
- boto3: `update_connection` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateConnection`

Request (`UpdateConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `ConnectionId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the connection. |
| `LinkId` | string | body | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link for the first device in the connection. |
| `ConnectedLinkId` | string | body | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link for the second device in the connection. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the connection.<br>Length Constraints: Maximum length of 256 characters. |

Response (`UpdateConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connection` | [Connection](shapes-1.md#connection) | body |  | Information about the connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateContextStore`

- Updates the description of a context store. The context store must be in the `AVAILABLE` state.
- HTTP: `PATCH /context-stores/{ContextStoreId}` (success 200)
- CLI: `aws networkmanager update-context-store`
- boto3: `update_context_store` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateContextStore`

Request (`UpdateContextStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContextStoreId` | string | uri | yes | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The new description of the context store.<br>Constraints: Maximum length of 256 characters. Only printable ASCII characters are allowed. |

Response (`UpdateContextStoreResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContextStore` | [ContextStore](shapes-1.md#contextstore) | body |  | Information about the context store. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateCoreNetwork`

- Updates the description of a core network.
- HTTP: `PATCH /core-networks/{CoreNetworkId}` (success 200)
- CLI: `aws networkmanager update-core-network`
- boto3: `update_core_network` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateCoreNetwork`

Request (`UpdateCoreNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The description of the update. |

Response (`UpdateCoreNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetwork` | [CoreNetwork](shapes-1.md#corenetwork) | body |  | Returns information about a core network update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateDevice`

- Updates the details for an existing device. To remove information for any of the parameters, specify an empty string.
- HTTP: `PATCH /global-networks/{GlobalNetworkId}/devices/{DeviceId}` (success 200)
- CLI: `aws networkmanager update-device`
- boto3: `update_device` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateDevice`

Request (`UpdateDeviceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |
| `AWSLocation` | [AWSLocation](shapes-1.md#awslocation) | body | no |  | The Amazon Web Services location of the device, if applicable. For an on-premises device, you can omit this parameter. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the device.<br>Constraints: Maximum length of 256 characters. |
| `Type` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The type of the device. |
| `Vendor` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The vendor of the device.<br>Constraints: Maximum length of 128 characters. |
| `Model` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The model of the device.<br>Constraints: Maximum length of 128 characters. |
| `SerialNumber` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The serial number of the device.<br>Constraints: Maximum length of 128 characters. |
| `Location` | [Location](shapes-1.md#location) | body | no | sensitive |  |
| `SiteId` | string | body | no | length 0..50; pattern `^[\s\S]*$` | The ID of the site. |

Response (`UpdateDeviceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Device` | [Device](shapes-2.md#device) | body |  | Information about the device. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateDirectConnectGatewayAttachment`

- Updates the edge locations associated with an Amazon Web Services Direct Connect gateway attachment.
- HTTP: `PATCH /direct-connect-gateway-attachments/{AttachmentId}` (success 200)
- CLI: `aws networkmanager update-direct-connect-gateway-attachment`
- boto3: `update_direct_connect_gateway_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateDirectConnectGatewayAttachment`

Request (`UpdateDirectConnectGatewayAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the Direct Connect gateway attachment for the updated edge locations. |
| `EdgeLocations` | list<string> | body | no |  | One or more edge locations to update for the Direct Connect gateway attachment. The updated array of edge locations overwrites the previous array of locations. `EdgeLocations` is only used for Direct Connect gateway attachments. |

Response (`UpdateDirectConnectGatewayAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectConnectGatewayAttachment` | [DirectConnectGatewayAttachment](shapes-2.md#directconnectgatewayattachment) | body |  | Returns details of the Direct Connect gateway attachment with the updated edge locations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateGlobalNetwork`

- Updates an existing global network. To remove information for any of the parameters, specify an empty string.
- HTTP: `PATCH /global-networks/{GlobalNetworkId}` (success 200)
- CLI: `aws networkmanager update-global-network`
- boto3: `update_global_network` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateGlobalNetwork`

Request (`UpdateGlobalNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of your global network. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the global network.<br>Constraints: Maximum length of 256 characters. |

Response (`UpdateGlobalNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GlobalNetwork` | [GlobalNetwork](shapes-2.md#globalnetwork) | body |  | Information about the global network object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateLink`

- Updates the details for an existing link. To remove information for any of the parameters, specify an empty string.
- HTTP: `PATCH /global-networks/{GlobalNetworkId}/links/{LinkId}` (success 200)
- CLI: `aws networkmanager update-link`
- boto3: `update_link` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateLink`

Request (`UpdateLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `LinkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the link.<br>Constraints: Maximum length of 256 characters. |
| `Type` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The type of the link.<br>Constraints: Maximum length of 128 characters. |
| `Bandwidth` | [Bandwidth](shapes-1.md#bandwidth) | body | no |  | The upload and download speed in Mbps. |
| `Provider` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The provider of the link.<br>Constraints: Maximum length of 128 characters. |

Response (`UpdateLinkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Link` | [Link](shapes-2.md#link) | body |  | Information about the link. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateNetworkResourceMetadata`

- Updates the resource metadata for the specified global network.
- HTTP: `PATCH /global-networks/{GlobalNetworkId}/network-resources/{ResourceArn}/metadata` (success 200)
- CLI: `aws networkmanager update-network-resource-metadata`
- boto3: `update_network_resource_metadata` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateNetworkResourceMetadata`

Request (`UpdateNetworkResourceMetadataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `ResourceArn` | string | uri | yes | length 0..1500; pattern `^[\s\S]*$` | The ARN of the resource. |
| `Metadata` | map<string, string> | body | yes |  | The resource metadata. |

Response (`UpdateNetworkResourceMetadataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | body | length 0..1500; pattern `^[\s\S]*$` | The ARN of the resource. |
| `Metadata` | map<string, string> | body |  | The updated resource metadata. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateSite`

- Updates the information for an existing site. To remove information for any of the parameters, specify an empty string.
- HTTP: `PATCH /global-networks/{GlobalNetworkId}/sites/{SiteId}` (success 200)
- CLI: `aws networkmanager update-site`
- boto3: `update_site` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateSite`

Request (`UpdateSiteRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `SiteId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of your site. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of your site.<br>Constraints: Maximum length of 256 characters. |
| `Location` | [Location](shapes-1.md#location) | body | no | sensitive | The site location:<br>- `Address`: The physical address of the site.<br>- `Latitude`: The latitude of the site.<br>- `Longitude`: The longitude of the site. |

Response (`UpdateSiteResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Site` | [Site](shapes-2.md#site) | body |  | Information about the site. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateSseConnect`

- Updates the description or the Regions of an SSE connect. Specify at least one of `Description` or `SseRegions`. You can't change the SSE provider. The SSE connect must be in the `AVAILABLE` state.<br>You can't remove a Region while a core network is attached to the SSE connect in that Region. Update the core network attachment first.
- HTTP: `PATCH /sse-connects/{SseConnectId}` (success 200)
- CLI: `aws networkmanager update-sse-connect`
- boto3: `update_sse_connect` (client `networkmanager`)
- IAM actions: not listed in the Service Authorization Reference

Request (`UpdateSseConnectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SseConnectId` | string | uri | yes | length 1..50; pattern `^sse-connect-[0-9a-f]{8,17}$` | The ID of the SSE connect to update. |
| `SseRegions` | list<string> | body | no | length 2..30 | The complete list of Regions where the SSE connect peers with the SSE provider. This list replaces the current Regions. You must specify at least two Regions, and the SSE provider must be available in each Region. If you omit this parameter, the Regions are unchanged. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The new description of the SSE connect. If you omit this parameter, the description is unchanged. |
| `DryRun` | boolean | body | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `AccessDeniedException`. |

Response (`UpdateSseConnectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SseConnect` | [SseConnect](shapes-2.md#sseconnect) | body |  | Information about the SSE connect. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DryRunOperation`](shapes-1.md#dryrunoperation), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateSseConnect`, lines 19108-19140 of the model file, verbatim): To update the Regions of an SSE connect

```json
          {
            "title": "To update the Regions of an SSE connect",
            "documentation": "The following example replaces the Regions of an SSE connect with aa-example-1, aa-example-2, and aa-example-3.",
            "input": {
              "SseConnectId": "sse-connect-1234567890abcdef0",
              "SseRegions": [
                "aa-example-1",
                "aa-example-2",
                "aa-example-3"
              ]
            },
            "output": {
              "SseConnect": {
                "SseConnectId": "sse-connect-1234567890abcdef0",
                "SseConnectArn": "arn:aws:networkmanager::111122223333:sse-connect/sse-connect-1234567890abcdef0",
                "Description": "Branch internet egress",
                "SseRegions": [
                  {
                    "RegionName": "aa-example-1"
                  },
                  {
                    "RegionName": "aa-example-2"
                  },
                  {
                    "RegionName": "aa-example-3"
                  }
                ],
                "SseVendor": "PALO_ALTO",
                "State": "UPDATING",
                "PartnerLinkStatus": "LINKED"
              }
            }
          }
```

### `UpdateVpcAttachment`

- Updates a VPC attachment.
- HTTP: `PATCH /vpc-attachments/{AttachmentId}` (success 200)
- CLI: `aws networkmanager update-vpc-attachment`
- boto3: `update_vpc_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateVpcAttachment`

Request (`UpdateVpcAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |
| `AddSubnetArns` | list<string> | body | no |  | Adds a subnet ARN to the VPC attachment. |
| `RemoveSubnetArns` | list<string> | body | no |  | Removes a subnet ARN from the attachment. |
| `Options` | [VpcOptions](shapes-2.md#vpcoptions) | body | no |  | Additional options for updating the VPC attachment. |

Response (`UpdateVpcAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcAttachment` | [VpcAttachment](shapes-2.md#vpcattachment) | body |  | Describes the updated VPC attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmanager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/networkmanager/2019-07-05/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 13 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/networkmanager/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

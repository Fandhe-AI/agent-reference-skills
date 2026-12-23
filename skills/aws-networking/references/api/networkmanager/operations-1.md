---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json
---

# AWS Network Manager operations (networkmanager) (part 1/3)

## Signature / Usage

Operations of `networkmanager` (sdkId `NetworkManager`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AcceptAttachment`

- Accepts a core network attachment request.<br>Once the attachment request is accepted by a core network owner, the attachment is created and connected to a core network.
- HTTP: `POST /attachments/{AttachmentId}/accept` (success 200)
- CLI: `aws networkmanager accept-attachment`
- boto3: `accept_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:AcceptAttachment`

Request (`AcceptAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |

Response (`AcceptAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [Attachment](shapes-2.md#attachment) | body |  | The response to the attachment request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `AssociateConnectPeer`

- Associates a core network Connect peer with a device and optionally, with a link.<br>If you specify a link, it must be associated with the specified device. You can only associate core network Connect peers that have been created on a core network Connect attachment on a core network.
- HTTP: `POST /global-networks/{GlobalNetworkId}/connect-peer-associations` (success 200)
- CLI: `aws networkmanager associate-connect-peer`
- boto3: `associate_connect_peer` (client `networkmanager`)
- IAM actions: `networkmanager:AssociateConnectPeer`

Request (`AssociateConnectPeerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of your global network. |
| `ConnectPeerId` | string | body | yes | length 0..50; pattern `^connect-peer-([0-9a-f]{8,17})$` | The ID of the Connect peer. |
| `DeviceId` | string | body | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |
| `LinkId` | string | body | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |

Response (`AssociateConnectPeerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectPeerAssociation` | [ConnectPeerAssociation](shapes-1.md#connectpeerassociation) | body |  | The response to the Connect peer request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `AssociateContextStore`

- Associates a transit gateway with a context store. The transit gateway must be registered with the global network of the context store, and can't be associated with more than one context store. The context store must be in the `AVAILABLE` state.<br>The association is in the `ASSOCIATING` state when it's created, and changes to `ASSOCIATED` when it's complete.
- HTTP: `POST /context-stores/{ContextStoreId}/associations` (success 200)
- CLI: `aws networkmanager associate-context-store`
- boto3: `associate_context_store` (client `networkmanager`)
- IAM actions: `networkmanager:AssociateContextStore`

Request (`AssociateContextStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContextStoreId` | string | uri | yes | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store. |
| `TransitGatewayArn` | string | body | no | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the transit gateway to associate with the context store. |

Response (`AssociateContextStoreResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContextStoreAssociation` | [ContextStoreAssociation](shapes-1.md#contextstoreassociation) | body |  | Information about the context store association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `AssociateCustomerGateway`

- Associates a customer gateway with a device and optionally, with a link. If you specify a link, it must be associated with the specified device.<br>You can only associate customer gateways that are connected to a VPN attachment on a transit gateway or core network registered in your global network. When you register a transit gateway or core network, customer gateways that are connected to the transit gateway are automatically included in the global network. To list customer gateways that are connected to a transit gateway, use the [DescribeVpnConnections](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeVpnConnections.html) EC2 API and filter by `transit-gateway-id`.<br>You cannot associate a customer gateway with more than one device and link.
- HTTP: `POST /global-networks/{GlobalNetworkId}/customer-gateway-associations` (success 200)
- CLI: `aws networkmanager associate-customer-gateway`
- boto3: `associate_customer_gateway` (client `networkmanager`)
- IAM actions: `networkmanager:AssociateCustomerGateway`

Request (`AssociateCustomerGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CustomerGatewayArn` | string | body | yes | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the customer gateway. |
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | body | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |
| `LinkId` | string | body | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |

Response (`AssociateCustomerGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CustomerGatewayAssociation` | [CustomerGatewayAssociation](shapes-1.md#customergatewayassociation) | body |  | The customer gateway association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `AssociateLink`

- Associates a link to a device. A device can be associated to multiple links and a link can be associated to multiple devices. The device and link must be in the same global network and the same site.
- HTTP: `POST /global-networks/{GlobalNetworkId}/link-associations` (success 200)
- CLI: `aws networkmanager associate-link`
- boto3: `associate_link` (client `networkmanager`)
- IAM actions: `networkmanager:AssociateLink`

Request (`AssociateLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | body | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |
| `LinkId` | string | body | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |

Response (`AssociateLinkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LinkAssociation` | [LinkAssociation](shapes-1.md#linkassociation) | body |  | The link association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `AssociateTransitGatewayConnectPeer`

- Associates a transit gateway Connect peer with a device, and optionally, with a link. If you specify a link, it must be associated with the specified device.<br>You can only associate transit gateway Connect peers that have been created on a transit gateway that's registered in your global network.<br>You cannot associate a transit gateway Connect peer with more than one device and link.
- HTTP: `POST /global-networks/{GlobalNetworkId}/transit-gateway-connect-peer-associations` (success 200)
- CLI: `aws networkmanager associate-transit-gateway-connect-peer`
- boto3: `associate_transit_gateway_connect_peer` (client `networkmanager`)
- IAM actions: `networkmanager:AssociateTransitGatewayConnectPeer`

Request (`AssociateTransitGatewayConnectPeerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `TransitGatewayConnectPeerArn` | string | body | yes | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the Connect peer. |
| `DeviceId` | string | body | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |
| `LinkId` | string | body | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |

Response (`AssociateTransitGatewayConnectPeerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayConnectPeerAssociation` | [TransitGatewayConnectPeerAssociation](shapes-2.md#transitgatewayconnectpeerassociation) | body |  | The transit gateway Connect peer association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateConnectAttachment`

- Creates a core network Connect attachment from a specified core network attachment.<br>A core network Connect attachment is a GRE-based tunnel attachment that you can use to establish a connection between a core network and an appliance. A core network Connect attachment uses an existing VPC attachment as the underlying transport mechanism.
- HTTP: `POST /connect-attachments` (success 200)
- CLI: `aws networkmanager create-connect-attachment`
- boto3: `create_connect_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:CreateConnectAttachment`, `networkmanager:PutAttachmentRoutingPolicyLabel`, `networkmanager:TagResource`, `networkmanager:UpdateAttachmentNatConfiguration`

Request (`CreateConnectAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | body | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network where you want to create the attachment. |
| `EdgeLocation` | string | body | yes | length 1..63; pattern `^[\s\S]*$` | The Region where the edge is located. |
| `TransportAttachmentId` | string | body | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment between the two connections. |
| `RoutingPolicyLabel` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The routing policy label to apply to the Connect attachment for traffic routing decisions. |
| `NatGatewaySupport` | [NatGatewaySupportValue](shapes-1.md#natgatewaysupportvalue) | body | no |  | Specifies whether to enable NAT gateway support on the Connect attachment. NAT is supported only on Connect attachments that use the GRE tunnel protocol. Tunnel-less Connect attachments aren't supported. To enable NAT gateway support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled. Only the core network owner can configure NAT on an attachment. |
| `NatGatewayRules` | list<[NatRuleRequest](shapes-1.md#natrulerequest)> | body | no | length 0..50 | The NAT rules for the Connect attachment, up to 50 rules. |
| `Options` | [ConnectAttachmentOptions](shapes-2.md#connectattachmentoptions) | body | yes |  | Options for creating an attachment. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The list of key-value tags associated with the request. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The client token associated with the request. |

Response (`CreateConnectAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectAttachment` | [ConnectAttachment](shapes-2.md#connectattachment) | body |  | The response to a Connect attachment request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateConnectPeer`

- Creates a core network Connect peer for a specified core network connect attachment between a core network and an appliance. The peer address and transit gateway address must be the same IP address family (IPv4 or IPv6).
- HTTP: `POST /connect-peers` (success 200)
- CLI: `aws networkmanager create-connect-peer`
- boto3: `create_connect_peer` (client `networkmanager`)
- IAM actions: `networkmanager:CreateConnectPeer`, `networkmanager:TagResource`

Request (`CreateConnectPeerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectAttachmentId` | string | body | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the connection attachment. |
| `CoreNetworkAddress` | string | body | no | length 1..50; pattern `^[\s\S]*$` | A Connect peer core network address. This only applies only when the protocol is `GRE`. |
| `PeerAddress` | string | body | yes | length 1..50; pattern `^[\s\S]*$` | The Connect peer address. |
| `BgpOptions` | [BgpOptions](shapes-1.md#bgpoptions) | body | no |  | The Connect peer BGP options. This only applies only when the protocol is `GRE`. |
| `InsideCidrBlocks` | list<string> | body | no |  | The inside IP addresses used for BGP peering. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags associated with the peer request. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The client token associated with the request. |
| `SubnetArn` | string | body | no | length 0..500; pattern `^arn:[^:]{1,63}:ec2:[^:]{0,63}:[^:]{0,63}:subnet\/subnet-[0-9a-f]{8,17}$\|^$` | The subnet ARN for the Connect peer. This only applies only when the protocol is NO_ENCAP. |

Response (`CreateConnectPeerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectPeer` | [ConnectPeer](shapes-2.md#connectpeer) | body |  | The response to the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateConnection`

- Creates a connection between two devices. The devices can be a physical or virtual appliance that connects to a third-party appliance in a VPC, or a physical appliance that connects to another physical appliance in an on-premises network.
- HTTP: `POST /global-networks/{GlobalNetworkId}/connections` (success 200)
- CLI: `aws networkmanager create-connection`
- boto3: `create_connection` (client `networkmanager`)
- IAM actions: `networkmanager:CreateConnection`, `networkmanager:TagResource`

Request (`CreateConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | body | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the first device in the connection. |
| `ConnectedDeviceId` | string | body | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the second device in the connection. |
| `LinkId` | string | body | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link for the first device. |
| `ConnectedLinkId` | string | body | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link for the second device. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the connection.<br>Length Constraints: Maximum length of 256 characters. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags to apply to the resource during creation. |

Response (`CreateConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connection` | [Connection](shapes-1.md#connection) | body |  | Information about the connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateContextStore`

- Creates a context store in a global network. A context store maintains context entries, such as security groups, subnets, and attachments, for the resources connected to the transit gateways that you associate with it.<br>The context store is in the `PENDING` state when it's created, and changes to `AVAILABLE` when it's ready to use.
- HTTP: `POST /global-networks/{GlobalNetworkId}/context-stores` (success 200)
- CLI: `aws networkmanager create-context-store`
- boto3: `create_context_store` (client `networkmanager`)
- IAM actions: `networkmanager:CreateContextStore`, `networkmanager:TagResource`

Request (`CreateContextStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network to create the context store in. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the context store.<br>Constraints: Maximum length of 256 characters. Only printable ASCII characters are allowed. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags to apply to the context store during creation. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateContextStoreResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContextStore` | [ContextStore](shapes-1.md#contextstore) | body |  | Information about the context store. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateCoreNetwork`

- Creates a core network as part of your global network, and optionally, with a core network policy.
- HTTP: `POST /core-networks` (success 200)
- CLI: `aws networkmanager create-core-network`
- boto3: `create_core_network` (client `networkmanager`)
- IAM actions: `networkmanager:CreateCoreNetwork`, `networkmanager:TagResource`

Request (`CreateCoreNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | body | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network that a core network will be a part of. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The description of a core network. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | Key-value tags associated with a core network request. |
| `PolicyDocument` | string | body | no | length 0..10000000; pattern `^[\s\S]*$` | The policy document for creating a core network. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The client token associated with a core network request. |

Response (`CreateCoreNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetwork` | [CoreNetwork](shapes-1.md#corenetwork) | body |  | Returns details about a core network. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`CoreNetworkPolicyException`](shapes-1.md#corenetworkpolicyexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateCoreNetworkPrefixListAssociation`

- Creates an association between a core network and a prefix list for routing control.
- HTTP: `POST /prefix-list` (success 200)
- CLI: `aws networkmanager create-core-network-prefix-list-association`
- boto3: `create_core_network_prefix_list_association` (client `networkmanager`)
- IAM actions: `networkmanager:CreateCoreNetworkPrefixListAssociation`

Request (`CreateCoreNetworkPrefixListAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | body | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network to associate with the prefix list. |
| `PrefixListArn` | string | body | yes | length 0..500; pattern `^[\s\S]*$` | The ARN of the prefix list to associate with the core network. |
| `PrefixListAlias` | string | body | yes | length 0..256; pattern `^[\s\S]*$` | An optional alias for the prefix list association. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateCoreNetworkPrefixListAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | body | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network associated with the prefix list. |
| `PrefixListArn` | string | body | length 0..500; pattern `^[\s\S]*$` | The ARN of the prefix list that was associated with the core network. |
| `PrefixListAlias` | string | body | length 0..256; pattern `^[\s\S]*$` | The alias of the prefix list association, if provided. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateDevice`

- Creates a new device in a global network. If you specify both a site ID and a location, the location of the site is used for visualization in the Network Manager console.
- HTTP: `POST /global-networks/{GlobalNetworkId}/devices` (success 200)
- CLI: `aws networkmanager create-device`
- boto3: `create_device` (client `networkmanager`)
- IAM actions: `networkmanager:CreateDevice`, `networkmanager:TagResource`

Request (`CreateDeviceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `AWSLocation` | [AWSLocation](shapes-1.md#awslocation) | body | no |  | The Amazon Web Services location of the device, if applicable. For an on-premises device, you can omit this parameter. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the device.<br>Constraints: Maximum length of 256 characters. |
| `Type` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The type of the device. |
| `Vendor` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The vendor of the device.<br>Constraints: Maximum length of 128 characters. |
| `Model` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The model of the device.<br>Constraints: Maximum length of 128 characters. |
| `SerialNumber` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The serial number of the device.<br>Constraints: Maximum length of 128 characters. |
| `Location` | [Location](shapes-1.md#location) | body | no | sensitive | The location of the device. |
| `SiteId` | string | body | no | length 0..50; pattern `^[\s\S]*$` | The ID of the site. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags to apply to the resource during creation. |

Response (`CreateDeviceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Device` | [Device](shapes-2.md#device) | body |  | Information about the device. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateDirectConnectGatewayAttachment`

- Creates an Amazon Web Services Direct Connect gateway attachment
- HTTP: `POST /direct-connect-gateway-attachments` (success 200)
- CLI: `aws networkmanager create-direct-connect-gateway-attachment`
- boto3: `create_direct_connect_gateway_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:CreateDirectConnectGatewayAttachment`, `networkmanager:PutAttachmentRoutingPolicyLabel`, `networkmanager:TagResource`, `networkmanager:UpdateAttachmentNatConfiguration`

Request (`CreateDirectConnectGatewayAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | body | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the Cloud WAN core network that the Direct Connect gateway attachment should be attached to. |
| `DirectConnectGatewayArn` | string | body | yes | length 0..500; pattern `^arn:[^:]{1,63}:directconnect::[^:]{0,63}:dx-gateway\/[0-9a-f]{8}-([0-9a-f]{4}-){3}[0-9a-f]{12}$` | The ARN of the Direct Connect gateway attachment. |
| `RoutingPolicyLabel` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The routing policy label to apply to the Direct Connect Gateway attachment for traffic routing decisions. |
| `EdgeLocations` | list<string> | body | yes |  | One or more core network edge locations that the Direct Connect gateway attachment is associated with. |
| `NatGatewaySupport` | [NatGatewaySupportValue](shapes-1.md#natgatewaysupportvalue) | body | no |  | Specifies whether to enable NAT gateway support on the Direct Connect gateway attachment. To enable NAT gateway support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled. Only the core network owner can configure NAT on an attachment. |
| `NatSystemRouteSupport` | boolean | body | no |  | Specifies whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules. System routes have a route type of `SYSTEM`. NAT is applied to traffic whether or not this option is enabled. The default is `true`. |
| `NatGatewayRules` | list<[NatRuleRequest](shapes-1.md#natrulerequest)> | body | no | length 0..50 | The NAT rules for the Direct Connect gateway attachment, up to 50 rules. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The key value tags to apply to the Direct Connect gateway attachment during creation. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | client token |

Response (`CreateDirectConnectGatewayAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectConnectGatewayAttachment` | [DirectConnectGatewayAttachment](shapes-2.md#directconnectgatewayattachment) | body |  | Describes the details of a `CreateDirectConnectGatewayAttachment` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateGlobalNetwork`

- Creates a new, empty global network.
- HTTP: `POST /global-networks` (success 200)
- CLI: `aws networkmanager create-global-network`
- boto3: `create_global_network` (client `networkmanager`)
- IAM actions: `networkmanager:CreateGlobalNetwork`, `networkmanager:TagResource`

Request (`CreateGlobalNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the global network.<br>Constraints: Maximum length of 256 characters. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags to apply to the resource during creation. |

Response (`CreateGlobalNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GlobalNetwork` | [GlobalNetwork](shapes-2.md#globalnetwork) | body |  | Information about the global network object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateLink`

- Creates a new link for a specified site.
- HTTP: `POST /global-networks/{GlobalNetworkId}/links` (success 200)
- CLI: `aws networkmanager create-link`
- boto3: `create_link` (client `networkmanager`)
- IAM actions: `networkmanager:CreateLink`, `networkmanager:TagResource`

Request (`CreateLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the link.<br>Constraints: Maximum length of 256 characters. |
| `Type` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The type of the link.<br>Constraints: Maximum length of 128 characters. Cannot include the following characters: \| \ ^ |
| `Bandwidth` | [Bandwidth](shapes-1.md#bandwidth) | body | yes |  | The upload speed and download speed in Mbps. |
| `Provider` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The provider of the link.<br>Constraints: Maximum length of 128 characters. Cannot include the following characters: \| \ ^ |
| `SiteId` | string | body | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the site. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags to apply to the resource during creation. |

Response (`CreateLinkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Link` | [Link](shapes-2.md#link) | body |  | Information about the link. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateSite`

- Creates a new site in a global network.
- HTTP: `POST /global-networks/{GlobalNetworkId}/sites` (success 200)
- CLI: `aws networkmanager create-site`
- boto3: `create_site` (client `networkmanager`)
- IAM actions: `networkmanager:CreateSite`, `networkmanager:TagResource`

Request (`CreateSiteRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of your site.<br>Constraints: Maximum length of 256 characters. |
| `Location` | [Location](shapes-1.md#location) | body | no | sensitive | The site location. This information is used for visualization in the Network Manager console. If you specify the address, the latitude and longitude are automatically calculated.<br>- `Address`: The physical address of the site.<br>- `Latitude`: The latitude of the site.<br>- `Longitude`: The longitude of the site. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags to apply to the resource during creation. |

Response (`CreateSiteResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Site` | [Site](shapes-2.md#site) | body |  | Information about the site. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateSiteToSiteVpnAttachment`

- Creates an Amazon Web Services site-to-site VPN attachment on an edge location of a core network.
- HTTP: `POST /site-to-site-vpn-attachments` (success 200)
- CLI: `aws networkmanager create-site-to-site-vpn-attachment`
- boto3: `create_site_to_site_vpn_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:CreateSiteToSiteVpnAttachment`, `networkmanager:PutAttachmentRoutingPolicyLabel`, `networkmanager:TagResource`, `networkmanager:UpdateAttachmentNatConfiguration`

Request (`CreateSiteToSiteVpnAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | body | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network where you're creating a site-to-site VPN attachment. |
| `VpnConnectionArn` | string | body | yes | length 0..500; pattern `^arn:[^:]{1,63}:ec2:[^:]{0,63}:[^:]{0,63}:vpn-connection\/vpn-[0-9a-f]{8,17}$` | The ARN identifying the VPN attachment. |
| `RoutingPolicyLabel` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The routing policy label to apply to the Site-to-Site VPN attachment for traffic routing decisions. |
| `NatGatewaySupport` | [NatGatewaySupportValue](shapes-1.md#natgatewaysupportvalue) | body | no |  | Specifies whether to enable NAT gateway support on the Site-to-Site VPN attachment. To enable NAT gateway support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled. Only the core network owner can configure NAT on an attachment. |
| `NatSystemRouteSupport` | boolean | body | no |  | Specifies whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules. System routes have a route type of `SYSTEM`. NAT is applied to traffic whether or not this option is enabled. The default is `true` for VPN connections that use BGP and `false` for VPN connections that use static routing. If the VPN connection uses static routing, you must specify `false` or omit this parameter. |
| `NatGatewayRules` | list<[NatRuleRequest](shapes-1.md#natrulerequest)> | body | no | length 0..50 | The NAT rules for the Site-to-Site VPN attachment, up to 50 rules. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags associated with the request. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The client token associated with the request. |

Response (`CreateSiteToSiteVpnAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SiteToSiteVpnAttachment` | [SiteToSiteVpnAttachment](shapes-2.md#sitetositevpnattachment) | body |  | Details about a site-to-site VPN attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateSseConnect`

- Creates an Amazon VPC SSE connect (SSE connect). An SSE connect sends traffic from your Amazon Web Services Transit Gateway or Amazon Web Services Cloud WAN network through a third-party Security Service Edge (SSE) provider for inspection, policy enforcement, and internet egress.<br>You can create one SSE connect for each SSE provider in your account. The SSE provider must be available in each Amazon Web Services Region that you specify. To find these Regions, use ListSSERegions.
- HTTP: `POST /sse-connects` (success 200)
- CLI: `aws networkmanager create-sse-connect`
- boto3: `create_sse_connect` (client `networkmanager`)
- IAM actions: `networkmanager:CreateSseConnect`, `networkmanager:TagResource`

Request (`CreateSseConnectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the SSE connect. |
| `SseRegions` | list<string> | body | yes | length 2..30 | The Regions where the SSE connect peers with the SSE provider. You must specify at least two Regions, and the SSE provider must be available in each Region. |
| `SseVendor` | string | body | yes | length 1..64 | The SSE provider to connect to. You can't change the SSE provider after you create the SSE connect. |
| `SseLicenseModel` | [SseLicenseModel](shapes-1.md#sselicensemodel) | body | no |  | How you subscribe to the SSE provider. Valid values:<br>- `BRING_YOUR_OWN_LICENSE` – You have an agreement directly with the SSE provider. This is the default.<br>- `AWS_MARKETPLACE` – You subscribed to the SSE provider through Amazon Web Services Marketplace. |
| `DryRun` | boolean | body | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `AccessDeniedException`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags to apply to the SSE connect. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the operation returns the result of the original request instead of creating another resource. |

Response (`CreateSseConnectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SseConnect` | [SseConnect](shapes-2.md#sseconnect) | body |  | Information about the SSE connect. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DryRunOperation`](shapes-1.md#dryrunoperation), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateSseConnect`, lines 4697-4739 of the model file, verbatim): To create an SSE connect

```json
          {
            "title": "To create an SSE connect",
            "documentation": "The following example creates an SSE connect to an SSE provider in aa-example-1 and aa-example-2.",
            "input": {
              "Description": "Branch internet egress",
              "SseRegions": [
                "aa-example-1",
                "aa-example-2"
              ],
              "SseVendor": "PALO_ALTO",
              "SseLicenseModel": "BRING_YOUR_OWN_LICENSE",
              "Tags": [
                {
                  "Key": "Name",
                  "Value": "branch-egress"
                }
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
                  }
                ],
                "SseVendor": "PALO_ALTO",
                "State": "CREATING",
                "PartnerLinkStatus": "PENDING",
                "Tags": [
                  {
                    "Key": "Name",
                    "Value": "branch-egress"
                  }
                ]
              }
            }
          }
```

### `CreateSseConnectAttachment`

- Creates an attachment between an SSE connect and a Cloud WAN core network. A core network uses a single attachment to an SSE connect for all Regions, so you don't specify an edge location. The SSE connect must be in the `AVAILABLE` state.<br>The attachment propagates default routes (`0.0.0.0/0` and `::/0`) toward your core network. To send traffic to the SSE provider, place the attachment in a network function group and use a `send-to` segment action in your core network policy.
- HTTP: `POST /sse-connect-attachments` (success 200)
- CLI: `aws networkmanager create-sse-connect-attachment`
- boto3: `create_sse_connect_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:CreateSseConnectAttachment`

Request (`CreateSseConnectAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | body | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network to attach to the SSE connect. |
| `SseConnectArn` | string | body | yes | length 1..500; pattern `^arn:aws[a-z-]*:networkmanager::[0-9]{12}:sse-connect/sse-connect-[0-9a-f]{8,17}$` | The ARN of the SSE connect. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags to apply to the attachment. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the operation returns the result of the original request instead of creating another resource. |

Response (`CreateSseConnectAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SseConnectAttachment` | [SseConnectAttachment](shapes-2.md#sseconnectattachment) | body |  | Information about the SSE connect core network attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateSseConnectAttachment`, lines 4779-4797 of the model file, verbatim): To attach a core network to an SSE connect

```json
          {
            "title": "To attach a core network to an SSE connect",
            "documentation": "The following example creates an attachment between an SSE connect and a Cloud WAN core network.",
            "input": {
              "CoreNetworkId": "core-network-1234567890abcdef0",
              "SseConnectArn": "arn:aws:networkmanager::111122223333:sse-connect/sse-connect-1234567890abcdef0"
            },
            "output": {
              "SseConnectAttachment": {
                "Attachment": {
                  "CoreNetworkId": "core-network-1234567890abcdef0",
                  "AttachmentId": "attachment-1234567890abcdef0",
                  "OwnerAccountId": "111122223333",
                  "State": "CREATING"
                },
                "SseConnectArn": "arn:aws:networkmanager::111122223333:sse-connect/sse-connect-1234567890abcdef0"
              }
            }
          }
```

### `CreateSseConnectTransitGatewayAttachment`

- Creates an attachment between an SSE connect and a transit gateway. The attachment is in the Region of the transit gateway, which doesn't need to be one of the Regions of the SSE connect. The SSE connect must be in the `AVAILABLE` state.<br>If another account owns the transit gateway, the attachment is in the `PENDING_ATTACHMENT_ACCEPTANCE` state until the transit gateway owner accepts it. You can't change the transit gateway of an attachment.
- HTTP: `POST /sse-connect-tgw-attachments` (success 200)
- CLI: `aws networkmanager create-sse-connect-transit-gateway-attachment`
- boto3: `create_sse_connect_transit_gateway_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:CreateSseConnectTransitGatewayAttachment`, `networkmanager:TagResource`

Request (`CreateSseConnectTransitGatewayAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SseConnectId` | string | body | yes | length 1..50; pattern `^sse-connect-[0-9a-f]{8,17}$` | The ID of the SSE connect. |
| `TransitGatewayArn` | string | body | yes | length 0..500; pattern `^[\s\S]*$` | The ARN of the transit gateway to attach. |
| `DryRun` | boolean | body | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `AccessDeniedException`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags to apply to the attachment. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the operation returns the result of the original request instead of creating another resource. |

Response (`CreateSseConnectTransitGatewayAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SseConnectTransitGatewayAttachment` | [SseConnectTransitGatewayAttachment](shapes-2.md#sseconnecttransitgatewayattachment) | body |  | Information about the SSE connect transit gateway attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DryRunOperation`](shapes-1.md#dryrunoperation), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateSseConnectTransitGatewayAttachment`, lines 4960-4977 of the model file, verbatim): To attach a transit gateway to an SSE connect

```json
          {
            "title": "To attach a transit gateway to an SSE connect",
            "documentation": "The following example creates an attachment between an SSE connect and a transit gateway in aa-example-1.",
            "input": {
              "SseConnectId": "sse-connect-1234567890abcdef0",
              "TransitGatewayArn": "arn:aws:ec2:aa-example-1:111122223333:transit-gateway/tgw-1234567890abcdef0"
            },
            "output": {
              "SseConnectTransitGatewayAttachment": {
                "SseConnectTransitGatewayAttachmentId": "sse-connect-tgw-attach-1234567890abcdef0",
                "SseConnectTransitGatewayAttachmentArn": "arn:aws:networkmanager::111122223333:sse-connect-tgw-attachment/sse-connect-tgw-attach-1234567890abcdef0",
                "SseConnectId": "sse-connect-1234567890abcdef0",
                "OwnerAccountId": "111122223333",
                "TransitGatewayArn": "arn:aws:ec2:aa-example-1:111122223333:transit-gateway/tgw-1234567890abcdef0",
                "State": "CREATING"
              }
            }
          }
```

### `CreateTransitGatewayPeering`

- Creates a transit gateway peering connection.
- HTTP: `POST /transit-gateway-peerings` (success 200)
- CLI: `aws networkmanager create-transit-gateway-peering`
- boto3: `create_transit_gateway_peering` (client `networkmanager`)
- IAM actions: `networkmanager:CreateTransitGatewayPeering`, `networkmanager:TagResource`

Request (`CreateTransitGatewayPeeringRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | body | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `TransitGatewayArn` | string | body | yes | length 0..500; pattern `^[\s\S]*$` | The ARN of the transit gateway for the peering request. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The list of key-value tags associated with the request. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The client token associated with the request. |

Response (`CreateTransitGatewayPeeringResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPeering` | [TransitGatewayPeering](shapes-2.md#transitgatewaypeering) | body |  | Returns information about the transit gateway peering connection request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateTransitGatewayRouteTableAttachment`

- Creates a transit gateway route table attachment.
- HTTP: `POST /transit-gateway-route-table-attachments` (success 200)
- CLI: `aws networkmanager create-transit-gateway-route-table-attachment`
- boto3: `create_transit_gateway_route_table_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:CreateTransitGatewayRouteTableAttachment`, `networkmanager:PutAttachmentRoutingPolicyLabel`, `networkmanager:TagResource`

Request (`CreateTransitGatewayRouteTableAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PeeringId` | string | body | yes | length 0..50; pattern `^peering-([0-9a-f]{8,17})$` | The ID of the peer for the |
| `TransitGatewayRouteTableArn` | string | body | yes | length 0..500; pattern `^[\s\S]*$` | The ARN of the transit gateway route table for the attachment request. For example, `"TransitGatewayRouteTableArn": "arn:aws:ec2:us-west-2:123456789012:transit-gateway-route-table/tgw-rtb-9876543210123456"`. |
| `RoutingPolicyLabel` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The routing policy label to apply to the Transit Gateway route table attachment for traffic routing decisions. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The list of key-value tags associated with the request. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The client token associated with the request. |

Response (`CreateTransitGatewayRouteTableAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableAttachment` | [TransitGatewayRouteTableAttachment](shapes-2.md#transitgatewayroutetableattachment) | body |  | The route table associated with the create transit gateway route table attachment request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateVpcAttachment`

- Creates a VPC attachment on an edge location of a core network.
- HTTP: `POST /vpc-attachments` (success 200)
- CLI: `aws networkmanager create-vpc-attachment`
- boto3: `create_vpc_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:CreateVpcAttachment`, `networkmanager:PutAttachmentRoutingPolicyLabel`, `networkmanager:TagResource`, `networkmanager:UpdateAttachmentNatConfiguration`

Request (`CreateVpcAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | body | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network for the VPC attachment. |
| `VpcArn` | string | body | yes | length 0..500; pattern `^arn:[^:]{1,63}:ec2:[^:]{0,63}:[^:]{0,63}:vpc\/vpc-[0-9a-f]{8,17}$` | The ARN of the VPC. |
| `SubnetArns` | list<string> | body | yes |  | The subnet ARN of the VPC attachment. |
| `Options` | [VpcOptions](shapes-2.md#vpcoptions) | body | no |  | Options for the VPC attachment. |
| `RoutingPolicyLabel` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The routing policy label to apply to the VPC attachment for traffic routing decisions. |
| `NatGatewaySupport` | [NatGatewaySupportValue](shapes-1.md#natgatewaysupportvalue) | body | no |  | Specifies whether to enable NAT gateway support on the VPC attachment. To enable NAT gateway support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled. Only the core network owner can configure NAT on an attachment. |
| `NatGatewayRules` | list<[NatRuleRequest](shapes-1.md#natrulerequest)> | body | no | length 0..50 | The NAT rules for the VPC attachment, up to 50 rules. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The key-value tags associated with the request. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The client token associated with the request. |

Response (`CreateVpcAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcAttachment` | [VpcAttachment](shapes-2.md#vpcattachment) | body |  | Provides details about the VPC attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAttachment`

- Deletes an attachment. Supports all attachment types.
- HTTP: `DELETE /attachments/{AttachmentId}` (success 200)
- CLI: `aws networkmanager delete-attachment`
- boto3: `delete_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteAttachment`

Request (`DeleteAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment to delete. |

Response (`DeleteAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [Attachment](shapes-2.md#attachment) | body |  | Information about the deleted attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteConnectPeer`

- Deletes a Connect peer.
- HTTP: `DELETE /connect-peers/{ConnectPeerId}` (success 200)
- CLI: `aws networkmanager delete-connect-peer`
- boto3: `delete_connect_peer` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteConnectPeer`

Request (`DeleteConnectPeerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectPeerId` | string | uri | yes | length 0..50; pattern `^connect-peer-([0-9a-f]{8,17})$` | The ID of the deleted Connect peer. |

Response (`DeleteConnectPeerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectPeer` | [ConnectPeer](shapes-2.md#connectpeer) | body |  | Information about the deleted Connect peer. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteConnection`

- Deletes the specified connection in your global network.
- HTTP: `DELETE /global-networks/{GlobalNetworkId}/connections/{ConnectionId}` (success 200)
- CLI: `aws networkmanager delete-connection`
- boto3: `delete_connection` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteConnection`

Request (`DeleteConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `ConnectionId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the connection. |

Response (`DeleteConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connection` | [Connection](shapes-1.md#connection) | body |  | Information about the connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteContextStore`

- Deletes a context store. The context store must be in the `AVAILABLE` state. You must disassociate all transit gateways from the context store before you can delete it.
- HTTP: `DELETE /context-stores/{ContextStoreId}` (success 200)
- CLI: `aws networkmanager delete-context-store`
- boto3: `delete_context_store` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteContextStore`

Request (`DeleteContextStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContextStoreId` | string | uri | yes | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store to delete. |

Response (`DeleteContextStoreResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContextStore` | [ContextStore](shapes-1.md#contextstore) | body |  | Information about the context store. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteCoreNetwork`

- Deletes a core network along with all core network policies. This can only be done if there are no attachments on a core network.
- HTTP: `DELETE /core-networks/{CoreNetworkId}` (success 200)
- CLI: `aws networkmanager delete-core-network`
- boto3: `delete_core_network` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteCoreNetwork`

Request (`DeleteCoreNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The network ID of the deleted core network. |

Response (`DeleteCoreNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetwork` | [CoreNetwork](shapes-1.md#corenetwork) | body |  | Information about the deleted core network. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteCoreNetworkPolicyVersion`

- Deletes a policy version from a core network. You can't delete the current LIVE policy.
- HTTP: `DELETE /core-networks/{CoreNetworkId}/core-network-policy-versions/{PolicyVersionId}` (success 200)
- CLI: `aws networkmanager delete-core-network-policy-version`
- boto3: `delete_core_network_policy_version` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteCoreNetworkPolicyVersion`

Request (`DeleteCoreNetworkPolicyVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network for the deleted policy. |
| `PolicyVersionId` | integer | uri | yes |  | The version ID of the deleted policy. |

Response (`DeleteCoreNetworkPolicyVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkPolicy` | [CoreNetworkPolicy](shapes-1.md#corenetworkpolicy) | body |  | Returns information about the deleted policy version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteCoreNetworkPrefixListAssociation`

- Deletes an association between a core network and a prefix list.
- HTTP: `DELETE /prefix-list/{PrefixListArn}/core-network/{CoreNetworkId}` (success 200)
- CLI: `aws networkmanager delete-core-network-prefix-list-association`
- boto3: `delete_core_network_prefix_list_association` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteCoreNetworkPrefixListAssociation`

Request (`DeleteCoreNetworkPrefixListAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network from which to delete the prefix list association. |
| `PrefixListArn` | string | uri | yes | length 0..500; pattern `^[\s\S]*$` | The ARN of the prefix list to disassociate from the core network. |

Response (`DeleteCoreNetworkPrefixListAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | body | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network from which the prefix list association was deleted. |
| `PrefixListArn` | string | body | length 0..500; pattern `^[\s\S]*$` | The ARN of the prefix list that was disassociated from the core network. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteDevice`

- Deletes an existing device. You must first disassociate the device from any links and customer gateways.
- HTTP: `DELETE /global-networks/{GlobalNetworkId}/devices/{DeviceId}` (success 200)
- CLI: `aws networkmanager delete-device`
- boto3: `delete_device` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteDevice`

Request (`DeleteDeviceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |

Response (`DeleteDeviceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Device` | [Device](shapes-2.md#device) | body |  | Information about the device. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteGlobalNetwork`

- Deletes an existing global network. You must first delete all global network objects (devices, links, and sites), deregister all transit gateways, and delete any core networks.
- HTTP: `DELETE /global-networks/{GlobalNetworkId}` (success 200)
- CLI: `aws networkmanager delete-global-network`
- boto3: `delete_global_network` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteGlobalNetwork`

Request (`DeleteGlobalNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |

Response (`DeleteGlobalNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GlobalNetwork` | [GlobalNetwork](shapes-2.md#globalnetwork) | body |  | Information about the global network. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteLink`

- Deletes an existing link. You must first disassociate the link from any devices and customer gateways.
- HTTP: `DELETE /global-networks/{GlobalNetworkId}/links/{LinkId}` (success 200)
- CLI: `aws networkmanager delete-link`
- boto3: `delete_link` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteLink`

Request (`DeleteLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `LinkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |

Response (`DeleteLinkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Link` | [Link](shapes-2.md#link) | body |  | Information about the link. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeletePeering`

- Deletes an existing peering connection.
- HTTP: `DELETE /peerings/{PeeringId}` (success 200)
- CLI: `aws networkmanager delete-peering`
- boto3: `delete_peering` (client `networkmanager`)
- IAM actions: `networkmanager:DeletePeering`

Request (`DeletePeeringRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PeeringId` | string | uri | yes | length 0..50; pattern `^peering-([0-9a-f]{8,17})$` | The ID of the peering connection to delete. |

Response (`DeletePeeringResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Peering` | [Peering](shapes-2.md#peering) | body |  | Information about a deleted peering connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteResourcePolicy`

- Deletes a resource policy for the specified resource. This revokes the access of the principals specified in the resource policy.
- HTTP: `DELETE /resource-policy/{ResourceArn}` (success 200)
- CLI: `aws networkmanager delete-resource-policy`
- boto3: `delete_resource_policy` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..1500; pattern `^[\s\S]*$` | The ARN of the policy to delete. |

Response (`DeleteResourcePolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteSite`

- Deletes an existing site. The site cannot be associated with any device or link.
- HTTP: `DELETE /global-networks/{GlobalNetworkId}/sites/{SiteId}` (success 200)
- CLI: `aws networkmanager delete-site`
- boto3: `delete_site` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteSite`

Request (`DeleteSiteRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `SiteId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the site. |

Response (`DeleteSiteResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Site` | [Site](shapes-2.md#site) | body |  | Information about the site. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteSseConnect`

- Deletes an SSE connect. You must delete all attachments of the SSE connect before you delete it. Deleting an SSE connect doesn't cancel your subscription with the SSE provider.
- HTTP: `DELETE /sse-connects/{SseConnectId}` (success 200)
- CLI: `aws networkmanager delete-sse-connect`
- boto3: `delete_sse_connect` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteSseConnect`

Request (`DeleteSseConnectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SseConnectId` | string | uri | yes | length 1..50; pattern `^sse-connect-[0-9a-f]{8,17}$` | The ID of the SSE connect to delete. |
| `DryRun` | boolean | query `dryRun` | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `AccessDeniedException`. |

Response (`DeleteSseConnectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SseConnect` | [SseConnect](shapes-2.md#sseconnect) | body |  | Information about the SSE connect. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DryRunOperation`](shapes-1.md#dryrunoperation), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteSseConnect`, lines 6477-6492 of the model file, verbatim): To delete an SSE connect

```json
          {
            "title": "To delete an SSE connect",
            "documentation": "The following example deletes an SSE connect that has no attachments.",
            "input": {
              "SseConnectId": "sse-connect-1234567890abcdef0"
            },
            "output": {
              "SseConnect": {
                "SseConnectId": "sse-connect-1234567890abcdef0",
                "SseConnectArn": "arn:aws:networkmanager::111122223333:sse-connect/sse-connect-1234567890abcdef0",
                "SseVendor": "PALO_ALTO",
                "State": "DELETING",
                "PartnerLinkStatus": "LINKED"
              }
            }
          }
```

### `DeleteSseConnectTransitGatewayAttachment`

- Deletes an SSE connect transit gateway attachment. Before you delete the attachment, update the transit gateway route tables that direct traffic to it.
- HTTP: `DELETE /sse-connect-tgw-attachments/{SseConnectTransitGatewayAttachmentId}` (success 200)
- CLI: `aws networkmanager delete-sse-connect-transit-gateway-attachment`
- boto3: `delete_sse_connect_transit_gateway_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteSseConnectTransitGatewayAttachment`

Request (`DeleteSseConnectTransitGatewayAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SseConnectTransitGatewayAttachmentId` | string | uri | yes | length 1..50; pattern `^sse-connect-tgw-attach-[0-9a-f]{17}$` | The ID of the SSE connect transit gateway attachment to delete. |
| `DryRun` | boolean | query `dryRun` | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `AccessDeniedException`. |

Response (`DeleteSseConnectTransitGatewayAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SseConnectTransitGatewayAttachment` | [SseConnectTransitGatewayAttachment](shapes-2.md#sseconnecttransitgatewayattachment) | body |  | Information about the SSE connect transit gateway attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DryRunOperation`](shapes-1.md#dryrunoperation), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteSseConnectTransitGatewayAttachment`, lines 6573-6590 of the model file, verbatim): To delete an SSE connect transit gateway attachment

```json
          {
            "title": "To delete an SSE connect transit gateway attachment",
            "documentation": "The following example deletes an SSE connect transit gateway attachment.",
            "input": {
              "SseConnectTransitGatewayAttachmentId": "sse-connect-tgw-attach-1234567890abcdef0"
            },
            "output": {
              "SseConnectTransitGatewayAttachment": {
                "SseConnectTransitGatewayAttachmentId": "sse-connect-tgw-attach-1234567890abcdef0",
                "SseConnectTransitGatewayAttachmentArn": "arn:aws:networkmanager::111122223333:sse-connect-tgw-attachment/sse-connect-tgw-attach-1234567890abcdef0",
                "SseConnectId": "sse-connect-1234567890abcdef0",
                "OwnerAccountId": "111122223333",
                "TransitGatewayArn": "arn:aws:ec2:aa-example-1:111122223333:transit-gateway/tgw-1234567890abcdef0",
                "TransitGatewayAttachmentId": "tgw-attach-1234567890abcdef0",
                "State": "DELETING"
              }
            }
          }
```

### `DeregisterTransitGateway`

- Deregisters a transit gateway from your global network. This action does not delete your transit gateway, or modify any of its attachments. This action removes any customer gateway associations.
- HTTP: `DELETE /global-networks/{GlobalNetworkId}/transit-gateway-registrations/{TransitGatewayArn}` (success 200)
- CLI: `aws networkmanager deregister-transit-gateway`
- boto3: `deregister_transit_gateway` (client `networkmanager`)
- IAM actions: `networkmanager:DeregisterTransitGateway`

Request (`DeregisterTransitGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `TransitGatewayArn` | string | uri | yes | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the transit gateway. |

Response (`DeregisterTransitGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRegistration` | [TransitGatewayRegistration](shapes-2.md#transitgatewayregistration) | body |  | The transit gateway registration information. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeGlobalNetworks`

- Describes one or more global networks. By default, all global networks are described. To describe the objects in your global network, you must use the appropriate `Get*` action. For example, to list the transit gateways in your global network, use GetTransitGatewayRegistrations.
- HTTP: `GET /global-networks` (success 200)
- CLI: `aws networkmanager describe-global-networks`
- boto3: `describe_global_networks` (client `networkmanager`)
- IAM actions: `networkmanager:DescribeGlobalNetworks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `GlobalNetworks`, pageSize `MaxResults`

Request (`DescribeGlobalNetworksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkIds` | list<string> | query `globalNetworkIds` | no |  | The IDs of one or more global networks. The maximum is 10. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`DescribeGlobalNetworksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GlobalNetworks` | list<[GlobalNetwork](shapes-2.md#globalnetwork)> | body |  | Information about the global networks. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateConnectPeer`

- Disassociates a core network Connect peer from a device and a link.
- HTTP: `DELETE /global-networks/{GlobalNetworkId}/connect-peer-associations/{ConnectPeerId}` (success 200)
- CLI: `aws networkmanager disassociate-connect-peer`
- boto3: `disassociate_connect_peer` (client `networkmanager`)
- IAM actions: `networkmanager:DisassociateConnectPeer`

Request (`DisassociateConnectPeerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `ConnectPeerId` | string | uri | yes | length 0..50; pattern `^connect-peer-([0-9a-f]{8,17})$` | The ID of the Connect peer to disassociate from a device. |

Response (`DisassociateConnectPeerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectPeerAssociation` | [ConnectPeerAssociation](shapes-1.md#connectpeerassociation) | body |  | Describes the Connect peer association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateContextStore`

- Disassociates a transit gateway from a context store. The association must be in the `ASSOCIATED` or `FAILED` state. The association stays in the `DISASSOCIATING` state until the disassociation completes.
- HTTP: `DELETE /context-stores/{ContextStoreId}/associations/{TransitGatewayArn}` (success 200)
- CLI: `aws networkmanager disassociate-context-store`
- boto3: `disassociate_context_store` (client `networkmanager`)
- IAM actions: `networkmanager:DisassociateContextStore`

Request (`DisassociateContextStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContextStoreId` | string | uri | yes | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store. |
| `TransitGatewayArn` | string | uri | yes | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the transit gateway to disassociate from the context store. |

Response (`DisassociateContextStoreResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContextStoreAssociation` | [ContextStoreAssociation](shapes-1.md#contextstoreassociation) | body |  | Information about the context store association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateCustomerGateway`

- Disassociates a customer gateway from a device and a link.
- HTTP: `DELETE /global-networks/{GlobalNetworkId}/customer-gateway-associations/{CustomerGatewayArn}` (success 200)
- CLI: `aws networkmanager disassociate-customer-gateway`
- boto3: `disassociate_customer_gateway` (client `networkmanager`)
- IAM actions: `networkmanager:DisassociateCustomerGateway`

Request (`DisassociateCustomerGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `CustomerGatewayArn` | string | uri | yes | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the customer gateway. |

Response (`DisassociateCustomerGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CustomerGatewayAssociation` | [CustomerGatewayAssociation](shapes-1.md#customergatewayassociation) | body |  | Information about the customer gateway association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateLink`

- Disassociates an existing device from a link. You must first disassociate any customer gateways that are associated with the link.
- HTTP: `DELETE /global-networks/{GlobalNetworkId}/link-associations` (success 200)
- CLI: `aws networkmanager disassociate-link`
- boto3: `disassociate_link` (client `networkmanager`)
- IAM actions: `networkmanager:DisassociateLink`

Request (`DisassociateLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | query `deviceId` | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |
| `LinkId` | string | query `linkId` | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |

Response (`DisassociateLinkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LinkAssociation` | [LinkAssociation](shapes-1.md#linkassociation) | body |  | Information about the link association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociateTransitGatewayConnectPeer`

- Disassociates a transit gateway Connect peer from a device and link.
- HTTP: `DELETE /global-networks/{GlobalNetworkId}/transit-gateway-connect-peer-associations/{TransitGatewayConnectPeerArn}` (success 200)
- CLI: `aws networkmanager disassociate-transit-gateway-connect-peer`
- boto3: `disassociate_transit_gateway_connect_peer` (client `networkmanager`)
- IAM actions: `networkmanager:DisassociateTransitGatewayConnectPeer`

Request (`DisassociateTransitGatewayConnectPeerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `TransitGatewayConnectPeerArn` | string | uri | yes | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the transit gateway Connect peer. |

Response (`DisassociateTransitGatewayConnectPeerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayConnectPeerAssociation` | [TransitGatewayConnectPeerAssociation](shapes-2.md#transitgatewayconnectpeerassociation) | body |  | The transit gateway Connect peer association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ExecuteCoreNetworkChangeSet`

- Executes a change set on your core network. Deploys changes globally based on the policy submitted..
- HTTP: `POST /core-networks/{CoreNetworkId}/core-network-change-sets/{PolicyVersionId}/execute` (success 200)
- CLI: `aws networkmanager execute-core-network-change-set`
- boto3: `execute_core_network_change_set` (client `networkmanager`)
- IAM actions: `networkmanager:ExecuteCoreNetworkChangeSet`

Request (`ExecuteCoreNetworkChangeSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `PolicyVersionId` | integer | uri | yes |  | The ID of the policy version. |

Response (`ExecuteCoreNetworkChangeSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetConnectAttachment`

- Returns information about a core network Connect attachment.
- HTTP: `GET /connect-attachments/{AttachmentId}` (success 200)
- CLI: `aws networkmanager get-connect-attachment`
- boto3: `get_connect_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:GetConnectAttachment`

Request (`GetConnectAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |

Response (`GetConnectAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectAttachment` | [ConnectAttachment](shapes-2.md#connectattachment) | body |  | Details about the Connect attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetConnectPeer`

- Returns information about a core network Connect peer.
- HTTP: `GET /connect-peers/{ConnectPeerId}` (success 200)
- CLI: `aws networkmanager get-connect-peer`
- boto3: `get_connect_peer` (client `networkmanager`)
- IAM actions: `networkmanager:GetConnectPeer`

Request (`GetConnectPeerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectPeerId` | string | uri | yes | length 0..50; pattern `^connect-peer-([0-9a-f]{8,17})$` | The ID of the Connect peer. |

Response (`GetConnectPeerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectPeer` | [ConnectPeer](shapes-2.md#connectpeer) | body |  | Returns information about a core network Connect peer. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetConnectPeerAssociations`

- Returns information about a core network Connect peer associations.
- HTTP: `GET /global-networks/{GlobalNetworkId}/connect-peer-associations` (success 200)
- CLI: `aws networkmanager get-connect-peer-associations`
- boto3: `get_connect_peer_associations` (client `networkmanager`)
- IAM actions: `networkmanager:GetConnectPeerAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConnectPeerAssociations`, pageSize `MaxResults`

Request (`GetConnectPeerAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `ConnectPeerIds` | list<string> | query `connectPeerIds` | no |  | The IDs of the Connect peers. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetConnectPeerAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectPeerAssociations` | list<[ConnectPeerAssociation](shapes-1.md#connectpeerassociation)> | body |  | Displays a list of Connect peer associations. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetConnections`

- Gets information about one or more of your connections in a global network.
- HTTP: `GET /global-networks/{GlobalNetworkId}/connections` (success 200)
- CLI: `aws networkmanager get-connections`
- boto3: `get_connections` (client `networkmanager`)
- IAM actions: `networkmanager:GetConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Connections`, pageSize `MaxResults`

Request (`GetConnectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `ConnectionIds` | list<string> | query `connectionIds` | no |  | One or more connection IDs. |
| `DeviceId` | string | query `deviceId` | no | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`GetConnectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connections` | list<[Connection](shapes-1.md#connection)> | body |  | Information about the connections. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token to use for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetContextStore`

- Returns information about a context store.
- HTTP: `GET /context-stores/{ContextStoreId}` (success 200)
- CLI: `aws networkmanager get-context-store`
- boto3: `get_context_store` (client `networkmanager`)
- IAM actions: `networkmanager:GetContextStore`

Request (`GetContextStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContextStoreId` | string | uri | yes | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store. |

Response (`GetContextStoreResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContextStore` | [ContextStore](shapes-1.md#contextstore) | body |  | Information about the context store. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetContextStoreAssociation`

- Returns information about the association between a context store and a transit gateway.
- HTTP: `GET /context-stores/{ContextStoreId}/associations/{TransitGatewayArn}` (success 200)
- CLI: `aws networkmanager get-context-store-association`
- boto3: `get_context_store_association` (client `networkmanager`)
- IAM actions: `networkmanager:GetContextStoreAssociation`

Request (`GetContextStoreAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContextStoreId` | string | uri | yes | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store. |
| `TransitGatewayArn` | string | uri | yes | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the transit gateway. |

Response (`GetContextStoreAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContextStoreAssociation` | [ContextStoreAssociation](shapes-1.md#contextstoreassociation) | body |  | Information about the context store association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmanager.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateSseConnectAttachment`: `networkmanager:CreateSseConnectAttachment` (linked to https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_CreateSseConnectAttachment.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/networkmanager/2019-07-05/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/networkmanager/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/direct-connect/service/2012-10-25/direct-connect-2012-10-25.json
---

# AWS Direct Connect data types (direct-connect)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `direct-connect`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/direct-connect/service/2012-10-25/direct-connect-2012-10-25.json#L5465-L5475 (shape `LoaContentType`, lines 5465-5475 of the model file, verbatim):

```json
    "com.amazonaws.directconnect#LoaContentType": {
      "type": "enum",
      "members": {
        "PDF": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "application/pdf"
          }
        }
      }
    },
```

## Options / Props

### AddressFamily

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |

### AsPathSegment

- Kind: structure
- A segment of an autonomous system (AS) path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pathType` | [AsPathType](shapes-1.md#aspathtype) | no |  | The type of the AS path segment.<br>The valid values are `seq` (an ordered `AS_SEQUENCE`) and `set` (an unordered `AS_SET`). |
| `path` | list<long> | no |  | The autonomous system (AS) numbers in the segment. |

### AsPathType

- Kind: enum

| Value | Description |
|---|---|
| `seq` |  |
| `set` |  |

### AssociatedCoreNetwork

- Kind: structure
- The Amazon Web Services Cloud WAN core network that the Direct Connect gateway is associated to. This is only returned when a Direct Connect gateway is associated to a Cloud WAN core network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 14..30; pattern `^core-network-([0-9a-f]{1,17})$` | The ID of the Cloud WAN core network that the Direct Connect gateway is associated to. |
| `ownerAccount` | string | no |  | The account owner of the Cloud WAN core network. |
| `attachmentId` | string | no | length 12..28; pattern `^attachment-([0-9a-f]{1,17})$` | the ID of the Direct Connect gateway attachment. |

### AssociatedGateway

- Kind: structure
- Information about the associated gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The ID of the associated gateway. |
| `type` | [GatewayType](shapes-1.md#gatewaytype) | no |  | The type of associated gateway. |
| `ownerAccount` | string | no |  | The ID of the Amazon Web Services account that owns the associated virtual private gateway or transit gateway. |
| `region` | string | no |  | The Region where the associated gateway is located. |

### AvailableBillingMode

- Kind: structure
- Information about a billing mode available at an Direct Connect location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `billingMode` | [BillingMode](shapes-1.md#billingmode) | no |  | The billing mode. |
| `availablePortSpeeds` | list<string> | no |  | The port speeds available for the billing mode. |
| `includedRegions` | list<string> | no |  | The Amazon Web Services Regions included with the billing mode. |

### BGPPeer

- Kind: structure
- Information about a BGP peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bgpPeerId` | string | no |  | The ID of the BGP peer. |
| `asn` | integer | no | model default `0` | The autonomous system number (ASN). The valid range is from 1 to 2147483646 for Border Gateway Protocol (BGP) configuration. If you provide a number greater than the maximum, an error is returned. Use `asnLong` instead.<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`.<br>- If you enter a 4-byte ASN for the `asn` parameter, the API returns an error.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields. |
| `asnLong` | long | no |  | The long ASN for the BGP peer. The valid range is from 1 to 4294967294 for BGP configuration.<br>Note the following limitations when using `asnLong`:<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- `asnLong` accepts any valid ASN value, regardless if it's 2-byte or 4-byte.<br>- When using a 4-byte `asnLong`, the API response returns `0` for the legacy `asn` attribute since 4-byte ASN values exceed the maximum supported value of 2,147,483,647.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`. |
| `authKey` | string | no |  | The authentication key for BGP configuration. This string has a minimum length of 6 characters and and a maximun lenth of 80 characters. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family for the BGP peer. |
| `amazonAddress` | string | no |  | The IP address assigned to the Amazon interface. |
| `customerAddress` | string | no |  | The IP address assigned to the customer interface. |
| `bgpPeerState` | [BGPPeerState](shapes-1.md#bgppeerstate) | no |  | The state of the BGP peer. The following are the possible values:<br>- `verifying`: The BGP peering addresses or ASN require validation before the BGP peer can be created. This state applies only to public virtual interfaces.<br>- `pending`: The BGP peer is created, and remains in this state until it is ready to be established.<br>- `available`: The BGP peer is ready to be established.<br>- `deleting`: The BGP peer is being deleted.<br>- `deleted`: The BGP peer is deleted and cannot be established. |
| `bgpStatus` | [BGPStatus](shapes-1.md#bgpstatus) | no |  | The status of the BGP peer. The following are the possible values:<br>- `up`: The BGP peer is established. This state does not indicate the state of the routing function. Ensure that you are receiving routes over the BGP session.<br>- `down`: The BGP peer is down.<br>- `unknown`: The BGP peer status is not available. |
| `awsDeviceV2` | string | no |  | The Direct Connect endpoint that terminates the BGP peer. |
| `awsLogicalDeviceId` | string | no |  | The Direct Connect endpoint that terminates the logical connection. This device might be different than the device that terminates the physical connection. |

### BGPPeerState

- Kind: enum

| Value | Description |
|---|---|
| `verifying` |  |
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### BGPStatus

- Kind: enum

| Value | Description |
|---|---|
| `up` |  |
| `down` |  |
| `unknown` |  |

### BillingMode

- Kind: enum

| Value | Description |
|---|---|
| `PayAsYouGo` |  |
| `FlatRateTier1` |  |
| `FlatRateTier2` |  |
| `FlatRateTier3` |  |
| `FlatRateTier4` |  |
| `FlatRateTier5` |  |
| `PortPairFlatRateTier1` |  |
| `PortPairFlatRateTier2` |  |
| `PortPairFlatRateTier3` |  |
| `PortPairFlatRateTier4` |  |
| `PortPairFlatRateTier5` |  |

### Connection

- Kind: structure
- Information about an Direct Connect connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ownerAccount` | string | no |  | The ID of the Amazon Web Services account that owns the connection. |
| `connectionId` | string | no |  | The ID of the connection. |
| `connectionName` | string | no |  | The name of the connection. |
| `connectionState` | [ConnectionState](shapes-1.md#connectionstate) | no |  | The state of the connection. The following are the possible values:<br>- `ordering`: The initial state of a hosted connection provisioned on an interconnect. The connection stays in the ordering state until the owner of the hosted connection confirms or declines the connection order.<br>- `requested`: The initial state of a standard connection. The connection stays in the requested state until the Letter of Authorization (LOA) is sent to the customer.<br>- `pending`: The connection has been approved and is being initialized.<br>- `available`: The network link is up and the connection is ready for use.<br>- `down`: The network link is down.<br>- `deleting`: The connection is being deleted.<br>- `deleted`: The connection has been deleted.<br>- `rejected`: A hosted connection in the `ordering` state enters the `rejected` state if it is deleted by the customer.<br>- `unknown`: The state of the connection is not available. |
| `region` | string | no |  | The Amazon Web Services Region where the connection is located. |
| `location` | string | no |  | The location of the connection. |
| `bandwidth` | string | no |  | The bandwidth of the connection. |
| `vlan` | integer | no | model default `0` | The ID of the VLAN. |
| `partnerName` | string | no |  | The name of the Direct Connect service provider associated with the connection. |
| `loaIssueTime` | timestamp | no |  | The time of the most recent call to DescribeLoa for this connection. |
| `lagId` | string | no |  | The ID of the LAG. |
| `awsDevice` | string | no |  | The Direct Connect endpoint on which the physical connection terminates. |
| `jumboFrameCapable` | boolean | no |  | Indicates whether jumbo frames are supported. |
| `awsDeviceV2` | string | no |  | The Direct Connect endpoint that terminates the physical connection. |
| `awsLogicalDeviceId` | string | no |  | The Direct Connect endpoint that terminates the logical connection. This device might be different than the device that terminates the physical connection. |
| `hasLogicalRedundancy` | [HasLogicalRedundancy](shapes-1.md#haslogicalredundancy) | no |  | Indicates whether the connection supports a secondary BGP peer in the same address family (IPv4/IPv6). |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags associated with the connection. |
| `providerName` | string | no |  | The name of the service provider associated with the connection. |
| `macSecCapable` | boolean | no |  | Indicates whether the connection supports MAC Security (MACsec). |
| `portEncryptionStatus` | string | no |  | The MAC Security (MACsec) port link status of the connection.<br>The valid values are `Encryption Up`, which means that there is an active Connection Key Name, or `Encryption Down`. |
| `encryptionMode` | string | no |  | The MAC Security (MACsec) connection encryption mode.<br>The valid values are `no_encrypt`, `should_encrypt`, and `must_encrypt`. |
| `macSecKeys` | list<[MacSecKey](shapes-1.md#macseckey)> | no |  | The MAC Security (MACsec) security keys associated with the connection. |
| `rateLimiterStatus` | [RateLimiterStatus](shapes-1.md#ratelimiterstatus) | no |  | The rate limiter status for the connection, including how many rate limiters are in use and the maximum allowed. |
| `partnerInterconnectMacSecCapable` | boolean | no |  | Indicates whether the interconnect hosting this connection supports MAC Security (MACsec). |
| `prefixPoolSizeIpv4` | integer | no | range 0.. | The total number of inbound IPv4 route prefixes you can allocate across the virtual interfaces on the connection. Not applicable to hosted connections or interconnects. |
| `prefixPoolSizeIpv6` | integer | no | range 0.. | The total number of inbound IPv6 route prefixes you can allocate across the virtual interfaces on the connection. Not applicable to hosted connections or interconnects. |
| `prefixPoolUnallocatedCountIpv4` | integer | no | range 0.. | The number of inbound IPv4 route prefixes in the connection prefix pool not yet allocated to a virtual interface. Not applicable to hosted connections or interconnects. |
| `prefixPoolUnallocatedCountIpv6` | integer | no | range 0.. | The number of inbound IPv6 route prefixes in the connection prefix pool not yet allocated to a virtual interface. Not applicable to hosted connections or interconnects. |
| `billingMode` | [BillingMode](shapes-1.md#billingmode) | no |  | The billing mode of the connection. |

### ConnectionState

- Kind: enum

| Value | Description |
|---|---|
| `ordering` |  |
| `requested` |  |
| `pending` |  |
| `available` |  |
| `down` |  |
| `deleting` |  |
| `deleted` |  |
| `rejected` |  |
| `unknown` |  |

### CustomerAgreement

- Kind: structure
- The name and status of a customer agreement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agreementName` | string | no | length 0..100 | The name of the agreement. |
| `status` | string | no | length 0..30 | The status of the customer agreement. This will be either `signed` or `unsigned` |

### DirectConnectClientException

- Kind: structure (error, client)
- One or more parameters are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DirectConnectGateway

- Kind: structure
- Information about a Direct Connect gateway, which enables you to connect virtual interfaces and virtual private gateway or transit gateways.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |
| `directConnectGatewayName` | string | no |  | The name of the Direct Connect gateway. |
| `amazonSideAsn` | long | no |  | The autonomous system number (AS) for the Amazon side of the connection. |
| `ownerAccount` | string | no |  | The ID of the Amazon Web Services account that owns the Direct Connect gateway. |
| `directConnectGatewayState` | [DirectConnectGatewayState](shapes-1.md#directconnectgatewaystate) | no |  | The state of the Direct Connect gateway. The following are the possible values:<br>- `pending`: The initial state after calling CreateDirectConnectGateway.<br>- `available`: The Direct Connect gateway is ready for use.<br>- `deleting`: The initial state after calling DeleteDirectConnectGateway.<br>- `deleted`: The Direct Connect gateway is deleted and cannot pass traffic. |
| `stateChangeError` | string | no |  | The error message if the state of an object failed to advance. |
| `totalPrefixPoolAllocations` | integer | no | range 0.. | The total number of inbound route prefixes allocated to the attachments on the Direct Connect gateway. The count combines the IPv4 and IPv6 address families. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | Information about a tag. |

### DirectConnectGatewayAssociation

- Kind: structure
- Information about an association between a Direct Connect gateway and a virtual private gateway or transit gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |
| `directConnectGatewayOwnerAccount` | string | no |  | The ID of the Amazon Web Services account that owns the associated gateway. |
| `associationState` | [DirectConnectGatewayAssociationState](shapes-1.md#directconnectgatewayassociationstate) | no |  | The state of the association. The following are the possible values:<br>- `associating`: The initial state after calling CreateDirectConnectGatewayAssociation.<br>- `associated`: The Direct Connect gateway and virtual private gateway or transit gateway are successfully associated and ready to pass traffic.<br>- `disassociating`: The initial state after calling DeleteDirectConnectGatewayAssociation.<br>- `disassociated`: The virtual private gateway or transit gateway is disassociated from the Direct Connect gateway. Traffic flow between the Direct Connect gateway and virtual private gateway or transit gateway is stopped.<br>- `updating`: The CIDR blocks for the virtual private gateway or transit gateway are currently being updated. This could be new CIDR blocks added or current CIDR blocks removed. |
| `stateChangeError` | string | no |  | The error message if the state of an object failed to advance. |
| `associatedGateway` | [AssociatedGateway](shapes-1.md#associatedgateway) | no |  | Information about the associated gateway. |
| `associationId` | string | no |  | The ID of the Direct Connect gateway association. |
| `allowedPrefixesToDirectConnectGateway` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> | no |  | The Amazon VPC prefixes to advertise to the Direct Connect gateway. |
| `associatedCoreNetwork` | [AssociatedCoreNetwork](shapes-1.md#associatedcorenetwork) | no |  | The ID of the Cloud WAN core network associated with the Direct Connect gateway attachment. |
| `virtualGatewayId` | string | no |  | The ID of the virtual private gateway. Applies only to private virtual interfaces. |
| `virtualGatewayRegion` | string | no |  | The Amazon Web Services Region where the virtual private gateway is located. |
| `virtualGatewayOwnerAccount` | string | no |  | The ID of the Amazon Web Services account that owns the virtual private gateway. |

### DirectConnectGatewayAssociationProposal

- Kind: structure
- Information about the proposal request to attach a virtual private gateway to a Direct Connect gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proposalId` | string | no |  | The ID of the association proposal. |
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |
| `directConnectGatewayOwnerAccount` | string | no |  | The ID of the Amazon Web Services account that owns the Direct Connect gateway. |
| `proposalState` | [DirectConnectGatewayAssociationProposalState](shapes-1.md#directconnectgatewayassociationproposalstate) | no |  | The state of the proposal. The following are possible values:<br>- `accepted`: The proposal has been accepted. The Direct Connect gateway association is available to use in this state.<br>- `deleted`: The proposal has been deleted by the owner that made the proposal. The Direct Connect gateway association cannot be used in this state.<br>- `requested`: The proposal has been requested. The Direct Connect gateway association cannot be used in this state. |
| `associatedGateway` | [AssociatedGateway](shapes-1.md#associatedgateway) | no |  | Information about the associated gateway. |
| `existingAllowedPrefixesToDirectConnectGateway` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> | no |  | The existing Amazon VPC prefixes advertised to the Direct Connect gateway. |
| `requestedAllowedPrefixesToDirectConnectGateway` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> | no |  | The Amazon VPC prefixes to advertise to the Direct Connect gateway. |

### DirectConnectGatewayAssociationProposalState

- Kind: enum

| Value | Description |
|---|---|
| `requested` |  |
| `accepted` |  |
| `deleted` |  |

### DirectConnectGatewayAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `associating` |  |
| `associated` |  |
| `disassociating` |  |
| `disassociated` |  |
| `updating` |  |

### DirectConnectGatewayAttachment

- Kind: structure
- Information about an attachment between a Direct Connect gateway and a virtual interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |
| `virtualInterfaceId` | string | no |  | The ID of the virtual interface. |
| `virtualInterfaceRegion` | string | no |  | The Amazon Web Services Region where the virtual interface is located. |
| `virtualInterfaceOwnerAccount` | string | no |  | The ID of the Amazon Web Services account that owns the virtual interface. |
| `attachmentState` | [DirectConnectGatewayAttachmentState](shapes-1.md#directconnectgatewayattachmentstate) | no |  | The state of the attachment. The following are the possible values:<br>- `attaching`: The initial state after a virtual interface is created using the Direct Connect gateway.<br>- `attached`: The Direct Connect gateway and virtual interface are attached and ready to pass traffic.<br>- `detaching`: The initial state after calling DeleteVirtualInterface.<br>- `detached`: The virtual interface is detached from the Direct Connect gateway. Traffic flow between the Direct Connect gateway and virtual interface is stopped. |
| `attachmentType` | [DirectConnectGatewayAttachmentType](shapes-1.md#directconnectgatewayattachmenttype) | no |  | The type of attachment. |
| `stateChangeError` | string | no |  | The error message if the state of an object failed to advance. |

### DirectConnectGatewayAttachmentState

- Kind: enum

| Value | Description |
|---|---|
| `attaching` |  |
| `attached` |  |
| `detaching` |  |
| `detached` |  |

### DirectConnectGatewayAttachmentType

- Kind: enum

| Value | Description |
|---|---|
| `TransitVirtualInterface` |  |
| `PrivateVirtualInterface` |  |

### DirectConnectGatewayState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### DirectConnectServerException

- Kind: structure (error, server, HTTP 500)
- A server-side error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DuplicateTagKeysException

- Kind: structure (error, client)
- A tag key was specified more than once.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GatewayType

- Kind: enum

| Value | Description |
|---|---|
| `virtualPrivateGateway` |  |
| `transitGateway` |  |

### HasLogicalRedundancy

- Kind: enum

| Value | Description |
|---|---|
| `unknown` |  |
| `yes` |  |
| `no` |  |

### Interconnect

- Kind: structure
- Information about an interconnect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `interconnectId` | string | no |  | The ID of the interconnect. |
| `interconnectName` | string | no |  | The name of the interconnect. |
| `interconnectState` | [InterconnectState](shapes-1.md#interconnectstate) | no |  | The state of the interconnect. The following are the possible values:<br>- `requested`: The initial state of an interconnect. The interconnect stays in the requested state until the Letter of Authorization (LOA) is sent to the customer.<br>- `pending`: The interconnect is approved, and is being initialized.<br>- `available`: The network link is up, and the interconnect is ready for use.<br>- `down`: The network link is down.<br>- `deleting`: The interconnect is being deleted.<br>- `deleted`: The interconnect is deleted.<br>- `unknown`: The state of the interconnect is not available. |
| `region` | string | no |  | The Amazon Web Services Region where the connection is located. |
| `location` | string | no |  | The location of the connection. |
| `bandwidth` | string | no |  | The bandwidth of the connection. |
| `loaIssueTime` | timestamp | no |  | The time of the most recent call to DescribeLoa for this connection. |
| `lagId` | string | no |  | The ID of the LAG. |
| `awsDevice` | string | no |  | The Direct Connect endpoint on which the physical connection terminates. |
| `jumboFrameCapable` | boolean | no |  | Indicates whether jumbo frames are supported. |
| `awsDeviceV2` | string | no |  | The Direct Connect endpoint that terminates the physical connection. |
| `awsLogicalDeviceId` | string | no |  | The Direct Connect endpoint that terminates the logical connection. This device might be different than the device that terminates the physical connection. |
| `hasLogicalRedundancy` | [HasLogicalRedundancy](shapes-1.md#haslogicalredundancy) | no |  | Indicates whether the interconnect supports a secondary BGP in the same address family (IPv4/IPv6). |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags associated with the interconnect. |
| `providerName` | string | no |  | The name of the service provider associated with the interconnect. |
| `macSecCapable` | boolean | no |  | Indicates whether the interconnect supports MAC Security (MACsec). |
| `portEncryptionStatus` | string | no |  | The MAC Security (MACsec) port link status.<br>The valid values are `Encryption Up`, which means that there is an active Connection Key Name, or `Encryption Down`. |
| `encryptionMode` | string | no |  | The MAC Security (MACsec) encryption mode.<br>The valid values are `no_encrypt`, `should_encrypt`, and `must_encrypt`. |
| `macSecKeys` | list<[MacSecKey](shapes-1.md#macseckey)> | no |  | The MAC Security (MACsec) security keys. |

### InterconnectState

- Kind: enum

| Value | Description |
|---|---|
| `requested` |  |
| `pending` |  |
| `available` |  |
| `down` |  |
| `deleting` |  |
| `deleted` |  |
| `unknown` |  |

### Lag

- Kind: structure
- Information about a link aggregation group (LAG).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionsBandwidth` | string | no |  | The individual bandwidth of the physical connections bundled by the LAG. The possible values are 1Gbps, 10Gbps, 100Gbps, or 400 Gbps.. |
| `numberOfConnections` | integer | no | model default `0` | The number of physical dedicated connections initially provisioned and bundled by the LAG. You can have a maximum of four connections when the port speed is 1 Gbps or 10 Gbps, or two when the port speed is 100 Gbps or 400 Gbps. |
| `lagId` | string | no |  | The ID of the LAG. |
| `ownerAccount` | string | no |  | The ID of the Amazon Web Services account that owns the LAG. |
| `lagName` | string | no |  | The name of the LAG. |
| `lagState` | [LagState](shapes-1.md#lagstate) | no |  | The state of the LAG. The following are the possible values:<br>- `requested`: The initial state of a LAG. The LAG stays in the requested state until the Letter of Authorization (LOA) is available.<br>- `pending`: The LAG has been approved and is being initialized.<br>- `available`: The network link is established and the LAG is ready for use.<br>- `down`: The network link is down.<br>- `deleting`: The LAG is being deleted.<br>- `deleted`: The LAG is deleted.<br>- `unknown`: The state of the LAG is not available. |
| `location` | string | no |  | The location of the LAG. |
| `region` | string | no |  | The Amazon Web Services Region where the connection is located. |
| `minimumLinks` | integer | no | model default `0` | The minimum number of physical dedicated connections that must be operational for the LAG itself to be operational. |
| `awsDevice` | string | no |  | The Direct Connect endpoint that hosts the LAG. |
| `awsDeviceV2` | string | no |  | The Direct Connect endpoint that hosts the LAG. |
| `awsLogicalDeviceId` | string | no |  | The Direct Connect endpoint that terminates the logical connection. This device might be different than the device that terminates the physical connection. |
| `connections` | list<[Connection](shapes-1.md#connection)> | no |  | The connections bundled by the LAG. |
| `allowsHostedConnections` | boolean | no | model default `false` | Indicates whether the LAG can host other connections. |
| `jumboFrameCapable` | boolean | no |  | Indicates whether jumbo frames are supported. |
| `hasLogicalRedundancy` | [HasLogicalRedundancy](shapes-1.md#haslogicalredundancy) | no |  | Indicates whether the LAG supports a secondary BGP peer in the same address family (IPv4/IPv6). |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags associated with the LAG. |
| `providerName` | string | no |  | The name of the service provider associated with the LAG. |
| `macSecCapable` | boolean | no |  | Indicates whether the LAG supports MAC Security (MACsec). |
| `encryptionMode` | string | no |  | The LAG MAC Security (MACsec) encryption mode.<br>The valid values are `no_encrypt`, `should_encrypt`, and `must_encrypt`. |
| `macSecKeys` | list<[MacSecKey](shapes-1.md#macseckey)> | no |  | The MAC Security (MACsec) security keys associated with the LAG. |
| `prefixPoolSizeIpv4` | integer | no | range 0.. | The total number of inbound IPv4 route prefixes you can allocate across the virtual interfaces on the LAG. Not applicable to LAGs that are interconnects and support hosted connections. |
| `prefixPoolSizeIpv6` | integer | no | range 0.. | The total number of inbound IPv6 route prefixes you can allocate across the virtual interfaces on the LAG. Not applicable to LAGs that are interconnects and support hosted connections. |
| `prefixPoolUnallocatedCountIpv4` | integer | no | range 0.. | The number of inbound IPv4 route prefixes in the LAG prefix pool not yet allocated to a virtual interface. Not applicable to LAGs that are interconnects and support hosted connections. |
| `prefixPoolUnallocatedCountIpv6` | integer | no | range 0.. | The number of inbound IPv6 route prefixes in the LAG prefix pool not yet allocated to a virtual interface. Not applicable to LAGs that are interconnects and support hosted connections. |
| `rateLimiterStatus` | [RateLimiterStatus](shapes-1.md#ratelimiterstatus) | no |  | The rate limiter status for the LAG, including how many rate limiters are in use and the maximum allowed. |
| `billingMode` | [BillingMode](shapes-1.md#billingmode) | no |  | The billing mode of the LAG. |

### LagState

- Kind: enum

| Value | Description |
|---|---|
| `requested` |  |
| `pending` |  |
| `available` |  |
| `down` |  |
| `deleting` |  |
| `deleted` |  |
| `unknown` |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- The rate limiter limit has been exceeded for the connection. You cannot add more rate limiters to virtual interfaces on this connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Loa

- Kind: structure
- Information about a Letter of Authorization - Connecting Facility Assignment (LOA-CFA) for a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loaContent` | blob | no |  | The binary contents of the LOA-CFA document. |
| `loaContentType` | [LoaContentType](shapes-1.md#loacontenttype) | no |  | The standard media type for the LOA-CFA document. The only supported value is application/pdf. |

### LoaContentType

- Kind: enum

| Value | Description |
|---|---|
| `application/pdf` |  |

### Location

- Kind: structure
- Information about an Direct Connect location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `locationCode` | string | no |  | The code for the location. |
| `locationName` | string | no |  | The name of the location. This includes the name of the colocation partner and the physical site of the building. |
| `region` | string | no |  | The Amazon Web Services Region for the location. |
| `availablePortSpeeds` | list<string> | no |  | The available port speeds for the location. |
| `availableProviders` | list<string> | no |  | The name of the service provider for the location. |
| `availableMacSecPortSpeeds` | list<string> | no |  | The available MAC Security (MACsec) port speeds for the location. |
| `availableBillingModes` | list<[AvailableBillingMode](shapes-1.md#availablebillingmode)> | no |  | The billing modes available at the location, including the port speeds and Amazon Web Services Regions supported by each mode. |

### MacSecKey

- Kind: structure
- Information about the MAC Security (MACsec) secret key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretARN` | string | no |  | The Amazon Resource Name (ARN) of the MAC Security (MACsec) secret key. |
| `ckn` | string | no |  | The Connection Key Name (CKN) for the MAC Security secret key. |
| `state` | string | no |  | The state of the MAC Security (MACsec) secret key.<br>The possible values are:<br>- `associating`: The MAC Security (MACsec) secret key is being validated and not yet associated with the connection or LAG.<br>- `associated`: The MAC Security (MACsec) secret key is validated and associated with the connection or LAG.<br>- `disassociating`: The MAC Security (MACsec) secret key is being disassociated from the connection or LAG<br>- `disassociated`: The MAC Security (MACsec) secret key is no longer associated with the connection or LAG. |
| `startOn` | string | no |  | The date that the MAC Security (MACsec) secret key takes effect. The value is displayed in UTC format. |

### NewBGPPeer

- Kind: structure
- Information about a new BGP peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `asn` | integer | no | model default `0` | The autonomous system number (ASN). The valid range is from 1 to 2147483646 for Border Gateway Protocol (BGP) configuration. If you provide a number greater than the maximum, an error is returned. Use `asnLong` instead. |
| `asnLong` | long | no |  | The long ASN for a new BGP peer. The valid range is from 1 to 4294967294. |
| `authKey` | string | no |  | The authentication key for BGP configuration. This string has a minimum length of 6 characters and and a maximun lenth of 80 characters. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family for the BGP peer. |
| `amazonAddress` | string | no |  | The IP address assigned to the Amazon interface. |
| `customerAddress` | string | no |  | The IP address assigned to the customer interface. |

### NewPrivateVirtualInterface

- Kind: structure
- Information about a private virtual interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceName` | string | yes |  | The name of the virtual interface assigned by the customer network. The name has a maximum of 100 characters. The following are valid characters: a-z, 0-9 and a hyphen (-). |
| `vlan` | integer | yes | model default `0` | The ID of the VLAN. |
| `asn` | integer | no | model default `0` | The autonomous system number (ASN). The valid range is from 1 to 2147483646 for Border Gateway Protocol (BGP) configuration. If you provide a number greater than the maximum, an error is returned. Use `asnLong` instead.<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`.<br>- If you enter a 4-byte ASN for the `asn` parameter, the API returns an error.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>The valid values are 1-2147483646. |
| `asnLong` | long | no |  | The long ASN for a new private virtual interface. The valid range is from 1 to 4294967294 for BGP configuration.<br>Note the following limitations when using `asnLong`:<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- `asnLong` accepts any valid ASN value, regardless if it's 2-byte or 4-byte.<br>- When using a 4-byte `asnLong`, the API response returns `0` for the legacy `asn` attribute since 4-byte ASN values exceed the maximum supported value of 2,147,483,647.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`. |
| `mtu` | integer | no |  | The maximum transmission unit (MTU), in bytes. The supported values are 1500 and 8500. The default value is 1500. |
| `authKey` | string | no |  | The authentication key for BGP configuration. This string has a minimum length of 6 characters and and a maximun lenth of 80 characters. |
| `amazonAddress` | string | no |  | The IP address assigned to the Amazon interface. |
| `customerAddress` | string | no |  | The IP address assigned to the customer interface. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family for the BGP peer. |
| `virtualGatewayId` | string | no |  | The ID of the virtual private gateway. |
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags associated with the private virtual interface. |
| `enableSiteLink` | boolean | no |  | Indicates whether to enable or disable SiteLink. |
| `prefixPoolAllocatedCountIpv4` | integer | no | range 0.. | The number of inbound IPv4 route prefixes to allocate to the virtual interface. |
| `prefixPoolAllocatedCountIpv6` | integer | no | range 0.. | The number of inbound IPv6 route prefixes to allocate to the virtual interface. |
| `rateLimit` | string | no |  | The rate limit (bandwidth allocation) to apply to the virtual interface. The rate limit restricts the maximum bandwidth that the virtual interface can use on the parent connection. |

### NewPrivateVirtualInterfaceAllocation

- Kind: structure
- Information about a private virtual interface to be provisioned on a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceName` | string | yes |  | The name of the virtual interface assigned by the customer network. The name has a maximum of 100 characters. The following are valid characters: a-z, 0-9 and a hyphen (-). |
| `vlan` | integer | yes | model default `0` | The ID of the VLAN. |
| `asn` | integer | no | model default `0` | The autonomous system number (ASN). The valid range is from 1 to 2147483646 for Border Gateway Protocol (BGP) configuration. If you provide a number greater than the maximum, an error is returned. Use `asnLong` instead.<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`.<br>- If you enter a 4-byte ASN for the `asn` parameter, the API returns an error.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>The valid values are 1-2147483646. |
| `asnLong` | long | no |  | The ASN when allocating a new private virtual interface. The valid range is from 1 to 4294967294 for BGP configuration.<br>Note the following limitations when using `asnLong`:<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- `asnLong` accepts any valid ASN value, regardless if it's 2-byte or 4-byte.<br>- When using a 4-byte `asnLong`, the API response returns `0` for the legacy `asn` attribute since 4-byte ASN values exceed the maximum supported value of 2,147,483,647.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`. |
| `mtu` | integer | no |  | The maximum transmission unit (MTU), in bytes. The supported values are 1500 and 8500. The default value is 1500. |
| `authKey` | string | no |  | The authentication key for BGP configuration. This string has a minimum length of 6 characters and and a maximun lenth of 80 characters. |
| `amazonAddress` | string | no |  | The IP address assigned to the Amazon interface. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family for the BGP peer. |
| `customerAddress` | string | no |  | The IP address assigned to the customer interface. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags associated with the private virtual interface. |
| `rateLimit` | string | no |  | The rate limit (bandwidth allocation) to apply to the virtual interface. The rate limit restricts the maximum bandwidth that the virtual interface can use on the parent connection. |

### NewPublicVirtualInterface

- Kind: structure
- Information about a public virtual interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceName` | string | yes |  | The name of the virtual interface assigned by the customer network. The name has a maximum of 100 characters. The following are valid characters: a-z, 0-9 and a hyphen (-). |
| `vlan` | integer | yes | model default `0` | The ID of the VLAN. |
| `asn` | integer | no | model default `0` | The autonomous system number (ASN). The valid range is from 1 to 2147483646 for Border Gateway Protocol (BGP) configuration. If you provide a number greater than the maximum, an error is returned. Use `asnLong` instead.<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`.<br>- If you enter a 4-byte ASN for the `asn` parameter, the API returns an error.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields. |
| `asnLong` | long | no |  | The long ASN for a new public virtual interface. The valid range is from 1 to 4294967294 for BGP configuration.<br>Note the following limitations when using `asnLong`:<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- `asnLong` accepts any valid ASN value, regardless if it's 2-byte or 4-byte.<br>- When using a 4-byte `asnLong`, the API response returns `0` for the legacy `asn` attribute since 4-byte ASN values exceed the maximum supported value of 2,147,483,647.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`. |
| `authKey` | string | no |  | The authentication key for BGP configuration. This string has a minimum length of 6 characters and and a maximun lenth of 80 characters. |
| `amazonAddress` | string | no |  | The IP address assigned to the Amazon interface. |
| `customerAddress` | string | no |  | The IP address assigned to the customer interface. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family for the BGP peer. |
| `routeFilterPrefixes` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> | no |  | The routes to be advertised to the Amazon Web Services network in this Region. Applies to public virtual interfaces. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags associated with the public virtual interface. |
| `rateLimit` | string | no |  | The rate limit (bandwidth allocation) to apply to the virtual interface. The rate limit restricts the maximum bandwidth that the virtual interface can use on the parent connection. |

### NewPublicVirtualInterfaceAllocation

- Kind: structure
- Information about a public virtual interface to be provisioned on a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceName` | string | yes |  | The name of the virtual interface assigned by the customer network. The name has a maximum of 100 characters. The following are valid characters: a-z, 0-9 and a hyphen (-). |
| `vlan` | integer | yes | model default `0` | The ID of the VLAN. |
| `asn` | integer | no | model default `0` | The autonomous system number (ASN). The valid range is from 1 to 2147483646 for Border Gateway Protocol (BGP) configuration. If you provide a number greater than the maximum, an error is returned. Use `asnLong` instead.<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`.<br>- If you enter a 4-byte ASN for the `asn` parameter, the API returns an error.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>The valid values are 1-2147483646. |
| `asnLong` | long | no |  | The ASN when allocating a new public virtual interface. The valid range is from 1 to 4294967294 for BGP configuration.<br>Note the following limitations when using `asnLong`:<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- `asnLong` accepts any valid ASN value, regardless if it's 2-byte or 4-byte.<br>- When using a 4-byte `asnLong`, the API response returns `0` for the legacy `asn` attribute since 4-byte ASN values exceed the maximum supported value of 2,147,483,647.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`. |
| `authKey` | string | no |  | The authentication key for BGP configuration. This string has a minimum length of 6 characters and and a maximun lenth of 80 characters. |
| `amazonAddress` | string | no |  | The IP address assigned to the Amazon interface. |
| `customerAddress` | string | no |  | The IP address assigned to the customer interface. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family for the BGP peer. |
| `routeFilterPrefixes` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> | no |  | The routes to be advertised to the Amazon Web Services network in this Region. Applies to public virtual interfaces. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags associated with the public virtual interface. |
| `rateLimit` | string | no |  | The rate limit (bandwidth allocation) to apply to the virtual interface. The rate limit restricts the maximum bandwidth that the virtual interface can use on the parent connection. |

### NewTransitVirtualInterface

- Kind: structure
- Information about a transit virtual interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceName` | string | no |  | The name of the virtual interface assigned by the customer network. The name has a maximum of 100 characters. The following are valid characters: a-z, 0-9 and a hyphen (-). |
| `vlan` | integer | no | model default `0` | The ID of the VLAN. |
| `asn` | integer | no | model default `0` | The autonomous system number (ASN). The valid range is from 1 to 2147483646 for Border Gateway Protocol (BGP) configuration. If you provide a number greater than the maximum, an error is returned. Use `asnLong` instead.<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`.<br>- If you enter a 4-byte ASN for the `asn` parameter, the API returns an error.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields. |
| `asnLong` | long | no |  | The long ASN for a new transit virtual interface.The valid range is from 1 to 4294967294 for BGP configuration.<br>Note the following limitations when using `asnLong`:<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- `asnLong` accepts any valid ASN value, regardless if it's 2-byte or 4-byte.<br>- When using a 4-byte `asnLong`, the API response returns `0` for the legacy `asn` attribute since 4-byte ASN values exceed the maximum supported value of 2,147,483,647.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`. |
| `mtu` | integer | no |  | The maximum transmission unit (MTU), in bytes. The supported values are 1500 and 8500. The default value is 1500. |
| `authKey` | string | no |  | The authentication key for BGP configuration. This string has a minimum length of 6 characters and and a maximun lenth of 80 characters. |
| `amazonAddress` | string | no |  | The IP address assigned to the Amazon interface. |
| `customerAddress` | string | no |  | The IP address assigned to the customer interface. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family for the BGP peer. |
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags associated with the transitive virtual interface. |
| `enableSiteLink` | boolean | no |  | Indicates whether to enable or disable SiteLink. |
| `prefixPoolAllocatedCountIpv4` | integer | no | range 0.. | The number of inbound IPv4 route prefixes to allocate to the virtual interface. |
| `prefixPoolAllocatedCountIpv6` | integer | no | range 0.. | The number of inbound IPv6 route prefixes to allocate to the virtual interface. |
| `rateLimit` | string | no |  | The rate limit (bandwidth allocation) to apply to the virtual interface. The rate limit restricts the maximum bandwidth that the virtual interface can use on the parent connection. |

### NewTransitVirtualInterfaceAllocation

- Kind: structure
- Information about a transit virtual interface to be provisioned on a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceName` | string | no |  | The name of the virtual interface assigned by the customer network. The name has a maximum of 100 characters. The following are valid characters: a-z, 0-9 and a hyphen (-). |
| `vlan` | integer | no | model default `0` | The ID of the VLAN. |
| `asn` | integer | no | model default `0` | The autonomous system number (ASN). The valid range is from 1 to 2147483646 for Border Gateway Protocol (BGP) configuration. If you provide a number greater than the maximum, an error is returned. Use `asnLong` instead.<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`.<br>- If you enter a 4-byte ASN for the `asn` parameter, the API returns an error.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>The valid values are 1-2147483646. |
| `asnLong` | long | no |  | The ASN when allocating a new transit virtual interface. The valid range is from 1 to 4294967294 for BGP configuration.<br>Note the following limitations when using `asnLong`:<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- `asnLong` accepts any valid ASN value, regardless if it's 2-byte or 4-byte.<br>- When using a 4-byte `asnLong`, the API response returns `0` for the legacy `asn` attribute since 4-byte ASN values exceed the maximum supported value of 2,147,483,647.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`. |
| `mtu` | integer | no |  | The maximum transmission unit (MTU), in bytes. The supported values are 1500 and 8500. The default value is 1500 |
| `authKey` | string | no |  | The authentication key for BGP configuration. This string has a minimum length of 6 characters and and a maximun lenth of 80 characters. |
| `amazonAddress` | string | no |  | The IP address assigned to the Amazon interface. |
| `customerAddress` | string | no |  | The IP address assigned to the customer interface. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family for the BGP peer. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags associated with the transitive virtual interface. |
| `rateLimit` | string | no |  | The rate limit (bandwidth allocation) to apply to the virtual interface. The rate limit restricts the maximum bandwidth that the virtual interface can use on the parent connection. |

### NniPartnerType

- Kind: enum

| Value | Description |
|---|---|
| `v1` |  |
| `v2` |  |
| `nonPartner` |  |

### RateLimiterStatus

- Kind: structure
- Contains information about the rate limiter status for a connection, including the maximum number of rate limiters allowed, the number currently in use, and the remaining capacity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxAllowed` | integer | no | model default `0` | The maximum number of rate limiters allowed on the connection. |
| `inUse` | integer | no | model default `0` | The number of rate limiters currently in use on the connection. |
| `remaining` | integer | no | model default `0` | The number of rate limiters remaining (available) on the connection. |
| `totalBandwidth` | string | no |  | The total bandwidth allocated across all rate limiters on the connection. |

### RequestBillingMode

- Kind: enum

| Value | Description |
|---|---|
| `PayAsYouGo` |  |
| `FlatRateTier1` |  |
| `FlatRateTier2` |  |
| `FlatRateTier3` |  |
| `FlatRateTier4` |  |
| `FlatRateTier5` |  |

### ResiliencyGroup

- Kind: structure
- Information about a resiliency group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resiliencyGroupId` | string | no | length 22..22; pattern `^(dxrg\|DXRG)-[0-9a-zA-Z]{17}$` | The ID of the resiliency group. |
| `resiliencyGroupArn` | string | no | length 1..1024; pattern `^arn:(aws\|aws-cn\|aws-us-gov):directconnect::[0-9]{12}:dx-resiliency-group/dxrg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resiliency group. |
| `resiliencyGroupName` | string | no | length 1..255; pattern `^[a-zA-Z0-9_\-]+$` | The name of the resiliency group. |
| `resiliencyGroupType` | [ResiliencyGroupType](shapes-1.md#resiliencygrouptype) | no |  | The type of the resiliency group. The valid value is `Managed`. |
| `ownerAccount` | string | no |  | The ID of the Amazon Web Services account that owns the resiliency group. |
| `state` | [ResiliencyGroupState](shapes-1.md#resiliencygroupstate) | no |  | The state of the resiliency group. The valid values are `pending`, `available`, `deleting`, and `deleted`. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags associated with the resiliency group. |

### ResiliencyGroupAssociation

- Kind: structure
- Information about an association between a connection and a resiliency group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resiliencyGroupId` | string | no | length 22..22; pattern `^(dxrg\|DXRG)-[0-9a-zA-Z]{17}$` | The ID of the resiliency group. |
| `connectionArn` | string | no | length 1..1024 | The Amazon Resource Name (ARN) of the associated connection. |
| `state` | [ResiliencyGroupAssociationState](shapes-1.md#resiliencygroupassociationstate) | no |  | The state of the association. The valid values are `associating`, `associated`, `disassociating`, and `disassociated`. |

### ResiliencyGroupAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `associating` |  |
| `associated` |  |
| `disassociating` |  |
| `disassociated` |  |

### ResiliencyGroupState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### ResiliencyGroupSummary

- Kind: structure
- Summary information about a resiliency group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resiliencyGroupId` | string | no | length 22..22; pattern `^(dxrg\|DXRG)-[0-9a-zA-Z]{17}$` | The ID of the resiliency group. |
| `resiliencyGroupArn` | string | no | length 1..1024; pattern `^arn:(aws\|aws-cn\|aws-us-gov):directconnect::[0-9]{12}:dx-resiliency-group/dxrg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resiliency group. |
| `resiliencyGroupName` | string | no | length 1..255; pattern `^[a-zA-Z0-9_\-]+$` | The name of the resiliency group. |
| `resiliencyGroupType` | [ResiliencyGroupType](shapes-1.md#resiliencygrouptype) | no |  | The type of the resiliency group. The valid value is `Managed`. |
| `ownerAccount` | string | no |  | The ID of the Amazon Web Services account that owns the resiliency group. |
| `state` | [ResiliencyGroupState](shapes-1.md#resiliencygroupstate) | no |  | The state of the resiliency group. |

### ResiliencyGroupType

- Kind: enum

| Value | Description |
|---|---|
| `Managed` |  |

### ResiliencyModel

- Kind: enum

| Value | Description |
|---|---|
| `maximum-resiliency` |  |
| `high-resiliency` |  |
| `basic-resiliency` |  |

### ResourceTag

- Kind: structure
- Information about a tag associated with an Direct Connect resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags. |

### Route

- Kind: structure
- Information about a route for a virtual interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cidr` | string | no |  | The CIDR (prefix) of the route. |
| `routeDirection` | [RouteDirection](shapes-1.md#routedirection) | no |  | The direction of the route.<br>The valid values are `accepted` (received from the customer network) and `advertised` (advertised to the customer network). |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family of the route.<br>The valid values are `ipv4` and `ipv6`. |
| `asPath` | list<[AsPathSegment](shapes-1.md#aspathsegment)> | no |  | The autonomous system (AS) path of the route. |
| `communities` | list<string> | no |  | The BGP communities associated with the route. |
| `awsLogicalDeviceId` | string | no |  | The Direct Connect endpoint that terminates the logical connection. This device might be different than the device that terminates the physical connection. |
| `routeInstalledAt` | timestamp | no |  | The time when the route was installed. The value is displayed in UTC format. |

### RouteDirection

- Kind: enum

| Value | Description |
|---|---|
| `accepted` |  |
| `advertised` |  |

### RouteFilterPrefix

- Kind: structure
- Information about a route filter prefix that a customer can advertise through Border Gateway Protocol (BGP) over a public virtual interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cidr` | string | no |  | The CIDR block for the advertised route. Separate multiple routes using commas. An IPv6 CIDR must use /64 or shorter. |

### RouteFilters

- Kind: structure
- The filters used to limit the routes returned by ListVirtualInterfaceRoutes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `routeDirection` | [RouteDirection](shapes-1.md#routedirection) | no |  | The direction of the routes to return.<br>The valid values are `accepted` (routes received from the customer network) and `advertised` (routes advertised to the customer network). |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family of the routes to return.<br>The valid values are `ipv4` and `ipv6`. |
| `cidrs` | list<string> | no | length 1..10 | The CIDRs (prefixes) used to filter the routes. You can specify up to 10 CIDRs. |
| `asPath` | list<long> | no |  | The autonomous system (AS) numbers used to filter the routes by their AS path. |
| `communities` | list<string> | no |  | The BGP communities used to filter the routes. |

### RouterType

- Kind: structure
- Information about the virtual router.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vendor` | string | no |  | The vendor for the virtual interface's router. |
| `platform` | string | no |  | The virtual interface router platform. |
| `software` | string | no |  | The router software. |
| `xsltTemplateName` | string | no |  | The template for the virtual interface's router. |
| `xsltTemplateNameForMacSec` | string | no |  | The MAC Security (MACsec) template for the virtual interface's router. |
| `routerTypeIdentifier` | string | no |  | Identifies the router by a combination of vendor, platform, and software version. For example, `CiscoSystemsInc-2900SeriesRouters-IOS124`. |

### Tag

- Kind: structure
- Information about a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The key. |
| `value` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value. |

### TooManyTagsException

- Kind: structure (error, client)
- You have reached the limit on the number of tags that can be assigned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### VirtualGateway

- Kind: structure
- Information about a virtual private gateway for a private virtual interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualGatewayId` | string | no |  | The ID of the virtual private gateway. |
| `virtualGatewayState` | string | no |  | The state of the virtual private gateway. The following are the possible values:<br>- `pending`: Initial state after creating the virtual private gateway.<br>- `available`: Ready for use by a private virtual interface.<br>- `deleting`: Initial state after deleting the virtual private gateway.<br>- `deleted`: The virtual private gateway is deleted. The private virtual interface is unable to send traffic over this gateway. |

### VirtualInterface

- Kind: structure
- Information about a virtual interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ownerAccount` | string | no |  | The ID of the Amazon Web Services account that owns the virtual interface. |
| `virtualInterfaceId` | string | no |  | The ID of the virtual interface. |
| `location` | string | no |  | The location of the connection. |
| `connectionId` | string | no |  | The ID of the connection. |
| `virtualInterfaceType` | string | no |  | The type of virtual interface. The possible values are `private`, `public` and `transit`. |
| `virtualInterfaceName` | string | no |  | The name of the virtual interface assigned by the customer network. The name has a maximum of 100 characters. The following are valid characters: a-z, 0-9 and a hyphen (-). |
| `vlan` | integer | no | model default `0` | The ID of the VLAN. |
| `asn` | integer | no | model default `0` | The autonomous system number (ASN). The valid range is from 1 to 2147483646 for Border Gateway Protocol (BGP) configuration. If you provide a number greater than the maximum, an error is returned. Use `asnLong` instead.<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`.<br>- If you enter a 4-byte ASN for the `asn` parameter, the API returns an error.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields. |
| `asnLong` | long | no |  | The long ASN for the virtual interface. The valid range is from 1 to 4294967294 for BGP configuration.<br>Note the following limitations when using `asnLong`:<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- `asnLong` accepts any valid ASN value, regardless if it's 2-byte or 4-byte.<br>- When using a 4-byte `asnLong`, the API response returns `0` for the legacy `asn` attribute since 4-byte ASN values exceed the maximum supported value of 2,147,483,647.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`. |
| `amazonSideAsn` | long | no |  | The autonomous system number (AS) for the Amazon side of the connection. |
| `authKey` | string | no |  | The authentication key for BGP configuration. This string has a minimum length of 6 characters and and a maximun lenth of 80 characters. |
| `amazonAddress` | string | no |  | The IP address assigned to the Amazon interface. |
| `customerAddress` | string | no |  | The IP address assigned to the customer interface. |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family for the BGP peer. |
| `virtualInterfaceState` | [VirtualInterfaceState](shapes-1.md#virtualinterfacestate) | no |  | The state of the virtual interface. The following are the possible values:<br>- `confirming`: The creation of the virtual interface is pending confirmation from the virtual interface owner. If the owner of the virtual interface is different from the owner of the connection on which it is provisioned, then the virtual interface will remain in this state until it is confirmed by the virtual interface owner.<br>- `verifying`: This state only applies to public virtual interfaces. Each public virtual interface needs validation before the virtual interface can be created.<br>- `pending`: A virtual interface is in this state from the time that it is created until the virtual interface is ready to forward traffic.<br>- `available`: A virtual interface that is able to forward traffic.<br>- `down`: A virtual interface that is BGP down.<br>- `testing`: A virtual interface is in this state immediately after calling StartBgpFailoverTest and remains in this state during the duration of the test.<br>- `deleting`: A virtual interface is in this state immediately after calling DeleteVirtualInterface until it can no longer forward traffic.<br>- `deleted`: A virtual interface that cannot forward traffic.<br>- `rejected`: The virtual interface owner has declined creation of the virtual interface. If a virtual interface in the `Confirming` state is deleted by the virtual interface owner, the virtual interface enters the `Rejected` state.<br>- `unknown`: The state of the virtual interface is not available. |
| `customerRouterConfig` | string | no |  | The customer router configuration. |
| `mtu` | integer | no |  | The maximum transmission unit (MTU), in bytes. The supported values are 1500 and 8500. The default value is 1500 |
| `jumboFrameCapable` | boolean | no |  | Indicates whether jumbo frames are supported. |
| `virtualGatewayId` | string | no |  | The ID of the virtual private gateway. Applies only to private virtual interfaces. |
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |
| `routeFilterPrefixes` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> | no |  | The routes to be advertised to the Amazon Web Services network in this Region. Applies to public virtual interfaces. |
| `bgpPeers` | list<[BGPPeer](shapes-1.md#bgppeer)> | no |  | The BGP peers configured on this virtual interface. |
| `region` | string | no |  | The Amazon Web Services Region where the virtual interface is located. |
| `awsDeviceV2` | string | no |  | The Direct Connect endpoint that terminates the physical connection. |
| `awsLogicalDeviceId` | string | no |  | The Direct Connect endpoint that terminates the logical connection. This device might be different than the device that terminates the physical connection. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags associated with the virtual interface. |
| `siteLinkEnabled` | boolean | no |  | Indicates whether SiteLink is enabled. |
| `prefixPoolAllocatedCountIpv4` | integer | no | range 0.. | The number of inbound IPv4 route prefixes allocated to the virtual interface. Not applicable to public virtual interfaces. |
| `prefixPoolAllocatedCountIpv6` | integer | no | range 0.. | The number of inbound IPv6 route prefixes allocated to the virtual interface. Not applicable to public virtual interfaces. |
| `rateLimit` | string | no |  | The rate limit (bandwidth allocation) applied to the virtual interface. The value must be one of the supported bandwidth values and cannot exceed the bandwidth of the parent connection or LAG. Supported values: `50Mbps`, `100Mbps`, `200Mbps`, `300Mbps`, `400Mbps`, `500Mbps`, `600Mbps`, `700Mbps`, `800Mbps`, `900Mbps`, `1Gbps`, `1.2Gbps`, `1.5Gbps`, `1.8Gbps`, `2Gbps`, `2.1Gbps`, `2.4Gbps`, `2.7Gbps`, `3Gbps`, `3.2Gbps`, `3.6Gbps`, `4Gbps`, `5Gbps`, `6Gbps`, `7Gbps`, `8Gbps`, `9Gbps`, `10Gbps`, `12Gbps`, `15Gbps`, `18Gbps`, `20Gbps`, `21Gbps`, `24Gbps`, `27Gbps`, `30Gbps`, `32Gbps`, `36Gbps`, `40Gbps`, `50Gbps`, `60Gbps`, `70Gbps`, `80Gbps`, `100Gbps`, `120Gbps`, `150Gbps`, `180Gbps`, `200Gbps`, `210Gbps`, `240Gbps`, `270Gbps`, `300Gbps`, `320Gbps`, `360Gbps`, `400Gbps`, `450Gbps`, `480Gbps`, `500Gbps`, `540Gbps`, `600Gbps`, `700Gbps`, `800Gbps`, `900Gbps`, `1Tbps`, `1.1Tbps`, `1.2Tbps`, `1.3Tbps`, `1.4Tbps`, `1.5Tbps`, `1.6Tbps`. |

### VirtualInterfaceState

- Kind: enum

| Value | Description |
|---|---|
| `confirming` |  |
| `verifying` |  |
| `pending` |  |
| `available` |  |
| `down` |  |
| `testing` |  |
| `deleting` |  |
| `deleted` |  |
| `rejected` |  |
| `unknown` |  |

### VirtualInterfaceTestHistory

- Kind: structure
- Information about the virtual interface failover test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testId` | string | no |  | The ID of the virtual interface failover test. |
| `virtualInterfaceId` | string | no |  | The ID of the tested virtual interface. |
| `bgpPeers` | list<string> | no |  | The BGP peers that were put in the DOWN state as part of the virtual interface failover test. |
| `status` | string | no |  | The status of the virtual interface failover test. |
| `ownerAccount` | string | no |  | The owner ID of the tested virtual interface. |
| `testDurationInMinutes` | integer | no |  | The time that the virtual interface failover test ran in minutes. |
| `startTime` | timestamp | no |  | The time that the virtual interface moves to the DOWN state. |
| `endTime` | timestamp | no |  | The time that the virtual interface moves out of the DOWN state. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/direct-connect/service/2012-10-25/direct-connect-2012-10-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)

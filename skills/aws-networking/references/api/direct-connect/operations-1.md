---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/direct-connect/service/2012-10-25/direct-connect-2012-10-25.json
---

# AWS Direct Connect operations (direct-connect) (part 1/2)

## Signature / Usage

Operations of `direct-connect` (sdkId `Direct Connect`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptDirectConnectGatewayAssociationProposal`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: OvertureService.AcceptDirectConnectGatewayAssociationProposal
```

## Options / Props

### `AcceptDirectConnectGatewayAssociationProposal`

- Accepts a proposal request to attach a virtual private gateway or transit gateway to a Direct Connect gateway.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.AcceptDirectConnectGatewayAssociationProposal`
- CLI: `aws directconnect accept-direct-connect-gateway-association-proposal`
- boto3: `accept_direct_connect_gateway_association_proposal` (client `directconnect`)
- IAM actions: `directconnect:AcceptDirectConnectGatewayAssociationProposal`

Request (`AcceptDirectConnectGatewayAssociationProposalRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGatewayId` | string | yes |  | The ID of the Direct Connect gateway. |
| `proposalId` | string | yes |  | The ID of the request proposal. |
| `associatedGatewayOwnerAccount` | string | yes |  | The ID of the Amazon Web Services account that owns the virtual private gateway or transit gateway. |
| `overrideAllowedPrefixesToDirectConnectGateway` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> | no |  | Overrides the Amazon VPC prefixes advertised to the Direct Connect gateway.<br>For information about how to set the prefixes, see [Allowed Prefixes](https://docs.aws.amazon.com/directconnect/latest/UserGuide/multi-account-associate-vgw.html#allowed-prefixes) in the Direct Connect User Guide. |

Response (`AcceptDirectConnectGatewayAssociationProposalResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGatewayAssociation` | [DirectConnectGatewayAssociation](shapes-1.md#directconnectgatewayassociation) |  | Information about an association between a Direct Connect gateway and a virtual gateway or transit gateway. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `AllocateConnectionOnInterconnect`

- Deprecated
- Note:<br>Deprecated. Use AllocateHostedConnection instead.<br>Creates a hosted connection on an interconnect.<br>Allocates a VLAN number and a specified amount of bandwidth for use by a hosted connection on the specified interconnect.<br>Note:<br>Intended for use by Direct Connect Partners only.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.AllocateConnectionOnInterconnect`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `allocate_connection_on_interconnect` (client `directconnect`)
- IAM actions: `directconnect:AllocateConnectionOnInterconnect`

Request (`AllocateConnectionOnInterconnectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bandwidth` | string | yes |  | The bandwidth of the connection. The possible values are 50Mbps, 100Mbps, 200Mbps, 300Mbps, 400Mbps, 500Mbps, 1Gbps, 2Gbps, 5Gbps, and 10Gbps. Note that only those Direct Connect Partners who have met specific requirements are allowed to create a 1Gbps, 2Gbps, 5Gbps or 10Gbps hosted connection. |
| `connectionName` | string | yes |  | The name of the provisioned connection. |
| `ownerAccount` | string | yes |  | The ID of the Amazon Web Services account of the customer for whom the connection will be provisioned. |
| `interconnectId` | string | yes |  | The ID of the interconnect on which the connection will be provisioned. |
| `vlan` | integer | yes | model default `0` | The dedicated VLAN provisioned to the connection. |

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

### `AllocateHostedConnection`

- Creates a hosted connection on the specified interconnect or a link aggregation group (LAG) of interconnects.<br>Allocates a VLAN number and a specified amount of capacity (bandwidth) for use by a hosted connection on the specified interconnect or LAG of interconnects. Amazon Web Services polices the hosted connection for the specified capacity and the Direct Connect Partner must also police the hosted connection for the specified capacity.<br>Note:<br>Intended for use by Direct Connect Partners only.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.AllocateHostedConnection`
- CLI: `aws directconnect allocate-hosted-connection`
- boto3: `allocate_hosted_connection` (client `directconnect`)
- IAM actions: `directconnect:AllocateHostedConnection`, `directconnect:TagResource`

Request (`AllocateHostedConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the interconnect or LAG. |
| `ownerAccount` | string | yes |  | The ID of the Amazon Web Services account ID of the customer for the connection. |
| `bandwidth` | string | yes |  | The bandwidth of the connection. The possible values are 50Mbps, 100Mbps, 200Mbps, 300Mbps, 400Mbps, 500Mbps, 1Gbps, 2Gbps, 5Gbps, 10Gbps, and 25Gbps. Note that only those Direct Connect Partners who have met specific requirements are allowed to create a 1Gbps, 2Gbps, 5Gbps, 10Gbps, or 25Gbps hosted connection. |
| `connectionName` | string | yes |  | The name of the hosted connection. |
| `vlan` | integer | yes | model default `0` | The dedicated VLAN provisioned to the hosted connection. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags associated with the connection. |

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

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `AllocatePrivateVirtualInterface`

- Provisions a private virtual interface to be owned by the specified Amazon Web Services account.<br>Virtual interfaces created using this action must be confirmed by the owner using ConfirmPrivateVirtualInterface. Until then, the virtual interface is in the `Confirming` state and is not available to handle traffic.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.AllocatePrivateVirtualInterface`
- CLI: `aws directconnect allocate-private-virtual-interface`
- boto3: `allocate_private_virtual_interface` (client `directconnect`)
- IAM actions: `directconnect:AllocatePrivateVirtualInterface`, `directconnect:TagResource`

Request (`AllocatePrivateVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the connection on which the private virtual interface is provisioned. |
| `ownerAccount` | string | yes |  | The ID of the Amazon Web Services account that owns the virtual private interface. |
| `newPrivateVirtualInterfaceAllocation` | [NewPrivateVirtualInterfaceAllocation](shapes-1.md#newprivatevirtualinterfaceallocation) | yes |  | Information about the private virtual interface. |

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

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `AllocatePublicVirtualInterface`

- Provisions a public virtual interface to be owned by the specified Amazon Web Services account.<br>The owner of a connection calls this function to provision a public virtual interface to be owned by the specified Amazon Web Services account.<br>Virtual interfaces created using this function must be confirmed by the owner using ConfirmPublicVirtualInterface. Until this step has been completed, the virtual interface is in the `confirming` state and is not available to handle traffic.<br>When creating an IPv6 public virtual interface, omit the Amazon address and customer address. IPv6 addresses are automatically assigned from the Amazon pool of IPv6 addresses; you cannot specify custom IPv6 addresses.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.AllocatePublicVirtualInterface`
- CLI: `aws directconnect allocate-public-virtual-interface`
- boto3: `allocate_public_virtual_interface` (client `directconnect`)
- IAM actions: `directconnect:AllocatePublicVirtualInterface`, `directconnect:TagResource`

Request (`AllocatePublicVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the connection on which the public virtual interface is provisioned. |
| `ownerAccount` | string | yes |  | The ID of the Amazon Web Services account that owns the public virtual interface. |
| `newPublicVirtualInterfaceAllocation` | [NewPublicVirtualInterfaceAllocation](shapes-1.md#newpublicvirtualinterfaceallocation) | yes |  | Information about the public virtual interface. |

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

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `AllocateTransitVirtualInterface`

- Provisions a transit virtual interface to be owned by the specified Amazon Web Services account. Use this type of interface to connect a transit gateway to your Direct Connect gateway.<br>The owner of a connection provisions a transit virtual interface to be owned by the specified Amazon Web Services account.<br>After you create a transit virtual interface, it must be confirmed by the owner using ConfirmTransitVirtualInterface. Until this step has been completed, the transit virtual interface is in the `requested` state and is not available to handle traffic.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.AllocateTransitVirtualInterface`
- CLI: `aws directconnect allocate-transit-virtual-interface`
- boto3: `allocate_transit_virtual_interface` (client `directconnect`)
- IAM actions: `directconnect:AllocateTransitVirtualInterface`, `directconnect:TagResource`

Request (`AllocateTransitVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the connection on which the transit virtual interface is provisioned. |
| `ownerAccount` | string | yes |  | The ID of the Amazon Web Services account that owns the transit virtual interface. |
| `newTransitVirtualInterfaceAllocation` | [NewTransitVirtualInterfaceAllocation](shapes-1.md#newtransitvirtualinterfaceallocation) | yes |  | Information about the transit virtual interface. |

Response (`AllocateTransitVirtualInterfaceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterface` | [VirtualInterface](shapes-1.md#virtualinterface) |  | Information about the transit virtual interface. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `AssociateConnectionWithLag`

- Associates an existing connection with a link aggregation group (LAG). The connection is interrupted and re-established as a member of the LAG (connectivity to Amazon Web Services is interrupted). The connection must be hosted on the same Direct Connect endpoint as the LAG, and its bandwidth must match the bandwidth for the LAG. You can re-associate a connection that's currently associated with a different LAG; however, if removing the connection would cause the original LAG to fall below its setting for minimum number of operational connections, the request fails.<br>Any virtual interfaces that are directly associated with the connection are automatically re-associated with the LAG. If the connection was originally associated with a different LAG, the virtual interfaces remain associated with the original LAG.<br>For interconnects, any hosted connections are automatically re-associated with the LAG. If the interconnect was originally associated with a different LAG, the hosted connections remain associated with the original LAG.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.AssociateConnectionWithLag`
- CLI: `aws directconnect associate-connection-with-lag`
- boto3: `associate_connection_with_lag` (client `directconnect`)
- IAM actions: `directconnect:AssociateConnectionWithLag`

Request (`AssociateConnectionWithLagRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the connection. |
| `lagId` | string | yes |  | The ID of the LAG with which to associate the connection. |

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

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `AssociateConnectionsToResiliencyGroup`

- Associates one or more connections with the specified resiliency group. This operation is atomic: either all of the specified connections are associated, or the operation fails and no changes are made.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.AssociateConnectionsToResiliencyGroup`
- CLI: `aws directconnect associate-connections-to-resiliency-group`
- boto3: `associate_connections_to_resiliency_group` (client `directconnect`)
- IAM actions: `directconnect:AssociateConnectionsToResiliencyGroup`

Request (`AssociateConnectionsToResiliencyGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionIdentifiers` | list<string> | yes | length 1..50 | The IDs or ARNs of the connections to associate with the resiliency group. |
| `resiliencyGroupId` | string | yes | length 22..22; pattern `^(dxrg\|DXRG)-[0-9a-zA-Z]{17}$` | The ID of the resiliency group. |
| `clientToken` | string | no | length 1..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`AssociateConnectionsToResiliencyGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resiliencyGroupAssociations` | list<[ResiliencyGroupAssociation](shapes-1.md#resiliencygroupassociation)> |  | The connection associations for the resiliency group. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `AssociateHostedConnection`

- Associates a hosted connection and its virtual interfaces with a link aggregation group (LAG) or interconnect. If the target interconnect or LAG has an existing hosted connection with a conflicting VLAN number or IP address, the operation fails. This action temporarily interrupts the hosted connection's connectivity to Amazon Web Services as it is being migrated.<br>Note:<br>Intended for use by Direct Connect Partners only.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.AssociateHostedConnection`
- CLI: `aws directconnect associate-hosted-connection`
- boto3: `associate_hosted_connection` (client `directconnect`)
- IAM actions: `directconnect:AssociateHostedConnection`

Request (`AssociateHostedConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the hosted connection. |
| `parentConnectionId` | string | yes |  | The ID of the interconnect or the LAG. |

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

### `AssociateMacSecKey`

- Associates a MAC Security (MACsec) Connection Key Name (CKN)/ Connectivity Association Key (CAK) pair with a Direct Connect connection.<br>You must supply either the `secretARN,` or the CKN/CAK (`ckn` and `cak`) pair in the request.<br>For information about MAC Security (MACsec) key considerations, see [MACsec pre-shared CKN/CAK key considerations](https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-mac-sec-getting-started.html#mac-sec-key-consideration) in the Direct Connect User Guide.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.AssociateMacSecKey`
- CLI: `aws directconnect associate-mac-sec-key`
- boto3: `associate_mac_sec_key` (client `directconnect`)
- IAM actions: `directconnect:AssociateMacSecKey`

Request (`AssociateMacSecKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the dedicated connection (dxcon-xxxx), interconnect (dxcon-xxxx), or LAG (dxlag-xxxx).<br>You can use DescribeConnections, DescribeInterconnects, or DescribeLags to retrieve connection ID. |
| `secretARN` | string | no |  | The Amazon Resource Name (ARN) of the MAC Security (MACsec) secret key to associate with the connection.<br>You can use DescribeConnections or DescribeLags to retrieve the MAC Security (MACsec) secret key.<br>If you use this request parameter, you do not use the `ckn` and `cak` request parameters. |
| `ckn` | string | no |  | The MAC Security (MACsec) CKN to associate with the connection.<br>You can create the CKN/CAK pair using an industry standard tool.<br>The valid values are 64 hexadecimal characters (0-9, A-E).<br>If you use this request parameter, you must use the `cak` request parameter and not use the `secretARN` request parameter. |
| `cak` | string | no |  | The MAC Security (MACsec) CAK to associate with the connection.<br>You can create the CKN/CAK pair using an industry standard tool.<br>The valid values are 64 hexadecimal characters (0-9, A-E).<br>If you use this request parameter, you must use the `ckn` request parameter and not use the `secretARN` request parameter. |

Response (`AssociateMacSecKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connectionId` | string |  | The ID of the dedicated connection (dxcon-xxxx), interconnect (dxcon-xxxx), or LAG (dxlag-xxxx). |
| `macSecKeys` | list<[MacSecKey](shapes-1.md#macseckey)> |  | The MAC Security (MACsec) security keys associated with the connection. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `AssociateVirtualInterface`

- Associates a virtual interface with a specified link aggregation group (LAG) or connection. Connectivity to Amazon Web Services is temporarily interrupted as the virtual interface is being migrated. If the target connection or LAG has an associated virtual interface with a conflicting VLAN number or a conflicting IP address, the operation fails.<br>Virtual interfaces associated with a hosted connection cannot be associated with a LAG; hosted connections must be migrated along with their virtual interfaces using AssociateHostedConnection.<br>To reassociate a virtual interface to a new connection or LAG, the requester must own either the virtual interface itself or the connection to which the virtual interface is currently associated. Additionally, the requester must own the connection or LAG for the association.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.AssociateVirtualInterface`
- CLI: `aws directconnect associate-virtual-interface`
- boto3: `associate_virtual_interface` (client `directconnect`)
- IAM actions: `directconnect:AssociateVirtualInterface`

Request (`AssociateVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceId` | string | yes |  | The ID of the virtual interface. |
| `connectionId` | string | yes |  | The ID of the LAG or connection. |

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

### `ConfirmConnection`

- Confirms the creation of the specified hosted connection on an interconnect.<br>Upon creation, the hosted connection is initially in the `Ordering` state, and remains in this state until the owner confirms creation of the hosted connection.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.ConfirmConnection`
- CLI: `aws directconnect confirm-connection`
- boto3: `confirm_connection` (client `directconnect`)
- IAM actions: `directconnect:ConfirmConnection`

Request (`ConfirmConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the hosted connection. |

Response (`ConfirmConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connectionState` | [ConnectionState](shapes-1.md#connectionstate) |  | The state of the connection. The following are the possible values:<br>- `ordering`: The initial state of a hosted connection provisioned on an interconnect. The connection stays in the ordering state until the owner of the hosted connection confirms or declines the connection order.<br>- `requested`: The initial state of a standard connection. The connection stays in the requested state until the Letter of Authorization (LOA) is sent to the customer.<br>- `pending`: The connection has been approved and is being initialized.<br>- `available`: The network link is up and the connection is ready for use.<br>- `down`: The network link is down.<br>- `deleting`: The connection is being deleted.<br>- `deleted`: The connection has been deleted.<br>- `rejected`: A hosted connection in the `ordering` state enters the `rejected` state if it is deleted by the customer.<br>- `unknown`: The state of the connection is not available. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `ConfirmCustomerAgreement`

- The confirmation of the terms of agreement when creating the connection/link aggregation group (LAG).
- HTTP: `POST /` with `X-Amz-Target: OvertureService.ConfirmCustomerAgreement`
- CLI: `aws directconnect confirm-customer-agreement`
- boto3: `confirm_customer_agreement` (client `directconnect`)
- IAM actions: `directconnect:ConfirmCustomerAgreement`

Request (`ConfirmCustomerAgreementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agreementName` | string | no | length 0..100 | The name of the customer agreement. |

Response (`ConfirmCustomerAgreementResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | string | length 0..30 | The status of the customer agreement when the connection was created. This will be either `signed` or `unsigned`. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `ConfirmPrivateVirtualInterface`

- Accepts ownership of a private virtual interface created by another Amazon Web Services account.<br>After the virtual interface owner makes this call, the virtual interface is created and attached to the specified virtual private gateway or Direct Connect gateway, and is made available to handle traffic.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.ConfirmPrivateVirtualInterface`
- CLI: `aws directconnect confirm-private-virtual-interface`
- boto3: `confirm_private_virtual_interface` (client `directconnect`)
- IAM actions: `directconnect:ConfirmPrivateVirtualInterface`

Request (`ConfirmPrivateVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceId` | string | yes |  | The ID of the virtual interface. |
| `virtualGatewayId` | string | no |  | The ID of the virtual private gateway. |
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |

Response (`ConfirmPrivateVirtualInterfaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterfaceState` | [VirtualInterfaceState](shapes-1.md#virtualinterfacestate) |  | The state of the virtual interface. The following are the possible values:<br>- `confirming`: The creation of the virtual interface is pending confirmation from the virtual interface owner. If the owner of the virtual interface is different from the owner of the connection on which it is provisioned, then the virtual interface will remain in this state until it is confirmed by the virtual interface owner.<br>- `verifying`: This state only applies to public virtual interfaces. Each public virtual interface needs validation before the virtual interface can be created.<br>- `pending`: A virtual interface is in this state from the time that it is created until the virtual interface is ready to forward traffic.<br>- `available`: A virtual interface that is able to forward traffic.<br>- `down`: A virtual interface that is BGP down.<br>- `testing`: A virtual interface is in this state immediately after calling StartBgpFailoverTest and remains in this state during the duration of the test.<br>- `deleting`: A virtual interface is in this state immediately after calling DeleteVirtualInterface until it can no longer forward traffic.<br>- `deleted`: A virtual interface that cannot forward traffic.<br>- `rejected`: The virtual interface owner has declined creation of the virtual interface. If a virtual interface in the `Confirming` state is deleted by the virtual interface owner, the virtual interface enters the `Rejected` state.<br>- `unknown`: The state of the virtual interface is not available. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `ConfirmPublicVirtualInterface`

- Accepts ownership of a public virtual interface created by another Amazon Web Services account.<br>After the virtual interface owner makes this call, the specified virtual interface is created and made available to handle traffic.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.ConfirmPublicVirtualInterface`
- CLI: `aws directconnect confirm-public-virtual-interface`
- boto3: `confirm_public_virtual_interface` (client `directconnect`)
- IAM actions: `directconnect:ConfirmPublicVirtualInterface`

Request (`ConfirmPublicVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceId` | string | yes |  | The ID of the virtual interface. |

Response (`ConfirmPublicVirtualInterfaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterfaceState` | [VirtualInterfaceState](shapes-1.md#virtualinterfacestate) |  | The state of the virtual interface. The following are the possible values:<br>- `confirming`: The creation of the virtual interface is pending confirmation from the virtual interface owner. If the owner of the virtual interface is different from the owner of the connection on which it is provisioned, then the virtual interface will remain in this state until it is confirmed by the virtual interface owner.<br>- `verifying`: This state only applies to public virtual interfaces. Each public virtual interface needs validation before the virtual interface can be created.<br>- `pending`: A virtual interface is in this state from the time that it is created until the virtual interface is ready to forward traffic.<br>- `available`: A virtual interface that is able to forward traffic.<br>- `down`: A virtual interface that is BGP down.<br>- `testing`: A virtual interface is in this state immediately after calling StartBgpFailoverTest and remains in this state during the duration of the test.<br>- `deleting`: A virtual interface is in this state immediately after calling DeleteVirtualInterface until it can no longer forward traffic.<br>- `deleted`: A virtual interface that cannot forward traffic.<br>- `rejected`: The virtual interface owner has declined creation of the virtual interface. If a virtual interface in the `Confirming` state is deleted by the virtual interface owner, the virtual interface enters the `Rejected` state.<br>- `unknown`: The state of the virtual interface is not available. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `ConfirmTransitVirtualInterface`

- Accepts ownership of a transit virtual interface created by another Amazon Web Services account.<br>After the owner of the transit virtual interface makes this call, the specified transit virtual interface is created and made available to handle traffic.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.ConfirmTransitVirtualInterface`
- CLI: `aws directconnect confirm-transit-virtual-interface`
- boto3: `confirm_transit_virtual_interface` (client `directconnect`)
- IAM actions: `directconnect:ConfirmTransitVirtualInterface`

Request (`ConfirmTransitVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceId` | string | yes |  | The ID of the virtual interface. |
| `directConnectGatewayId` | string | yes |  | The ID of the Direct Connect gateway. |

Response (`ConfirmTransitVirtualInterfaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterfaceState` | [VirtualInterfaceState](shapes-1.md#virtualinterfacestate) |  | The state of the virtual interface. The following are the possible values:<br>- `confirming`: The creation of the virtual interface is pending confirmation from the virtual interface owner. If the owner of the virtual interface is different from the owner of the connection on which it is provisioned, then the virtual interface will remain in this state until it is confirmed by the virtual interface owner.<br>- `verifying`: This state only applies to public virtual interfaces. Each public virtual interface needs validation before the virtual interface can be created.<br>- `pending`: A virtual interface is in this state from the time that it is created until the virtual interface is ready to forward traffic.<br>- `available`: A virtual interface that is able to forward traffic.<br>- `down`: A virtual interface that is BGP down.<br>- `testing`: A virtual interface is in this state immediately after calling StartBgpFailoverTest and remains in this state during the duration of the test.<br>- `deleting`: A virtual interface is in this state immediately after calling DeleteVirtualInterface until it can no longer forward traffic.<br>- `deleted`: A virtual interface that cannot forward traffic.<br>- `rejected`: The virtual interface owner has declined creation of the virtual interface. If a virtual interface in the `Confirming` state is deleted by the virtual interface owner, the virtual interface enters the `Rejected` state.<br>- `unknown`: The state of the virtual interface is not available. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `CreateBGPPeer`

- Creates a BGP peer on the specified virtual interface.<br>You must create a BGP peer for the corresponding address family (IPv4/IPv6) in order to access Amazon Web Services resources that also use that address family.<br>If logical redundancy is not supported by the connection, interconnect, or LAG, the BGP peer cannot be in the same address family as an existing BGP peer on the virtual interface.<br>When creating a IPv6 BGP peer, omit the Amazon address and customer address. IPv6 addresses are automatically assigned from the Amazon pool of IPv6 addresses; you cannot specify custom IPv6 addresses.<br>Important:<br>If you let Amazon Web Services auto-assign IPv4 addresses, a /30 CIDR will be allocated from 169.254.0.0/16. Amazon Web Services does not recommend this option if you intend to use the customer router peer IP address as the source and destination for traffic. Instead you should use RFC 1918 or other addressing, and specify the address yourself. For more information about RFC 1918 see [Address Allocation for Private Internets](https://datatracker.ietf.org/doc/html/rfc1918).<br>For a public virtual interface, the Autonomous System Number (ASN) must be private or already on the allow list for the virtual interface.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.CreateBGPPeer`
- CLI: `aws directconnect create-bgp-peer`
- boto3: `create_bgp_peer` (client `directconnect`)
- IAM actions: `directconnect:CreateBGPPeer`

Request (`CreateBGPPeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceId` | string | no |  | The ID of the virtual interface. |
| `newBGPPeer` | [NewBGPPeer](shapes-1.md#newbgppeer) | no |  | Information about the BGP peer. |

Response (`CreateBGPPeerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterface` | [VirtualInterface](shapes-1.md#virtualinterface) |  | The virtual interface. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `CreateConnection`

- Creates a connection between a customer network and a specific Direct Connect location.<br>A connection links your internal network to an Direct Connect location over a standard Ethernet fiber-optic cable. One end of the cable is connected to your router, the other to an Direct Connect router.<br>To find the locations for your Region, use DescribeLocations.<br>You can automatically add the new connection to a link aggregation group (LAG) by specifying a LAG ID in the request. This ensures that the new connection is allocated on the same Direct Connect endpoint that hosts the specified LAG. If there are no available ports on the endpoint, the request fails and no connection is created.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.CreateConnection`
- CLI: `aws directconnect create-connection`
- boto3: `create_connection` (client `directconnect`)
- IAM actions: `directconnect:CreateConnection`, `directconnect:TagResource`

Request (`CreateConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `location` | string | yes |  | The location of the connection. |
| `bandwidth` | string | yes |  | The bandwidth of the connection. |
| `connectionName` | string | yes |  | The name of the connection. |
| `lagId` | string | no |  | The ID of the LAG. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags to associate with the lag. |
| `providerName` | string | no |  | The name of the service provider associated with the requested connection. |
| `requestMACSec` | boolean | no |  | Indicates whether you want the connection to support MAC Security (MACsec).<br>MAC Security (MACsec) is unavailable on hosted connections. For information about MAC Security (MACsec) prerequisites, see [MAC Security in Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACSec.html) in the Direct Connect User Guide. |
| `billingMode` | [RequestBillingMode](shapes-1.md#requestbillingmode) | no |  | The billing mode for the connection. |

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

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateDirectConnectGateway`

- Creates a Direct Connect gateway, which is an intermediate object that enables you to connect a set of virtual interfaces and virtual private gateways. A Direct Connect gateway is global and visible in any Amazon Web Services Region after it is created. The virtual interfaces and virtual private gateways that are connected through a Direct Connect gateway can be in different Amazon Web Services Regions. This enables you to connect to a VPC in any Region, regardless of the Region in which the virtual interfaces are located, and pass traffic between them.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.CreateDirectConnectGateway`
- CLI: `aws directconnect create-direct-connect-gateway`
- boto3: `create_direct_connect_gateway` (client `directconnect`)
- IAM actions: `directconnect:CreateDirectConnectGateway`, `directconnect:TagResource`

Request (`CreateDirectConnectGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGatewayName` | string | yes |  | The name of the Direct Connect gateway. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The key-value pair tags associated with the request. |
| `amazonSideAsn` | long | no |  | The autonomous system number (ASN) for Border Gateway Protocol (BGP) to be configured on the Amazon side of the connection. The ASN must be in the private range of 64,512 to 65,534 or 4,200,000,000 to 4,294,967,294. The default is 64512. |

Response (`CreateDirectConnectGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGateway` | [DirectConnectGateway](shapes-1.md#directconnectgateway) |  | The Direct Connect gateway. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `CreateDirectConnectGatewayAssociation`

- Creates an association between a Direct Connect gateway and a virtual private gateway. The virtual private gateway must be attached to a VPC and must not be associated with another Direct Connect gateway.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.CreateDirectConnectGatewayAssociation`
- CLI: `aws directconnect create-direct-connect-gateway-association`
- boto3: `create_direct_connect_gateway_association` (client `directconnect`)
- IAM actions: `directconnect:CreateDirectConnectGatewayAssociation`

Request (`CreateDirectConnectGatewayAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGatewayId` | string | yes |  | The ID of the Direct Connect gateway. |
| `gatewayId` | string | no |  | The ID of the virtual private gateway or transit gateway. |
| `addAllowedPrefixesToDirectConnectGateway` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> | no |  | The Amazon VPC prefixes to advertise to the Direct Connect gateway<br>This parameter is required when you create an association to a transit gateway.<br>For information about how to set the prefixes, see [Allowed Prefixes](https://docs.aws.amazon.com/directconnect/latest/UserGuide/multi-account-associate-vgw.html#allowed-prefixes) in the Direct Connect User Guide. |
| `virtualGatewayId` | string | no |  | The ID of the virtual private gateway. |

Response (`CreateDirectConnectGatewayAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGatewayAssociation` | [DirectConnectGatewayAssociation](shapes-1.md#directconnectgatewayassociation) |  | The association to be created. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `CreateDirectConnectGatewayAssociationProposal`

- Creates a proposal to associate the specified virtual private gateway or transit gateway with the specified Direct Connect gateway.<br>You can associate a Direct Connect gateway and virtual private gateway or transit gateway that is owned by any Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.CreateDirectConnectGatewayAssociationProposal`
- CLI: `aws directconnect create-direct-connect-gateway-association-proposal`
- boto3: `create_direct_connect_gateway_association_proposal` (client `directconnect`)
- IAM actions: `directconnect:CreateDirectConnectGatewayAssociationProposal`

Request (`CreateDirectConnectGatewayAssociationProposalRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGatewayId` | string | yes |  | The ID of the Direct Connect gateway. |
| `directConnectGatewayOwnerAccount` | string | yes |  | The ID of the Amazon Web Services account that owns the Direct Connect gateway. |
| `gatewayId` | string | yes |  | The ID of the virtual private gateway or transit gateway. |
| `addAllowedPrefixesToDirectConnectGateway` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> | no |  | The Amazon VPC prefixes to advertise to the Direct Connect gateway. |
| `removeAllowedPrefixesToDirectConnectGateway` | list<[RouteFilterPrefix](shapes-1.md#routefilterprefix)> | no |  | The Amazon VPC prefixes to no longer advertise to the Direct Connect gateway. |

Response (`CreateDirectConnectGatewayAssociationProposalResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGatewayAssociationProposal` | [DirectConnectGatewayAssociationProposal](shapes-1.md#directconnectgatewayassociationproposal) |  | Information about the Direct Connect gateway proposal. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `CreateInterconnect`

- Creates an interconnect between an Direct Connect Partner's network and a specific Direct Connect location.<br>An interconnect is a connection that is capable of hosting other connections. The Direct Connect Partner can use an interconnect to provide Direct Connect hosted connections to customers through their own network services. Like a standard connection, an interconnect links the partner's network to an Direct Connect location over a standard Ethernet fiber-optic cable. One end is connected to the partner's router, the other to an Direct Connect router.<br>You can automatically add the new interconnect to a link aggregation group (LAG) by specifying a LAG ID in the request. This ensures that the new interconnect is allocated on the same Direct Connect endpoint that hosts the specified LAG. If there are no available ports on the endpoint, the request fails and no interconnect is created.<br>For each end customer, the Direct Connect Partner provisions a connection on their interconnect by calling AllocateHostedConnection. The end customer can then connect to Amazon Web Services resources by creating a virtual interface on their connection, using the VLAN assigned to them by the Direct Connect Partner.<br>Note:<br>Intended for use by Direct Connect Partners only.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.CreateInterconnect`
- CLI: `aws directconnect create-interconnect`
- boto3: `create_interconnect` (client `directconnect`)
- IAM actions: `directconnect:CreateInterconnect`, `directconnect:TagResource`

Request (`CreateInterconnectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `interconnectName` | string | yes |  | The name of the interconnect. |
| `bandwidth` | string | yes |  | The port bandwidth, in Gbps. The possible values are 1, 10, and 100. |
| `location` | string | yes |  | The location of the interconnect. |
| `lagId` | string | no |  | The ID of the LAG. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags to associate with the interconnect. |
| `providerName` | string | no |  | The name of the service provider associated with the interconnect. |
| `requestMACSec` | boolean | no |  | Indicates whether you want the interconnect to support MAC Security (MACsec). |

Response (`Interconnect`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `interconnectId` | string |  | The ID of the interconnect. |
| `interconnectName` | string |  | The name of the interconnect. |
| `interconnectState` | [InterconnectState](shapes-1.md#interconnectstate) |  | The state of the interconnect. The following are the possible values:<br>- `requested`: The initial state of an interconnect. The interconnect stays in the requested state until the Letter of Authorization (LOA) is sent to the customer.<br>- `pending`: The interconnect is approved, and is being initialized.<br>- `available`: The network link is up, and the interconnect is ready for use.<br>- `down`: The network link is down.<br>- `deleting`: The interconnect is being deleted.<br>- `deleted`: The interconnect is deleted.<br>- `unknown`: The state of the interconnect is not available. |
| `region` | string |  | The Amazon Web Services Region where the connection is located. |
| `location` | string |  | The location of the connection. |
| `bandwidth` | string |  | The bandwidth of the connection. |
| `loaIssueTime` | timestamp |  | The time of the most recent call to DescribeLoa for this connection. |
| `lagId` | string |  | The ID of the LAG. |
| `awsDevice` | string |  | The Direct Connect endpoint on which the physical connection terminates. |
| `jumboFrameCapable` | boolean |  | Indicates whether jumbo frames are supported. |
| `awsDeviceV2` | string |  | The Direct Connect endpoint that terminates the physical connection. |
| `awsLogicalDeviceId` | string |  | The Direct Connect endpoint that terminates the logical connection. This device might be different than the device that terminates the physical connection. |
| `hasLogicalRedundancy` | [HasLogicalRedundancy](shapes-1.md#haslogicalredundancy) |  | Indicates whether the interconnect supports a secondary BGP in the same address family (IPv4/IPv6). |
| `tags` | list<[Tag](shapes-1.md#tag)> | length 1.. | The tags associated with the interconnect. |
| `providerName` | string |  | The name of the service provider associated with the interconnect. |
| `macSecCapable` | boolean |  | Indicates whether the interconnect supports MAC Security (MACsec). |
| `portEncryptionStatus` | string |  | The MAC Security (MACsec) port link status.<br>The valid values are `Encryption Up`, which means that there is an active Connection Key Name, or `Encryption Down`. |
| `encryptionMode` | string |  | The MAC Security (MACsec) encryption mode.<br>The valid values are `no_encrypt`, `should_encrypt`, and `must_encrypt`. |
| `macSecKeys` | list<[MacSecKey](shapes-1.md#macseckey)> |  | The MAC Security (MACsec) security keys. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateLag`

- Creates a link aggregation group (LAG) with the specified number of bundled physical dedicated connections between the customer network and a specific Direct Connect location. A LAG is a logical interface that uses the Link Aggregation Control Protocol (LACP) to aggregate multiple interfaces, enabling you to treat them as a single interface.<br>All connections in a LAG must use the same bandwidth (either 1Gbps, 10Gbps, 100Gbps, or 400Gbps) and must terminate at the same Direct Connect endpoint.<br>You can have up to 10 dedicated connections per location. Regardless of this limit, if you request more connections for the LAG than Direct Connect can allocate on a single endpoint, no LAG is created..<br>You can specify an existing physical dedicated connection or interconnect to include in the LAG (which counts towards the total number of connections). Doing so interrupts the current physical dedicated connection, and re-establishes them as a member of the LAG. The LAG will be created on the same Direct Connect endpoint to which the dedicated connection terminates. Any virtual interfaces associated with the dedicated connection are automatically disassociated and re-associated with the LAG. The connection ID does not change.<br>If the Amazon Web Services account used to create a LAG is a registered Direct Connect Partner, the LAG is automatically enabled to host sub-connections. For a LAG owned by a partner, any associated virtual interfaces cannot be directly configured.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.CreateLag`
- CLI: `aws directconnect create-lag`
- boto3: `create_lag` (client `directconnect`)
- IAM actions: `directconnect:CreateLag`, `directconnect:TagResource`

Request (`CreateLagRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numberOfConnections` | integer | yes | model default `0` | The number of physical dedicated connections initially provisioned and bundled by the LAG. You can have a maximum of four connections when the port speed is 1Gbps or 10Gbps, or two when the port speed is 100Gbps or 400Gbps. |
| `location` | string | yes |  | The location for the LAG. |
| `connectionsBandwidth` | string | yes |  | The bandwidth of the individual physical dedicated connections bundled by the LAG. The possible values are 1Gbps,10Gbps, 100Gbps, and 400Gbps. |
| `lagName` | string | yes |  | The name of the LAG. |
| `connectionId` | string | no |  | The ID of an existing dedicated connection to migrate to the LAG. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags to associate with the LAG. |
| `childConnectionTags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags to associate with the automtically created LAGs. |
| `providerName` | string | no |  | The name of the service provider associated with the LAG. |
| `requestMACSec` | boolean | no |  | Indicates whether the connection will support MAC Security (MACsec).<br>Note:<br>All connections in the LAG must be capable of supporting MAC Security (MACsec). For information about MAC Security (MACsec) prerequisties, see [MACsec prerequisties](https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-mac-sec-getting-started.html#mac-sec-prerequisites) in the Direct Connect User Guide. |
| `billingMode` | [RequestBillingMode](shapes-1.md#requestbillingmode) | no |  | The billing mode for the LAG. |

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

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreatePrivateVirtualInterface`

- Creates a private virtual interface. A virtual interface is the VLAN that transports Direct Connect traffic. A private virtual interface can be connected to either a Direct Connect gateway or a Virtual Private Gateway (VGW). Connecting the private virtual interface to a Direct Connect gateway enables the possibility for connecting to multiple VPCs, including VPCs in different Amazon Web Services Regions. Connecting the private virtual interface to a VGW only provides access to a single VPC within the same Region.<br>Setting the MTU of a virtual interface to 8500 (jumbo frames) can cause an update to the underlying physical connection if it wasn't updated to support jumbo frames. Updating the connection disrupts network connectivity for all virtual interfaces associated with the connection for up to 30 seconds. To check whether your connection supports jumbo frames, call DescribeConnections. To check whether your virtual interface supports jumbo frames, call DescribeVirtualInterfaces.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.CreatePrivateVirtualInterface`
- CLI: `aws directconnect create-private-virtual-interface`
- boto3: `create_private_virtual_interface` (client `directconnect`)
- IAM actions: `directconnect:CreatePrivateVirtualInterface`, `directconnect:TagResource`

Request (`CreatePrivateVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the connection. |
| `newPrivateVirtualInterface` | [NewPrivateVirtualInterface](shapes-1.md#newprivatevirtualinterface) | yes |  | Information about the private virtual interface. |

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

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreatePublicVirtualInterface`

- Creates a public virtual interface. A virtual interface is the VLAN that transports Direct Connect traffic. A public virtual interface supports sending traffic to public services of Amazon Web Services such as Amazon S3.<br>When creating an IPv6 public virtual interface (`addressFamily` is `ipv6`), leave the `customer` and `amazon` address fields blank to use auto-assigned IPv6 space. Custom IPv6 addresses are not supported.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.CreatePublicVirtualInterface`
- CLI: `aws directconnect create-public-virtual-interface`
- boto3: `create_public_virtual_interface` (client `directconnect`)
- IAM actions: `directconnect:CreatePublicVirtualInterface`, `directconnect:TagResource`

Request (`CreatePublicVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the connection. |
| `newPublicVirtualInterface` | [NewPublicVirtualInterface](shapes-1.md#newpublicvirtualinterface) | yes |  | Information about the public virtual interface. |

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

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateResiliencyGroup`

- Creates a resiliency group. A resiliency group lets you group Direct Connect connections together and manage them as a single unit to meet a target resiliency model.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.CreateResiliencyGroup`
- CLI: `aws directconnect create-resiliency-group`
- boto3: `create_resiliency_group` (client `directconnect`)
- IAM actions: `directconnect:CreateResiliencyGroup`, `directconnect:TagResource`

Request (`CreateResiliencyGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resiliencyGroupName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_\-]+$` | The name of the resiliency group. |
| `intendedResiliencyModel` | [ResiliencyModel](shapes-1.md#resiliencymodel) | yes |  | The resiliency model that the resiliency group is intended to meet. The valid values are `maximum-resiliency`, `high-resiliency`, and `basic-resiliency`. |
| `clientToken` | string | no | length 1..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags to associate with the resiliency group. |

Response (`CreateResiliencyGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resiliencyGroup` | [ResiliencyGroup](shapes-1.md#resiliencygroup) |  | Information about the resiliency group. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateTransitVirtualInterface`

- Creates a transit virtual interface. A transit virtual interface should be used to access one or more transit gateways associated with Direct Connect gateways. A transit virtual interface enables the connection of multiple VPCs attached to a transit gateway to a Direct Connect gateway.<br>Important:<br>If you associate your transit gateway with one or more Direct Connect gateways, the Autonomous System Number (ASN) used by the transit gateway and the Direct Connect gateway must be different. For example, if you use the default ASN 64512 for both your the transit gateway and Direct Connect gateway, the association request fails.<br>A jumbo MTU value must be either 1500 or 8500. No other values will be accepted. Setting the MTU of a virtual interface to 8500 (jumbo frames) can cause an update to the underlying physical connection if it wasn't updated to support jumbo frames. Updating the connection disrupts network connectivity for all virtual interfaces associated with the connection for up to 30 seconds. To check whether your connection supports jumbo frames, call DescribeConnections. To check whether your virtual interface supports jumbo frames, call DescribeVirtualInterfaces.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.CreateTransitVirtualInterface`
- CLI: `aws directconnect create-transit-virtual-interface`
- boto3: `create_transit_virtual_interface` (client `directconnect`)
- IAM actions: `directconnect:CreateTransitVirtualInterface`, `directconnect:TagResource`

Request (`CreateTransitVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the connection. |
| `newTransitVirtualInterface` | [NewTransitVirtualInterface](shapes-1.md#newtransitvirtualinterface) | yes |  | Information about the transit virtual interface. |

Response (`CreateTransitVirtualInterfaceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterface` | [VirtualInterface](shapes-1.md#virtualinterface) |  | Information about a virtual interface. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `DeleteBGPPeer`

- Deletes the specified BGP peer on the specified virtual interface with the specified customer address and ASN.<br>You cannot delete the last BGP peer from a virtual interface.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DeleteBGPPeer`
- CLI: `aws directconnect delete-bgp-peer`
- boto3: `delete_bgp_peer` (client `directconnect`)
- IAM actions: `directconnect:DeleteBGPPeer`

Request (`DeleteBGPPeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceId` | string | no |  | The ID of the virtual interface. |
| `asn` | integer | no | model default `0` | The autonomous system number (ASN). The valid range is from 1 to 2147483646 for Border Gateway Protocol (BGP) configuration. If you provide a number greater than the maximum, an error is returned. Use `asnLong` instead.<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`.<br>- If you enter a 4-byte ASN for the `asn` parameter, the API returns an error.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields. |
| `asnLong` | long | no |  | The long ASN for the BGP peer to be deleted from a Direct Connect virtual interface. The valid range is from 1 to 4294967294 for BGP configuration.<br>Note the following limitations when using `asnLong`:<br>- You can use `asnLong` or `asn`, but not both. We recommend using `asnLong` as it supports a greater pool of numbers.<br>- `asnLong` accepts any valid ASN value, regardless if it's 2-byte or 4-byte.<br>- When using a 4-byte `asnLong`, the API response returns `0` for the legacy `asn` attribute since 4-byte ASN values exceed the maximum supported value of 2,147,483,647.<br>- If you are using a 2-byte ASN, the API response will include the 2-byte value for both the `asn` and `asnLong` fields.<br>- If you provide a value in the same API call for both `asn` and `asnLong`, the API will only accept the value for `asnLong`. |
| `customerAddress` | string | no |  | The IP address assigned to the customer interface. |
| `bgpPeerId` | string | no |  | The ID of the BGP peer. |

Response (`DeleteBGPPeerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterface` | [VirtualInterface](shapes-1.md#virtualinterface) |  | The virtual interface. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DeleteConnection`

- Deletes the specified connection.<br>Deleting a connection only stops the Direct Connect port hour and data transfer charges. If you are partnering with any third parties to connect with the Direct Connect location, you must cancel your service with them separately.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DeleteConnection`
- CLI: `aws directconnect delete-connection`
- boto3: `delete_connection` (client `directconnect`)
- IAM actions: `directconnect:DeleteConnection`

Request (`DeleteConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the connection. |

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

### `DeleteDirectConnectGateway`

- Deletes the specified Direct Connect gateway. You must first delete all virtual interfaces that are attached to the Direct Connect gateway and disassociate all virtual private gateways associated with the Direct Connect gateway.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DeleteDirectConnectGateway`
- CLI: `aws directconnect delete-direct-connect-gateway`
- boto3: `delete_direct_connect_gateway` (client `directconnect`)
- IAM actions: `directconnect:DeleteDirectConnectGateway`

Request (`DeleteDirectConnectGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGatewayId` | string | yes |  | The ID of the Direct Connect gateway. |

Response (`DeleteDirectConnectGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGateway` | [DirectConnectGateway](shapes-1.md#directconnectgateway) |  | The Direct Connect gateway. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DeleteDirectConnectGatewayAssociation`

- Deletes the association between the specified Direct Connect gateway and virtual private gateway.<br>We recommend that you specify the `associationID` to delete the association. Alternatively, if you own virtual gateway and a Direct Connect gateway association, you can specify the `virtualGatewayId` and `directConnectGatewayId` to delete an association.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DeleteDirectConnectGatewayAssociation`
- CLI: `aws directconnect delete-direct-connect-gateway-association`
- boto3: `delete_direct_connect_gateway_association` (client `directconnect`)
- IAM actions: `directconnect:DeleteDirectConnectGatewayAssociation`

Request (`DeleteDirectConnectGatewayAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `associationId` | string | no |  | The ID of the Direct Connect gateway association. |
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |
| `virtualGatewayId` | string | no |  | The ID of the virtual private gateway. |

Response (`DeleteDirectConnectGatewayAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGatewayAssociation` | [DirectConnectGatewayAssociation](shapes-1.md#directconnectgatewayassociation) |  | Information about the deleted association. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DeleteDirectConnectGatewayAssociationProposal`

- Deletes the association proposal request between the specified Direct Connect gateway and virtual private gateway or transit gateway.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DeleteDirectConnectGatewayAssociationProposal`
- CLI: `aws directconnect delete-direct-connect-gateway-association-proposal`
- boto3: `delete_direct_connect_gateway_association_proposal` (client `directconnect`)
- IAM actions: `directconnect:DeleteDirectConnectGatewayAssociationProposal`

Request (`DeleteDirectConnectGatewayAssociationProposalRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proposalId` | string | yes |  | The ID of the proposal. |

Response (`DeleteDirectConnectGatewayAssociationProposalResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGatewayAssociationProposal` | [DirectConnectGatewayAssociationProposal](shapes-1.md#directconnectgatewayassociationproposal) |  | The ID of the associated gateway. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DeleteInterconnect`

- Deletes the specified interconnect.<br>Note:<br>Intended for use by Direct Connect Partners only.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DeleteInterconnect`
- CLI: `aws directconnect delete-interconnect`
- boto3: `delete_interconnect` (client `directconnect`)
- IAM actions: `directconnect:DeleteInterconnect`

Request (`DeleteInterconnectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `interconnectId` | string | yes |  | The ID of the interconnect. |

Response (`DeleteInterconnectResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `interconnectState` | [InterconnectState](shapes-1.md#interconnectstate) |  | The state of the interconnect. The following are the possible values:<br>- `requested`: The initial state of an interconnect. The interconnect stays in the requested state until the Letter of Authorization (LOA) is sent to the customer.<br>- `pending`: The interconnect is approved, and is being initialized.<br>- `available`: The network link is up, and the interconnect is ready for use.<br>- `down`: The network link is down.<br>- `deleting`: The interconnect is being deleted.<br>- `deleted`: The interconnect is deleted.<br>- `unknown`: The state of the interconnect is not available. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DeleteLag`

- Deletes the specified link aggregation group (LAG). You cannot delete a LAG if it has active virtual interfaces or hosted connections.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DeleteLag`
- CLI: `aws directconnect delete-lag`
- boto3: `delete_lag` (client `directconnect`)
- IAM actions: `directconnect:DeleteLag`

Request (`DeleteLagRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lagId` | string | yes |  | The ID of the LAG. |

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

### `DeleteResiliencyGroup`

- Deletes the specified resiliency group. Deletion is asynchronous: the resiliency group transitions through the `deleting` state before it reaches the `deleted` state. The response returns the resiliency group so you can observe its current state without a subsequent GetResiliencyGroup call.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DeleteResiliencyGroup`
- CLI: `aws directconnect delete-resiliency-group`
- boto3: `delete_resiliency_group` (client `directconnect`)
- IAM actions: `directconnect:DeleteResiliencyGroup`

Request (`DeleteResiliencyGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resiliencyGroupId` | string | yes | length 22..22; pattern `^(dxrg\|DXRG)-[0-9a-zA-Z]{17}$` | The ID of the resiliency group. |

Response (`DeleteResiliencyGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resiliencyGroup` | [ResiliencyGroup](shapes-1.md#resiliencygroup) |  | Information about the resiliency group. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DeleteVirtualInterface`

- Deletes a virtual interface.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DeleteVirtualInterface`
- CLI: `aws directconnect delete-virtual-interface`
- boto3: `delete_virtual_interface` (client `directconnect`)
- IAM actions: `directconnect:DeleteVirtualInterface`

Request (`DeleteVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualInterfaceId` | string | yes |  | The ID of the virtual interface. |

Response (`DeleteVirtualInterfaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `virtualInterfaceState` | [VirtualInterfaceState](shapes-1.md#virtualinterfacestate) |  | The state of the virtual interface. The following are the possible values:<br>- `confirming`: The creation of the virtual interface is pending confirmation from the virtual interface owner. If the owner of the virtual interface is different from the owner of the connection on which it is provisioned, then the virtual interface will remain in this state until it is confirmed by the virtual interface owner.<br>- `verifying`: This state only applies to public virtual interfaces. Each public virtual interface needs validation before the virtual interface can be created.<br>- `pending`: A virtual interface is in this state from the time that it is created until the virtual interface is ready to forward traffic.<br>- `available`: A virtual interface that is able to forward traffic.<br>- `down`: A virtual interface that is BGP down.<br>- `testing`: A virtual interface is in this state immediately after calling StartBgpFailoverTest and remains in this state during the duration of the test.<br>- `deleting`: A virtual interface is in this state immediately after calling DeleteVirtualInterface until it can no longer forward traffic.<br>- `deleted`: A virtual interface that cannot forward traffic.<br>- `rejected`: The virtual interface owner has declined creation of the virtual interface. If a virtual interface in the `Confirming` state is deleted by the virtual interface owner, the virtual interface enters the `Rejected` state.<br>- `unknown`: The state of the virtual interface is not available. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeConnectionLoa`

- Deprecated
- Note:<br>Deprecated. Use DescribeLoa instead.<br>Gets the LOA-CFA for a connection.<br>The Letter of Authorization - Connecting Facility Assignment (LOA-CFA) is a document that your APN partner or service provider uses when establishing your cross connect to Amazon Web Services at the colocation facility. For more information, see [Requesting Cross Connects at Direct Connect Locations](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Colocation.html) in the Direct Connect User Guide.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeConnectionLoa`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_connection_loa` (client `directconnect`)
- IAM actions: `directconnect:DescribeConnectionLoa`

Request (`DescribeConnectionLoaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes |  | The ID of the connection. |
| `providerName` | string | no |  | The name of the APN partner or service provider who establishes connectivity on your behalf. If you specify this parameter, the LOA-CFA lists the provider name alongside your company name as the requester of the cross connect. |
| `loaContentType` | [LoaContentType](shapes-1.md#loacontenttype) | no |  | The standard media type for the LOA-CFA document. The only supported value is application/pdf. |

Response (`DescribeConnectionLoaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `loa` | [Loa](shapes-1.md#loa) |  | The Letter of Authorization - Connecting Facility Assignment (LOA-CFA). |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeConnections`

- Displays the specified connection or all connections in this Region.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeConnections`
- CLI: `aws directconnect describe-connections`
- boto3: `describe_connections` (client `directconnect`)
- IAM actions: `directconnect:DescribeConnections`

Request (`DescribeConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | no |  | The ID of the connection. |
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token for the next page of results. |

Response (`Connections`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connections` | list<[Connection](shapes-1.md#connection)> |  | The connections. |
| `nextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeConnectionsOnInterconnect`

- Deprecated
- Note:<br>Deprecated. Use DescribeHostedConnections instead.<br>Lists the connections that have been provisioned on the specified interconnect.<br>Note:<br>Intended for use by Direct Connect Partners only.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeConnectionsOnInterconnect`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_connections_on_interconnect` (client `directconnect`)
- IAM actions: `directconnect:DescribeConnectionsOnInterconnect`

Request (`DescribeConnectionsOnInterconnectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `interconnectId` | string | yes |  | The ID of the interconnect. |

Response (`Connections`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connections` | list<[Connection](shapes-1.md#connection)> |  | The connections. |
| `nextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeCustomerMetadata`

- Get and view a list of customer agreements, along with their signed status and whether the customer is an NNIPartner, NNIPartnerV2, or a nonPartner.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeCustomerMetadata`
- CLI: `aws directconnect describe-customer-metadata`
- boto3: `describe_customer_metadata` (client `directconnect`)
- IAM actions: `directconnect:DescribeCustomerMetadata`

Request: none

Response (`DescribeCustomerMetadataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `agreements` | list<[CustomerAgreement](shapes-1.md#customeragreement)> |  | The list of customer agreements. |
| `nniPartnerType` | [NniPartnerType](shapes-1.md#nnipartnertype) |  | The type of network-to-network interface (NNI) partner. The partner type will be one of the following:<br>- V1: This partner can only allocate 50Mbps, 100Mbps, 200Mbps, 300Mbps, 400Mbps, or 500Mbps subgigabit connections.<br>- V2: This partner can only allocate 1GB, 2GB, 5GB, or 10GB hosted connections.<br>- nonPartner: The customer is not a partner. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeDirectConnectGatewayAssociationProposals`

- Describes one or more association proposals for connection between a virtual private gateway or transit gateway and a Direct Connect gateway.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeDirectConnectGatewayAssociationProposals`
- CLI: `aws directconnect describe-direct-connect-gateway-association-proposals`
- boto3: `describe_direct_connect_gateway_association_proposals` (client `directconnect`)
- IAM actions: `directconnect:DescribeDirectConnectGatewayAssociationProposals`

Request (`DescribeDirectConnectGatewayAssociationProposalsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |
| `proposalId` | string | no |  | The ID of the proposal. |
| `associatedGatewayId` | string | no |  | The ID of the associated gateway. |
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeDirectConnectGatewayAssociationProposalsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGatewayAssociationProposals` | list<[DirectConnectGatewayAssociationProposal](shapes-1.md#directconnectgatewayassociationproposal)> |  | Describes the Direct Connect gateway association proposals. |
| `nextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeDirectConnectGatewayAssociations`

- Lists the associations between your Direct Connect gateways and virtual private gateways and transit gateways. You must specify one of the following:<br>- A Direct Connect gateway<br>The response contains all virtual private gateways and transit gateways associated with the Direct Connect gateway.<br>- A virtual private gateway<br>The response contains the Direct Connect gateway.<br>- A transit gateway<br>The response contains the Direct Connect gateway.<br>- A Direct Connect gateway and a virtual private gateway<br>The response contains the association between the Direct Connect gateway and virtual private gateway.<br>- A Direct Connect gateway and a transit gateway<br>The response contains the association between the Direct Connect gateway and transit gateway.<br>- A Direct Connect gateway and a virtual private gateway<br>The response contains the association between the Direct Connect gateway and virtual private gateway.<br>- A Direct Connect gateway association to a Cloud WAN core network<br>The response contains the Cloud WAN core network ID that the Direct Connect gateway is associated to.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeDirectConnectGatewayAssociations`
- CLI: `aws directconnect describe-direct-connect-gateway-associations`
- boto3: `describe_direct_connect_gateway_associations` (client `directconnect`)
- IAM actions: `directconnect:DescribeDirectConnectGatewayAssociations`

Request (`DescribeDirectConnectGatewayAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `associationId` | string | no |  | The ID of the Direct Connect gateway association. |
| `associatedGatewayId` | string | no |  | The ID of the associated gateway. |
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token provided in the previous call to retrieve the next page. |
| `virtualGatewayId` | string | no |  | The ID of the virtual private gateway or transit gateway. |

Response (`DescribeDirectConnectGatewayAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGatewayAssociations` | list<[DirectConnectGatewayAssociation](shapes-1.md#directconnectgatewayassociation)> |  | Information about the associations. |
| `nextToken` | string |  | The token to retrieve the next page. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeDirectConnectGatewayAttachments`

- Lists the attachments between your Direct Connect gateways and virtual interfaces. You must specify a Direct Connect gateway, a virtual interface, or both. If you specify a Direct Connect gateway, the response contains all virtual interfaces attached to the Direct Connect gateway. If you specify a virtual interface, the response contains all Direct Connect gateways attached to the virtual interface. If you specify both, the response contains the attachment between the Direct Connect gateway and the virtual interface.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeDirectConnectGatewayAttachments`
- CLI: `aws directconnect describe-direct-connect-gateway-attachments`
- boto3: `describe_direct_connect_gateway_attachments` (client `directconnect`)
- IAM actions: `directconnect:DescribeDirectConnectGatewayAttachments`

Request (`DescribeDirectConnectGatewayAttachmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |
| `virtualInterfaceId` | string | no |  | The ID of the virtual interface. |
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token provided in the previous call to retrieve the next page. |

Response (`DescribeDirectConnectGatewayAttachmentsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGatewayAttachments` | list<[DirectConnectGatewayAttachment](shapes-1.md#directconnectgatewayattachment)> |  | The attachments. |
| `nextToken` | string |  | The token to retrieve the next page. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

### `DescribeDirectConnectGateways`

- Lists all your Direct Connect gateways or only the specified Direct Connect gateway. Deleted Direct Connect gateways are not returned.
- HTTP: `POST /` with `X-Amz-Target: OvertureService.DescribeDirectConnectGateways`
- CLI: `aws directconnect describe-direct-connect-gateways`
- boto3: `describe_direct_connect_gateways` (client `directconnect`)
- IAM actions: `directconnect:DescribeDirectConnectGateways`

Request (`DescribeDirectConnectGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGatewayId` | string | no |  | The ID of the Direct Connect gateway. |
| `maxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>If `MaxResults` is given a value larger than 100, only 100 results are returned. |
| `nextToken` | string | no |  | The token provided in the previous call to retrieve the next page. |

Response (`DescribeDirectConnectGatewaysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `directConnectGateways` | list<[DirectConnectGateway](shapes-1.md#directconnectgateway)> |  | The Direct Connect gateways. |
| `nextToken` | string |  | The token to retrieve the next page. |

Errors: [`DirectConnectClientException`](shapes-1.md#directconnectclientexception), [`DirectConnectServerException`](shapes-1.md#directconnectserverexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/direct-connect/service/2012-10-25/direct-connect-2012-10-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `AllocateConnectionOnInterconnect` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Deprecated: the operation `DescribeConnectionLoa` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Deprecated: the operation `DescribeConnectionsOnInterconnect` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_directconnect.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/directconnect/2012-10-25/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/directconnect/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

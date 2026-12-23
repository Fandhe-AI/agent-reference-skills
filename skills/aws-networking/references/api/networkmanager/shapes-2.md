---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json
---

# AWS Network Manager data types (networkmanager) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `networkmanager`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json#L1524-L1537 (shape `ConnectAttachmentOptions`, lines 1524-1537 of the model file, verbatim):

```json
    "com.amazonaws.networkmanager#ConnectAttachmentOptions": {
      "type": "structure",
      "members": {
        "Protocol": {
          "target": "com.amazonaws.networkmanager#TunnelProtocol",
          "traits": {
            "smithy.api#documentation": "<p>The protocol used for the attachment connection.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Describes a core network Connect attachment options.</p>"
      }
    },
```

## Options / Props

### Attachment

- Kind: structure
- Describes a core network attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `CoreNetworkArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The ARN of a core network. |
| `AttachmentId` | string | no | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |
| `OwnerAccountId` | string | no | length 12..12; pattern `^[\s\S]*$` | The ID of the attachment account owner. |
| `AttachmentType` | [AttachmentType](shapes-1.md#attachmenttype) | no |  | The type of attachment. |
| `State` | [AttachmentState](shapes-1.md#attachmentstate) | no |  | The state of the attachment. |
| `EdgeLocation` | string | no | length 1..63; pattern `^[\s\S]*$` | The Region where the edge is located. This is returned for all attachment types except a Direct Connect gateway attachment, which instead returns `EdgeLocations`. |
| `EdgeLocations` | list<string> | no |  | The edge locations that the Direct Connect gateway is associated with. This is returned only for Direct Connect gateway attachments. All other attachment types retrun `EdgeLocation`. |
| `ResourceArn` | string | no | length 0..1500; pattern `^[\s\S]*$` | The attachment resource ARN. |
| `AttachmentPolicyRuleNumber` | integer | no |  | The policy rule number associated with the attachment. |
| `SegmentName` | string | no | length 0..256; pattern `^[\s\S]*$` | The name of the segment attachment. |
| `NetworkFunctionGroupName` | string | no | pattern `^[\s\S]*$` | The name of the network function group. |
| `NatGatewaySupport` | [NatGatewaySupportState](shapes-1.md#natgatewaysupportstate) | no |  | The state of NAT gateway support on the attachment. This is returned only to the core network owner for attachment types that support NAT. |
| `NatSystemRouteSupport` | boolean | no |  | Indicates whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules. This is returned only to the core network owner for attachment types that support NAT. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags associated with the attachment. |
| `ProposedSegmentChange` | [ProposedSegmentChange](shapes-2.md#proposedsegmentchange) | no |  | The attachment to move from one segment to another. |
| `ProposedNetworkFunctionGroupChange` | [ProposedNetworkFunctionGroupChange](shapes-2.md#proposednetworkfunctiongroupchange) | no |  | Describes a proposed change to a network function group associated with the attachment. |
| `CreatedAt` | timestamp | no |  | The timestamp when the attachment was created. |
| `UpdatedAt` | timestamp | no |  | The timestamp when the attachment was last updated. |
| `LastModificationErrors` | list<[AttachmentError](shapes-1.md#attachmenterror)> | no | length 0..20 | Describes the error associated with the attachment request. |

### ConnectAttachment

- Kind: structure
- Describes a core network Connect attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [Attachment](shapes-2.md#attachment) | no |  | The attachment details. |
| `TransportAttachmentId` | string | no | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the transport attachment. |
| `Options` | [ConnectAttachmentOptions](shapes-2.md#connectattachmentoptions) | no |  | Options for connecting an attachment. |

### ConnectAttachmentOptions

- Kind: structure
- Describes a core network Connect attachment options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | [TunnelProtocol](shapes-2.md#tunnelprotocol) | no |  | The protocol used for the attachment connection. |

### ConnectPeer

- Kind: structure
- Describes a core network Connect peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `ConnectAttachmentId` | string | no | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment to connect. |
| `ConnectPeerId` | string | no | length 0..50; pattern `^connect-peer-([0-9a-f]{8,17})$` | The ID of the Connect peer. |
| `EdgeLocation` | string | no | length 1..63; pattern `^[\s\S]*$` | The Connect peer Regions where edges are located. |
| `State` | [ConnectPeerState](shapes-1.md#connectpeerstate) | no |  | The state of the Connect peer. |
| `CreatedAt` | timestamp | no |  | The timestamp when the Connect peer was created. |
| `Configuration` | [ConnectPeerConfiguration](shapes-2.md#connectpeerconfiguration) | no |  | The configuration of the Connect peer. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The list of key-value tags associated with the Connect peer. |
| `SubnetArn` | string | no | length 0..500; pattern `^arn:[^:]{1,63}:ec2:[^:]{0,63}:[^:]{0,63}:subnet\/subnet-[0-9a-f]{8,17}$\|^$` | The subnet ARN for the Connect peer. This only applies only when the protocol is NO_ENCAP. |
| `LastModificationErrors` | list<[ConnectPeerError](shapes-1.md#connectpeererror)> | no | length 0..20 | Describes the error associated with the attachment request. |

### ConnectPeerConfiguration

- Kind: structure
- Describes a core network Connect peer configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkAddress` | string | no | length 1..50; pattern `^[\s\S]*$` | The IP address of a core network. |
| `PeerAddress` | string | no | length 1..50; pattern `^[\s\S]*$` | The IP address of the Connect peer. |
| `InsideCidrBlocks` | list<string> | no |  | The inside IP addresses used for a Connect peer configuration. |
| `Protocol` | [TunnelProtocol](shapes-2.md#tunnelprotocol) | no |  | The protocol used for a Connect peer configuration. |
| `BgpConfigurations` | list<[ConnectPeerBgpConfiguration](shapes-1.md#connectpeerbgpconfiguration)> | no |  | The Connect peer BGP configurations. |

### CoreNetworkChange

- Kind: structure
- Details describing a core network change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ChangeType](shapes-1.md#changetype) | no |  | The type of change. |
| `Action` | [ChangeAction](shapes-1.md#changeaction) | no |  | The action to take for a core network. |
| `Identifier` | string | no | length 0..256; pattern `^[\s\S]*$` | The resource identifier. |
| `PreviousValues` | [CoreNetworkChangeValues](shapes-2.md#corenetworkchangevalues) | no |  | The previous values for a core network. |
| `NewValues` | [CoreNetworkChangeValues](shapes-2.md#corenetworkchangevalues) | no |  | The new value for a core network |
| `IdentifierPath` | string | no | length 0..256; pattern `^[\s\S]*$` | Uniquely identifies the path for a change within the changeset. For example, the `IdentifierPath` for a core network segment change might be `"CORE_NETWORK_SEGMENT/us-east-1/devsegment"`. |

### CoreNetworkChangeValues

- Kind: structure
- Describes a core network change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SegmentName` | string | no | length 0..256; pattern `^[\s\S]*$` | The names of the segments in a core network. |
| `NetworkFunctionGroupName` | string | no | length 0..256; pattern `^[\s\S]*$` | The network function group name if the change event is associated with a network function group. |
| `EdgeLocations` | list<string> | no |  | The Regions where edges are located in a core network. |
| `Asn` | long | no |  | The ASN of a core network. |
| `Cidr` | string | no | length 0..256; pattern `^[\s\S]*$` | The IP addresses used for a core network. |
| `DestinationIdentifier` | string | no | length 0..256; pattern `^[\s\S]*$` | The ID of the destination. |
| `InsideCidrBlocks` | list<string> | no |  | The inside IP addresses used for core network change values. |
| `SharedSegments` | list<string> | no |  | The shared segments for a core network change value. |
| `ServiceInsertionActions` | list<[ServiceInsertionAction](shapes-2.md#serviceinsertionaction)> | no |  | Describes the service insertion action. |
| `VpnEcmpSupport` | boolean | no | model default `false` | Indicates whether Equal Cost Multipath (ECMP) is enabled for the core network. |
| `DnsSupport` | boolean | no | model default `false` | Indicates whether public DNS support is supported. The default is `true`. |
| `SecurityGroupReferencingSupport` | boolean | no | model default `false` | Indicates whether security group referencing is enabled for the core network. |
| `RoutingPolicyDirection` | [RoutingPolicyDirection](shapes-1.md#routingpolicydirection) | no |  | The routing policy direction (inbound/outbound) in the core network change values. |
| `RoutingPolicy` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The routing policy configuration in the core network change values. |
| `PeerEdgeLocations` | list<string> | no |  | The edge locations of peers in the core network change values. |
| `AttachmentId` | string | no | length 0..256; pattern `^[\s\S]*$` | The attachment identifier in the core network change values. |
| `RoutingPolicyAssociationDetails` | list<[RoutingPolicyAssociationDetail](shapes-1.md#routingpolicyassociationdetail)> | no |  | The names of the routing policies and other association details in the core network change values. |
| `MultipathResilience` | [MultipathResilienceChangeValues](shapes-1.md#multipathresiliencechangevalues) | no |  | The change in multipath resilience configuration in the core network change values. |

### Device

- Kind: structure
- Describes a device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |
| `DeviceArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the device. |
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `AWSLocation` | [AWSLocation](shapes-1.md#awslocation) | no |  | The Amazon Web Services location of the device. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | The description of the device. |
| `Type` | string | no | length 0..256; pattern `^[\s\S]*$` | The device type. |
| `Vendor` | string | no | length 0..256; pattern `^[\s\S]*$` | The device vendor. |
| `Model` | string | no | length 0..256; pattern `^[\s\S]*$` | The device model. |
| `SerialNumber` | string | no | length 0..256; pattern `^[\s\S]*$` | The device serial number. |
| `Location` | [Location](shapes-1.md#location) | no | sensitive | The site location. |
| `SiteId` | string | no | length 0..50; pattern `^[\s\S]*$` | The site ID. |
| `CreatedAt` | timestamp | no |  | The date and time that the site was created. |
| `State` | [DeviceState](shapes-1.md#devicestate) | no |  | The device state. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags for the device. |

### DirectConnectGatewayAttachment

- Kind: structure
- Describes a Direct Connect gateway attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [Attachment](shapes-2.md#attachment) | no |  |  |
| `DirectConnectGatewayArn` | string | no | length 0..500; pattern `^arn:[^:]{1,63}:directconnect::[^:]{0,63}:dx-gateway\/[0-9a-f]{8}-([0-9a-f]{4}-){3}[0-9a-f]{12}$` | The Direct Connect gateway attachment ARN. |

### DryRunChangeState

- Kind: enum

| Value | Description |
|---|---|
| `ADDED` |  |
| `REMOVED` |  |
| `UPDATED` |  |
| `NO_CHANGES` |  |

### DryRunState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `STALE` |  |
| `FAILED` |  |

### ErrorReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `SCOPE_OWNER_NOT_ORGANIZATION_MEMBER` |  |
| `SCOPE_OWNER_NOT_NETWORK_MANAGER_DELEGATED_ADMINISTRATOR` |  |
| `NETWORK_MANAGER_SERVICE_ACCESS_NOT_ENABLED` |  |
| `NETWORK_SECURITY_ANALYSIS_SERVICE_ACCESS_NOT_ENABLED` |  |
| `NETWORK_SECURITY_ANALYSIS_POLICY_TYPE_NOT_ENABLED` |  |
| `NETWORK_SECURITY_ANALYSIS_POLICY_MANAGEMENT_NOT_DELEGATED` |  |
| `NOT_IN_OWNER_ORGANIZATION` |  |
| `NETWORK_MANAGER_SERVICE_LINKED_ROLE_NOT_ASSUMABLE` |  |

### GlobalNetwork

- Kind: structure
- Describes a global network. This is a single private network acting as a high-level container for your network objects, including an Amazon Web Services-managed Core Network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `GlobalNetworkArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the global network. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | The description of the global network. |
| `CreatedAt` | timestamp | no |  | The date and time that the global network was created. |
| `State` | [GlobalNetworkState](shapes-1.md#globalnetworkstate) | no |  | The state of the global network. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags for the global network. |

### Link

- Kind: structure
- Describes a link.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LinkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |
| `LinkArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the link. |
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `SiteId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the site. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | The description of the link. |
| `Type` | string | no | length 0..256; pattern `^[\s\S]*$` | The type of the link. |
| `Bandwidth` | [Bandwidth](shapes-1.md#bandwidth) | no |  | The bandwidth for the link. |
| `Provider` | string | no | length 0..256; pattern `^[\s\S]*$` | The provider of the link. |
| `CreatedAt` | timestamp | no |  | The date and time that the link was created. |
| `State` | [LinkState](shapes-1.md#linkstate) | no |  | The state of the link. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags for the link. |

### NetworkResource

- Kind: structure
- Describes a network resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegisteredGatewayArn` | string | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the gateway. |
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `AwsRegion` | string | no | length 1..63; pattern `^[\s\S]*$` | The Amazon Web Services Region. |
| `AccountId` | string | no | length 12..12; pattern `^[\s\S]*$` | The Amazon Web Services account ID. |
| `ResourceType` | string | no | length 0..256; pattern `^[\s\S]*$` | The resource type.<br>The following are the supported resource types for Direct Connect:<br>- `dxcon`<br>- `dx-gateway`<br>- `dx-vif`<br>The following are the supported resource types for Network Manager:<br>- `attachment`<br>- `connect-peer`<br>- `connection`<br>- `core-network`<br>- `device`<br>- `link`<br>- `peering`<br>- `site`<br>The following are the supported resource types for Amazon VPC:<br>- `customer-gateway`<br>- `transit-gateway`<br>- `transit-gateway-attachment`<br>- `transit-gateway-connect-peer`<br>- `transit-gateway-route-table`<br>- `vpn-connection` |
| `ResourceId` | string | no | length 0..256; pattern `^[\s\S]*$` | The ID of the resource. |
| `ResourceArn` | string | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the resource. |
| `Definition` | string | no | length 0..256; pattern `^[\s\S]*$` | Information about the resource, in JSON format. Network Manager gets this information by describing the resource using its Describe API call. |
| `DefinitionTimestamp` | timestamp | no |  | The time that the resource definition was retrieved. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags. |
| `Metadata` | map<string, string> | no |  | The resource metadata. |

### NetworkScope

- Kind: structure
- Describes a network scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkScopeId` | string | yes | length 1..50; pattern `^[\s\S]*$` | The ID of the network scope. |
| `NetworkScopeArn` | string | yes | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the network scope. |
| `Name` | string | yes | length 1..128; pattern `^[\s\S]*$` | The name of the network scope. |
| `AccessMode` | [NetworkScopeAccessMode](shapes-2.md#networkscopeaccessmode) | yes |  | How the network scope admits principals. Each principal must be the ID of an AWS account that has the AWS Network Manager service-linked role. With `ACCOUNTS`, the account can be any AWS account. With `ORGANIZATIONS`, the account that owns the network scope must be the management account or a delegated administrator for AWS Network Manager in its organization, and each principal must be an active member account of that organization. A delegated administrator can't add the management account. You choose the access mode when you create the network scope, and you can't change it. |
| `NetworkScopeRegions` | list<string> | yes | length 1..50 | The AWS Regions that the network scope covers. |
| `State` | [NetworkScopeState](shapes-2.md#networkscopestate) | yes |  | The state of the network scope. The possible values are the following:<br>- `PENDING`: The network scope is being created.<br>- `AVAILABLE`: The network scope is ready to use.<br>- `UPDATING`: A change to the Regions of the network scope is being applied.<br>- `DELETING`: The network scope is being deleted.<br>- `DELETED`: The network scope is deleted. `GetNetworkScope` and `ListNetworkScopes` return it for 2 hours.<br>- `FAILED`: A prerequisite that you must complete blocked the creation or the deletion of the network scope. The network scope isn't in use, `StateReason` describes what to complete, and deleting the network scope is the only way to leave this state. A change that's blocked by a prerequisite that you must complete leaves the network scope `AVAILABLE` with a `StateReason`. If a change fails for another reason, the network scope stays `UPDATING` while the change is retried. |
| `StateReason` | [NetworkScopeStateReason](shapes-2.md#networkscopestatereason) | no |  | The reason for the current state of the network scope. A `FAILED` network scope always has a reason. An `AVAILABLE` network scope has a reason when there's a prerequisite that you must complete. For an `AVAILABLE` network scope, the reason clears after you resolve the cause and the network scope is next checked. A `FAILED` network scope keeps its reason until you delete it. |
| `CreatedAt` | timestamp | yes |  | The date and time that the network scope was created. |

### NetworkScopeAccessMode

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNTS` |  |
| `ORGANIZATIONS` |  |

### NetworkScopePrincipal

- Kind: structure
- Describes a principal associated with a network scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkScopeId` | string | yes | length 1..50; pattern `^[\s\S]*$` | The ID of the network scope. |
| `Principal` | string | yes | length 1..68; pattern `^[\s\S]*$` | The principal. |
| `PrincipalRegions` | list<string> | yes | length 1..50 | The AWS Regions of the network scope. A principal always has all of the Regions of the network scope. If the account isn't covered in a Region for a reason that you must fix, `StateReason` says so. |
| `State` | [NetworkScopePrincipalState](shapes-2.md#networkscopeprincipalstate) | yes |  | The state of the principal. The possible values are the following:<br>- `ASSOCIATING`: The principal is being associated with the network scope.<br>- `ASSOCIATED`: The principal is associated with the network scope.<br>- `FAILED`: The principal isn't covered in any Region of the network scope. If you must fix the cause, `StateReason` describes it. The association is retried, and the principal becomes `ASSOCIATED` when it's covered in at least one Region.<br>- `DISASSOCIATING`: The principal is being disassociated from the network scope.<br>- `DISASSOCIATED`: The principal is disassociated from the network scope. The network scope then removes the principal, so `ListNetworkScopePrincipals` no longer returns it.<br>- `INACTIVE`: The principal no longer qualifies for the network scope, because the account left the organization or the network scope's owner lost its standing in the organization. The network scope keeps the principal but doesn't cover it, and `StateReason` describes the cause. The principal returns to `ASSOCIATING` when the cause is resolved. This state applies only to network scopes with the `ORGANIZATIONS` access mode. |
| `StateReason` | [NetworkScopePrincipalStateReason](shapes-2.md#networkscopeprincipalstatereason) | no |  | The reason for the current state of the principal. A reason is always returned for a principal in the `INACTIVE` state. For a principal in the `FAILED` state, or in the `ASSOCIATED` state when it covers only some of the Regions of the network scope, a reason is returned when the cause is one that you must fix. A reason is also returned for a principal in the `DISASSOCIATING` state when you must complete a prerequisite to finish removing it. |

### NetworkScopePrincipalState

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATING` |  |
| `ASSOCIATED` |  |
| `FAILED` |  |
| `DISASSOCIATING` |  |
| `DISASSOCIATED` |  |
| `INACTIVE` |  |

### NetworkScopePrincipalStateReason

- Kind: structure
- Contains a code and a message that describe why a network scope principal is in its current state, for example why the account isn't covered in a Region of the network scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [NetworkScopePrincipalStateReasonCode](shapes-2.md#networkscopeprincipalstatereasoncode) | no |  | A stable code that identifies why the resource is in its current state. Branch on this value rather than on `Message`. |
| `Message` | string | no | length 0..10000000; pattern `^[\s\S]*$` | A human-readable description of the reason, including details such as the action that was denied, the account, or the Region. Don't parse this value to determine state. |

### NetworkScopePrincipalStateReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `ORGANIZATION_ACCESS_LOST` |  |
| `SCOPE_OWNER_NOT_ORGANIZATION_MEMBER` |  |
| `NETWORK_MANAGER_SERVICE_ACCESS_NOT_ENABLED` |  |
| `SCOPE_OWNER_NOT_NETWORK_MANAGER_DELEGATED_ADMINISTRATOR` |  |
| `NOT_IN_OWNER_ORGANIZATION` |  |
| `ORGANIZATIONAL_UNIT_DELETED` |  |
| `NETWORK_MANAGER_SERVICE_LINKED_ROLE_NOT_ASSUMABLE` |  |
| `REGION_NOT_ENABLED` |  |
| `NETWORK_SECURITY_ANALYSIS_POLICY_MANAGEMENT_NOT_DELEGATED` |  |
| `NETWORK_SECURITY_ANALYSIS_POLICY_ATTACHMENT_LIMIT_EXCEEDED` |  |

### NetworkScopeState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `DELETED` |  |
| `FAILED` |  |

### NetworkScopeStateReason

- Kind: structure
- Contains a code and a message that describe why a network scope is in its current state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [NetworkScopeStateReasonCode](shapes-2.md#networkscopestatereasoncode) | no |  | A stable code that identifies why the resource is in its current state. Branch on this value rather than on `Message`. |
| `Message` | string | no | length 0..10000000; pattern `^[\s\S]*$` | A human-readable description of the reason, including details such as the action that was denied, the account, or the Region. Don't parse this value to determine state. |

### NetworkScopeStateReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `SCOPE_OWNER_NOT_ORGANIZATION_MEMBER` |  |
| `NETWORK_MANAGER_SERVICE_ACCESS_NOT_ENABLED` |  |
| `SCOPE_OWNER_NOT_NETWORK_MANAGER_DELEGATED_ADMINISTRATOR` |  |
| `NETWORK_SECURITY_ANALYSIS_SERVICE_ACCESS_NOT_ENABLED` |  |
| `NETWORK_SECURITY_ANALYSIS_POLICY_TYPE_NOT_ENABLED` |  |
| `NETWORK_SECURITY_ANALYSIS_POLICY_MANAGEMENT_NOT_DELEGATED` |  |
| `PRINCIPALS_NOT_FULLY_COVERED` |  |

### NetworkScopeSummary

- Kind: structure
- Describes a network scope returned by `ListNetworkScopes`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkScopeId` | string | yes | length 1..50; pattern `^[\s\S]*$` | The ID of the network scope. |
| `NetworkScopeArn` | string | yes | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the network scope. |
| `Name` | string | yes | length 1..128; pattern `^[\s\S]*$` | The name of the network scope. |
| `AccessMode` | [NetworkScopeAccessMode](shapes-2.md#networkscopeaccessmode) | yes |  | How the network scope admits principals. Each principal must be the ID of an AWS account that has the AWS Network Manager service-linked role. With `ACCOUNTS`, the account can be any AWS account. With `ORGANIZATIONS`, the account that owns the network scope must be the management account or a delegated administrator for AWS Network Manager in its organization, and each principal must be an active member account of that organization. A delegated administrator can't add the management account. You choose the access mode when you create the network scope, and you can't change it. |
| `State` | [NetworkScopeState](shapes-2.md#networkscopestate) | yes |  | The state of the network scope. To see the Regions of the network scope, call `GetNetworkScope`. |
| `StateReason` | [NetworkScopeStateReason](shapes-2.md#networkscopestatereason) | no |  | The reason for the current state of the network scope, if a reason applies. |
| `CreatedAt` | timestamp | yes |  | The date and time that the network scope was created. |

### Peering

- Kind: structure
- Describes a peering connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network for the peering request. |
| `CoreNetworkArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The ARN of a core network. |
| `PeeringId` | string | no | length 0..50; pattern `^peering-([0-9a-f]{8,17})$` | The ID of the peering attachment. |
| `OwnerAccountId` | string | no | length 12..12; pattern `^[\s\S]*$` | The ID of the account owner. |
| `PeeringType` | [PeeringType](shapes-1.md#peeringtype) | no |  | The type of peering. This will be `TRANSIT_GATEWAY`. |
| `State` | [PeeringState](shapes-1.md#peeringstate) | no |  | The current state of the peering connection. |
| `EdgeLocation` | string | no | length 1..63; pattern `^[\s\S]*$` | The edge location for the peer. |
| `ResourceArn` | string | no | length 0..1500; pattern `^[\s\S]*$` | The resource ARN of the peer. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The list of key-value tags associated with the peering. |
| `CreatedAt` | timestamp | no |  | The timestamp when the attachment peer was created. |
| `LastModificationErrors` | list<[PeeringError](shapes-1.md#peeringerror)> | no | length 0..20 | Describes the error associated with the peering request. |

### ProposedNetworkFunctionGroupChange

- Kind: structure
- Describes proposed changes to a network function group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The list of proposed changes to the key-value tags associated with the network function group. |
| `AttachmentPolicyRuleNumber` | integer | no |  | The proposed new attachment policy rule number for the network function group. |
| `NetworkFunctionGroupName` | string | no | length 0..256; pattern `^[\s\S]*$` | The proposed name change for the network function group name. |

### ProposedSegmentChange

- Kind: structure
- Describes a proposed segment change. In some cases, the segment change must first be evaluated and accepted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The list of key-value tags that changed for the segment. |
| `AttachmentPolicyRuleNumber` | integer | no |  | The rule number in the policy document that applies to this change. |
| `SegmentName` | string | no | length 0..256; pattern `^[\s\S]*$` | The name of the segment to change. |

### ServiceInsertionAction

- Kind: structure
- Describes the action that the service insertion will take for any segments associated with it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [SegmentActionServiceInsertion](shapes-1.md#segmentactionserviceinsertion) | no |  | The action the service insertion takes for traffic. `send-via` sends east-west traffic between attachments. `send-to` sends north-south traffic to the security appliance, and then from that to either the Internet or to an on-premesis location. |
| `Mode` | [SendViaMode](shapes-1.md#sendviamode) | no |  | Describes the mode packets take for the `send-via` action. This is not used when the action is `send-to`. `dual-hop` packets traverse attachments in both the source to the destination core network edges. This mode requires that an inspection attachment must be present in all Regions of the service insertion-enabled segments. For `single-hop`, packets traverse a single intermediate inserted attachment. You can use `EdgeOverride` to specify a specific edge to use. |
| `WhenSentTo` | [WhenSentTo](shapes-2.md#whensentto) | no |  | The list of destination segments if the service insertion action is `send-via`. |
| `Via` | [Via](shapes-2.md#via) | no |  | The list of network function groups and any edge overrides for the chosen service insertion action. Used for both `send-to` or `send-via`. |

### Site

- Kind: structure
- Describes a site.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SiteId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the site. |
| `SiteArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the site. |
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | The description of the site. |
| `Location` | [Location](shapes-1.md#location) | no | sensitive | The location of the site. |
| `CreatedAt` | timestamp | no |  | The date and time that the site was created. |
| `State` | [SiteState](shapes-1.md#sitestate) | no |  | The state of the site. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags for the site. |

### SiteToSiteVpnAttachment

- Kind: structure
- Creates a site-to-site VPN attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [Attachment](shapes-2.md#attachment) | no |  | Provides details about a site-to-site VPN attachment. |
| `VpnConnectionArn` | string | no | length 0..500; pattern `^arn:[^:]{1,63}:ec2:[^:]{0,63}:[^:]{0,63}:vpn-connection\/vpn-[0-9a-f]{8,17}$` | The ARN of the site-to-site VPN attachment. |

### SseConnect

- Kind: structure
- Describes an SSE connect, which connects your transit gateways or core network to an SSE provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SseConnectId` | string | no | length 1..50; pattern `^sse-connect-[0-9a-f]{8,17}$` | The ID of the SSE connect. |
| `SseConnectArn` | string | no | length 1..500; pattern `^arn:aws[a-z-]*:networkmanager::[0-9]{12}:sse-connect/sse-connect-[0-9a-f]{8,17}$` | The ARN of the SSE connect. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | The description of the SSE connect. |
| `SseRegions` | list<[SseConnectSseRegion](shapes-1.md#sseconnectsseregion)> | no | length 2..30 | The Regions where the SSE connect peers with the SSE provider, and the peer health in each Region. |
| `AttachmentRegions` | list<[SseConnectAttachmentRegion](shapes-1.md#sseconnectattachmentregion)> | no | length 0..30 | The Regions where the SSE connect has attachments. |
| `SseVendor` | string | no | length 1..64 | The SSE provider. |
| `State` | [SseConnectState](shapes-1.md#sseconnectstate) | no |  | The state of the SSE connect. Valid values:<br>- `CREATING` – The SSE connect is being created.<br>- `AVAILABLE` – The SSE connect is available for use.<br>- `UPDATING` – An update is in progress.<br>- `FAILED` – The operation didn't complete.<br>- `DELETING` – The SSE connect is being deleted.<br>- `DELETED` – The SSE connect was deleted. |
| `PartnerLinkStatus` | [SseConnectPartnerLinkStatus](shapes-1.md#sseconnectpartnerlinkstatus) | no |  | The status of the link between the SSE connect and your account with the SSE provider. The link status is separate from the state of the SSE connect. Link the SSE connect before you add attachments.<br>- `PENDING` – Account linking is in progress.<br>- `LINKED` – Account linking is complete.<br>- `NOT_LINKED` – The SSE connect isn't linked to an account with the SSE provider. |
| `CreatedAt` | timestamp | no |  | The timestamp when the SSE connect was created. |
| `UpdatedAt` | timestamp | no |  | The timestamp when the SSE connect was last updated. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags associated with the SSE connect. |

### SseConnectAttachment

- Kind: structure
- Describes an attachment between an SSE connect and a Cloud WAN core network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [Attachment](shapes-2.md#attachment) | no |  | The attachment details. |
| `SseConnectArn` | string | no | length 1..500; pattern `^arn:aws[a-z-]*:networkmanager::[0-9]{12}:sse-connect/sse-connect-[0-9a-f]{8,17}$` | The ARN of the SSE connect. |

### SseConnectTransitGatewayAttachment

- Kind: structure
- Describes an attachment between an SSE connect and a transit gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SseConnectTransitGatewayAttachmentId` | string | no | length 1..50; pattern `^sse-connect-tgw-attach-[0-9a-f]{17}$` | The ID of the SSE connect transit gateway attachment. |
| `SseConnectTransitGatewayAttachmentArn` | string | no | length 1..500; pattern `^arn:aws[a-z-]*:networkmanager::[0-9]{12}:sse-connect-tgw-attachment/sse-connect-tgw-attach-[0-9a-f]{17}$` | The ARN of the SSE connect transit gateway attachment. |
| `SseConnectId` | string | no | length 1..50; pattern `^sse-connect-[0-9a-f]{8,17}$` | The ID of the SSE connect. |
| `OwnerAccountId` | string | no | length 12..12; pattern `^[\s\S]*$` | The ID of the account that owns the attachment. |
| `TransitGatewayArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The ARN of the transit gateway. |
| `TransitGatewayAttachmentId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the underlying transit gateway attachment. Use this ID to accept or reject the attachment and to configure transit gateway route table association and propagation. |
| `State` | [SseConnectTransitGatewayAttachmentState](shapes-1.md#sseconnecttransitgatewayattachmentstate) | no |  | The state of the attachment. Valid values:<br>- `CREATING` – The attachment is being created.<br>- `PENDING_ATTACHMENT_ACCEPTANCE` – The transit gateway owner must accept the attachment.<br>- `AVAILABLE` – The attachment is available for routing.<br>- `UPDATING` – An update is in progress.<br>- `FAILED` – The attachment couldn't be created or updated.<br>- `REJECTED` – The transit gateway owner rejected the attachment.<br>- `DELETING` – The attachment is being deleted.<br>- `DELETED` – The attachment was deleted. |
| `StateReason` | [SseConnectTransitGatewayAttachmentStateReason](shapes-1.md#sseconnecttransitgatewayattachmentstatereason) | no |  | The reason for the current state of the attachment, if available. |
| `CreatedAt` | timestamp | no |  | The timestamp when the attachment was created. |
| `UpdatedAt` | timestamp | no |  | The timestamp when the attachment was last updated. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags associated with the attachment. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..10000000; pattern `^[\s\S]*$` |  |
| `RetryAfterSeconds` | integer | no |  | Indicates when to retry the request. |

### TransitGatewayConnectPeerAssociation

- Kind: structure
- Describes a transit gateway Connect peer association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayConnectPeerArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the transit gateway Connect peer. |
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |
| `LinkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |
| `State` | [TransitGatewayConnectPeerAssociationState](shapes-2.md#transitgatewayconnectpeerassociationstate) | no |  | The state of the association. |

### TransitGatewayConnectPeerAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `DELETED` |  |

### TransitGatewayPeering

- Kind: structure
- Describes a transit gateway peering attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Peering` | [Peering](shapes-2.md#peering) | no |  | Describes a transit gateway peer connection. |
| `TransitGatewayArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The ARN of the transit gateway. |
| `TransitGatewayPeeringAttachmentId` | string | no | length 0..50; pattern `^tgw-attach-([0-9a-f]{8,17})$` | The ID of the transit gateway peering attachment. |

### TransitGatewayRegistration

- Kind: structure
- Describes the registration of a transit gateway to a global network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `TransitGatewayArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the transit gateway. |
| `State` | [TransitGatewayRegistrationStateReason](shapes-2.md#transitgatewayregistrationstatereason) | no |  | The state of the transit gateway registration. |

### TransitGatewayRegistrationState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `DELETED` |  |
| `FAILED` |  |

### TransitGatewayRegistrationStateReason

- Kind: structure
- Describes the status of a transit gateway registration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [TransitGatewayRegistrationState](shapes-2.md#transitgatewayregistrationstate) | no |  | The code for the state reason. |
| `Message` | string | no | length 0..256; pattern `^[\s\S]*$` | The message for the state reason. |

### TransitGatewayRouteTableAttachment

- Kind: structure
- Describes a transit gateway route table attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [Attachment](shapes-2.md#attachment) | no |  |  |
| `PeeringId` | string | no | length 0..50; pattern `^peering-([0-9a-f]{8,17})$` | The ID of the peering attachment. |
| `TransitGatewayRouteTableArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The ARN of the transit gateway attachment route table. For example, `"TransitGatewayRouteTableArn": "arn:aws:ec2:us-west-2:123456789012:transit-gateway-route-table/tgw-rtb-9876543210123456"`. |

### TunnelProtocol

- Kind: enum

| Value | Description |
|---|---|
| `GRE` |  |
| `NO_ENCAP` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..10000000; pattern `^[\s\S]*$` |  |
| `Reason` | [ValidationExceptionReason](shapes-2.md#validationexceptionreason) | no |  | The reason for the error. |
| `Fields` | list<[ValidationExceptionField](shapes-2.md#validationexceptionfield)> | no |  | The fields that caused the error, if applicable. |
| `ReasonCode` | [ErrorReasonCode](shapes-2.md#errorreasoncode) | no |  | A prerequisite that you must complete before you retry the request. Only the network scope operations return this value. Branch on this value rather than on `Message`. These are the same codes that a network scope and a network scope principal carry in `StateReason`, so a prerequisite that is missing when you make the request and one that is found to be missing later are reported the same way. |

### ValidationExceptionField

- Kind: structure
- Describes a validation exception for a field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..10000000; pattern `^[\s\S]*$` | The name of the field. |
| `Message` | string | yes | length 0..10000000; pattern `^[\s\S]*$` | The message for the field. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `UnknownOperation` |  |
| `CannotParse` |  |
| `FieldValidationFailed` |  |
| `Other` |  |

### Via

- Kind: structure
- The list of network function groups and edge overrides for the service insertion action. Used for both the `send-to` and `send-via` actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkFunctionGroups` | list<[NetworkFunctionGroup](shapes-1.md#networkfunctiongroup)> | no |  | The list of network function groups associated with the service insertion action. |
| `WithEdgeOverrides` | list<[EdgeOverride](shapes-1.md#edgeoverride)> | no |  | Describes any edge overrides. An edge override is a specific edge to be used for traffic. |

### VpcAttachment

- Kind: structure
- Describes a VPC attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [Attachment](shapes-2.md#attachment) | no |  | Provides details about the VPC attachment. |
| `SubnetArns` | list<string> | no |  | The subnet ARNs. |
| `Options` | [VpcOptions](shapes-2.md#vpcoptions) | no |  | Provides details about the VPC attachment. |

### VpcOptions

- Kind: structure
- Describes the VPC options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Support` | boolean | no | model default `false` | Indicates whether IPv6 is supported. |
| `ApplianceModeSupport` | boolean | no | model default `false` | Indicates whether appliance mode is supported. If enabled, traffic flow between a source and destination use the same Availability Zone for the VPC attachment for the lifetime of that flow. The default value is `false`. |
| `DnsSupport` | boolean | no | model default `false` | Indicates whether DNS is supported. |
| `SecurityGroupReferencingSupport` | boolean | no | model default `false` | Indicates whether security group referencing is enabled for this VPC attachment. The default is `true`. However, at the core network policy-level the default is set to `false`. |

### WhenSentTo

- Kind: structure
- Displays a list of the destination segments. Used only when the service insertion action is `send-to`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhenSentToSegmentsList` | list<string> | no |  | The list of destination segments when the service insertion action is `send-to`. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json
---

# AWS Network Manager data types (networkmanager) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `networkmanager`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json#L18535-L18545 (shape `PeeringType`, lines 18535-18545 of the model file, verbatim):

```json
    "com.amazonaws.networkmanager#PeeringType": {
      "type": "enum",
      "members": {
        "TRANSIT_GATEWAY": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "TRANSIT_GATEWAY"
          }
        }
      }
    },
```

## Options / Props

### AWSLocation

- Kind: structure
- Specifies a location in Amazon Web Services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Zone` | string | no | length 0..256; pattern `^[\s\S]*$` | The Zone that the device is located in. Specify the ID of an Availability Zone, Local Zone, Wavelength Zone, or an Outpost. |
| `SubnetArn` | string | no | length 0..500; pattern `^arn:[^:]{1,63}:ec2:[^:]{0,63}:[^:]{0,63}:subnet\/subnet-[0-9a-f]{8,17}$\|^$` | The Amazon Resource Name (ARN) of the subnet that the device is located in. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..10000000; pattern `^[\s\S]*$` |  |
| `ReasonCode` | [ErrorReasonCode](shapes-2.md#errorreasoncode) | no |  | A prerequisite that you must complete before you retry the request. Only the network scope operations return this value. Branch on this value rather than on `Message`. These are the same codes that a network scope and a network scope principal carry in `StateReason`, so a prerequisite that is missing when you make the request and one that is found to be missing later are reported the same way. |

### AccountStatus

- Kind: structure
- Describes the current status of an account within an Amazon Web Services Organization, including service-linked roles (SLRs).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 0..50 | The ID of an account within the Amazon Web Services Organization. |
| `SLRDeploymentStatus` | string | no | length 0..50 | The status of SLR deployment for the account. |

### AttachmentError

- Kind: structure
- Describes the error associated with an attachment request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [AttachmentErrorCode](shapes-1.md#attachmenterrorcode) | no |  | The error code for the attachment request. |
| `Message` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The message associated with the error `code`. |
| `ResourceArn` | string | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the requested attachment resource. |
| `RequestId` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The ID of the attachment request. |

### AttachmentErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `VPC_NOT_FOUND` |  |
| `SUBNET_NOT_FOUND` |  |
| `SUBNET_DUPLICATED_IN_AVAILABILITY_ZONE` |  |
| `SUBNET_NO_FREE_ADDRESSES` |  |
| `SUBNET_UNSUPPORTED_AVAILABILITY_ZONE` |  |
| `SUBNET_NO_IPV6_CIDRS` |  |
| `SECURITY_GROUP_REFERENCING_UNSUPPORTED_AVAILABILITY_ZONE` |  |
| `VPN_CONNECTION_NOT_FOUND` |  |
| `MAXIMUM_NO_ENCAP_LIMIT_EXCEEDED` |  |
| `DIRECT_CONNECT_GATEWAY_NOT_FOUND` |  |
| `DIRECT_CONNECT_GATEWAY_EXISTING_ATTACHMENTS` |  |
| `DIRECT_CONNECT_GATEWAY_NO_PRIVATE_VIF` |  |
| `VPN_EXISTING_ASSOCIATIONS` |  |
| `VPN_STATIC_ROUTES_NAT_UNSUPPORTED` |  |
| `VPC_UNSUPPORTED_FEATURES` |  |
| `DIRECT_CONNECT_GATEWAY_TOPOLOGY_RESTRICTIONS` |  |
| `CREATION_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETION_FAILED` |  |

### AttachmentNatConfiguration

- Kind: structure
- Describes the NAT configuration of a core network attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachmentId` | string | no | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |
| `NatGatewaySupport` | [NatGatewaySupportState](shapes-1.md#natgatewaysupportstate) | no |  | The state of NAT gateway support on the attachment. |
| `NatSystemRouteSupport` | boolean | no |  | Indicates whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules. |
| `NatGatewayRules` | list<[NatRule](shapes-1.md#natrule)> | no | length 0..50 | The NAT rules of the attachment. |

### AttachmentRoutingPolicyAssociationSummary

- Kind: structure
- Summary information about routing policy associations for an attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachmentId` | string | no | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment associated with the routing policy. |
| `PendingRoutingPolicies` | list<string> | no |  | The list of routing policies that are pending association with the attachment. |
| `AssociatedRoutingPolicies` | list<string> | no |  | The list of routing policies currently associated with the attachment. |
| `RoutingPolicyLabel` | string | no | length 0..256; pattern `^[\s\S]*$` | The routing policy label associated with the attachment. |

### AttachmentState

- Kind: enum

| Value | Description |
|---|---|
| `REJECTED` |  |
| `PENDING_ATTACHMENT_ACCEPTANCE` |  |
| `CREATING` |  |
| `FAILED` |  |
| `AVAILABLE` |  |
| `UPDATING` |  |
| `PENDING_NETWORK_UPDATE` |  |
| `PENDING_TAG_ACCEPTANCE` |  |
| `DELETING` |  |

### AttachmentType

- Kind: enum

| Value | Description |
|---|---|
| `CONNECT` |  |
| `SITE_TO_SITE_VPN` |  |
| `VPC` |  |
| `DIRECT_CONNECT_GATEWAY` |  |
| `TRANSIT_GATEWAY_ROUTE_TABLE` |  |

### Bandwidth

- Kind: structure
- Describes bandwidth information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UploadSpeed` | integer | no |  | Upload speed in Mbps. |
| `DownloadSpeed` | integer | no |  | Download speed in Mbps. |

### BgpOptions

- Kind: structure
- Describes the BGP options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeerAsn` | long | no |  | The Peer ASN of the BGP. |

### ChangeAction

- Kind: enum

| Value | Description |
|---|---|
| `ADD` |  |
| `MODIFY` |  |
| `REMOVE` |  |

### ChangeSetState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_GENERATION` |  |
| `FAILED_GENERATION` |  |
| `READY_TO_EXECUTE` |  |
| `EXECUTING` |  |
| `EXECUTION_SUCCEEDED` |  |
| `OUT_OF_DATE` |  |

### ChangeStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_STARTED` |  |
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `FAILED` |  |

### ChangeType

- Kind: enum

| Value | Description |
|---|---|
| `CORE_NETWORK_SEGMENT` |  |
| `NETWORK_FUNCTION_GROUP` |  |
| `CORE_NETWORK_EDGE` |  |
| `ATTACHMENT_MAPPING` |  |
| `ATTACHMENT_ROUTE_PROPAGATION` |  |
| `ATTACHMENT_ROUTE_STATIC` |  |
| `ROUTING_POLICY` |  |
| `ROUTING_POLICY_SEGMENT_ASSOCIATION` |  |
| `ROUTING_POLICY_EDGE_ASSOCIATION` |  |
| `ROUTING_POLICY_ATTACHMENT_ASSOCIATION` |  |
| `CORE_NETWORK_CONFIGURATION` |  |
| `SEGMENTS_CONFIGURATION` |  |
| `SEGMENT_ACTIONS_CONFIGURATION` |  |
| `ATTACHMENT_POLICIES_CONFIGURATION` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..10000000; pattern `^[\s\S]*$` |  |
| `ResourceId` | string | yes | length 0..10000000; pattern `^[\s\S]*$` | The ID of the resource. |
| `ResourceType` | string | yes | length 0..10000000; pattern `^[\s\S]*$` | The resource type. |

### ConnectPeerAssociation

- Kind: structure
- Describes a core network Connect peer association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectPeerId` | string | no | length 0..50; pattern `^connect-peer-([0-9a-f]{8,17})$` | The ID of the Connect peer. |
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the device to connect to. |
| `LinkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |
| `State` | [ConnectPeerAssociationState](shapes-1.md#connectpeerassociationstate) | no |  | The state of the Connect peer association. |

### ConnectPeerAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `DELETED` |  |

### ConnectPeerBgpConfiguration

- Kind: structure
- Describes a core network BGP configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkAsn` | long | no |  | The ASN of the Coret Network. |
| `PeerAsn` | long | no |  | The ASN of the Connect peer. |
| `CoreNetworkAddress` | string | no | length 1..50; pattern `^[\s\S]*$` | The address of a core network. |
| `PeerAddress` | string | no | length 1..50; pattern `^[\s\S]*$` | The address of a core network Connect peer. |

### ConnectPeerError

- Kind: structure
- Describes an error associated with a Connect peer request

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [ConnectPeerErrorCode](shapes-1.md#connectpeererrorcode) | no |  | The error code for the Connect peer request. |
| `Message` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The message associated with the error `code`. |
| `ResourceArn` | string | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the requested Connect peer resource. |
| `RequestId` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The ID of the Connect peer request. |

### ConnectPeerErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `EDGE_LOCATION_NO_FREE_IPS` |  |
| `EDGE_LOCATION_PEER_DUPLICATE` |  |
| `SUBNET_NOT_FOUND` |  |
| `IP_OUTSIDE_SUBNET_CIDR_RANGE` |  |
| `INVALID_INSIDE_CIDR_BLOCK` |  |
| `NO_ASSOCIATED_CIDR_BLOCK` |  |
| `CREATION_FAILED` |  |
| `DELETION_FAILED` |  |

### ConnectPeerState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `FAILED` |  |
| `AVAILABLE` |  |
| `DELETING` |  |

### ConnectPeerSummary

- Kind: structure
- Summary description of a Connect peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `ConnectAttachmentId` | string | no | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of a Connect peer attachment. |
| `ConnectPeerId` | string | no | length 0..50; pattern `^connect-peer-([0-9a-f]{8,17})$` | The ID of a Connect peer. |
| `EdgeLocation` | string | no | length 1..63; pattern `^[\s\S]*$` | The Region where the edge is located. |
| `ConnectPeerState` | [ConnectPeerState](shapes-1.md#connectpeerstate) | no |  | The state of a Connect peer. |
| `CreatedAt` | timestamp | no |  | The timestamp when a Connect peer was created. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The list of key-value tags associated with the Connect peer summary. |
| `SubnetArn` | string | no | length 0..500; pattern `^arn:[^:]{1,63}:ec2:[^:]{0,63}:[^:]{0,63}:subnet\/subnet-[0-9a-f]{8,17}$\|^$` | The subnet ARN for the Connect peer summary. |

### Connection

- Kind: structure
- Describes a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the connection. |
| `ConnectionArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the connection. |
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the first device in the connection. |
| `ConnectedDeviceId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the second device in the connection. |
| `LinkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link for the first device in the connection. |
| `ConnectedLinkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link for the second device in the connection. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | The description of the connection. |
| `CreatedAt` | timestamp | no |  | The date and time that the connection was created. |
| `State` | [ConnectionState](shapes-1.md#connectionstate) | no |  | The state of the connection. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags for the connection. |

### ConnectionHealth

- Kind: structure
- Describes connection health.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The connection type. |
| `Status` | [ConnectionStatus](shapes-1.md#connectionstatus) | no |  | The connection status. |
| `Timestamp` | timestamp | no |  | The time the status was last updated. |

### ConnectionState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `UPDATING` |  |

### ConnectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `UP` |  |
| `DOWN` |  |

### ConnectionType

- Kind: enum

| Value | Description |
|---|---|
| `BGP` |  |
| `IPSEC` |  |

### ContextChange

- Kind: structure
- Describes a context entry that was added to or removed from a context store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeType` | [ContextChangeType](shapes-1.md#contextchangetype) | no |  | The type of change. The possible values are the following:<br>- `ADDED`: The context entry was added to the context store.<br>- `REMOVED`: The context entry was removed from the context store. |
| `Context` | [ContextEntry](shapes-1.md#contextentry) | no |  | The context entry that was added or removed. |

### ContextChangeType

- Kind: enum

| Value | Description |
|---|---|
| `ADDED` |  |
| `REMOVED` |  |

### ContextEntry

- Kind: structure
- Describes a context entry in a context store. A context entry describes a resource, such as a security group, subnet, or attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContextId` | string | no | length 0..256; pattern `^[\s\S]*$` | The ID of the context entry. |
| `ContextType` | string | no | length 0..256; pattern `^[\s\S]*$` | The type of the context entry, for example `SegmentId`, `Subnet`, or `Attachment`. |
| `SegmentType` | string | no | length 0..256; pattern `^[\s\S]*$` | The type of the segment, for example `SecurityGroup`. Network Manager returns this value only when the context type is `SegmentId`. |
| `PublicId` | string | no | length 0..256; pattern `^[\s\S]*$` | The ID of the resource, for example a security group ID, subnet ID, or transit gateway attachment ID. |
| `Region` | string | no | length 1..63; pattern `^[\s\S]*$` | The Amazon Web Services Region of the resource. |
| `AvailabilityZone` | string | no | length 0..256; pattern `^[\s\S]*$` | The ID of the Availability Zone of the resource, for example `use1-az2`. Network Manager returns this value only when the context type is `Subnet`. |
| `AttachmentType` | string | no | length 0..256; pattern `^[\s\S]*$` | The type of the attachment, for example `VPC`. Network Manager returns this value only when the context type is `Attachment`. |

### ContextStore

- Kind: structure
- Describes a context store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network that the context store belongs to. |
| `ContextStoreId` | string | no | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store. |
| `ContextStoreArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the context store. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | The description of the context store. |
| `CreatedAt` | timestamp | no |  | The date and time that the context store was created. |
| `State` | [ContextStoreState](shapes-1.md#contextstorestate) | no |  | The state of the context store. The possible values are the following:<br>- `PENDING`: The context store is being created.<br>- `AVAILABLE`: The context store is ready to use.<br>- `UPDATING`: The context store is being updated.<br>- `DELETING`: The context store is being deleted.<br>- `DELETED`: The context store is deleted. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags associated with the context store. |

### ContextStoreAssociation

- Kind: structure
- Describes the association between a context store and a transit gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContextStoreId` | string | no | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store. |
| `TransitGatewayArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the transit gateway. |
| `CreatedAt` | timestamp | no |  | The date and time that the association was created. |
| `State` | [ContextStoreAssociationState](shapes-1.md#contextstoreassociationstate) | no |  | The state of the association. The possible values are the following:<br>- `ASSOCIATING`: The transit gateway is being associated with the context store.<br>- `ASSOCIATED`: The transit gateway is associated with the context store.<br>- `DISASSOCIATING`: The transit gateway is being disassociated from the context store.<br>- `FAILED`: The association failed. To remove it, disassociate the transit gateway. |

### ContextStoreAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATING` |  |
| `ASSOCIATED` |  |
| `DISASSOCIATING` |  |
| `FAILED` |  |

### ContextStoreState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `DELETED` |  |

### CoreNetwork

- Kind: structure
- Describes a core network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network that your core network is a part of. |
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `CoreNetworkArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The ARN of a core network. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | The description of a core network. |
| `CreatedAt` | timestamp | no |  | The timestamp when a core network was created. |
| `State` | [CoreNetworkState](shapes-1.md#corenetworkstate) | no |  | The current state of a core network. |
| `Segments` | list<[CoreNetworkSegment](shapes-1.md#corenetworksegment)> | no |  | The segments within a core network. |
| `NetworkFunctionGroups` | list<[CoreNetworkNetworkFunctionGroup](shapes-1.md#corenetworknetworkfunctiongroup)> | no |  | The network function groups associated with a core network. |
| `Edges` | list<[CoreNetworkEdge](shapes-1.md#corenetworkedge)> | no |  | The edges within a core network. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The list of key-value tags associated with a core network. |

### CoreNetworkChangeEvent

- Kind: structure
- Describes a core network change event. This can be a change to a segment, attachment, route, etc.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ChangeType](shapes-1.md#changetype) | no |  | Describes the type of change event. |
| `Action` | [ChangeAction](shapes-1.md#changeaction) | no |  | The action taken for the change event. |
| `IdentifierPath` | string | no | length 0..256; pattern `^[\s\S]*$` | Uniquely identifies the path for a change within the changeset. For example, the `IdentifierPath` for a core network segment change might be `"CORE_NETWORK_SEGMENT/us-east-1/devsegment"`. |
| `EventTime` | timestamp | no |  | The timestamp for an event change in status. |
| `Status` | [ChangeStatus](shapes-1.md#changestatus) | no |  | The status of the core network change event. |
| `Values` | [CoreNetworkChangeEventValues](shapes-1.md#corenetworkchangeeventvalues) | no |  | Details of the change event. |

### CoreNetworkChangeEventValues

- Kind: structure
- Describes a core network change event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgeLocation` | string | no | length 1..63; pattern `^[\s\S]*$` | The edge location for the core network change event. |
| `PeerEdgeLocation` | string | no | length 1..63; pattern `^[\s\S]*$` | The edge location of the peer in a core network change event. |
| `RoutingPolicyDirection` | [RoutingPolicyDirection](shapes-1.md#routingpolicydirection) | no |  | The routing policy direction (inbound/outbound) in a core network change event. |
| `SegmentName` | string | no | length 0..256; pattern `^[\s\S]*$` | The segment name if the change event is associated with a segment. |
| `NetworkFunctionGroupName` | string | no | length 0..256; pattern `^[\s\S]*$` | The changed network function group name. |
| `AttachmentId` | string | no | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment if the change event is associated with an attachment. |
| `Cidr` | string | no | length 0..256; pattern `^[\s\S]*$` | For a `STATIC_ROUTE` event, this is the IP address. |
| `RoutingPolicyAssociationDetails` | list<[RoutingPolicyAssociationDetail](shapes-1.md#routingpolicyassociationdetail)> | no |  | The names of the routing policies and other association details in a core network change event. |

### CoreNetworkEdge

- Kind: structure
- Describes a core network edge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgeLocation` | string | no | length 1..63; pattern `^[\s\S]*$` | The Region where a core network edge is located. |
| `Asn` | long | no |  | The ASN of a core network edge. |
| `InsideCidrBlocks` | list<string> | no |  | The inside IP addresses used for core network edges. |

### CoreNetworkNetworkFunctionGroup

- Kind: structure
- Describes a network function group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..256; pattern `^[\s\S]*$` | The name of the network function group. |
| `EdgeLocations` | list<string> | no |  | The core network edge locations. |
| `Segments` | [ServiceInsertionSegments](shapes-1.md#serviceinsertionsegments) | no |  | The segments associated with the network function group. |

### CoreNetworkNetworkFunctionGroupIdentifier

- Kind: structure
- Describes a core network

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network. |
| `NetworkFunctionGroupName` | string | no | length 0..256; pattern `^[\s\S]*$` | The network function group name. |
| `EdgeLocation` | string | no | length 1..63; pattern `^[\s\S]*$` | The location for the core network edge. |

### CoreNetworkPolicy

- Kind: structure
- Describes a core network policy. You can have only one LIVE Core Policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `PolicyVersionId` | integer | no |  | The ID of the policy version. |
| `Alias` | [CoreNetworkPolicyAlias](shapes-1.md#corenetworkpolicyalias) | no |  | Whether a core network policy is the current LIVE policy or the most recently submitted policy. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | The description of a core network policy. |
| `CreatedAt` | timestamp | no |  | The timestamp when a core network policy was created. |
| `ChangeSetState` | [ChangeSetState](shapes-1.md#changesetstate) | no |  | The state of a core network policy. |
| `PolicyErrors` | list<[CoreNetworkPolicyError](shapes-1.md#corenetworkpolicyerror)> | no |  | Describes any errors in a core network policy. |
| `PolicyDocument` | string | no | length 0..10000000; pattern `^[\s\S]*$` | Describes a core network policy. |
| `DryRunState` | [DryRunState](shapes-2.md#dryrunstate) | no |  | The state of the dry run for the policy version.<br>Possible values:<br>`PENDING` - The dry run is in progress.<br>`AVAILABLE` - The dry run results are ready.<br>`STALE` - The dry run no longer reflects the current state of the core network. To get current results, start a new dry run.<br>`FAILED` - The dry run failed. For the reason, see `DryRunFailureReason`. |
| `DryRunUpdatedAt` | timestamp | no |  | The timestamp when the dry run state of the policy version was last updated. |
| `DryRunFailureReason` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The reason that the dry run failed. The service returns this value only when `DryRunState` is `FAILED`. |

### CoreNetworkPolicyAlias

- Kind: enum

| Value | Description |
|---|---|
| `LIVE` |  |
| `LATEST` |  |

### CoreNetworkPolicyError

- Kind: structure
- Provides details about an error in a core network policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 0..10000000; pattern `^[\s\S]*$` | The error code associated with a core network policy error. |
| `Message` | string | yes | length 0..10000000; pattern `^[\s\S]*$` | The message associated with a core network policy error code. |
| `Path` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The JSON path where the error was discovered in the policy document. |

### CoreNetworkPolicyException

- Kind: structure (error, client, HTTP 400)
- Describes a core network policy exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..10000000; pattern `^[\s\S]*$` |  |
| `Errors` | list<[CoreNetworkPolicyError](shapes-1.md#corenetworkpolicyerror)> | no |  | Describes a core network policy exception. |

### CoreNetworkPolicyVersion

- Kind: structure
- Describes a core network policy version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `PolicyVersionId` | integer | no |  | The ID of the policy version. |
| `Alias` | [CoreNetworkPolicyAlias](shapes-1.md#corenetworkpolicyalias) | no |  | Whether a core network policy is the current policy or the most recently submitted policy. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | The description of a core network policy version. |
| `CreatedAt` | timestamp | no |  | The timestamp when a core network policy version was created. |
| `ChangeSetState` | [ChangeSetState](shapes-1.md#changesetstate) | no |  | The status of the policy version change set. |

### CoreNetworkRoutingInformation

- Kind: structure
- Routing information for a core network, including route details and BGP attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no | length 0..256; pattern `^[\s\S]*$` | The IP prefix for the route. |
| `NextHop` | [RoutingInformationNextHop](shapes-1.md#routinginformationnexthop) | no |  | The next hop information for the route. |
| `LocalPreference` | string | no | length 0..256; pattern `^[\s\S]*$` | The BGP local preference value for the route. |
| `Med` | string | no | length 0..256; pattern `^[\s\S]*$` | The BGP Multi-Exit Discriminator (MED) value for the route. |
| `AsPath` | list<string> | no |  | The BGP AS path for the route. |
| `Communities` | list<string> | no |  | The BGP community values for the route. |

### CoreNetworkSegment

- Kind: structure
- Describes a core network segment, which are dedicated routes. Only attachments within this segment can communicate with each other.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..256; pattern `^[\s\S]*$` | The name of a core network segment. |
| `EdgeLocations` | list<string> | no |  | The Regions where the edges are located. |
| `SharedSegments` | list<string> | no |  | The shared segments of a core network. |

### CoreNetworkSegmentEdgeIdentifier

- Kind: structure
- Returns details about a core network edge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `SegmentName` | string | no | length 0..256; pattern `^[\s\S]*$` | The name of the segment edge. |
| `EdgeLocation` | string | no | length 1..63; pattern `^[\s\S]*$` | The Region where the segment edge is located. |

### CoreNetworkState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |

### CoreNetworkSummary

- Kind: structure
- Returns summary information about a core network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `CoreNetworkArn` | string | no | length 0..500; pattern `^[\s\S]*$` | a core network ARN. |
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The global network ID. |
| `OwnerAccountId` | string | no | length 12..12; pattern `^[\s\S]*$` | The ID of the account owner. |
| `State` | [CoreNetworkState](shapes-1.md#corenetworkstate) | no |  | The state of a core network. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | The description of a core network. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The key-value tags associated with a core network summary. |

### CustomerGatewayAssociation

- Kind: structure
- Describes the association between a customer gateway, a device, and a link.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerGatewayArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the customer gateway. |
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |
| `LinkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |
| `State` | [CustomerGatewayAssociationState](shapes-1.md#customergatewayassociationstate) | no |  | The association state. |

### CustomerGatewayAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `DELETED` |  |

### DeviceState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `UPDATING` |  |

### DryRunOperation

- Kind: structure (error, client, HTTP 412)
- You have the required permissions. You specified the `DryRun` parameter, so the request didn't run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..10000000; pattern `^[\s\S]*$` |  |

### EdgeOverride

- Kind: structure
- Describes the edge that's used for the override.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgeSets` | list<list<string>> | no |  | The list of edge locations. |
| `UseEdge` | string | no | length 0..256; pattern `^[\s\S]*$` | The edge that should be used when overriding the current edge order. |

### GlobalNetworkState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `UPDATING` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request has failed due to an internal error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..10000000; pattern `^[\s\S]*$` |  |
| `RetryAfterSeconds` | integer | no |  | Indicates when to retry the request. |

### LinkAssociation

- Kind: structure
- Describes the association between a device and a link.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | no | length 0..50; pattern `^[\s\S]*$` | The device ID for the link association. |
| `LinkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |
| `LinkAssociationState` | [LinkAssociationState](shapes-1.md#linkassociationstate) | no |  | The state of the association. |

### LinkAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `DELETED` |  |

### LinkState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `UPDATING` |  |

### Location

- Kind: structure
- Describes a location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no | length 0..256; pattern `^[\s\S]*$` | The physical address. |
| `Latitude` | string | no | length 0..256; pattern `^[\s\S]*$` | The latitude. |
| `Longitude` | string | no | length 0..256; pattern `^[\s\S]*$` | The longitude. |

### MultipathResilienceChangeValues

- Kind: structure
- Information about a change in multipath resilience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [MultipathResilienceMode](shapes-1.md#multipathresiliencemode) | no |  | The mode (best-effort/disabled) of multipath resilience. |
| `EdgeSets` | list<list<string>> | no |  | A set of two edge locations. |

### MultipathResilienceMode

- Kind: enum

| Value | Description |
|---|---|
| `best-effort` |  |
| `disabled` |  |

### NatGatewaySupportState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `ENABLING` |  |
| `DISABLED` |  |
| `DISABLING` |  |
| `PENDING_ATTACHMENT_ACCEPTANCE` |  |

### NatGatewaySupportValue

- Kind: enum

| Value | Description |
|---|---|
| `ENABLE` |  |
| `DISABLE` |  |

### NatRule

- Kind: structure
- Describes a NAT rule of an attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleNumber` | integer | no | range 1..32766 | The rule number. Rule numbers identify the rules of an attachment and don't set the order in which rules are evaluated. |
| `MatchSourceCidr` | string | no | length 1..50; pattern `^[\s\S]*$` | The source CIDR block that the rule matches for traffic from the attachment. |
| `NatCidr` | string | no | length 1..50; pattern `^[\s\S]*$` | The CIDR block that matching source addresses are translated to. |
| `State` | [NatRuleState](shapes-1.md#natrulestate) | no |  | The state of the NAT rule. The possible values are the following:<br>- `CREATING`: The rule is being created.<br>- `MODIFYING`: The rule is being modified.<br>- `DELETING`: The rule is being deleted.<br>- `ACTIVATING`: NAT gateway support is being enabled, and the rule is being applied.<br>- `ACTIVATED`: NAT gateway support is enabled, and the rule is applied.<br>- `DEACTIVATING`: NAT gateway support is being disabled, and the rule is being removed from use.<br>- `DEACTIVATED`: NAT gateway support is disabled, and the rule isn't applied.<br>- `FAILED`: The attachment failed to be created, and the rule isn't applied.<br>- `PENDING_ATTACHMENT_ACCEPTANCE`: The attachment is pending acceptance. The rule is applied after the attachment is accepted. |

### NatRuleRequest

- Kind: structure
- Describes a NAT rule to configure on an attachment. Source addresses in the source CIDR block of traffic from the attachment are translated to the same host addresses in the NAT CIDR block. Traffic to an address in the NAT CIDR block is translated back to the matching address in the source CIDR block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleNumber` | integer | yes | range 1..32766 | The rule number, from 1 to 32766. Each rule number must be unique for the attachment. |
| `MatchSourceCidr` | string | yes | length 1..50; pattern `^[\s\S]*$` | The IPv4 CIDR block to match against the source address of traffic from the attachment. The CIDR block can't overlap with the multicast range (224.0.0.0/4). |
| `NatCidr` | string | yes | length 1..50; pattern `^[\s\S]*$` | The IPv4 CIDR block to translate matching source addresses to. The prefix length must be the same as the prefix length of `MatchSourceCidr`. The CIDR block must be within a private (RFC 1918) or shared address space (RFC 6598) range. The CIDR blocks of the NAT rules of an attachment can't overlap with each other. |

### NatRuleState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `MODIFYING` |  |
| `DELETING` |  |
| `ACTIVATED` |  |
| `ACTIVATING` |  |
| `DEACTIVATED` |  |
| `DEACTIVATING` |  |
| `FAILED` |  |
| `PENDING_ATTACHMENT_ACCEPTANCE` |  |

### NetworkFunctionGroup

- Kind: structure
- Describes a network function group for service insertion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..256; pattern `^[\s\S]*$` | The name of the network function group. |

### NetworkResourceCount

- Kind: structure
- Describes a resource count.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no | length 0..256; pattern `^[\s\S]*$` | The resource type. |
| `Count` | integer | no |  | The resource count. |

### NetworkResourceSummary

- Kind: structure
- Describes a network resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegisteredGatewayArn` | string | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the gateway. |
| `ResourceArn` | string | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the resource. |
| `ResourceType` | string | no | length 0..256; pattern `^[\s\S]*$` | The resource type. |
| `Definition` | string | no | length 0..256; pattern `^[\s\S]*$` | Information about the resource, in JSON format. Network Manager gets this information by describing the resource using its Describe API call. |
| `NameTag` | string | no | length 0..256; pattern `^[\s\S]*$` | The value for the Name tag. |
| `IsMiddlebox` | boolean | no | model default `false` | Indicates whether this is a middlebox appliance. |

### NetworkRoute

- Kind: structure
- Describes a network route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | no | length 0..256; pattern `^[\s\S]*$` | A unique identifier for the route, such as a CIDR block. |
| `Destinations` | list<[NetworkRouteDestination](shapes-1.md#networkroutedestination)> | no |  | The destinations. |
| `PrefixListId` | string | no | length 0..256; pattern `^[\s\S]*$` | The ID of the prefix list. |
| `State` | [RouteState](shapes-1.md#routestate) | no |  | The route state. The possible values are `ACTIVE`, `BLACKHOLE`, and `PENDING_DEPLOYMENT`.<br>`PENDING_DEPLOYMENT` - The route might not be installed, because routing policies or service insertion act on an overlapping CIDR block. The route is resolved only after the policy version is deployed. Only `ListCoreNetworkDryRunRoutes` returns this value. |
| `Type` | [RouteType](shapes-1.md#routetype) | no |  | The route type. The possible values are `PROPAGATED`, `STATIC`, and `SYSTEM`. A `SYSTEM` route is installed by the core network for the NAT CIDR block of an attachment's NAT rule. |
| `IsOverlappingRoute` | boolean | no | model default `false` | Indicates whether the route overlaps with another route, so that the route used to forward traffic can't be determined. Only `ListCoreNetworkDryRunRoutes` returns this value. |
| `DryRunChangeState` | [DryRunChangeState](shapes-2.md#dryrunchangestate) | no |  | How the route changes when the policy version is applied, compared to the current routes of the core network. Only `ListCoreNetworkDryRunRoutes` returns this value.<br>Possible values:<br>`ADDED` - The policy version adds the route.<br>`REMOVED` - The policy version removes the route.<br>`UPDATED` - The policy version changes the route.<br>`NO_CHANGES` - The policy version doesn't change the route. |

### NetworkRouteDestination

- Kind: structure
- Describes the destination of a network route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkAttachmentId` | string | no | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of a core network attachment. |
| `TransitGatewayAttachmentId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the transit gateway attachment. |
| `SegmentName` | string | no | length 0..256; pattern `^[\s\S]*$` | The name of the segment. |
| `NetworkFunctionGroupName` | string | no | length 0..256; pattern `^[\s\S]*$` | The network function group name associated with the destination. |
| `EdgeLocation` | string | no | length 1..63; pattern `^[\s\S]*$` | The edge location for the network destination. |
| `ResourceType` | string | no | length 0..256; pattern `^[\s\S]*$` | The resource type. |
| `ResourceId` | string | no | length 0..256; pattern `^[\s\S]*$` | The ID of the resource. |

### NetworkTelemetry

- Kind: structure
- Describes the telemetry information for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegisteredGatewayArn` | string | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the gateway. |
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `AwsRegion` | string | no | length 1..63; pattern `^[\s\S]*$` | The Amazon Web Services Region. |
| `AccountId` | string | no | length 12..12; pattern `^[\s\S]*$` | The Amazon Web Services account ID. |
| `ResourceType` | string | no | length 0..256; pattern `^[\s\S]*$` | The resource type. |
| `ResourceId` | string | no | length 0..256; pattern `^[\s\S]*$` | The ID of the resource. |
| `ResourceArn` | string | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the resource. |
| `Address` | string | no | length 0..256; pattern `^[\s\S]*$` | The address. |
| `Health` | [ConnectionHealth](shapes-1.md#connectionhealth) | no |  | The connection health. |

### OrganizationStatus

- Kind: structure
- The status of an Amazon Web Services Organization and the accounts within that organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationId` | string | no | length 0..50; pattern `^o-([0-9a-f]{8,17})$` | The ID of an Amazon Web Services Organization. |
| `OrganizationAwsServiceAccessStatus` | string | no | length 0..50 | The status of the organization's AWS service access. This will be `ENABLED` or `DISABLED`. |
| `SLRDeploymentStatus` | string | no | length 0..50 | The status of the SLR deployment for the account. This will be either `SUCCEEDED` or `IN_PROGRESS`. |
| `AccountStatusList` | list<[AccountStatus](shapes-1.md#accountstatus)> | no |  | The current service-linked role (SLR) deployment status for an Amazon Web Services Organization's accounts. This will be either `SUCCEEDED` or `IN_PROGRESS`. |

### PathComponent

- Kind: structure
- Describes a path component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sequence` | integer | no |  | The sequence number in the path. The destination is 0. |
| `Resource` | [NetworkResourceSummary](shapes-1.md#networkresourcesummary) | no |  | The resource. |
| `DestinationCidrBlock` | string | no | length 0..256; pattern `^[\s\S]*$` | The destination CIDR block in the route table. |

### PeeringError

- Kind: structure
- Describes an error associated with a peering request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [PeeringErrorCode](shapes-1.md#peeringerrorcode) | no |  | The error code for the peering request. |
| `Message` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The message associated with the error `code`. |
| `ResourceArn` | string | no | length 0..1500; pattern `^[\s\S]*$` | The ARN of the requested peering resource. |
| `RequestId` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The ID of the Peering request. |
| `MissingPermissionsContext` | [PermissionsErrorContext](shapes-1.md#permissionserrorcontext) | no |  | Provides additional information about missing permissions for the peering error. |

### PeeringErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `TRANSIT_GATEWAY_NOT_FOUND` |  |
| `TRANSIT_GATEWAY_PEERS_LIMIT_EXCEEDED` |  |
| `MISSING_PERMISSIONS` |  |
| `INTERNAL_ERROR` |  |
| `EDGE_LOCATION_PEER_DUPLICATE` |  |
| `INVALID_TRANSIT_GATEWAY_STATE` |  |
| `TRANSIT_GATEWAY_ENCRYPTION_NOT_SUPPORTED` |  |
| `CREATION_FAILED` |  |
| `DELETION_FAILED` |  |

### PeeringState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `FAILED` |  |
| `AVAILABLE` |  |
| `DELETING` |  |

### PeeringType

- Kind: enum

| Value | Description |
|---|---|
| `TRANSIT_GATEWAY` |  |

### PermissionsErrorContext

- Kind: structure
- Describes additional information about missing permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MissingPermission` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The missing permissions. |

### PrefixListAssociation

- Kind: structure
- Information about a prefix list association with a core network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | no | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network in the association. |
| `PrefixListArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The ARN of the prefix list in the association. |
| `PrefixListAlias` | string | no | length 0..256; pattern `^[\s\S]*$` | The alias of the prefix list in the association. |

### Relationship

- Kind: structure
- Describes a resource relationship.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | string | no | length 0..256; pattern `^[\s\S]*$` | The ARN of the resource. |
| `To` | string | no | length 0..256; pattern `^[\s\S]*$` | The ARN of the resource. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..10000000; pattern `^[\s\S]*$` |  |
| `ResourceId` | string | yes | length 0..10000000; pattern `^[\s\S]*$` | The ID of the resource. |
| `ResourceType` | string | yes | length 0..10000000; pattern `^[\s\S]*$` | The resource type. |
| `Context` | map<string, string> | no |  | The specified resource could not be found. |

### RouteAnalysis

- Kind: structure
- Describes a route analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalNetworkId` | string | no | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `OwnerAccountId` | string | no | length 12..12; pattern `^[\s\S]*$` | The ID of the AWS account that created the route analysis. |
| `RouteAnalysisId` | string | no | length 0..256; pattern `^[\s\S]*$` | The ID of the route analysis. |
| `StartTimestamp` | timestamp | no |  | The time that the analysis started. |
| `Status` | [RouteAnalysisStatus](shapes-1.md#routeanalysisstatus) | no |  | The status of the route analysis. |
| `Source` | [RouteAnalysisEndpointOptions](shapes-1.md#routeanalysisendpointoptions) | no |  | The source. |
| `Destination` | [RouteAnalysisEndpointOptions](shapes-1.md#routeanalysisendpointoptions) | no |  | The destination. |
| `IncludeReturnPath` | boolean | no | model default `false` | Indicates whether to analyze the return path. The return path is not analyzed if the forward path analysis does not succeed. |
| `UseMiddleboxes` | boolean | no | model default `false` | Indicates whether to include the location of middlebox appliances in the route analysis. |
| `ForwardPath` | [RouteAnalysisPath](shapes-1.md#routeanalysispath) | no |  | The forward path. |
| `ReturnPath` | [RouteAnalysisPath](shapes-1.md#routeanalysispath) | no |  | The return path. |

### RouteAnalysisCompletion

- Kind: structure
- Describes the status of an analysis at completion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultCode` | [RouteAnalysisCompletionResultCode](shapes-1.md#routeanalysiscompletionresultcode) | no |  | The result of the analysis. If the status is `NOT_CONNECTED`, check the reason code. |
| `ReasonCode` | [RouteAnalysisCompletionReasonCode](shapes-1.md#routeanalysiscompletionreasoncode) | no |  | The reason code. Available only if a connection is not found.<br>- `BLACKHOLE_ROUTE_FOR_DESTINATION_FOUND` - Found a black hole route with the destination CIDR block.<br>- `CYCLIC_PATH_DETECTED` - Found the same resource multiple times while traversing the path.<br>- `INACTIVE_ROUTE_FOR_DESTINATION_FOUND` - Found an inactive route with the destination CIDR block.<br>- `MAX_HOPS_EXCEEDED` - Analysis exceeded 64 hops without finding the destination.<br>- `ROUTE_NOT_FOUND` - Cannot find a route table with the destination CIDR block.<br>- `TGW_ATTACH_ARN_NO_MATCH` - Found an attachment, but not with the correct destination ARN.<br>- `TGW_ATTACH_NOT_FOUND` - Cannot find an attachment.<br>- `TGW_ATTACH_NOT_IN_TGW` - Found an attachment, but not to the correct transit gateway.<br>- `TGW_ATTACH_STABLE_ROUTE_TABLE_NOT_FOUND` - The state of the route table association is not associated. |
| `ReasonContext` | map<string, string> | no |  | Additional information about the path. Available only if a connection is not found. |

### RouteAnalysisCompletionReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `TRANSIT_GATEWAY_ATTACHMENT_NOT_FOUND` |  |
| `TRANSIT_GATEWAY_ATTACHMENT_NOT_IN_TRANSIT_GATEWAY` |  |
| `CYCLIC_PATH_DETECTED` |  |
| `TRANSIT_GATEWAY_ATTACHMENT_STABLE_ROUTE_TABLE_NOT_FOUND` |  |
| `ROUTE_NOT_FOUND` |  |
| `BLACKHOLE_ROUTE_FOR_DESTINATION_FOUND` |  |
| `INACTIVE_ROUTE_FOR_DESTINATION_FOUND` |  |
| `TRANSIT_GATEWAY_ATTACHMENT_ATTACH_ARN_NO_MATCH` |  |
| `MAX_HOPS_EXCEEDED` |  |
| `POSSIBLE_MIDDLEBOX` |  |
| `NO_DESTINATION_ARN_PROVIDED` |  |

### RouteAnalysisCompletionResultCode

- Kind: enum

| Value | Description |
|---|---|
| `CONNECTED` |  |
| `NOT_CONNECTED` |  |

### RouteAnalysisEndpointOptions

- Kind: structure
- Describes a source or a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The ARN of the transit gateway attachment. |
| `TransitGatewayArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The ARN of the transit gateway. |
| `IpAddress` | string | no | length 1..50; pattern `^[\s\S]*$` | The IP address. |

### RouteAnalysisEndpointOptionsSpecification

- Kind: structure
- Describes a source or a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The ARN of the transit gateway attachment. |
| `IpAddress` | string | no | length 1..50; pattern `^[\s\S]*$` | The IP address. |

### RouteAnalysisPath

- Kind: structure
- Describes a route analysis path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompletionStatus` | [RouteAnalysisCompletion](shapes-1.md#routeanalysiscompletion) | no |  | The status of the analysis at completion. |
| `Path` | list<[PathComponent](shapes-1.md#pathcomponent)> | no |  | The route analysis path. |

### RouteAnalysisStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### RouteState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `BLACKHOLE` |  |
| `PENDING_DEPLOYMENT` |  |

### RouteTableIdentifier

- Kind: structure
- Describes a route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableArn` | string | no | length 0..500; pattern `^[\s\S]*$` | The ARN of the transit gateway route table for the attachment request. For example, `"TransitGatewayRouteTableArn": "arn:aws:ec2:us-west-2:123456789012:transit-gateway-route-table/tgw-rtb-9876543210123456"`. |
| `CoreNetworkSegmentEdge` | [CoreNetworkSegmentEdgeIdentifier](shapes-1.md#corenetworksegmentedgeidentifier) | no |  | The segment edge in a core network. |
| `CoreNetworkNetworkFunctionGroup` | [CoreNetworkNetworkFunctionGroupIdentifier](shapes-1.md#corenetworknetworkfunctiongroupidentifier) | no |  | The route table identifier associated with the network function group. |

### RouteTableType

- Kind: enum

| Value | Description |
|---|---|
| `TRANSIT_GATEWAY_ROUTE_TABLE` |  |
| `CORE_NETWORK_SEGMENT` |  |
| `NETWORK_FUNCTION_GROUP` |  |

### RouteType

- Kind: enum

| Value | Description |
|---|---|
| `PROPAGATED` |  |
| `STATIC` |  |
| `SYSTEM` |  |

### RoutingInformationNextHop

- Kind: structure
- Information about the next hop for a route in the core network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddress` | string | no | length 1..50; pattern `^[\s\S]*$` | The IP address of the next hop. |
| `CoreNetworkAttachmentId` | string | no | length 0..256; pattern `^[\s\S]*$` | The ID of the core network attachment for the next hop. |
| `ResourceId` | string | no | length 0..256; pattern `^[\s\S]*$` | The ID of the resource for the next hop. |
| `ResourceType` | string | no | length 0..256; pattern `^[\s\S]*$` | The type of resource for the next hop. |
| `SegmentName` | string | no | length 0..256; pattern `^[\s\S]*$` | The name of the segment for the next hop. |
| `EdgeLocation` | string | no | length 1..63; pattern `^[\s\S]*$` | The edge location for the next hop. |

### RoutingPolicyAssociationDetail

- Kind: structure
- Information about a routing policy association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoutingPolicyNames` | list<string> | no |  | The names of the routing policies in the association. |
| `SharedSegments` | list<string> | no |  | The names of the segments that are shared with each other in the association. |

### RoutingPolicyDirection

- Kind: enum

| Value | Description |
|---|---|
| `inbound` |  |
| `outbound` |  |

### SegmentActionServiceInsertion

- Kind: enum

| Value | Description |
|---|---|
| `send-via` |  |
| `send-to` |  |

### SendViaMode

- Kind: enum

| Value | Description |
|---|---|
| `dual-hop` |  |
| `single-hop` |  |

### ServiceInsertionSegments

- Kind: structure
- Describes the segments associated with the service insertion action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SendVia` | list<string> | no |  | The list of segments associated with the `send-via` action. |
| `SendTo` | list<string> | no |  | The list of segments associated with the `send-to` action. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- A service limit was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..10000000; pattern `^[\s\S]*$` | The error message. |
| `ResourceId` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The ID of the resource. |
| `ResourceType` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The resource type. |
| `LimitCode` | string | yes | length 0..10000000; pattern `^[\s\S]*$` | The limit code. |
| `ServiceCode` | string | yes | length 0..10000000; pattern `^[\s\S]*$` | The service code. |

### SiteState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `UPDATING` |  |

### SseConnectAttachmentRegion

- Kind: structure
- Describes a Region where an SSE connect has attachments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no | length 1..63; pattern `^[\s\S]*$` | The name of the Region. |

### SseConnectPartnerLinkStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `LINKED` |  |
| `NOT_LINKED` |  |

### SseConnectPeerHealthStatus

- Kind: enum

| Value | Description |
|---|---|
| `HEALTHY` |  |
| `UNHEALTHY` |  |

### SseConnectRoute

- Kind: structure
- Describes a route of an SSE connect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | no | length 0..256; pattern `^[\s\S]*$` | The destination CIDR block of the route. |
| `Destinations` | list<[SseConnectRouteDestination](shapes-1.md#sseconnectroutedestination)> | no |  | The destinations of the route. |
| `Source` | [SseConnectRouteSource](shapes-1.md#sseconnectroutesource) | no |  | The source of the traffic that this route applies to. Valid values:<br>- `SSE` – Traffic that the SSE connect receives from the SSE provider.<br>- `ATTACHED_NETWORK` – Traffic that the SSE connect receives from an attached transit gateway or core network. |

### SseConnectRouteDestination

- Kind: structure
- Describes a destination of an SSE connect route. Exactly one of the members is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SseDestination` | [SseRouteSseDestination](shapes-1.md#sseroutessedestination) | no |  | The SSE provider destination, if the route points to the SSE provider. |
| `TransitGatewayDestination` | [SseRouteTransitGatewayDestination](shapes-1.md#sseroutetransitgatewaydestination) | no |  | The transit gateway destination, if the route points to an SSE connect transit gateway attachment. |
| `CoreNetworkDestination` | [SseRouteCoreNetworkDestination](shapes-1.md#sseroutecorenetworkdestination) | no |  | The core network destination, if the route points to an SSE connect core network attachment. |

### SseConnectRouteSource

- Kind: enum

| Value | Description |
|---|---|
| `SSE` |  |
| `ATTACHED_NETWORK` |  |

### SseConnectSseRegion

- Kind: structure
- Describes a Region where an SSE connect peers with the SSE provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no | length 1..63; pattern `^[\s\S]*$` | The name of the Region. |
| `PeerHealthStatus` | [SseConnectPeerHealthStatus](shapes-1.md#sseconnectpeerhealthstatus) | no |  | The health of the connection between the SSE connect and the SSE provider in the Region. |

### SseConnectState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `AVAILABLE` |  |
| `UPDATING` |  |
| `FAILED` |  |
| `DELETING` |  |
| `DELETED` |  |

### SseConnectTransitGatewayAttachmentState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `PENDING_ATTACHMENT_ACCEPTANCE` |  |
| `AVAILABLE` |  |
| `UPDATING` |  |
| `FAILED` |  |
| `REJECTED` |  |
| `DELETING` |  |
| `DELETED` |  |

### SseConnectTransitGatewayAttachmentStateReason

- Kind: structure
- Describes the reason for the state of an SSE connect transit gateway attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [SseConnectTransitGatewayAttachmentStateReasonCode](shapes-1.md#sseconnecttransitgatewayattachmentstatereasoncode) | no |  | The reason code. `TRANSIT_GATEWAY_OWNER_REJECTED` means that the transit gateway owner rejected the attachment. |
| `Message` | string | no | length 0..10000000; pattern `^[\s\S]*$` | A message that describes the reason for the state. |

### SseConnectTransitGatewayAttachmentStateReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `TRANSIT_GATEWAY_OWNER_REJECTED` |  |

### SseLicenseModel

- Kind: enum

| Value | Description |
|---|---|
| `BRING_YOUR_OWN_LICENSE` |  |
| `AWS_MARKETPLACE` |  |

### SseRouteCoreNetworkDestination

- Kind: structure
- Describes a core network route destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SseConnectCoreNetworkAttachmentId` | string | no | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the SSE connect core network attachment. |

### SseRouteSseDestination

- Kind: structure
- Describes an SSE provider route destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SseRegion` | string | no | length 1..63; pattern `^[\s\S]*$` | The Region of the SSE provider destination. |
| `SseVendor` | string | no | length 1..64 | The SSE provider. |
| `SseRouteType` | [SseRouteType](shapes-1.md#sseroutetype) | no |  | The type of SSE provider route. Valid values:<br>- `DEFAULT` – A default route that sends traffic from your network to the SSE provider.<br>- `SNAT` – A route for the source NAT (SNAT) prefixes that the SSE provider assigned to your account. |

### SseRouteTransitGatewayDestination

- Kind: structure
- Describes a transit gateway route destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SseConnectTransitGatewayAttachmentId` | string | no | length 1..50; pattern `^sse-connect-tgw-attach-[0-9a-f]{17}$` | The ID of the SSE connect transit gateway attachment. |

### SseRouteType

- Kind: enum

| Value | Description |
|---|---|
| `SNAT` |  |
| `DEFAULT` |  |

### Tag

- Kind: structure
- Describes a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The tag key.<br>Constraints: Maximum length of 128 characters. |
| `Value` | string | no | length 0..10000000; pattern `^[\s\S]*$` | The tag value.<br>Constraints: Maximum length of 256 characters. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)

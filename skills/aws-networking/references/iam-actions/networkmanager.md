---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmanager.html
---

# AWS Network Manager IAM actions, resources and condition keys (`networkmanager`)

## Signature / Usage

Use `networkmanager:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `networkmanager` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/network-manager/latest/tgwnm/nm-security-iam.html (lines 201-236 of its Markdown twin https://docs.aws.amazon.com/network-manager/latest/tgwnm/nm-security-iam.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 10 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "networkmanager:CreateSite"
            ],
            "Resource": [
                "arn:aws:networkmanager::111122223333:global-network/global-network-1122334455aabbccd",
                "arn:aws:networkmanager::111122223333:site/*"
            ]
        },
        {
            "Effect": "Allow",
            "Action": [
                "networkmanager:CreateDevice"
            ],
            "Resource": [
                "arn:aws:networkmanager::111122223333:global-network/global-network-1122334455aabbccd",
                "arn:aws:networkmanager::111122223333:site/*",
                "arn:aws:networkmanager::111122223333:device/*"
            ]
        },
        {
            "Effect": "Allow",
            "Action": [
                "networkmanager:CreateLink"
            ],
            "Resource": [
                "arn:aws:networkmanager::111122223333:global-network/global-network-1122334455aabbccd",
                "arn:aws:networkmanager::111122223333:link/*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `networkmanager:AcceptAttachment` | Grants permission to accept creation of an attachment between a source and destination in a core network | Write | attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:AssociateConnectPeer` | Grants permission to associate a Connect Peer | Write | device\*, global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:AssociateContextStore` | Grants permission to associate a transit gateway with a context store | Write | context-store\* | `aws:ResourceTag/${TagKey}`, `networkmanager:tgwArn` |
| `networkmanager:AssociateCustomerGateway` | Grants permission to associate a customer gateway to a device | Write | device\*, global-network\*, link | `aws:ResourceTag/${TagKey}`, `networkmanager:cgwArn` |
| `networkmanager:AssociateLink` | Grants permission to associate a link to a device | Write | device\*, global-network\*, link\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:AssociateNetworkScopePrincipal` | Grants permission to associate a principal with a network scope | Write | network-scope\* | `aws:ResourceTag/${TagKey}`, `networkmanager:ManagedBy` |
| `networkmanager:AssociateTransitGatewayConnectPeer` | Grants permission to associate a transit gateway connect peer to a device | Write | device\*, global-network\*, link | `aws:ResourceTag/${TagKey}`, `networkmanager:tgwConnectPeerArn` |
| `networkmanager:CreateConnectAttachment` | Grants permission to create a Connect attachment | Write | attachment\*, core-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkmanager:CreateConnectPeer` | Grants permission to create a Connect Peer connection | Write | attachment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkmanager:CreateConnection` | Grants permission to create a new connection | Write | global-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkmanager:CreateContextStore` | Grants permission to create a context store in a global network | Write | global-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkmanager:CreateCoreNetwork` | Grants permission to create a new core network | Write | global-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkmanager:CreateCoreNetworkPrefixListAssociation` | Grants permission to create a prefix list core network association | Write | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:CreateDevice` | Grants permission to create a new device | Write | global-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkmanager:CreateDirectConnectGatewayAttachment` | Grants permission to create a Direct Connect gateway attachment | Write | core-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `networkmanager:directConnectGatewayArn`, `networkmanager:edgeLocations` |
| `networkmanager:CreateGlobalNetwork` | Grants permission to create a new global network | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `networkmanager:CreateLink` | Grants permission to create a new link | Write | global-network\*, site | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkmanager:CreateNetworkScope` | Grants permission to create a network scope | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `networkmanager:CreateSite` | Grants permission to create a new site | Write | global-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkmanager:CreateSiteToSiteVpnAttachment` | Grants permission to create a site-to-site VPN attachment | Write | core-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `networkmanager:vpnConnectionArn` |
| `networkmanager:CreateSseConnect` | Grants permission to create an SSE Connect | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `networkmanager:CreateSseConnectAttachment` | Grants permission to create an SSE Connect attachment | Write | core-network\*, sse-connect\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkmanager:CreateSseConnectTransitGatewayAttachment` | Grants permission to create an SSE Connect transit gateway attachment | Write | sse-connect\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `networkmanager:tgwArn` |
| `networkmanager:CreateTransitGatewayPeering` | Grants permission to create a Transit Gateway peering | Write | core-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `networkmanager:tgwArn` |
| `networkmanager:CreateTransitGatewayRouteTableAttachment` | Grants permission to create a TGW RTB attachment | Write | peering\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `networkmanager:tgwRtbArn` |
| `networkmanager:CreateVpcAttachment` | Grants permission to create a VPC attachment | Write | core-network\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `networkmanager:subnetArns`, `networkmanager:vpcArn` |
| `networkmanager:DeleteAttachment` | Grants permission to delete an attachment | Write | attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteConnectPeer` | Grants permission to delete a Connect Peer | Write | connect-peer\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteConnection` | Grants permission to delete a connection | Write | connection\*, global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteContextStore` | Grants permission to delete a context store | Write | context-store\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteCoreNetwork` | Grants permission to delete a core network | Write | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteCoreNetworkPolicyVersion` | Grants permission to delete the core network policy version | Write | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteCoreNetworkPrefixListAssociation` | Grants permission to delete a prefix list core network association | Write | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteDevice` | Grants permission to delete a device | Write | device\*, global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteGlobalNetwork` | Grants permission to delete a global network | Write | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteLink` | Grants permission to delete a link | Write | global-network\*, link\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteNetworkScope` | Grants permission to delete a network scope | Write | network-scope\* | `aws:ResourceTag/${TagKey}`, `networkmanager:ManagedBy` |
| `networkmanager:DeletePeering` | Grants permission to delete a peering | Write | peering\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteResourcePolicy` | Grants permission to delete a resource | Permissions management, Write | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteSite` | Grants permission to delete a site | Write | global-network\*, site\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteSseConnect` | Grants permission to delete an SSE Connect | Write | sse-connect\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeleteSseConnectTransitGatewayAttachment` | Grants permission to delete an SSE Connect transit gateway attachment | Write | sse-connect-tgw-attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DeregisterTransitGateway` | Grants permission to deregister a transit gateway from a global network | Write | global-network\* | `aws:ResourceTag/${TagKey}`, `networkmanager:tgwArn` |
| `networkmanager:DescribeGlobalNetworks` | Grants permission to describe global networks | List | global-network | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DisassociateConnectPeer` | Grants permission to disassociate a Connect Peer | Write | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DisassociateContextStore` | Grants permission to disassociate a transit gateway from a context store | Write | context-store\* | `aws:ResourceTag/${TagKey}`, `networkmanager:tgwArn` |
| `networkmanager:DisassociateCustomerGateway` | Grants permission to disassociate a customer gateway from a device | Write | global-network\* | `aws:ResourceTag/${TagKey}`, `networkmanager:cgwArn` |
| `networkmanager:DisassociateLink` | Grants permission to disassociate a link from a device | Write | device\*, global-network\*, link\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:DisassociateNetworkScopePrincipal` | Grants permission to disassociate a principal from a network scope | Write | network-scope\* | `aws:ResourceTag/${TagKey}`, `networkmanager:ManagedBy` |
| `networkmanager:DisassociateTransitGatewayConnectPeer` | Grants permission to disassociate a transit gateway connect peer from a device | Write | global-network\* | `aws:ResourceTag/${TagKey}`, `networkmanager:tgwConnectPeerArn` |
| `networkmanager:ExecuteCoreNetworkChangeSet` | Grants permission to apply changes to the core network | Write | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetConnectAttachment` | Grants permission to retrieve a Connect attachment | Read | attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetConnectPeer` | Grants permission to retrieve a Connect Peer | Read | connect-peer\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetConnectPeerAssociations` | Grants permission to describe Connect Peer associations | Read | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetConnections` | Grants permission to describe connections | List | connection, global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetContextStore` | Grants permission to retrieve a context store | Read | context-store\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetContextStoreAssociation` | Grants permission to retrieve the association between a context store and a transit gateway | Read | context-store\* | `aws:ResourceTag/${TagKey}`, `networkmanager:tgwArn` |
| `networkmanager:GetContextVersion` | Grants permission to retrieve the current context version of a context store | Read | context-store\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetCoreNetwork` | Grants permission to retrieve a core network | Read | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetCoreNetworkChangeEvents` | Grants permission to retrieve a list of core network change events | Read | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetCoreNetworkChangeSet` | Grants permission to retrieve a list of core network change sets | Read | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetCoreNetworkPolicy` | Grants permission to retrieve core network policy | Read | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetCustomerGatewayAssociations` | Grants permission to describe customer gateway associations | List | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetDevices` | Grants permission to describe devices | List | device, global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetDirectConnectGatewayAttachment` | Grants permission to retrieve a Direct Connect gateway attachment | Read | attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetLinkAssociations` | Grants permission to describe link associations | List | device, global-network\*, link | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetLinks` | Grants permission to describe links | List | global-network\*, link | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetNetworkResourceCounts` | Grants permission to return the number of resources for a global network grouped by type | Read | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetNetworkResourceRelationships` | Grants permission to retrieve related resources for a resource within the global network | Read | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetNetworkResources` | Grants permission to retrieve a global network resource | Read | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetNetworkRoutes` | Grants permission to retrieve routes for a route table within the global network | Read | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetNetworkScope` | Grants permission to retrieve a network scope | Read | network-scope\* | `aws:ResourceTag/${TagKey}`, `networkmanager:ManagedBy` |
| `networkmanager:GetNetworkTelemetry` | Grants permission to retrieve network telemetry objects for the global network | Read | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetResourcePolicy` | Grants permission to retrieve a resource policy | Read | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetRouteAnalysis` | Grants permission to retrieve a route analysis configuration and result | Read | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetSiteToSiteVpnAttachment` | Grants permission to retrieve a site-to-site VPN attachment | Read | attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetSites` | Grants permission to describe global networks | List | global-network\*, site | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetSseConnect` | Grants permission to retrieve an SSE Connect | Read | sse-connect\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetSseConnectAttachment` | Grants permission to retrieve an SSE Connect attachment | Read | attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetSseConnectRoutes` | Grants permission to retrieve routes for an SSE Connect in an SSE Region | Read | sse-connect\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetSseConnectTransitGatewayAttachment` | Grants permission to retrieve an SSE Connect transit gateway attachment | Read | sse-connect-tgw-attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetTransitGatewayConnectPeerAssociations` | Grants permission to describe transit gateway connect peer associations | List | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetTransitGatewayPeering` | Grants permission to retrieve a Transit Gateway peering | Read | peering\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetTransitGatewayRegistrations` | Grants permission to describe transit gateway registrations | List | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetTransitGatewayRouteTableAttachment` | Grants permission to retrieve a TGW RTB attachment | Read | attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:GetVpcAttachment` | Grants permission to retrieve a VPC attachment | Read | attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:ListAttachmentNatConfigurations` | Grants permission to list the NAT configurations of attachments | List | attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:ListAttachmentRoutingPolicyAssociations` | Grants permission to list all routing policies associated to core network attachments | List | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:ListAttachments` | Grants permission to describe attachments | List | attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:ListConnectPeers` | Grants permission to describe Connect Peers | List | connect-peer\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:ListContextChanges` | Grants permission to list the resource context changes in a context store since a context version | Read | context-store\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:ListContextStoreAssociations` | Grants permission to list the transit gateway associations of a context store | List | context-store\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:ListContextStores` | Grants permission to list context stores | List | context-store | `aws:ResourceTag/${TagKey}` |
| `networkmanager:ListContexts` | Grants permission to list the resource contexts in a context store | Read | context-store\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:ListCoreNetworkDryRunRoutes` | Grants permission to list core network dry run routes | List | not listed | not listed |
| `networkmanager:ListCoreNetworkPolicyVersions` | Grants permission to list core network policy versions | List | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:ListCoreNetworkPrefixListAssociations` | Grants permission to list core network prefix list associaitons | List | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:ListCoreNetworkRoutingInformation` | Grants permission to list core network routing information | List | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:ListCoreNetworks` | Grants permission to list core networks | List | not listed | not listed |
| `networkmanager:ListNetworkScopePrincipals` | Grants permission to list the principals associated with a network scope | List | network-scope\* | `aws:ResourceTag/${TagKey}`, `networkmanager:ManagedBy` |
| `networkmanager:ListNetworkScopes` | Grants permission to list network scopes | List | network-scope\* | `aws:ResourceTag/${TagKey}`, `networkmanager:ManagedBy` |
| `networkmanager:ListOrganizationServiceAccessStatus` | Grants permission to list organization service access status | List | not listed | not listed |
| `networkmanager:ListPeerings` | Grants permission to describe peerings | List | not listed | not listed |
| `networkmanager:ListSSERegions` | Grants permission to list the Regions available for an SSE vendor | List | not listed | not listed |
| `networkmanager:ListSseConnectTransitGatewayAttachments` | Grants permission to list SSE Connect transit gateway attachments | List | not listed | not listed |
| `networkmanager:ListSseConnects` | Grants permission to list SSE Connects | List | not listed | not listed |
| `networkmanager:ListTagsForResource` | Grants permission to list tags for a Network Manager resource | Read | attachment, connect-peer, connection, context-store, core-network, device, global-network, link, network-scope, peering, site | `aws:ResourceTag/${TagKey}`, `networkmanager:ManagedBy` |
| `networkmanager:PutAttachmentRoutingPolicyLabel` | Grants permission to put an attachment routing policy label | Write | attachment\*, core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:PutCoreNetworkPolicy` | Grants permission to create a core network policy | Write | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:PutResourcePolicy` | Grants permission to create or update a resource policy | Permissions management, Write | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:RegisterTransitGateway` | Grants permission to register a transit gateway to a global network | Write | global-network\* | `aws:ResourceTag/${TagKey}`, `networkmanager:tgwArn` |
| `networkmanager:RejectAttachment` | Grants permission to reject attachment request | Write | attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:RemoveAttachmentRoutingPolicyLabel` | Grants permission to remove an attachment routing policy label | Write | attachment\*, core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:RestoreCoreNetworkPolicyVersion` | Grants permission to restore the core network policy to a previous version | Write | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:StartCoreNetworkPolicyDryRun` | Grants permission to start a core network dry run | Write | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:StartOrganizationServiceAccessUpdate` | Grants permission to start organization service access update | Permissions management, Write | not listed | not listed |
| `networkmanager:StartRouteAnalysis` | Grants permission to start a route analysis and stores analysis configuration | Write | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:TagResource` | Grants permission to tag a Network Manager resource | Tagging, Write | attachment, connect-peer, connection, context-store, core-network, device, global-network, link, network-scope, peering, site, sse-connect, sse-connect-tgw-attachment | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `networkmanager:ManagedBy` |
| `networkmanager:UntagResource` | Grants permission to untag a Network Manager resource | Tagging, Write | attachment, connect-peer, connection, context-store, core-network, device, global-network, link, network-scope, peering, site, sse-connect, sse-connect-tgw-attachment | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `networkmanager:ManagedBy` |
| `networkmanager:UpdateAttachmentNatConfiguration` | Grants permission to update the NAT configuration of an attachment | Write | attachment\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:UpdateConnection` | Grants permission to update a connection | Write | connection\*, global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:UpdateContextStore` | Grants permission to update a context store | Write | context-store\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:UpdateCoreNetwork` | Grants permission to update a core network | Write | core-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:UpdateDevice` | Grants permission to update a device | Write | device\*, global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:UpdateDirectConnectGatewayAttachment` | Grants permission to update a Direct Connect gateway attachment | Write | attachment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `networkmanager:edgeLocations` |
| `networkmanager:UpdateGlobalNetwork` | Grants permission to update a global network | Write | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:UpdateLink` | Grants permission to update a link | Write | global-network\*, link\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:UpdateNetworkResourceMetadata` | Grants permission to add or update metadata key/value pairs on network resource | Write | global-network\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:UpdateNetworkScope` | Grants permission to update a network scope | Write | network-scope\* | `aws:ResourceTag/${TagKey}`, `networkmanager:ManagedBy` |
| `networkmanager:UpdateSite` | Grants permission to update a site | Write | global-network\*, site\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:UpdateSseConnect` | Grants permission to update an SSE Connect | Write | sse-connect\* | `aws:ResourceTag/${TagKey}` |
| `networkmanager:UpdateVpcAttachment` | Grants permission to update a VPC attachment | Write | attachment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `networkmanager:subnetArns` |
| `networkmanager:ListFindings` | Grants permission to list the findings for a network scope | List | network-scope\* | `aws:ResourceTag/${TagKey}`, `networkmanager:ManagedBy` |
| `networkmanager:QueryTopology` | Grants permission to query the network topology of a network scope | Read | network-scope\* | `aws:ResourceTag/${TagKey}`, `networkmanager:ManagedBy` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `attachment` | `arn:${Partition}:networkmanager::${Account}:attachment/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `connect-peer` | `arn:${Partition}:networkmanager::${Account}:connect-peer/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `connection` | `arn:${Partition}:networkmanager::${Account}:connection/${GlobalNetworkId}/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `context-store` | `arn:${Partition}:networkmanager::${Account}:context-store/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `core-network` | `arn:${Partition}:networkmanager::${Account}:core-network/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `device` | `arn:${Partition}:networkmanager::${Account}:device/${GlobalNetworkId}/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `global-network` | `arn:${Partition}:networkmanager::${Account}:global-network/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `link` | `arn:${Partition}:networkmanager::${Account}:link/${GlobalNetworkId}/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `network-scope` | `arn:${Partition}:networkmanager:${Region}:${Account}:network-scope/${ResourceId}` | `aws:ResourceTag/${TagKey}`, `networkmanager:ManagedBy` |
| `peering` | `arn:${Partition}:networkmanager::${Account}:peering/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `site` | `arn:${Partition}:networkmanager::${Account}:site/${GlobalNetworkId}/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `sse-connect` | `arn:${Partition}:networkmanager::${Account}:sse-connect/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `sse-connect-tgw-attachment` | `arn:${Partition}:networkmanager::${Account}:sse-connect-tgw-attachment/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `networkmanager:ManagedBy` | Filters access by the service that manages the network scope | String |
| `networkmanager:cgwArn` | Filters access by which customer gateways can be associated or disassociated | ARN |
| `networkmanager:directConnectGatewayArn` | Filters access by which Direct Connect gateway can be used to a create/update attachment | ARN |
| `networkmanager:edgeLocations` | Filters access by which edge locations can be added or removed from a Direct Connect gateway attachment | ArrayOfString |
| `networkmanager:subnetArns` | Filters access by which VPC subnets can be added or removed from a VPC attachment | ArrayOfARN |
| `networkmanager:tgwArn` | Filters access by which transit gateways can be registered, deregistered, or peered, or associated with or disassociated from a context store | ARN |
| `networkmanager:tgwConnectPeerArn` | Filters access by which transit gateway connect peers can be associated or disassociated | ARN |
| `networkmanager:tgwRtbArn` | Filters access by which Transit Gateway Route Table can be used to create an attachment | ARN |
| `networkmanager:vpcArn` | Filters access by which VPC can be used to a create/update attachment | ARN |
| `networkmanager:vpnConnectionArn` | Filters access by which Site-to-Site VPN can be used to a create/update attachment | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptAttachment` | not listed | `networkmanager:AcceptAttachment` |
| `AssociateConnectPeer` | not listed | `networkmanager:AssociateConnectPeer` |
| `AssociateContextStore` | not listed | `networkmanager:AssociateContextStore` |
| `AssociateCustomerGateway` | not listed | `networkmanager:AssociateCustomerGateway` |
| `AssociateLink` | not listed | `networkmanager:AssociateLink` |
| `AssociateNetworkScopePrincipal` | not listed | `networkmanager:AssociateNetworkScopePrincipal` |
| `AssociateTransitGatewayConnectPeer` | not listed | `networkmanager:AssociateTransitGatewayConnectPeer` |
| `CreateConnectAttachment` | not listed | `networkmanager:CreateConnectAttachment`, `networkmanager:PutAttachmentRoutingPolicyLabel`, `networkmanager:TagResource`, `networkmanager:UpdateAttachmentNatConfiguration` |
| `CreateConnectPeer` | not listed | `networkmanager:CreateConnectPeer`, `networkmanager:TagResource` |
| `CreateConnection` | not listed | `networkmanager:CreateConnection`, `networkmanager:TagResource` |
| `CreateContextStore` | not listed | `networkmanager:CreateContextStore`, `networkmanager:TagResource` |
| `CreateCoreNetwork` | not listed | `networkmanager:CreateCoreNetwork`, `networkmanager:TagResource` |
| `CreateCoreNetworkPrefixListAssociation` | not listed | `networkmanager:CreateCoreNetworkPrefixListAssociation` |
| `CreateDevice` | not listed | `networkmanager:CreateDevice`, `networkmanager:TagResource` |
| `CreateDirectConnectGatewayAttachment` | not listed | `networkmanager:CreateDirectConnectGatewayAttachment`, `networkmanager:PutAttachmentRoutingPolicyLabel`, `networkmanager:TagResource`, `networkmanager:UpdateAttachmentNatConfiguration` |
| `CreateGlobalNetwork` | not listed | `networkmanager:CreateGlobalNetwork`, `networkmanager:TagResource` |
| `CreateLink` | not listed | `networkmanager:CreateLink`, `networkmanager:TagResource` |
| `CreateNetworkScope` | not listed | `networkmanager:CreateNetworkScope`, `networkmanager:TagResource` |
| `CreateSite` | not listed | `networkmanager:CreateSite`, `networkmanager:TagResource` |
| `CreateSiteToSiteVpnAttachment` | not listed | `networkmanager:CreateSiteToSiteVpnAttachment`, `networkmanager:PutAttachmentRoutingPolicyLabel`, `networkmanager:TagResource`, `networkmanager:UpdateAttachmentNatConfiguration` |
| `CreateSseConnect` | not listed | `networkmanager:CreateSseConnect`, `networkmanager:TagResource` |
| `CreateSseConnectTransitGatewayAttachment` | not listed | `networkmanager:CreateSseConnectTransitGatewayAttachment`, `networkmanager:TagResource` |
| `CreateTransitGatewayPeering` | not listed | `networkmanager:CreateTransitGatewayPeering`, `networkmanager:TagResource` |
| `CreateTransitGatewayRouteTableAttachment` | not listed | `networkmanager:CreateTransitGatewayRouteTableAttachment`, `networkmanager:PutAttachmentRoutingPolicyLabel`, `networkmanager:TagResource` |
| `CreateVpcAttachment` | not listed | `networkmanager:CreateVpcAttachment`, `networkmanager:PutAttachmentRoutingPolicyLabel`, `networkmanager:TagResource`, `networkmanager:UpdateAttachmentNatConfiguration` |
| `DeleteAttachment` | not listed | `networkmanager:DeleteAttachment` |
| `DeleteConnectPeer` | not listed | `networkmanager:DeleteConnectPeer` |
| `DeleteConnection` | not listed | `networkmanager:DeleteConnection` |
| `DeleteContextStore` | not listed | `networkmanager:DeleteContextStore` |
| `DeleteCoreNetwork` | not listed | `networkmanager:DeleteCoreNetwork` |
| `DeleteCoreNetworkPolicyVersion` | not listed | `networkmanager:DeleteCoreNetworkPolicyVersion` |
| `DeleteCoreNetworkPrefixListAssociation` | not listed | `networkmanager:DeleteCoreNetworkPrefixListAssociation` |
| `DeleteDevice` | not listed | `networkmanager:DeleteDevice` |
| `DeleteGlobalNetwork` | not listed | `networkmanager:DeleteGlobalNetwork` |
| `DeleteLink` | not listed | `networkmanager:DeleteLink` |
| `DeleteNetworkScope` | not listed | `networkmanager:DeleteNetworkScope` |
| `DeletePeering` | not listed | `networkmanager:DeletePeering` |
| `DeleteResourcePolicy` | not listed | `networkmanager:DeleteResourcePolicy` |
| `DeleteSite` | not listed | `networkmanager:DeleteSite` |
| `DeleteSseConnect` | not listed | `networkmanager:DeleteSseConnect` |
| `DeleteSseConnectTransitGatewayAttachment` | not listed | `networkmanager:DeleteSseConnectTransitGatewayAttachment` |
| `DeregisterTransitGateway` | not listed | `networkmanager:DeregisterTransitGateway` |
| `DescribeGlobalNetworks` | not listed | `networkmanager:DescribeGlobalNetworks` |
| `DisassociateConnectPeer` | not listed | `networkmanager:DisassociateConnectPeer` |
| `DisassociateContextStore` | not listed | `networkmanager:DisassociateContextStore` |
| `DisassociateCustomerGateway` | not listed | `networkmanager:DisassociateCustomerGateway` |
| `DisassociateLink` | not listed | `networkmanager:DisassociateLink` |
| `DisassociateNetworkScopePrincipal` | not listed | `networkmanager:DisassociateNetworkScopePrincipal` |
| `DisassociateTransitGatewayConnectPeer` | not listed | `networkmanager:DisassociateTransitGatewayConnectPeer` |
| `ExecuteCoreNetworkChangeSet` | not listed | `networkmanager:ExecuteCoreNetworkChangeSet` |
| `GetConnectAttachment` | not listed | `networkmanager:GetConnectAttachment` |
| `GetConnectPeer` | not listed | `networkmanager:GetConnectPeer` |
| `GetConnectPeerAssociations` | not listed | `networkmanager:GetConnectPeerAssociations` |
| `GetConnections` | not listed | `networkmanager:GetConnections` |
| `GetContextStore` | not listed | `networkmanager:GetContextStore` |
| `GetContextStoreAssociation` | not listed | `networkmanager:GetContextStoreAssociation` |
| `GetContextVersion` | not listed | `networkmanager:GetContextVersion` |
| `GetCoreNetwork` | not listed | `networkmanager:GetCoreNetwork` |
| `GetCoreNetworkChangeEvents` | not listed | `networkmanager:GetCoreNetworkChangeEvents` |
| `GetCoreNetworkChangeSet` | not listed | `networkmanager:GetCoreNetworkChangeSet` |
| `GetCoreNetworkPolicy` | not listed | `networkmanager:GetCoreNetworkPolicy` |
| `GetCustomerGatewayAssociations` | not listed | `networkmanager:GetCustomerGatewayAssociations` |
| `GetDevices` | not listed | `networkmanager:GetDevices` |
| `GetDirectConnectGatewayAttachment` | not listed | `networkmanager:GetDirectConnectGatewayAttachment` |
| `GetLinkAssociations` | not listed | `networkmanager:GetLinkAssociations` |
| `GetLinks` | not listed | `networkmanager:GetLinks` |
| `GetNetworkResourceCounts` | not listed | `networkmanager:GetNetworkResourceCounts` |
| `GetNetworkResourceRelationships` | not listed | `networkmanager:GetNetworkResourceRelationships` |
| `GetNetworkResources` | not listed | `networkmanager:GetNetworkResources` |
| `GetNetworkRoutes` | not listed | `networkmanager:GetNetworkRoutes` |
| `GetNetworkScope` | not listed | `networkmanager:GetNetworkScope` |
| `GetNetworkTelemetry` | not listed | `networkmanager:GetNetworkTelemetry` |
| `GetResourcePolicy` | not listed | `networkmanager:GetResourcePolicy` |
| `GetRouteAnalysis` | not listed | `networkmanager:GetRouteAnalysis` |
| `GetSiteToSiteVpnAttachment` | not listed | `networkmanager:GetSiteToSiteVpnAttachment` |
| `GetSites` | not listed | `networkmanager:GetSites` |
| `GetSseConnect` | not listed | `networkmanager:GetSseConnect`, `networkmanager:ListTagsForResource` |
| `GetSseConnectAttachment` | not listed | `networkmanager:GetSseConnectAttachment` |
| `GetSseConnectRoutes` | not listed | `networkmanager:GetSseConnectRoutes` |
| `GetSseConnectTransitGatewayAttachment` | not listed | `networkmanager:GetSseConnectTransitGatewayAttachment`, `networkmanager:ListTagsForResource` |
| `GetTransitGatewayConnectPeerAssociations` | not listed | `networkmanager:GetTransitGatewayConnectPeerAssociations` |
| `GetTransitGatewayPeering` | not listed | `networkmanager:GetTransitGatewayPeering` |
| `GetTransitGatewayRegistrations` | not listed | `networkmanager:GetTransitGatewayRegistrations` |
| `GetTransitGatewayRouteTableAttachment` | not listed | `networkmanager:GetTransitGatewayRouteTableAttachment` |
| `GetVpcAttachment` | not listed | `networkmanager:GetVpcAttachment` |
| `ListAttachmentNatConfigurations` | not listed | `networkmanager:ListAttachmentNatConfigurations` |
| `ListAttachmentRoutingPolicyAssociations` | not listed | `networkmanager:ListAttachmentRoutingPolicyAssociations` |
| `ListAttachments` | not listed | `networkmanager:ListAttachments` |
| `ListConnectPeers` | not listed | `networkmanager:ListConnectPeers` |
| `ListContextChanges` | not listed | `networkmanager:ListContextChanges` |
| `ListContextStoreAssociations` | not listed | `networkmanager:ListContextStoreAssociations` |
| `ListContextStores` | not listed | `networkmanager:ListContextStores` |
| `ListContexts` | not listed | `networkmanager:ListContexts` |
| `ListCoreNetworkDryRunRoutes` | not listed | `networkmanager:ListCoreNetworkDryRunRoutes` |
| `ListCoreNetworkPolicyVersions` | not listed | `networkmanager:ListCoreNetworkPolicyVersions` |
| `ListCoreNetworkPrefixListAssociations` | not listed | `networkmanager:ListCoreNetworkPrefixListAssociations` |
| `ListCoreNetworkRoutingInformation` | not listed | `networkmanager:ListCoreNetworkRoutingInformation` |
| `ListCoreNetworks` | not listed | `networkmanager:ListCoreNetworks` |
| `ListNetworkScopePrincipals` | not listed | `networkmanager:ListNetworkScopePrincipals` |
| `ListNetworkScopes` | not listed | `networkmanager:ListNetworkScopes` |
| `ListOrganizationServiceAccessStatus` | not listed | `networkmanager:ListOrganizationServiceAccessStatus` |
| `ListPeerings` | not listed | `networkmanager:ListPeerings` |
| `ListSSERegions` | not listed | `networkmanager:ListSSERegions` |
| `ListSseConnectTransitGatewayAttachments` | not listed | `networkmanager:ListSseConnectTransitGatewayAttachments`, `networkmanager:ListTagsForResource` |
| `ListSseConnects` | not listed | `networkmanager:ListSseConnects`, `networkmanager:ListTagsForResource` |
| `ListTagsForResource` | not listed | `networkmanager:ListTagsForResource` |
| `PutAttachmentRoutingPolicyLabel` | not listed | `networkmanager:PutAttachmentRoutingPolicyLabel` |
| `PutCoreNetworkPolicy` | not listed | `networkmanager:PutCoreNetworkPolicy` |
| `PutResourcePolicy` | not listed | `networkmanager:PutResourcePolicy` |
| `RegisterTransitGateway` | not listed | `networkmanager:RegisterTransitGateway` |
| `RejectAttachment` | not listed | `networkmanager:RejectAttachment` |
| `RemoveAttachmentRoutingPolicyLabel` | not listed | `networkmanager:RemoveAttachmentRoutingPolicyLabel` |
| `RestoreCoreNetworkPolicyVersion` | not listed | `networkmanager:RestoreCoreNetworkPolicyVersion` |
| `StartCoreNetworkPolicyDryRun` | not listed | `networkmanager:StartCoreNetworkPolicyDryRun` |
| `StartOrganizationServiceAccessUpdate` | not listed | `networkmanager:StartOrganizationServiceAccessUpdate` |
| `StartRouteAnalysis` | not listed | `networkmanager:StartRouteAnalysis` |
| `TagResource` | not listed | `networkmanager:TagResource` |
| `UntagResource` | not listed | `networkmanager:UntagResource` |
| `UpdateAttachmentNatConfiguration` | not listed | `networkmanager:UpdateAttachmentNatConfiguration` |
| `UpdateConnection` | not listed | `networkmanager:UpdateConnection` |
| `UpdateContextStore` | not listed | `networkmanager:UpdateContextStore` |
| `UpdateCoreNetwork` | not listed | `networkmanager:UpdateCoreNetwork` |
| `UpdateDevice` | not listed | `networkmanager:UpdateDevice` |
| `UpdateDirectConnectGatewayAttachment` | not listed | `networkmanager:UpdateDirectConnectGatewayAttachment` |
| `UpdateGlobalNetwork` | not listed | `networkmanager:UpdateGlobalNetwork` |
| `UpdateLink` | not listed | `networkmanager:UpdateLink` |
| `UpdateNetworkResourceMetadata` | not listed | `networkmanager:UpdateNetworkResourceMetadata` |
| `UpdateNetworkScope` | not listed | `networkmanager:UpdateNetworkScope` |
| `UpdateSite` | not listed | `networkmanager:UpdateSite` |
| `UpdateSseConnect` | not listed | `networkmanager:ListTagsForResource`, `networkmanager:UpdateSseConnect` |
| `UpdateVpcAttachment` | not listed | `networkmanager:UpdateVpcAttachment` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmanager.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/network-manager/latest/tgwnm/nm-security-iam.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/network-manager/latest/tgwnm/nm-security-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 201-236 the Markdown twin wraps 10 placeholder values of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 131 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)

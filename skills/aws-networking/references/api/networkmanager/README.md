# AWS Network Manager API (networkmanager)

| Name | Description | Path |
|---|---|---|
| `AcceptAttachment` | Accepts a core network attachment request. | [operations-1.md](operations-1.md#acceptattachment) |
| `AssociateConnectPeer` | Associates a core network Connect peer with a device and optionally, with a link. | [operations-1.md](operations-1.md#associateconnectpeer) |
| `AssociateContextStore` | Associates a transit gateway with a context store. | [operations-1.md](operations-1.md#associatecontextstore) |
| `AssociateCustomerGateway` | Associates a customer gateway with a device and optionally, with a link. | [operations-1.md](operations-1.md#associatecustomergateway) |
| `AssociateLink` | Associates a link to a device. | [operations-1.md](operations-1.md#associatelink) |
| `AssociateNetworkScopePrincipal` | Associates an AWS account with a network scope as a principal. | [operations-3.md](operations-3.md#associatenetworkscopeprincipal) |
| `AssociateTransitGatewayConnectPeer` | Associates a transit gateway Connect peer with a device, and optionally, with a link. | [operations-1.md](operations-1.md#associatetransitgatewayconnectpeer) |
| `CreateConnectAttachment` | Creates a core network Connect attachment from a specified core network attachment. | [operations-1.md](operations-1.md#createconnectattachment) |
| `CreateConnectPeer` | Creates a core network Connect peer for a specified core network connect attachment between a core network and an ... | [operations-1.md](operations-1.md#createconnectpeer) |
| `CreateConnection` | Creates a connection between two devices. | [operations-1.md](operations-1.md#createconnection) |
| `CreateContextStore` | Creates a context store in a global network. | [operations-1.md](operations-1.md#createcontextstore) |
| `CreateCoreNetwork` | Creates a core network as part of your global network, and optionally, with a core network policy. | [operations-1.md](operations-1.md#createcorenetwork) |
| `CreateCoreNetworkPrefixListAssociation` | Creates an association between a core network and a prefix list for routing control. | [operations-1.md](operations-1.md#createcorenetworkprefixlistassociation) |
| `CreateDevice` | Creates a new device in a global network. | [operations-1.md](operations-1.md#createdevice) |
| `CreateDirectConnectGatewayAttachment` | Creates an Amazon Web Services Direct Connect gateway attachment | [operations-1.md](operations-1.md#createdirectconnectgatewayattachment) |
| `CreateGlobalNetwork` | Creates a new, empty global network. | [operations-1.md](operations-1.md#createglobalnetwork) |
| `CreateLink` | Creates a new link for a specified site. | [operations-1.md](operations-1.md#createlink) |
| `CreateNetworkScope` | Creates a network scope for AWS Ops Agent for networking. | [operations-3.md](operations-3.md#createnetworkscope) |
| `CreateSite` | Creates a new site in a global network. | [operations-1.md](operations-1.md#createsite) |
| `CreateSiteToSiteVpnAttachment` | Creates an Amazon Web Services site-to-site VPN attachment on an edge location of a core network. | [operations-1.md](operations-1.md#createsitetositevpnattachment) |
| `CreateSseConnect` | Creates an Amazon VPC SSE connect (SSE connect). | [operations-1.md](operations-1.md#createsseconnect) |
| `CreateSseConnectAttachment` | Creates an attachment between an SSE connect and a Cloud WAN core network. | [operations-1.md](operations-1.md#createsseconnectattachment) |
| `CreateSseConnectTransitGatewayAttachment` | Creates an attachment between an SSE connect and a transit gateway. | [operations-1.md](operations-1.md#createsseconnecttransitgatewayattachment) |
| `CreateTransitGatewayPeering` | Creates a transit gateway peering connection. | [operations-1.md](operations-1.md#createtransitgatewaypeering) |
| `CreateTransitGatewayRouteTableAttachment` | Creates a transit gateway route table attachment. | [operations-1.md](operations-1.md#createtransitgatewayroutetableattachment) |
| `CreateVpcAttachment` | Creates a VPC attachment on an edge location of a core network. | [operations-1.md](operations-1.md#createvpcattachment) |
| `DeleteAttachment` | Deletes an attachment. | [operations-1.md](operations-1.md#deleteattachment) |
| `DeleteConnectPeer` | Deletes a Connect peer. | [operations-1.md](operations-1.md#deleteconnectpeer) |
| `DeleteConnection` | Deletes the specified connection in your global network. | [operations-1.md](operations-1.md#deleteconnection) |
| `DeleteContextStore` | Deletes a context store. | [operations-1.md](operations-1.md#deletecontextstore) |
| `DeleteCoreNetwork` | Deletes a core network along with all core network policies. | [operations-1.md](operations-1.md#deletecorenetwork) |
| `DeleteCoreNetworkPolicyVersion` | Deletes a policy version from a core network. | [operations-1.md](operations-1.md#deletecorenetworkpolicyversion) |
| `DeleteCoreNetworkPrefixListAssociation` | Deletes an association between a core network and a prefix list. | [operations-1.md](operations-1.md#deletecorenetworkprefixlistassociation) |
| `DeleteDevice` | Deletes an existing device. | [operations-1.md](operations-1.md#deletedevice) |
| `DeleteGlobalNetwork` | Deletes an existing global network. | [operations-1.md](operations-1.md#deleteglobalnetwork) |
| `DeleteLink` | Deletes an existing link. | [operations-1.md](operations-1.md#deletelink) |
| `DeleteNetworkScope` | Deletes a network scope. | [operations-3.md](operations-3.md#deletenetworkscope) |
| `DeletePeering` | Deletes an existing peering connection. | [operations-1.md](operations-1.md#deletepeering) |
| `DeleteResourcePolicy` | Deletes a resource policy for the specified resource. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteSite` | Deletes an existing site. | [operations-1.md](operations-1.md#deletesite) |
| `DeleteSseConnect` | Deletes an SSE connect. | [operations-1.md](operations-1.md#deletesseconnect) |
| `DeleteSseConnectTransitGatewayAttachment` | Deletes an SSE connect transit gateway attachment. | [operations-1.md](operations-1.md#deletesseconnecttransitgatewayattachment) |
| `DeregisterTransitGateway` | Deregisters a transit gateway from your global network. | [operations-1.md](operations-1.md#deregistertransitgateway) |
| `DescribeGlobalNetworks` | Describes one or more global networks. | [operations-1.md](operations-1.md#describeglobalnetworks) |
| `DisassociateConnectPeer` | Disassociates a core network Connect peer from a device and a link. | [operations-1.md](operations-1.md#disassociateconnectpeer) |
| `DisassociateContextStore` | Disassociates a transit gateway from a context store. | [operations-1.md](operations-1.md#disassociatecontextstore) |
| `DisassociateCustomerGateway` | Disassociates a customer gateway from a device and a link. | [operations-1.md](operations-1.md#disassociatecustomergateway) |
| `DisassociateLink` | Disassociates an existing device from a link. | [operations-1.md](operations-1.md#disassociatelink) |
| `DisassociateNetworkScopePrincipal` | Disassociates a principal from a network scope. | [operations-3.md](operations-3.md#disassociatenetworkscopeprincipal) |
| `DisassociateTransitGatewayConnectPeer` | Disassociates a transit gateway Connect peer from a device and link. | [operations-1.md](operations-1.md#disassociatetransitgatewayconnectpeer) |
| `ExecuteCoreNetworkChangeSet` | Executes a change set on your core network. | [operations-1.md](operations-1.md#executecorenetworkchangeset) |
| `GetConnectAttachment` | Returns information about a core network Connect attachment. | [operations-1.md](operations-1.md#getconnectattachment) |
| `GetConnectPeer` | Returns information about a core network Connect peer. | [operations-1.md](operations-1.md#getconnectpeer) |
| `GetConnectPeerAssociations` | Returns information about a core network Connect peer associations. | [operations-1.md](operations-1.md#getconnectpeerassociations) |
| `GetConnections` | Gets information about one or more of your connections in a global network. | [operations-1.md](operations-1.md#getconnections) |
| `GetContextStore` | Returns information about a context store. | [operations-1.md](operations-1.md#getcontextstore) |
| `GetContextStoreAssociation` | Returns information about the association between a context store and a transit gateway. | [operations-1.md](operations-1.md#getcontextstoreassociation) |
| `GetContextVersion` | Returns the current version of the context entries of a context store. | [operations-2.md](operations-2.md#getcontextversion) |
| `GetCoreNetwork` | Returns information about the LIVE policy for a core network. | [operations-2.md](operations-2.md#getcorenetwork) |
| `GetCoreNetworkChangeEvents` | Returns information about a core network change event. | [operations-2.md](operations-2.md#getcorenetworkchangeevents) |
| `GetCoreNetworkChangeSet` | Returns a change set between the LIVE core network policy and a submitted policy. | [operations-2.md](operations-2.md#getcorenetworkchangeset) |
| `GetCoreNetworkPolicy` | Returns details about a core network policy. | [operations-2.md](operations-2.md#getcorenetworkpolicy) |
| `GetCustomerGatewayAssociations` | Gets the association information for customer gateways that are associated with devices and links in your global ... | [operations-2.md](operations-2.md#getcustomergatewayassociations) |
| `GetDevices` | Gets information about one or more of your devices in a global network. | [operations-2.md](operations-2.md#getdevices) |
| `GetDirectConnectGatewayAttachment` | Returns information about a specific Amazon Web Services Direct Connect gateway attachment. | [operations-2.md](operations-2.md#getdirectconnectgatewayattachment) |
| `GetLinkAssociations` | Gets the link associations for a device or a link. | [operations-2.md](operations-2.md#getlinkassociations) |
| `GetLinks` | Gets information about one or more links in a specified global network. | [operations-2.md](operations-2.md#getlinks) |
| `GetNetworkResourceCounts` | Gets the count of network resources, by resource type, for the specified global network. | [operations-2.md](operations-2.md#getnetworkresourcecounts) |
| `GetNetworkResourceRelationships` | Gets the network resource relationships for the specified global network. | [operations-2.md](operations-2.md#getnetworkresourcerelationships) |
| `GetNetworkResources` | Describes the network resources for the specified global network. | [operations-2.md](operations-2.md#getnetworkresources) |
| `GetNetworkRoutes` | Gets the network routes of the specified global network. | [operations-2.md](operations-2.md#getnetworkroutes) |
| `GetNetworkScope` | Returns information about a network scope. | [operations-3.md](operations-3.md#getnetworkscope) |
| `GetNetworkTelemetry` | Gets the network telemetry of the specified global network. | [operations-2.md](operations-2.md#getnetworktelemetry) |
| `GetResourcePolicy` | Returns information about a resource policy. | [operations-2.md](operations-2.md#getresourcepolicy) |
| `GetRouteAnalysis` | Gets information about the specified route analysis. | [operations-2.md](operations-2.md#getrouteanalysis) |
| `GetSiteToSiteVpnAttachment` | Returns information about a site-to-site VPN attachment. | [operations-2.md](operations-2.md#getsitetositevpnattachment) |
| `GetSites` | Gets information about one or more of your sites in a global network. | [operations-2.md](operations-2.md#getsites) |
| `GetSseConnect` | Returns information about an SSE connect, including its state, link status, Regions, and peer health. | [operations-2.md](operations-2.md#getsseconnect) |
| `GetSseConnectAttachment` | Returns information about an attachment between an SSE connect and a Cloud WAN core network. | [operations-2.md](operations-2.md#getsseconnectattachment) |
| `GetSseConnectRoutes` | Lists the routes of an SSE connect in a Region. | [operations-2.md](operations-2.md#getsseconnectroutes) |
| `GetSseConnectTransitGatewayAttachment` | Returns information about an SSE connect transit gateway attachment, including the ID of the underlying transit gateway ... | [operations-2.md](operations-2.md#getsseconnecttransitgatewayattachment) |
| `GetTransitGatewayConnectPeerAssociations` | Gets information about one or more of your transit gateway Connect peer associations in a global network. | [operations-2.md](operations-2.md#gettransitgatewayconnectpeerassociations) |
| `GetTransitGatewayPeering` | Returns information about a transit gateway peer. | [operations-2.md](operations-2.md#gettransitgatewaypeering) |
| `GetTransitGatewayRegistrations` | Gets information about the transit gateway registrations in a specified global network. | [operations-2.md](operations-2.md#gettransitgatewayregistrations) |
| `GetTransitGatewayRouteTableAttachment` | Returns information about a transit gateway route table attachment. | [operations-2.md](operations-2.md#gettransitgatewayroutetableattachment) |
| `GetVpcAttachment` | Returns information about a VPC attachment. | [operations-2.md](operations-2.md#getvpcattachment) |
| `ListAttachmentNatConfigurations` | Returns the NAT configurations of core network attachments. | [operations-2.md](operations-2.md#listattachmentnatconfigurations) |
| `ListAttachmentRoutingPolicyAssociations` | Lists the routing policy associations for attachments in a core network. | [operations-2.md](operations-2.md#listattachmentroutingpolicyassociations) |
| `ListAttachments` | Returns a list of core network attachments. | [operations-2.md](operations-2.md#listattachments) |
| `ListConnectPeers` | Returns a list of core network Connect peers. | [operations-2.md](operations-2.md#listconnectpeers) |
| `ListContextChanges` | Returns the context entries that were added to or removed from a context store after the specified version. | [operations-2.md](operations-2.md#listcontextchanges) |
| `ListContextStoreAssociations` | Returns the transit gateway associations of a context store. | [operations-2.md](operations-2.md#listcontextstoreassociations) |
| `ListContextStores` | Returns the context stores in your account. | [operations-2.md](operations-2.md#listcontextstores) |
| `ListContexts` | Returns the context entries of a context store, and the version of the context entries. | [operations-2.md](operations-2.md#listcontexts) |
| `ListCoreNetworkDryRunRoutes` | Returns the routes that a core network policy version produces in a segment or network function group at an edge ... | [operations-3.md](operations-3.md#listcorenetworkdryrunroutes) |
| `ListCoreNetworkPolicyVersions` | Returns a list of core network policy versions. | [operations-2.md](operations-2.md#listcorenetworkpolicyversions) |
| `ListCoreNetworkPrefixListAssociations` | Lists the prefix list associations for a core network. | [operations-2.md](operations-2.md#listcorenetworkprefixlistassociations) |
| `ListCoreNetworkRoutingInformation` | Lists routing information for a core network, including routes and their attributes. | [operations-2.md](operations-2.md#listcorenetworkroutinginformation) |
| `ListCoreNetworks` | Returns a list of owned and shared core networks. | [operations-2.md](operations-2.md#listcorenetworks) |
| `ListNetworkScopePrincipals` | Lists the principals associated with a network scope. | [operations-3.md](operations-3.md#listnetworkscopeprincipals) |
| `ListNetworkScopes` | Lists the network scopes owned by your AWS account in the current Region. | [operations-3.md](operations-3.md#listnetworkscopes) |
| `ListOrganizationServiceAccessStatus` | Gets the status of the Service Linked Role (SLR) deployment for the accounts in a given Amazon Web Services ... | [operations-2.md](operations-2.md#listorganizationserviceaccessstatus) |
| `ListPeerings` | Lists the peerings for a core network. | [operations-2.md](operations-2.md#listpeerings) |
| `ListSSERegions` | Lists the Regions where an SSE provider is available. | [operations-2.md](operations-2.md#listsseregions) |
| `ListSseConnectTransitGatewayAttachments` | Lists the SSE connect transit gateway attachments in your account. | [operations-2.md](operations-2.md#listsseconnecttransitgatewayattachments) |
| `ListSseConnects` | Lists the SSE connects in your account. | [operations-2.md](operations-2.md#listsseconnects) |
| `ListTagsForResource` | Lists the tags for a specified resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `PutAttachmentRoutingPolicyLabel` | Applies a routing policy label to an attachment for traffic routing decisions. | [operations-2.md](operations-2.md#putattachmentroutingpolicylabel) |
| `PutCoreNetworkPolicy` | Creates a new, immutable version of a core network policy. | [operations-2.md](operations-2.md#putcorenetworkpolicy) |
| `PutResourcePolicy` | Creates or updates a resource policy. | [operations-3.md](operations-3.md#putresourcepolicy) |
| `RegisterTransitGateway` | Registers a transit gateway in your global network. | [operations-3.md](operations-3.md#registertransitgateway) |
| `RejectAttachment` | Rejects a core network attachment request. | [operations-3.md](operations-3.md#rejectattachment) |
| `RemoveAttachmentRoutingPolicyLabel` | Removes a routing policy label from an attachment. | [operations-3.md](operations-3.md#removeattachmentroutingpolicylabel) |
| `RestoreCoreNetworkPolicyVersion` | Restores a previous policy version as a new, immutable version of a core network policy. | [operations-3.md](operations-3.md#restorecorenetworkpolicyversion) |
| `StartCoreNetworkPolicyDryRun` | Starts a dry run of a core network policy version. | [operations-3.md](operations-3.md#startcorenetworkpolicydryrun) |
| `StartOrganizationServiceAccessUpdate` | Enables the Network Manager service for an Amazon Web Services Organization. | [operations-3.md](operations-3.md#startorganizationserviceaccessupdate) |
| `StartRouteAnalysis` | Starts analyzing the routing path between the specified source and destination. | [operations-3.md](operations-3.md#startrouteanalysis) |
| `TagResource` | Tags a specified resource. | [operations-3.md](operations-3.md#tagresource) |
| `UntagResource` | Removes tags from a specified resource. | [operations-3.md](operations-3.md#untagresource) |
| `UpdateAttachmentNatConfiguration` | Updates the NAT configuration of a core network attachment. | [operations-3.md](operations-3.md#updateattachmentnatconfiguration) |
| `UpdateConnection` | Updates the information for an existing connection. | [operations-3.md](operations-3.md#updateconnection) |
| `UpdateContextStore` | Updates the description of a context store. | [operations-3.md](operations-3.md#updatecontextstore) |
| `UpdateCoreNetwork` | Updates the description of a core network. | [operations-3.md](operations-3.md#updatecorenetwork) |
| `UpdateDevice` | Updates the details for an existing device. | [operations-3.md](operations-3.md#updatedevice) |
| `UpdateDirectConnectGatewayAttachment` | Updates the edge locations associated with an Amazon Web Services Direct Connect gateway attachment. | [operations-3.md](operations-3.md#updatedirectconnectgatewayattachment) |
| `UpdateGlobalNetwork` | Updates an existing global network. | [operations-3.md](operations-3.md#updateglobalnetwork) |
| `UpdateLink` | Updates the details for an existing link. | [operations-3.md](operations-3.md#updatelink) |
| `UpdateNetworkResourceMetadata` | Updates the resource metadata for the specified global network. | [operations-3.md](operations-3.md#updatenetworkresourcemetadata) |
| `UpdateNetworkScope` | Updates the name or the Regions of a network scope. | [operations-3.md](operations-3.md#updatenetworkscope) |
| `UpdateSite` | Updates the information for an existing site. | [operations-3.md](operations-3.md#updatesite) |
| `UpdateSseConnect` | Updates the description or the Regions of an SSE connect. | [operations-3.md](operations-3.md#updatesseconnect) |
| `UpdateVpcAttachment` | Updates a VPC attachment. | [operations-3.md](operations-3.md#updatevpcattachment) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `networkmanager`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `networkmanager`. | [shapes-2.md](shapes-2.md) |

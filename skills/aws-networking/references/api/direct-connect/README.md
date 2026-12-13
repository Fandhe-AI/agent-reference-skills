# AWS Direct Connect API (direct-connect)

| Name | Description | Path |
|---|---|---|
| `AcceptDirectConnectGatewayAssociationProposal` | Accepts a proposal request to attach a virtual private gateway or transit gateway to a Direct Connect gateway. | [operations-1.md](operations-1.md#acceptdirectconnectgatewayassociationproposal) |
| `AllocateConnectionOnInterconnect` | Creates a hosted connection on an interconnect. | [operations-1.md](operations-1.md#allocateconnectiononinterconnect) |
| `AllocateHostedConnection` | Creates a hosted connection on the specified interconnect or a link aggregation group (LAG) of interconnects. | [operations-1.md](operations-1.md#allocatehostedconnection) |
| `AllocatePrivateVirtualInterface` | Provisions a private virtual interface to be owned by the specified Amazon Web Services account. | [operations-1.md](operations-1.md#allocateprivatevirtualinterface) |
| `AllocatePublicVirtualInterface` | Provisions a public virtual interface to be owned by the specified Amazon Web Services account. | [operations-1.md](operations-1.md#allocatepublicvirtualinterface) |
| `AllocateTransitVirtualInterface` | Provisions a transit virtual interface to be owned by the specified Amazon Web Services account. | [operations-1.md](operations-1.md#allocatetransitvirtualinterface) |
| `AssociateConnectionWithLag` | Associates an existing connection with a link aggregation group (LAG). | [operations-1.md](operations-1.md#associateconnectionwithlag) |
| `AssociateConnectionsToResiliencyGroup` | Associates one or more connections with the specified resiliency group. | [operations-1.md](operations-1.md#associateconnectionstoresiliencygroup) |
| `AssociateHostedConnection` | Associates a hosted connection and its virtual interfaces with a link aggregation group (LAG) or interconnect. | [operations-1.md](operations-1.md#associatehostedconnection) |
| `AssociateMacSecKey` | Associates a MAC Security (MACsec) Connection Key Name (CKN)/ Connectivity Association Key (CAK) pair with a Direct ... | [operations-1.md](operations-1.md#associatemacseckey) |
| `AssociateVirtualInterface` | Associates a virtual interface with a specified link aggregation group (LAG) or connection. | [operations-1.md](operations-1.md#associatevirtualinterface) |
| `ConfirmConnection` | Confirms the creation of the specified hosted connection on an interconnect. | [operations-1.md](operations-1.md#confirmconnection) |
| `ConfirmCustomerAgreement` | The confirmation of the terms of agreement when creating the connection/link aggregation group (LAG). | [operations-1.md](operations-1.md#confirmcustomeragreement) |
| `ConfirmPrivateVirtualInterface` | Accepts ownership of a private virtual interface created by another Amazon Web Services account. | [operations-1.md](operations-1.md#confirmprivatevirtualinterface) |
| `ConfirmPublicVirtualInterface` | Accepts ownership of a public virtual interface created by another Amazon Web Services account. | [operations-1.md](operations-1.md#confirmpublicvirtualinterface) |
| `ConfirmTransitVirtualInterface` | Accepts ownership of a transit virtual interface created by another Amazon Web Services account. | [operations-1.md](operations-1.md#confirmtransitvirtualinterface) |
| `CreateBGPPeer` | Creates a BGP peer on the specified virtual interface. | [operations-1.md](operations-1.md#createbgppeer) |
| `CreateConnection` | Creates a connection between a customer network and a specific Direct Connect location. | [operations-1.md](operations-1.md#createconnection) |
| `CreateDirectConnectGateway` | Creates a Direct Connect gateway, which is an intermediate object that enables you to connect a set of virtual ... | [operations-1.md](operations-1.md#createdirectconnectgateway) |
| `CreateDirectConnectGatewayAssociation` | Creates an association between a Direct Connect gateway and a virtual private gateway. | [operations-1.md](operations-1.md#createdirectconnectgatewayassociation) |
| `CreateDirectConnectGatewayAssociationProposal` | Creates a proposal to associate the specified virtual private gateway or transit gateway with the specified Direct ... | [operations-1.md](operations-1.md#createdirectconnectgatewayassociationproposal) |
| `CreateInterconnect` | Creates an interconnect between an Direct Connect Partner's network and a specific Direct Connect location. | [operations-1.md](operations-1.md#createinterconnect) |
| `CreateLag` | Creates a link aggregation group (LAG) with the specified number of bundled physical dedicated connections between the ... | [operations-1.md](operations-1.md#createlag) |
| `CreatePrivateVirtualInterface` | Creates a private virtual interface. | [operations-1.md](operations-1.md#createprivatevirtualinterface) |
| `CreatePublicVirtualInterface` | Creates a public virtual interface. | [operations-1.md](operations-1.md#createpublicvirtualinterface) |
| `CreateResiliencyGroup` | Creates a resiliency group. | [operations-1.md](operations-1.md#createresiliencygroup) |
| `CreateTransitVirtualInterface` | Creates a transit virtual interface. | [operations-1.md](operations-1.md#createtransitvirtualinterface) |
| `DeleteBGPPeer` | Deletes the specified BGP peer on the specified virtual interface with the specified customer address and ASN. | [operations-1.md](operations-1.md#deletebgppeer) |
| `DeleteConnection` | Deletes the specified connection. | [operations-1.md](operations-1.md#deleteconnection) |
| `DeleteDirectConnectGateway` | Deletes the specified Direct Connect gateway. | [operations-1.md](operations-1.md#deletedirectconnectgateway) |
| `DeleteDirectConnectGatewayAssociation` | Deletes the association between the specified Direct Connect gateway and virtual private gateway. | [operations-1.md](operations-1.md#deletedirectconnectgatewayassociation) |
| `DeleteDirectConnectGatewayAssociationProposal` | Deletes the association proposal request between the specified Direct Connect gateway and virtual private gateway or ... | [operations-1.md](operations-1.md#deletedirectconnectgatewayassociationproposal) |
| `DeleteInterconnect` | Deletes the specified interconnect. | [operations-1.md](operations-1.md#deleteinterconnect) |
| `DeleteLag` | Deletes the specified link aggregation group (LAG). | [operations-1.md](operations-1.md#deletelag) |
| `DeleteResiliencyGroup` | Deletes the specified resiliency group. | [operations-1.md](operations-1.md#deleteresiliencygroup) |
| `DeleteVirtualInterface` | Deletes a virtual interface. | [operations-1.md](operations-1.md#deletevirtualinterface) |
| `DescribeConnectionLoa` | Gets the LOA-CFA for a connection. | [operations-1.md](operations-1.md#describeconnectionloa) |
| `DescribeConnections` | Displays the specified connection or all connections in this Region. | [operations-1.md](operations-1.md#describeconnections) |
| `DescribeConnectionsOnInterconnect` | Lists the connections that have been provisioned on the specified interconnect. | [operations-1.md](operations-1.md#describeconnectionsoninterconnect) |
| `DescribeCustomerMetadata` | Get and view a list of customer agreements, along with their signed status and whether the customer is an NNIPartner, ... | [operations-1.md](operations-1.md#describecustomermetadata) |
| `DescribeDirectConnectGatewayAssociationProposals` | Describes one or more association proposals for connection between a virtual private gateway or transit gateway and a ... | [operations-1.md](operations-1.md#describedirectconnectgatewayassociationproposals) |
| `DescribeDirectConnectGatewayAssociations` | Lists the associations between your Direct Connect gateways and virtual private gateways and transit gateways. | [operations-1.md](operations-1.md#describedirectconnectgatewayassociations) |
| `DescribeDirectConnectGatewayAttachments` | Lists the attachments between your Direct Connect gateways and virtual interfaces. | [operations-1.md](operations-1.md#describedirectconnectgatewayattachments) |
| `DescribeDirectConnectGateways` | Lists all your Direct Connect gateways or only the specified Direct Connect gateway. | [operations-1.md](operations-1.md#describedirectconnectgateways) |
| `DescribeHostedConnections` | Lists the hosted connections that have been provisioned on the specified interconnect or link aggregation group (LAG). | [operations-2.md](operations-2.md#describehostedconnections) |
| `DescribeInterconnectLoa` | Gets the LOA-CFA for the specified interconnect. | [operations-2.md](operations-2.md#describeinterconnectloa) |
| `DescribeInterconnects` | Lists the interconnects owned by the Amazon Web Services account or only the specified interconnect. | [operations-2.md](operations-2.md#describeinterconnects) |
| `DescribeLags` | Describes all your link aggregation groups (LAG) or the specified LAG. | [operations-2.md](operations-2.md#describelags) |
| `DescribeLoa` | Gets the LOA-CFA for a connection, interconnect, or link aggregation group (LAG). | [operations-2.md](operations-2.md#describeloa) |
| `DescribeLocations` | Lists the Direct Connect locations in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#describelocations) |
| `DescribeRouterConfiguration` | Details about the router. | [operations-2.md](operations-2.md#describerouterconfiguration) |
| `DescribeTags` | Describes the tags associated with the specified Direct Connect resources. | [operations-2.md](operations-2.md#describetags) |
| `DescribeVirtualGateways` | Lists the virtual private gateways owned by the Amazon Web Services account. | [operations-2.md](operations-2.md#describevirtualgateways) |
| `DescribeVirtualInterfaces` | Displays all virtual interfaces for an Amazon Web Services account. | [operations-2.md](operations-2.md#describevirtualinterfaces) |
| `DisassociateConnectionFromLag` | Disassociates a connection from a link aggregation group (LAG). | [operations-2.md](operations-2.md#disassociateconnectionfromlag) |
| `DisassociateConnectionsFromResiliencyGroup` | Disassociates one or more connections from the specified resiliency group. | [operations-2.md](operations-2.md#disassociateconnectionsfromresiliencygroup) |
| `DisassociateMacSecKey` | Removes the association between a MAC Security (MACsec) security key and a Direct Connect connection. | [operations-2.md](operations-2.md#disassociatemacseckey) |
| `GetResiliencyGroup` | Gets information about the specified resiliency group. | [operations-2.md](operations-2.md#getresiliencygroup) |
| `ListResiliencyGroupAssociations` | Lists the connection associations for the specified resiliency group. | [operations-2.md](operations-2.md#listresiliencygroupassociations) |
| `ListResiliencyGroups` | Lists the resiliency groups owned by your Amazon Web Services account in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#listresiliencygroups) |
| `ListVirtualInterfaceRoutes` | Lists the routes for the specified virtual interface. | [operations-2.md](operations-2.md#listvirtualinterfaceroutes) |
| `ListVirtualInterfaceTestHistory` | Lists the virtual interface failover test history. | [operations-2.md](operations-2.md#listvirtualinterfacetesthistory) |
| `StartBgpFailoverTest` | Starts the virtual interface failover test that verifies your configuration meets your resiliency requirements by ... | [operations-2.md](operations-2.md#startbgpfailovertest) |
| `StopBgpFailoverTest` | Stops the virtual interface failover test. | [operations-2.md](operations-2.md#stopbgpfailovertest) |
| `TagResource` | Adds the specified tags to the specified Direct Connect resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes one or more tags from the specified Direct Connect resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateConnection` | Updates the Direct Connect connection configuration. | [operations-2.md](operations-2.md#updateconnection) |
| `UpdateConnectionsBillingMode` | Updates the billing mode for the specified Direct Connect connections. | [operations-2.md](operations-2.md#updateconnectionsbillingmode) |
| `UpdateDirectConnectGateway` | Updates the name of a current Direct Connect gateway. | [operations-2.md](operations-2.md#updatedirectconnectgateway) |
| `UpdateDirectConnectGatewayAssociation` | Updates the specified attributes of the Direct Connect gateway association. | [operations-2.md](operations-2.md#updatedirectconnectgatewayassociation) |
| `UpdateLag` | Updates the attributes of the specified link aggregation group (LAG). | [operations-2.md](operations-2.md#updatelag) |
| `UpdateResiliencyGroup` | Updates the name of the specified resiliency group. | [operations-2.md](operations-2.md#updateresiliencygroup) |
| `UpdateVirtualInterfaceAttributes` | Updates the specified attributes of the specified virtual private interface. | [operations-2.md](operations-2.md#updatevirtualinterfaceattributes) |
| Data types | Structures, unions, enums and errors referenced by the operations of `direct-connect`. | [shapes-1.md](shapes-1.md) |

# AWS Global Accelerator API (global-accelerator)

| Name | Description | Path |
|---|---|---|
| `AddCustomRoutingEndpoints` | Associate a virtual private cloud (VPC) subnet endpoint with your custom routing accelerator. | [operations-1.md](operations-1.md#addcustomroutingendpoints) |
| `AddEndpoints` | Add endpoints to an endpoint group. | [operations-1.md](operations-1.md#addendpoints) |
| `AdvertiseByoipCidr` | Advertises an IPv4 address range that is provisioned for use with your Amazon Web Services resources through bring your ... | [operations-1.md](operations-1.md#advertisebyoipcidr) |
| `AllowCustomRoutingTraffic` | Specify the Amazon EC2 instance (destination) IP addresses and ports for a VPC subnet endpoint that can receive traffic ... | [operations-1.md](operations-1.md#allowcustomroutingtraffic) |
| `CreateAccelerator` | Create an accelerator. | [operations-1.md](operations-1.md#createaccelerator) |
| `CreateCrossAccountAttachment` | Create a cross-account attachment in Global Accelerator. | [operations-1.md](operations-1.md#createcrossaccountattachment) |
| `CreateCustomRoutingAccelerator` | Create a custom routing accelerator. | [operations-1.md](operations-1.md#createcustomroutingaccelerator) |
| `CreateCustomRoutingEndpointGroup` | Create an endpoint group for the specified listener for a custom routing accelerator. | [operations-1.md](operations-1.md#createcustomroutingendpointgroup) |
| `CreateCustomRoutingListener` | Create a listener to process inbound connections from clients to a custom routing accelerator. | [operations-1.md](operations-1.md#createcustomroutinglistener) |
| `CreateEndpointGroup` | Create an endpoint group for the specified listener. | [operations-1.md](operations-1.md#createendpointgroup) |
| `CreateListener` | Create a listener to process inbound connections from clients to an accelerator. | [operations-1.md](operations-1.md#createlistener) |
| `DeleteAccelerator` | Delete an accelerator. | [operations-1.md](operations-1.md#deleteaccelerator) |
| `DeleteCrossAccountAttachment` | Delete a cross-account attachment. | [operations-1.md](operations-1.md#deletecrossaccountattachment) |
| `DeleteCustomRoutingAccelerator` | Delete a custom routing accelerator. | [operations-1.md](operations-1.md#deletecustomroutingaccelerator) |
| `DeleteCustomRoutingEndpointGroup` | Delete an endpoint group from a listener for a custom routing accelerator. | [operations-1.md](operations-1.md#deletecustomroutingendpointgroup) |
| `DeleteCustomRoutingListener` | Delete a listener for a custom routing accelerator. | [operations-1.md](operations-1.md#deletecustomroutinglistener) |
| `DeleteEndpointGroup` | Delete an endpoint group from a listener. | [operations-1.md](operations-1.md#deleteendpointgroup) |
| `DeleteListener` | Delete a listener from an accelerator. | [operations-1.md](operations-1.md#deletelistener) |
| `DenyCustomRoutingTraffic` | Specify the Amazon EC2 instance (destination) IP addresses and ports for a VPC subnet endpoint that cannot receive ... | [operations-1.md](operations-1.md#denycustomroutingtraffic) |
| `DeprovisionByoipCidr` | Releases the specified address range that you provisioned to use with your Amazon Web Services resources through bring ... | [operations-1.md](operations-1.md#deprovisionbyoipcidr) |
| `DescribeAccelerator` | Describe an accelerator. | [operations-1.md](operations-1.md#describeaccelerator) |
| `DescribeAcceleratorAttributes` | Describe the attributes of an accelerator. | [operations-1.md](operations-1.md#describeacceleratorattributes) |
| `DescribeCrossAccountAttachment` | Gets configuration information about a cross-account attachment. | [operations-1.md](operations-1.md#describecrossaccountattachment) |
| `DescribeCustomRoutingAccelerator` | Describe a custom routing accelerator. | [operations-1.md](operations-1.md#describecustomroutingaccelerator) |
| `DescribeCustomRoutingAcceleratorAttributes` | Describe the attributes of a custom routing accelerator. | [operations-1.md](operations-1.md#describecustomroutingacceleratorattributes) |
| `DescribeCustomRoutingEndpointGroup` | Describe an endpoint group for a custom routing accelerator. | [operations-1.md](operations-1.md#describecustomroutingendpointgroup) |
| `DescribeCustomRoutingListener` | The description of a listener for a custom routing accelerator. | [operations-1.md](operations-1.md#describecustomroutinglistener) |
| `DescribeEndpointGroup` | Describe an endpoint group. | [operations-1.md](operations-1.md#describeendpointgroup) |
| `DescribeListener` | Describe a listener. | [operations-1.md](operations-1.md#describelistener) |
| `ListAccelerators` | List the accelerators for an Amazon Web Services account. | [operations-1.md](operations-1.md#listaccelerators) |
| `ListByoipCidrs` | Lists the IP address ranges that were specified in calls to ProvisionByoipCidr, including the current state and a ... | [operations-1.md](operations-1.md#listbyoipcidrs) |
| `ListCrossAccountAttachments` | List the cross-account attachments that have been created in Global Accelerator. | [operations-1.md](operations-1.md#listcrossaccountattachments) |
| `ListCrossAccountResourceAccounts` | List the accounts that have cross-account resources. | [operations-1.md](operations-1.md#listcrossaccountresourceaccounts) |
| `ListCrossAccountResources` | List the cross-account resources available to work with. | [operations-1.md](operations-1.md#listcrossaccountresources) |
| `ListCustomRoutingAccelerators` | List the custom routing accelerators for an Amazon Web Services account. | [operations-1.md](operations-1.md#listcustomroutingaccelerators) |
| `ListCustomRoutingEndpointGroups` | List the endpoint groups that are associated with a listener for a custom routing accelerator. | [operations-1.md](operations-1.md#listcustomroutingendpointgroups) |
| `ListCustomRoutingListeners` | List the listeners for a custom routing accelerator. | [operations-1.md](operations-1.md#listcustomroutinglisteners) |
| `ListCustomRoutingPortMappings` | Provides a complete mapping from the public accelerator IP address and port to destination EC2 instance IP addresses ... | [operations-1.md](operations-1.md#listcustomroutingportmappings) |
| `ListCustomRoutingPortMappingsByDestination` | List the port mappings for a specific EC2 instance (destination) in a VPC subnet endpoint. | [operations-1.md](operations-1.md#listcustomroutingportmappingsbydestination) |
| `ListEndpointGroups` | List the endpoint groups that are associated with a listener. | [operations-1.md](operations-1.md#listendpointgroups) |
| `ListListeners` | List the listeners for an accelerator. | [operations-1.md](operations-1.md#listlisteners) |
| `ListTagsForResource` | List all tags for an accelerator. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ProvisionByoipCidr` | Provisions an IP address range to use with your Amazon Web Services resources through bring your own IP addresses ... | [operations-1.md](operations-1.md#provisionbyoipcidr) |
| `RemoveCustomRoutingEndpoints` | Remove endpoints from a custom routing accelerator. | [operations-1.md](operations-1.md#removecustomroutingendpoints) |
| `RemoveEndpoints` | Remove endpoints from an endpoint group. | [operations-1.md](operations-1.md#removeendpoints) |
| `TagResource` | Add tags to an accelerator resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Remove tags from a Global Accelerator resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAccelerator` | Be aware that static IP addresses remain assigned to your accelerator for as long as it exists, even if you disable the ... | [operations-1.md](operations-1.md#updateaccelerator) |
| `UpdateAcceleratorAttributes` | Update the attributes for an accelerator. | [operations-1.md](operations-1.md#updateacceleratorattributes) |
| `UpdateCrossAccountAttachment` | Update a cross-account attachment to add or remove principals or resources. | [operations-1.md](operations-1.md#updatecrossaccountattachment) |
| `UpdateCustomRoutingAccelerator` | Update a custom routing accelerator. | [operations-1.md](operations-1.md#updatecustomroutingaccelerator) |
| `UpdateCustomRoutingAcceleratorAttributes` | Update the attributes for a custom routing accelerator. | [operations-1.md](operations-1.md#updatecustomroutingacceleratorattributes) |
| `UpdateCustomRoutingListener` | Update a listener for a custom routing accelerator. | [operations-1.md](operations-1.md#updatecustomroutinglistener) |
| `UpdateEndpointGroup` | Update an endpoint group. | [operations-1.md](operations-1.md#updateendpointgroup) |
| `UpdateListener` | Update a listener. | [operations-1.md](operations-1.md#updatelistener) |
| `WithdrawByoipCidr` | Stops advertising an address range that is provisioned as an address pool. | [operations-1.md](operations-1.md#withdrawbyoipcidr) |
| Data types | Structures, unions, enums and errors referenced by the operations of `global-accelerator`. | [shapes-1.md](shapes-1.md) |

---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_directconnect.html
---

# AWS Direct Connect IAM actions, resources and condition keys (`directconnect`)

## Signature / Usage

Use `directconnect:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `directconnect` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/directconnect/latest/UserGuide/security_iam_id-based-policy-examples.html (lines 54-66 of its Markdown twin https://docs.aws.amazon.com/directconnect/latest/UserGuide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "directconnect:Describe*",
                "ec2:DescribeVpnGateways"
            ],
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `directconnect:AcceptDirectConnectGatewayAssociationProposal` | Grants permission to accept a proposal request to attach a virtual private gateway to a Direct Connect gateway | Write | dx-gateway\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:AllocateConnectionOnInterconnect` | Grants permission to create a hosted connection on an interconnect | Write | dxcon\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:AllocateHostedConnection` | Grants permission to create a new hosted connection between a AWS Direct Connect partner's network and a specific AWS Direct Connect location | Write | dxcon, dxlag | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:AllocatePrivateVirtualInterface` | Grants permission to provision a private virtual interface to be owned by a different customer | Write | dxcon, dxlag | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:AllocatePublicVirtualInterface` | Grants permission to provision a public virtual interface to be owned by a different customer | Write | dxcon, dxlag | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:AllocateTransitVirtualInterface` | Grants permission to provision a transit virtual interface to be owned by a different customer | Write | dxcon, dxlag | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:AssociateConnectionWithLag` | Grants permission to associate a connection with a LAG | Write | dxcon\*, dxlag\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:AssociateConnectionsToResiliencyGroup` | Grants permission to associate one or more connections with a resiliency group | Write | dx-resiliency-group\*, dxcon\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:AssociateHostedConnection` | Grants permission to associate a hosted connection and its virtual interfaces with a link aggregation group (LAG) or interconnect | Write | dxcon\*, dxlag | `aws:ResourceTag/${TagKey}` |
| `directconnect:AssociateMacSecKey` | Grants permission to associate a MAC Security (MACsec) Connection Key Name (CKN)/ Connectivity Association Key (CAK) pair with an AWS Direct Connect dedicated connection | Write | dxcon, dxlag | `aws:ResourceTag/${TagKey}` |
| `directconnect:AssociateVirtualInterface` | Grants permission to associate a virtual interface with a specified link aggregation group (LAG) or connection | Write | dxcon, dxlag, dxvif\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:ConfirmConnection` | Grants permission to confirm the creation of a hosted connection on an interconnect | Write | dxcon\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:ConfirmCustomerAgreement` | Grants permission to confirm the the terms of agreement when creating the connection or link aggregation group (LAG) | Write | not listed | not listed |
| `directconnect:ConfirmPrivateVirtualInterface` | Grants permission to accept ownership of a private virtual interface created by another customer | Write | dxvif\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:ConfirmPublicVirtualInterface` | Grants permission to accept ownership of a public virtual interface created by another customer | Write | dxvif\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:ConfirmTransitVirtualInterface` | Grants permission to accept ownership of a transit virtual interface created by another customer | Write | dxvif\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:CreateBGPPeer` | Grants permission to create a BGP peer on the specified virtual interface | Write | dxvif\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:CreateConnection` | Grants permission to create a new connection between the customer network and a specific AWS Direct Connect location | Write | dxlag | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:CreateDirectConnectGateway` | Grants permission to create a Direct Connect gateway, which is an intermediate object that enables you to connect a set of virtual interfaces and virtual private gateways | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:CreateDirectConnectGatewayAssociation` | Grants permission to create an association between a Direct Connect gateway and a virtual private gateway | Write | dx-gateway\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:CreateDirectConnectGatewayAssociationProposal` | Grants permission to create a proposal to associate the specified virtual private gateway with the specified Direct Connect gateway | Write | dx-gateway\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:CreateInterconnect` | Grants permission to create a new interconnect between a AWS Direct Connect partner's network and a specific AWS Direct Connect location | Write | dxlag | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:CreateLag` | Grants permission to create a link aggregation group (LAG) with the specified number of bundled physical connections between the customer network and a specific AWS Direct Connect location | Write | dxcon | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:CreatePrivateVirtualInterface` | Grants permission to create a new private virtual interface | Write | dxcon, dxlag | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:CreatePublicVirtualInterface` | Grants permission to create a new public virtual interface | Write | dxcon, dxlag | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:CreateResiliencyGroup` | Grants permission to create a resiliency group | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:CreateTransitVirtualInterface` | Grants permission to create a new transit virtual interface | Write | dxcon, dxlag | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:DeleteBGPPeer` | Grants permission to delete the specified BGP peer on the specified virtual interface with the specified customer address and ASN | Write | dxvif\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DeleteConnection` | Grants permission to delete the connection | Write | dxcon\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DeleteDirectConnectGateway` | Grants permission to delete the specified Direct Connect gateway | Write | dx-gateway\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DeleteDirectConnectGatewayAssociation` | Grants permission to delete the association between the specified Direct Connect gateway and virtual private gateway | Write | dx-gateway\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DeleteDirectConnectGatewayAssociationProposal` | Grants permission to delete the association proposal request between the specified Direct Connect gateway and virtual private gateway | Write | not listed | not listed |
| `directconnect:DeleteInterconnect` | Grants permission to delete the specified interconnect | Write | dxcon\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DeleteLag` | Grants permission to delete the specified link aggregation group (LAG) | Write | dxlag\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DeleteResiliencyGroup` | Grants permission to delete a resiliency group | Write | dx-resiliency-group\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DeleteVirtualInterface` | Grants permission to delete a virtual interface | Write | dxvif\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeConnectionLoa` | Grants permission to describe the LOA-CFA for a Connection | Read | dxcon\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeConnections` | Grants permission to describe all connections in this region | Read | dxcon | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeConnectionsOnInterconnect` | Grants permission to describe a list of connections that have been provisioned on the given interconnect | Read | dxcon\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeCustomerMetadata` | Grants permission to view a list of customer agreements, along with their signed status and whether the customer is an NNIPartner, NNIPartnerV2, or a nonPartner | Read | not listed | not listed |
| `directconnect:DescribeDirectConnectGatewayAssociationProposals` | Grants permission to describe one or more association proposals for connection between a virtual private gateway and a Direct Connect gateway | Read | dx-gateway | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeDirectConnectGatewayAssociations` | Grants permission to describe the associations between your Direct Connect gateways and virtual private gateways | Read | dx-gateway | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeDirectConnectGatewayAttachments` | Grants permission to describe the attachments between your Direct Connect gateways and virtual interfaces | Read | dx-gateway | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeDirectConnectGateways` | Grants permission to describe all your Direct Connect gateways or only the specified Direct Connect gateway | Read | dx-gateway | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeHostedConnections` | Grants permission to describe the hosted connections that have been provisioned on the specified interconnect or link aggregation group (LAG) | Read | dxcon, dxlag | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeInterconnectLoa` | Grants permission to describe the LOA-CFA for an Interconnect | Read | dxcon\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeInterconnects` | Grants permission to describe a list of interconnects owned by the AWS account | Read | dxcon | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeLags` | Grants permission to describe all your link aggregation groups (LAG) or the specified LAG | Read | dxlag | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeLoa` | Grants permission to describe the LOA-CFA for a connection, interconnect, or link aggregation group (LAG) | Read | dxcon, dxlag | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeLocations` | Grants permission to describe the list of AWS Direct Connect locations in the current AWS region | Read | not listed | not listed |
| `directconnect:DescribeRouterConfiguration` | Grants permission to describe Details about the router for a virtual interface | Read | dxvif\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeTags` | Grants permission to describe the tags associated with the specified AWS Direct Connect resources | Read | dx-gateway, dx-resiliency-group, dxcon, dxlag, dxvif | `aws:ResourceTag/${TagKey}` |
| `directconnect:DescribeVirtualGateways` | Grants permission to describe a list of virtual private gateways owned by the AWS account | Read | not listed | not listed |
| `directconnect:DescribeVirtualInterfaces` | Grants permission to describe all virtual interfaces for an AWS account | Read | dxcon, dxlag, dxvif | `aws:ResourceTag/${TagKey}` |
| `directconnect:DisassociateConnectionFromLag` | Grants permission to disassociate a connection from a link aggregation group (LAG) | Write | dxcon\*, dxlag\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DisassociateConnectionsFromResiliencyGroup` | Grants permission to disassociate one or more connections from a resiliency group | Write | dx-resiliency-group\*, dxcon\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:DisassociateMacSecKey` | Grants permission to remove the association between a MAC Security (MACsec) security key and an AWS Direct Connect dedicated connection | Write | dxcon, dxlag | `aws:ResourceTag/${TagKey}` |
| `directconnect:GetResiliencyGroup` | Grants permission to describe a resiliency group | Read | dx-resiliency-group\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:ListResiliencyGroupAssociations` | Grants permission to list the connection associations of a resiliency group | List | dx-resiliency-group\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:ListResiliencyGroups` | Grants permission to list all resiliency groups owned by the AWS account | List | not listed | not listed |
| `directconnect:ListVirtualInterfaceRoutes` | Grants permission to list the routes accepted and advertised over a virtual interface | List | dxvif\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:ListVirtualInterfaceTestHistory` | Grants permission to list the virtual interface failover test history | List | dxvif\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:StartBgpFailoverTest` | Grants permission to start the virtual interface failover test that verifies your configuration meets your resiliency requirements by placing the BGP peering session in the DOWN state. You can then send traffic to verify that there are no outages | Write | dxvif\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:StopBgpFailoverTest` | Grants permission to stop the virtual interface failover test | Write | dxvif\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:TagResource` | Grants permission to add the specified tags to the specified AWS Direct Connect resource. Each resource can have a maximum of 50 tags | Tagging, Write | dx-gateway, dx-resiliency-group, dxcon, dxlag, dxvif | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:UntagResource` | Grants permission to remove one or more tags from the specified AWS Direct Connect resource | Tagging, Write | dx-gateway, dx-resiliency-group, dxcon, dxlag, dxvif | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `directconnect:UpdateConnection` | Grants permission to update the AWS Direct Connect dedicated connection configuration. You can update the following parameters for a connection: The connection name or The connection's MAC Security (MACsec) encryption mode | Write | dxcon\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:UpdateConnectionsBillingMode` | Grants permission to update the billing mode for up to 200 AWS Direct Connect connections in a single request | Write | dxcon\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:UpdateDirectConnectGateway` | Grants permission to update the name of a Direct Connect gateway | Write | dx-gateway\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:UpdateDirectConnectGatewayAssociation` | Grants permission to update the specified attributes of the Direct Connect gateway association | Write | not listed | not listed |
| `directconnect:UpdateLag` | Grants permission to update the attributes of the specified link aggregation group (LAG) | Write | dxlag\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:UpdateResiliencyGroup` | Grants permission to update the attributes of a resiliency group | Write | dx-resiliency-group\* | `aws:ResourceTag/${TagKey}` |
| `directconnect:UpdateVirtualInterfaceAttributes` | Grants permission to update the specified attributes of the specified virtual private interface | Write | dxvif\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `dx-gateway` | `arn:${Partition}:directconnect::${Account}:dx-gateway/${DirectConnectGatewayId}` | `aws:ResourceTag/${TagKey}` |
| `dx-resiliency-group` | `arn:${Partition}:directconnect::${Account}:dx-resiliency-group/${ResiliencyGroupId}` | `aws:ResourceTag/${TagKey}` |
| `dxcon` | `arn:${Partition}:directconnect:${Region}:${Account}:dxcon/${ConnectionId}` | `aws:ResourceTag/${TagKey}` |
| `dxlag` | `arn:${Partition}:directconnect:${Region}:${Account}:dxlag/${LagId}` | `aws:ResourceTag/${TagKey}` |
| `dxvif` | `arn:${Partition}:directconnect:${Region}:${Account}:dxvif/${VirtualInterfaceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by actions based on the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptDirectConnectGatewayAssociationProposal` | not listed | `directconnect:AcceptDirectConnectGatewayAssociationProposal` |
| `AllocateConnectionOnInterconnect` | not listed | `directconnect:AllocateConnectionOnInterconnect` |
| `AllocateHostedConnection` | not listed | `directconnect:AllocateHostedConnection`, `directconnect:TagResource` |
| `AllocatePrivateVirtualInterface` | not listed | `directconnect:AllocatePrivateVirtualInterface`, `directconnect:TagResource` |
| `AllocatePublicVirtualInterface` | not listed | `directconnect:AllocatePublicVirtualInterface`, `directconnect:TagResource` |
| `AllocateTransitVirtualInterface` | not listed | `directconnect:AllocateTransitVirtualInterface`, `directconnect:TagResource` |
| `AssociateConnectionWithLag` | not listed | `directconnect:AssociateConnectionWithLag` |
| `AssociateConnectionsToResiliencyGroup` | not listed | `directconnect:AssociateConnectionsToResiliencyGroup` |
| `AssociateHostedConnection` | not listed | `directconnect:AssociateHostedConnection` |
| `AssociateMacSecKey` | not listed | `directconnect:AssociateMacSecKey` |
| `AssociateVirtualInterface` | not listed | `directconnect:AssociateVirtualInterface` |
| `ConfirmConnection` | not listed | `directconnect:ConfirmConnection` |
| `ConfirmCustomerAgreement` | not listed | `directconnect:ConfirmCustomerAgreement` |
| `ConfirmPrivateVirtualInterface` | not listed | `directconnect:ConfirmPrivateVirtualInterface` |
| `ConfirmPublicVirtualInterface` | not listed | `directconnect:ConfirmPublicVirtualInterface` |
| `ConfirmTransitVirtualInterface` | not listed | `directconnect:ConfirmTransitVirtualInterface` |
| `CreateBGPPeer` | not listed | `directconnect:CreateBGPPeer` |
| `CreateConnection` | not listed | `directconnect:CreateConnection`, `directconnect:TagResource` |
| `CreateDirectConnectGateway` | not listed | `directconnect:CreateDirectConnectGateway`, `directconnect:TagResource` |
| `CreateDirectConnectGatewayAssociation` | not listed | `directconnect:CreateDirectConnectGatewayAssociation` |
| `CreateDirectConnectGatewayAssociationProposal` | not listed | `directconnect:CreateDirectConnectGatewayAssociationProposal` |
| `CreateInterconnect` | not listed | `directconnect:CreateInterconnect`, `directconnect:TagResource` |
| `CreateLag` | not listed | `directconnect:CreateLag`, `directconnect:TagResource` |
| `CreatePrivateVirtualInterface` | not listed | `directconnect:CreatePrivateVirtualInterface`, `directconnect:TagResource` |
| `CreatePublicVirtualInterface` | not listed | `directconnect:CreatePublicVirtualInterface`, `directconnect:TagResource` |
| `CreateResiliencyGroup` | not listed | `directconnect:CreateResiliencyGroup`, `directconnect:TagResource` |
| `CreateTransitVirtualInterface` | not listed | `directconnect:CreateTransitVirtualInterface`, `directconnect:TagResource` |
| `DeleteBGPPeer` | not listed | `directconnect:DeleteBGPPeer` |
| `DeleteConnection` | not listed | `directconnect:DeleteConnection` |
| `DeleteDirectConnectGateway` | not listed | `directconnect:DeleteDirectConnectGateway` |
| `DeleteDirectConnectGatewayAssociation` | not listed | `directconnect:DeleteDirectConnectGatewayAssociation` |
| `DeleteDirectConnectGatewayAssociationProposal` | not listed | `directconnect:DeleteDirectConnectGatewayAssociationProposal` |
| `DeleteInterconnect` | not listed | `directconnect:DeleteInterconnect` |
| `DeleteLag` | not listed | `directconnect:DeleteLag` |
| `DeleteResiliencyGroup` | not listed | `directconnect:DeleteResiliencyGroup` |
| `DeleteVirtualInterface` | not listed | `directconnect:DeleteVirtualInterface` |
| `DescribeConnectionLoa` | not listed | `directconnect:DescribeConnectionLoa` |
| `DescribeConnections` | not listed | `directconnect:DescribeConnections` |
| `DescribeConnectionsOnInterconnect` | not listed | `directconnect:DescribeConnectionsOnInterconnect` |
| `DescribeCustomerMetadata` | not listed | `directconnect:DescribeCustomerMetadata` |
| `DescribeDirectConnectGatewayAssociationProposals` | not listed | `directconnect:DescribeDirectConnectGatewayAssociationProposals` |
| `DescribeDirectConnectGatewayAssociations` | not listed | `directconnect:DescribeDirectConnectGatewayAssociations` |
| `DescribeDirectConnectGatewayAttachments` | not listed | `directconnect:DescribeDirectConnectGatewayAttachments` |
| `DescribeDirectConnectGateways` | not listed | `directconnect:DescribeDirectConnectGateways` |
| `DescribeHostedConnections` | not listed | `directconnect:DescribeHostedConnections` |
| `DescribeInterconnectLoa` | not listed | `directconnect:DescribeInterconnectLoa` |
| `DescribeInterconnects` | not listed | `directconnect:DescribeInterconnects` |
| `DescribeLags` | not listed | `directconnect:DescribeLags` |
| `DescribeLoa` | not listed | `directconnect:DescribeLoa` |
| `DescribeLocations` | not listed | `directconnect:DescribeLocations` |
| `DescribeRouterConfiguration` | not listed | `directconnect:DescribeRouterConfiguration` |
| `DescribeTags` | not listed | `directconnect:DescribeTags` |
| `DescribeVirtualGateways` | not listed | `directconnect:DescribeVirtualGateways` |
| `DescribeVirtualInterfaces` | not listed | `directconnect:DescribeVirtualInterfaces` |
| `DisassociateConnectionFromLag` | not listed | `directconnect:DisassociateConnectionFromLag` |
| `DisassociateConnectionsFromResiliencyGroup` | not listed | `directconnect:DisassociateConnectionsFromResiliencyGroup` |
| `DisassociateMacSecKey` | not listed | `directconnect:DisassociateMacSecKey` |
| `GetResiliencyGroup` | not listed | `directconnect:GetResiliencyGroup` |
| `ListResiliencyGroupAssociations` | not listed | `directconnect:ListResiliencyGroupAssociations` |
| `ListResiliencyGroups` | not listed | `directconnect:ListResiliencyGroups` |
| `ListVirtualInterfaceRoutes` | not listed | `directconnect:ListVirtualInterfaceRoutes` |
| `ListVirtualInterfaceTestHistory` | not listed | `directconnect:ListVirtualInterfaceTestHistory` |
| `StartBgpFailoverTest` | not listed | `directconnect:StartBgpFailoverTest` |
| `StopBgpFailoverTest` | not listed | `directconnect:StopBgpFailoverTest` |
| `TagResource` | not listed | `directconnect:TagResource` |
| `UntagResource` | not listed | `directconnect:UntagResource` |
| `UpdateConnection` | not listed | `directconnect:UpdateConnection` |
| `UpdateConnectionsBillingMode` | not listed | `directconnect:UpdateConnectionsBillingMode` |
| `UpdateDirectConnectGateway` | not listed | `directconnect:UpdateDirectConnectGateway` |
| `UpdateDirectConnectGatewayAssociation` | not listed | `directconnect:UpdateDirectConnectGatewayAssociation` |
| `UpdateLag` | not listed | `directconnect:UpdateLag` |
| `UpdateResiliencyGroup` | not listed | `directconnect:UpdateResiliencyGroup` |
| `UpdateVirtualInterfaceAttributes` | not listed | `directconnect:UpdateVirtualInterfaceAttributes` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_directconnect.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/directconnect/latest/UserGuide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/directconnect/latest/UserGuide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

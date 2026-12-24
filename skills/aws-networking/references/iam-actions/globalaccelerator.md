---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_globalaccelerator.html
---

# AWS Global Accelerator IAM actions, resources and condition keys (`globalaccelerator`)

## Signature / Usage

Use `globalaccelerator:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `globalaccelerator` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/global-accelerator/latest/dg/security_iam_id-based-policy-examples.html (lines 97-108 of its Markdown twin https://docs.aws.amazon.com/global-accelerator/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement": [
      {
         "Effect": "Allow",
         "Action": [
            "globalaccelerator:CreateAccelerator"
         ],
         "Resource":"*"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `globalaccelerator:AddCustomRoutingEndpoints` | Grants permission to add a virtual private cloud (VPC) subnet endpoint to a custom routing accelerator endpoint group | Write | endpointgroup\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:AddEndpoints` | Grants permission to add an endpoint to a standard accelerator endpoint group | Write | endpointgroup\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:AdvertiseByoipCidr` | Grants permission to advertises an IPv4 address range that is provisioned for use with your accelerator through bring your own IP addresses (BYOIP) | Write | not listed | not listed |
| `globalaccelerator:AllowCustomRoutingTraffic` | Grants permission to allows custom routing of user traffic to a private destination IP:PORT in a specific VPC subnet | Write | endpointgroup\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:CreateAccelerator` | Grants permission to create a standard accelerator | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `globalaccelerator:CreateCrossAccountAttachment` | Grants permission to create a CrossAccountAttachment | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `globalaccelerator:CreateCustomRoutingAccelerator` | Grants permission to create a Custom Routing accelerator | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `globalaccelerator:CreateCustomRoutingEndpointGroup` | Grants permission to create an endpoint group for the specified listener for a custom routing accelerator | Write | listener\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:CreateCustomRoutingListener` | Grants permission to create a listener to process inbound connections from clients to a custom routing accelerator | Write | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:CreateEndpointGroup` | Grants permission to add an endpoint group to a standard accelerator listener | Write | listener\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:CreateListener` | Grants permission to add a listener to a standard accelerator | Write | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DeleteAccelerator` | Grants permission to delete a standard accelerator | Write | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DeleteCrossAccountAttachment` | Grants permission to delete a CrossAccountAttachment | Write | attachment\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DeleteCustomRoutingAccelerator` | Grants permission to delete a custom routing accelerator | Write | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DeleteCustomRoutingEndpointGroup` | Grants permission to delete an endpoint group from a listener for a custom routing accelerator | Write | endpointgroup\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DeleteCustomRoutingListener` | Grants permission to delete a listener for a custom routing accelerator | Write | listener\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DeleteEndpointGroup` | Grants permission to delete an endpoint group associated with a standard accelerator listener | Write | endpointgroup\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DeleteListener` | Grants permission to delete a listener from a standard accelerator | Write | listener\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DenyCustomRoutingTraffic` | Grants permission to disallows custom routing of user traffic to a private destination IP:PORT in a specific VPC subnet | Write | endpointgroup\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DeprovisionByoipCidr` | Grants permission to releases the specified address range that you provisioned for use with your accelerator through bring your own IP addresses (BYOIP) | Write | not listed | not listed |
| `globalaccelerator:DescribeAccelerator` | Grants permissions to describe a standard accelerator | Read | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DescribeAcceleratorAttributes` | Grants permission to describe a standard accelerator attributes | Read | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DescribeCrossAccountAttachment` | Grants permissions to describe a CrossAccountAttachment | Read | attachment\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DescribeCustomRoutingAccelerator` | Grants permission to describe a custom routing accelerator | Read | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DescribeCustomRoutingAcceleratorAttributes` | Grants permission to describe the attributes of a custom routing accelerator | Read | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DescribeCustomRoutingEndpointGroup` | Grants permission to describe an endpoint group for a custom routing accelerator | Read | endpointgroup\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DescribeCustomRoutingListener` | Grants permission to describe a listener for a custom routing accelerator | Read | listener\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DescribeEndpointGroup` | Grants permission to describe a standard accelerator endpoint group | Read | endpointgroup\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:DescribeListener` | Grants permission to describe a standard accelerator listener | Read | listener\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:ListAccelerators` | Grants permission to list all standard accelerators | List | not listed | not listed |
| `globalaccelerator:ListByoipCidrs` | Grants permission to list the BYOIP cidrs | List | not listed | not listed |
| `globalaccelerator:ListCrossAccountAttachments` | Grants permission to list all CrossAccountAttachments | List | not listed | not listed |
| `globalaccelerator:ListCrossAccountResourceAccounts` | Grants permission to list accounts with CrossAccountAttachments listing caller as a principal | List | not listed | not listed |
| `globalaccelerator:ListCrossAccountResources` | Grants permission to list all CrossAccountAttachment resources usable by caller | List | not listed | not listed |
| `globalaccelerator:ListCustomRoutingAccelerators` | Grants permission to list the custom routing accelerators for an AWS account | List | not listed | not listed |
| `globalaccelerator:ListCustomRoutingEndpointGroups` | Grants permission to list the endpoint groups that are associated with a listener for a custom routing accelerator | List | listener\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:ListCustomRoutingListeners` | Grants permission to list the listeners for a custom routing accelerator | List | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:ListCustomRoutingPortMappings` | Grants permission to list the port mappings for a custom routing accelerator | List | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:ListCustomRoutingPortMappingsByDestination` | Grants permission to list the port mappings for a specific endpoint IP address (a destination address) in a subnet | List | not listed | not listed |
| `globalaccelerator:ListEndpointGroups` | Grants permission to list all endpoint groups associated with a standard accelerator listener | List | listener\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:ListListeners` | Grants permission to list all listeners associated with a standard accelerator | List | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:ListTagsForResource` | Grants permission to list tags for a globalaccelerator resource | Read | accelerator, attachment | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:ProvisionByoipCidr` | Grants permission to provisions an address range for use with your accelerator through bring your own IP addresses (BYOIP) | Write | not listed | not listed |
| `globalaccelerator:RemoveCustomRoutingEndpoints` | Grants permission to remove virtual private cloud (VPC) subnet endpoints from a custom routing accelerator endpoint group | Write | endpointgroup\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:RemoveEndpoints` | Grants permission to remove an endpoint from a standard accelerator endpoint group | Write | endpointgroup\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:TagResource` | Grants permission to add tags to a globalaccelerator resource | Tagging, Write | accelerator, attachment | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `globalaccelerator:UntagResource` | Grants permission to remove tags from a globalaccelerator resource | Tagging, Write | accelerator, attachment | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `globalaccelerator:UpdateAccelerator` | Grants permission to update a standard accelerator | Write | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:UpdateAcceleratorAttributes` | Grants permission to update a standard accelerator attributes | Write | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:UpdateCrossAccountAttachment` | Grants permission to update a CrossAccountAttachment | Write | attachment\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:UpdateCustomRoutingAccelerator` | Grants permission to update a custom routing accelerator | Write | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:UpdateCustomRoutingAcceleratorAttributes` | Grants permission to update the attributes for a custom routing accelerator | Write | accelerator\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:UpdateCustomRoutingListener` | Grants permission to update a listener for a custom routing accelerator | Write | listener\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:UpdateEndpointGroup` | Grants permission to update an endpoint group on a standard accelerator listener | Write | endpointgroup\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:UpdateListener` | Grants permission to update a listener on a standard accelerator | Write | listener\* | `aws:ResourceTag/${TagKey}` |
| `globalaccelerator:WithdrawByoipCidr` | Grants permission to stops advertising a BYOIP IPv4 address | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `accelerator` | `arn:${Partition}:globalaccelerator::${Account}:accelerator/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `attachment` | `arn:${Partition}:globalaccelerator::${Account}:attachment/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `endpointgroup` | `arn:${Partition}:globalaccelerator::${Account}:accelerator/${ResourceId}/listener/${ListenerId}/endpoint-group/${EndpointGroupId}` | `aws:ResourceTag/${TagKey}` |
| `listener` | `arn:${Partition}:globalaccelerator::${Account}:accelerator/${ResourceId}/listener/${ListenerId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddCustomRoutingEndpoints` | not listed | `globalaccelerator:AddCustomRoutingEndpoints` |
| `AddEndpoints` | not listed | `globalaccelerator:AddEndpoints`, `globalaccelerator:UpdateEndpointGroup` |
| `AdvertiseByoipCidr` | not listed | `globalaccelerator:AdvertiseByoipCidr` |
| `AllowCustomRoutingTraffic` | not listed | `globalaccelerator:AllowCustomRoutingTraffic` |
| `CreateAccelerator` | not listed | `globalaccelerator:CreateAccelerator`, `globalaccelerator:TagResource` |
| `CreateCrossAccountAttachment` | not listed | `globalaccelerator:CreateCrossAccountAttachment`, `globalaccelerator:TagResource` |
| `CreateCustomRoutingAccelerator` | not listed | `globalaccelerator:CreateCustomRoutingAccelerator`, `globalaccelerator:TagResource` |
| `CreateCustomRoutingEndpointGroup` | not listed | `globalaccelerator:CreateCustomRoutingEndpointGroup` |
| `CreateCustomRoutingListener` | not listed | `globalaccelerator:CreateCustomRoutingListener` |
| `CreateEndpointGroup` | not listed | `globalaccelerator:CreateEndpointGroup` |
| `CreateListener` | not listed | `globalaccelerator:CreateListener` |
| `DeleteAccelerator` | not listed | `globalaccelerator:DeleteAccelerator` |
| `DeleteCrossAccountAttachment` | not listed | `globalaccelerator:DeleteCrossAccountAttachment` |
| `DeleteCustomRoutingAccelerator` | not listed | `globalaccelerator:DeleteCustomRoutingAccelerator` |
| `DeleteCustomRoutingEndpointGroup` | not listed | `globalaccelerator:DeleteCustomRoutingEndpointGroup` |
| `DeleteCustomRoutingListener` | not listed | `globalaccelerator:DeleteCustomRoutingListener` |
| `DeleteEndpointGroup` | not listed | `globalaccelerator:DeleteEndpointGroup` |
| `DeleteListener` | not listed | `globalaccelerator:DeleteListener` |
| `DenyCustomRoutingTraffic` | not listed | `globalaccelerator:DenyCustomRoutingTraffic` |
| `DeprovisionByoipCidr` | not listed | `globalaccelerator:DeprovisionByoipCidr` |
| `DescribeAccelerator` | not listed | `globalaccelerator:DescribeAccelerator` |
| `DescribeAcceleratorAttributes` | not listed | `globalaccelerator:DescribeAcceleratorAttributes` |
| `DescribeCrossAccountAttachment` | not listed | `globalaccelerator:DescribeCrossAccountAttachment` |
| `DescribeCustomRoutingAccelerator` | not listed | `globalaccelerator:DescribeCustomRoutingAccelerator` |
| `DescribeCustomRoutingAcceleratorAttributes` | not listed | `globalaccelerator:DescribeCustomRoutingAcceleratorAttributes` |
| `DescribeCustomRoutingEndpointGroup` | not listed | `globalaccelerator:DescribeCustomRoutingEndpointGroup` |
| `DescribeCustomRoutingListener` | not listed | `globalaccelerator:DescribeCustomRoutingListener` |
| `DescribeEndpointGroup` | not listed | `globalaccelerator:DescribeEndpointGroup` |
| `DescribeListener` | not listed | `globalaccelerator:DescribeListener` |
| `ListAccelerators` | not listed | `globalaccelerator:ListAccelerators` |
| `ListByoipCidrs` | not listed | `globalaccelerator:ListByoipCidrs` |
| `ListCrossAccountAttachments` | not listed | `globalaccelerator:ListCrossAccountAttachments` |
| `ListCrossAccountResourceAccounts` | not listed | `globalaccelerator:ListCrossAccountResourceAccounts` |
| `ListCrossAccountResources` | not listed | `globalaccelerator:ListCrossAccountResources` |
| `ListCustomRoutingAccelerators` | not listed | `globalaccelerator:ListCustomRoutingAccelerators` |
| `ListCustomRoutingEndpointGroups` | not listed | `globalaccelerator:ListCustomRoutingEndpointGroups` |
| `ListCustomRoutingListeners` | not listed | `globalaccelerator:ListCustomRoutingListeners` |
| `ListCustomRoutingPortMappings` | not listed | `globalaccelerator:ListCustomRoutingPortMappings` |
| `ListCustomRoutingPortMappingsByDestination` | not listed | `globalaccelerator:ListCustomRoutingPortMappingsByDestination` |
| `ListEndpointGroups` | not listed | `globalaccelerator:ListEndpointGroups` |
| `ListListeners` | not listed | `globalaccelerator:ListListeners` |
| `ListTagsForResource` | not listed | `globalaccelerator:ListTagsForResource` |
| `ProvisionByoipCidr` | not listed | `globalaccelerator:ProvisionByoipCidr` |
| `RemoveCustomRoutingEndpoints` | not listed | `globalaccelerator:RemoveCustomRoutingEndpoints` |
| `RemoveEndpoints` | not listed | `globalaccelerator:RemoveEndpoints`, `globalaccelerator:UpdateEndpointGroup` |
| `TagResource` | not listed | `globalaccelerator:TagResource` |
| `UntagResource` | not listed | `globalaccelerator:UntagResource` |
| `UpdateAccelerator` | not listed | `globalaccelerator:UpdateAccelerator` |
| `UpdateAcceleratorAttributes` | not listed | `globalaccelerator:UpdateAcceleratorAttributes` |
| `UpdateCrossAccountAttachment` | not listed | `globalaccelerator:UpdateCrossAccountAttachment` |
| `UpdateCustomRoutingAccelerator` | not listed | `globalaccelerator:UpdateCustomRoutingAccelerator` |
| `UpdateCustomRoutingAcceleratorAttributes` | not listed | `globalaccelerator:UpdateCustomRoutingAcceleratorAttributes` |
| `UpdateCustomRoutingListener` | not listed | `globalaccelerator:UpdateCustomRoutingListener` |
| `UpdateEndpointGroup` | not listed | `globalaccelerator:UpdateEndpointGroup` |
| `UpdateListener` | not listed | `globalaccelerator:UpdateListener` |
| `WithdrawByoipCidr` | not listed | `globalaccelerator:WithdrawByoipCidr` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_globalaccelerator.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/global-accelerator/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/global-accelerator/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

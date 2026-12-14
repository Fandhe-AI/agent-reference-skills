---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appmesh.html
---

# AWS App Mesh IAM actions, resources and condition keys (`appmesh`)

## Signature / Usage

Use `appmesh:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `appmesh` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/app-mesh/latest/userguide/security_iam_id-based-policy-examples.html (lines 130-142 of its Markdown twin https://docs.aws.amazon.com/app-mesh/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "appmesh:DescribeMesh",
                "appmesh:ListMeshes"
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
| `appmesh:CreateGatewayRoute` | Grants permission to create a gateway route that is associated with a virtual gateway | Write | gatewayRoute\*, virtualService | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appmesh:CreateMesh` | Grants permission to create a service mesh | Write | mesh\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appmesh:CreateRoute` | Grants permission to create a route that is associated with a virtual router | Write | route\*, virtualNode | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appmesh:CreateVirtualGateway` | Grants permission to create a virtual gateway within a service mesh | Write | virtualGateway\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appmesh:CreateVirtualNode` | Grants permission to create a virtual node within a service mesh | Write | virtualNode\*, virtualService | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appmesh:CreateVirtualRouter` | Grants permission to create a virtual router within a service mesh | Write | virtualRouter\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appmesh:CreateVirtualService` | Grants permission to create a virtual service within a service mesh | Write | virtualNode, virtualRouter, virtualService\* | `aws:ResourceTag/${TagKey}`, `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `appmesh:DeleteGatewayRoute` | Grants permission to delete an existing gateway route | Write | gatewayRoute\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DeleteMesh` | Grants permission to delete an existing service mesh | Write | mesh\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DeleteRoute` | Grants permission to delete an existing route | Write | route\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DeleteVirtualGateway` | Grants permission to delete an existing virtual gateway | Write | virtualGateway\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DeleteVirtualNode` | Grants permission to delete an existing virtual node | Write | virtualNode\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DeleteVirtualRouter` | Grants permission to delete an existing virtual router | Write | virtualRouter\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DeleteVirtualService` | Grants permission to delete an existing virtual service | Write | virtualService\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DescribeGatewayRoute` | Grants permission to describe an existing gateway route | Read | gatewayRoute\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DescribeMesh` | Grants permission to describe an existing service mesh | Read | mesh\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DescribeRoute` | Grants permission to describe an existing route | Read | route\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DescribeVirtualGateway` | Grants permission to describe an existing virtual gateway | Read | virtualGateway\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DescribeVirtualNode` | Grants permission to describe an existing virtual node | Read | virtualNode\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DescribeVirtualRouter` | Grants permission to describe an existing virtual router | Read | virtualRouter\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DescribeVirtualService` | Grants permission to describe an existing virtual service | Read | virtualService\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:ListGatewayRoutes` | Grants permission to list existing gateway routes in a service mesh | List | virtualGateway\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:ListMeshes` | Grants permission to list existing service meshes | List | not listed | not listed |
| `appmesh:ListRoutes` | Grants permission to list existing routes in a service mesh | List | virtualRouter\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:ListTagsForResource` | Grants permission to list the tags for an App Mesh resource | List | gatewayRoute, mesh, route, virtualGateway, virtualNode, virtualRouter, virtualService | `aws:ResourceTag/${TagKey}` |
| `appmesh:ListVirtualGateways` | Grants permission to list existing virtual gateways in a service mesh | List | mesh\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:ListVirtualNodes` | Grants permission to list existing virtual nodes | List | mesh\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:ListVirtualRouters` | Grants permission to list existing virtual routers in a service mesh | List | mesh\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:ListVirtualServices` | Grants permission to list existing virtual services in a service mesh | List | mesh\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:StreamAggregatedResources` | Grants permission to receive streamed resources for an App Mesh endpoint (VirtualNode/VirtualGateway) | Read | virtualGateway, virtualNode | `aws:ResourceTag/${TagKey}` |
| `appmesh:TagResource` | Grants permission to tag a resource with a specified resourceArn | Tagging, Write | gatewayRoute, mesh, route, virtualGateway, virtualNode, virtualRouter, virtualService | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appmesh:UntagResource` | Grants permission to delete a tag from a resource | Tagging, Write | gatewayRoute, mesh, route, virtualGateway, virtualNode, virtualRouter, virtualService | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appmesh:UpdateGatewayRoute` | Grants permission to update an existing gateway route for a specified service mesh and virtual gateway | Write | gatewayRoute\*, virtualService | `aws:ResourceTag/${TagKey}` |
| `appmesh:UpdateMesh` | Grants permission to update an existing service mesh | Write | mesh\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:UpdateRoute` | Grants permission to update an existing route for a specified service mesh and virtual router | Write | route\*, virtualNode | `aws:ResourceTag/${TagKey}` |
| `appmesh:UpdateVirtualGateway` | Grants permission to update an existing virtual gateway in a specified service mesh | Write | virtualGateway\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:UpdateVirtualNode` | Grants permission to update an existing virtual node in a specified service mesh | Write | virtualNode\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:UpdateVirtualRouter` | Grants permission to update an existing virtual router in a specified service mesh | Write | virtualRouter\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:UpdateVirtualService` | Grants permission to update an existing virtual service in a specified service mesh | Write | virtualNode, virtualRouter, virtualService\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:DeleteMeshPolicy` | Grants permission to delete the RAM access control policy for a mesh | Write | mesh\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:GetMeshPolicy` | Grants permission to read the RAM access control policy for a mesh | Read | mesh\* | `aws:ResourceTag/${TagKey}` |
| `appmesh:PutMeshPolicy` | Grants permission to define the RAM access control policy for a mesh | Write | mesh\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `gatewayRoute` | `arn:${Partition}:appmesh:${Region}:${Account}:mesh/${MeshName}/virtualGateway/${VirtualGatewayName}/gatewayRoute/${GatewayRouteName}` | `aws:ResourceTag/${TagKey}` |
| `mesh` | `arn:${Partition}:appmesh:${Region}:${Account}:mesh/${MeshName}` | `aws:ResourceTag/${TagKey}` |
| `route` | `arn:${Partition}:appmesh:${Region}:${Account}:mesh/${MeshName}/virtualRouter/${VirtualRouterName}/route/${RouteName}` | `aws:ResourceTag/${TagKey}` |
| `virtualGateway` | `arn:${Partition}:appmesh:${Region}:${Account}:mesh/${MeshName}/virtualGateway/${VirtualGatewayName}` | `aws:ResourceTag/${TagKey}` |
| `virtualNode` | `arn:${Partition}:appmesh:${Region}:${Account}:mesh/${MeshName}/virtualNode/${VirtualNodeName}` | `aws:ResourceTag/${TagKey}` |
| `virtualRouter` | `arn:${Partition}:appmesh:${Region}:${Account}:mesh/${MeshName}/virtualRouter/${VirtualRouterName}` | `aws:ResourceTag/${TagKey}` |
| `virtualService` | `arn:${Partition}:appmesh:${Region}:${Account}:mesh/${MeshName}/virtualService/${VirtualServiceName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions by the tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters actions by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateGatewayRoute` | not listed | `appmesh:CreateGatewayRoute`, `appmesh:TagResource` |
| `CreateMesh` | not listed | `appmesh:CreateMesh`, `appmesh:TagResource` |
| `CreateRoute` | not listed | `appmesh:CreateRoute`, `appmesh:TagResource` |
| `CreateVirtualGateway` | not listed | `appmesh:CreateVirtualGateway`, `appmesh:TagResource` |
| `CreateVirtualNode` | not listed | `appmesh:CreateVirtualNode`, `appmesh:TagResource`, `iam:PassRole` |
| `CreateVirtualRouter` | not listed | `appmesh:CreateVirtualRouter`, `appmesh:TagResource` |
| `CreateVirtualService` | not listed | `appmesh:CreateVirtualService`, `appmesh:TagResource` |
| `DeleteGatewayRoute` | not listed | `appmesh:DeleteGatewayRoute` |
| `DeleteMesh` | not listed | `appmesh:DeleteMesh` |
| `DeleteRoute` | not listed | `appmesh:DeleteRoute` |
| `DeleteVirtualGateway` | not listed | `appmesh:DeleteVirtualGateway` |
| `DeleteVirtualNode` | not listed | `appmesh:DeleteVirtualNode` |
| `DeleteVirtualRouter` | not listed | `appmesh:DeleteVirtualRouter` |
| `DeleteVirtualService` | not listed | `appmesh:DeleteVirtualService` |
| `DescribeGatewayRoute` | not listed | `appmesh:DescribeGatewayRoute` |
| `DescribeMesh` | not listed | `appmesh:DescribeMesh` |
| `DescribeRoute` | not listed | `appmesh:DescribeRoute` |
| `DescribeVirtualGateway` | not listed | `appmesh:DescribeVirtualGateway` |
| `DescribeVirtualNode` | not listed | `appmesh:DescribeVirtualNode` |
| `DescribeVirtualRouter` | not listed | `appmesh:DescribeVirtualRouter` |
| `DescribeVirtualService` | not listed | `appmesh:DescribeVirtualService` |
| `ListGatewayRoutes` | not listed | `appmesh:ListGatewayRoutes` |
| `ListMeshes` | not listed | `appmesh:ListMeshes` |
| `ListRoutes` | not listed | `appmesh:ListRoutes` |
| `ListTagsForResource` | not listed | `appmesh:ListTagsForResource` |
| `ListVirtualGateways` | not listed | `appmesh:ListVirtualGateways` |
| `ListVirtualNodes` | not listed | `appmesh:ListVirtualNodes` |
| `ListVirtualRouters` | not listed | `appmesh:ListVirtualRouters` |
| `ListVirtualServices` | not listed | `appmesh:ListVirtualServices` |
| `TagResource` | not listed | `appmesh:TagResource` |
| `UntagResource` | not listed | `appmesh:UntagResource` |
| `UpdateGatewayRoute` | not listed | `appmesh:UpdateGatewayRoute` |
| `UpdateMesh` | not listed | `appmesh:UpdateMesh` |
| `UpdateRoute` | not listed | `appmesh:UpdateRoute` |
| `UpdateVirtualGateway` | not listed | `appmesh:UpdateVirtualGateway` |
| `UpdateVirtualNode` | not listed | `appmesh:UpdateVirtualNode` |
| `UpdateVirtualRouter` | not listed | `appmesh:UpdateVirtualRouter` |
| `UpdateVirtualService` | not listed | `appmesh:UpdateVirtualService` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appmesh.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/app-mesh/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/app-mesh/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

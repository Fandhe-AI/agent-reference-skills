---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appmesh-preview.html
---

# AWS App Mesh Preview IAM actions, resources and condition keys (`appmesh-preview`)

## Signature / Usage

Use `appmesh-preview:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `appmesh-preview` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `appmesh-preview:CreateGatewayRoute` | Grants permission to create a gateway route that is associated with a virtual gateway | Write | gatewayRoute\*, virtualService | not listed |
| `appmesh-preview:CreateMesh` | Grants permission to create a service mesh | Write | mesh\* | not listed |
| `appmesh-preview:CreateRoute` | Grants permission to create a route that is associated with a virtual router | Write | route\*, virtualNode | not listed |
| `appmesh-preview:CreateVirtualGateway` | Grants permission to create a virtual gateway within a service mesh | Write | virtualGateway\* | not listed |
| `appmesh-preview:CreateVirtualNode` | Grants permission to create a virtual node within a service mesh | Write | virtualNode\*, virtualService | not listed |
| `appmesh-preview:CreateVirtualRouter` | Grants permission to create a virtual router within a service mesh | Write | virtualRouter\* | not listed |
| `appmesh-preview:CreateVirtualService` | Grants permission to create a virtual service within a service mesh | Write | virtualNode, virtualRouter, virtualService\* | not listed |
| `appmesh-preview:DeleteGatewayRoute` | Grants permission to delete an existing gateway route | Write | gatewayRoute\* | not listed |
| `appmesh-preview:DeleteMesh` | Grants permission to delete an existing service mesh | Write | mesh\* | not listed |
| `appmesh-preview:DeleteRoute` | Grants permission to delete an existing route | Write | route\* | not listed |
| `appmesh-preview:DeleteVirtualGateway` | Grants permission to delete an existing virtual gateway | Write | virtualGateway\* | not listed |
| `appmesh-preview:DeleteVirtualNode` | Grants permission to delete an existing virtual node | Write | virtualNode\* | not listed |
| `appmesh-preview:DeleteVirtualRouter` | Grants permission to delete an existing virtual router | Write | virtualRouter\* | not listed |
| `appmesh-preview:DeleteVirtualService` | Grants permission to delete an existing virtual service | Write | virtualService\* | not listed |
| `appmesh-preview:DescribeGatewayRoute` | Grants permission to describe an existing gateway route | Read | gatewayRoute\* | not listed |
| `appmesh-preview:DescribeMesh` | Grants permission to describe an existing service mesh | Read | mesh\* | not listed |
| `appmesh-preview:DescribeRoute` | Grants permission to describe an existing route | Read | route\* | not listed |
| `appmesh-preview:DescribeVirtualGateway` | Grants permission to describe an existing virtual gateway | Read | virtualGateway\* | not listed |
| `appmesh-preview:DescribeVirtualNode` | Grants permission to describe an existing virtual node | Read | virtualNode\* | not listed |
| `appmesh-preview:DescribeVirtualRouter` | Grants permission to describe an existing virtual router | Read | virtualRouter\* | not listed |
| `appmesh-preview:DescribeVirtualService` | Grants permission to describe an existing virtual service | Read | virtualService\* | not listed |
| `appmesh-preview:ListGatewayRoutes` | Grants permission to list existing gateway routes in a service mesh | List | virtualGateway\* | not listed |
| `appmesh-preview:ListMeshes` | Grants permission to list existing service meshes | List | not listed | not listed |
| `appmesh-preview:ListRoutes` | Grants permission to list existing routes in a service mesh | List | virtualRouter\* | not listed |
| `appmesh-preview:ListVirtualGateways` | Grants permission to list existing virtual gateways in a service mesh | List | mesh\* | not listed |
| `appmesh-preview:ListVirtualNodes` | Grants permission to list existing virtual nodes | List | mesh\* | not listed |
| `appmesh-preview:ListVirtualRouters` | Grants permission to list existing virtual routers in a service mesh | List | mesh\* | not listed |
| `appmesh-preview:ListVirtualServices` | Grants permission to list existing virtual services in a service mesh | List | mesh\* | not listed |
| `appmesh-preview:StreamAggregatedResources` | Grants permission to receive streamed resources for an App Mesh endpoint (VirtualNode/VirtualGateway) | Read | virtualGateway, virtualNode | not listed |
| `appmesh-preview:UpdateGatewayRoute` | Grants permission to update an existing gateway route for a specified service mesh and virtual gateway | Write | gatewayRoute\*, virtualService | not listed |
| `appmesh-preview:UpdateMesh` | Grants permission to update an existing service mesh | Write | mesh\* | not listed |
| `appmesh-preview:UpdateRoute` | Grants permission to update an existing route for a specified service mesh and virtual router | Write | route\*, virtualNode | not listed |
| `appmesh-preview:UpdateVirtualGateway` | Grants permission to update an existing virtual gateway in a specified service mesh | Write | virtualGateway\* | not listed |
| `appmesh-preview:UpdateVirtualNode` | Grants permission to update an existing virtual node in a specified service mesh | Write | virtualNode\* | not listed |
| `appmesh-preview:UpdateVirtualRouter` | Grants permission to update an existing virtual router in a specified service mesh | Write | virtualRouter\* | not listed |
| `appmesh-preview:UpdateVirtualService` | Grants permission to update an existing virtual service in a specified service mesh | Write | virtualNode, virtualRouter, virtualService\* | not listed |
| `appmesh-preview:DeleteMeshPolicy` | Grants permission to delete the RAM access control policy for a mesh | Write | mesh\* | not listed |
| `appmesh-preview:GetMeshPolicy` | Grants permission to read the RAM access control policy for a mesh | Read | mesh\* | not listed |
| `appmesh-preview:PutMeshPolicy` | Grants permission to define the RAM access control policy for a mesh | Write | mesh\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `gatewayRoute` | `arn:${Partition}:appmesh-preview:${Region}:${Account}:mesh/${MeshName}/virtualGateway/${VirtualGatewayName}/gatewayRoute/${GatewayRouteName}` | not listed |
| `mesh` | `arn:${Partition}:appmesh-preview:${Region}:${Account}:mesh/${MeshName}` | not listed |
| `route` | `arn:${Partition}:appmesh-preview:${Region}:${Account}:mesh/${MeshName}/virtualRouter/${VirtualRouterName}/route/${RouteName}` | not listed |
| `virtualGateway` | `arn:${Partition}:appmesh-preview:${Region}:${Account}:mesh/${MeshName}/virtualGateway/${VirtualGatewayName}` | not listed |
| `virtualNode` | `arn:${Partition}:appmesh-preview:${Region}:${Account}:mesh/${MeshName}/virtualNode/${VirtualNodeName}` | not listed |
| `virtualRouter` | `arn:${Partition}:appmesh-preview:${Region}:${Account}:mesh/${MeshName}/virtualRouter/${VirtualRouterName}` | not listed |
| `virtualService` | `arn:${Partition}:appmesh-preview:${Region}:${Account}:mesh/${MeshName}/virtualService/${VirtualServiceName}` | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appmesh-preview.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS App Mesh User Guide and the AWS App Mesh API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `appmesh-preview:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

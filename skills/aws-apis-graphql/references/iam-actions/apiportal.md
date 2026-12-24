---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apiportal.html
---

# AWS API Portal IAM actions, resources and condition keys (`apiportal`)

## Signature / Usage

Use `apiportal:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `apiportal` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/apigateway/latest/developerguide/apiportal-portals-access.html (lines 44-60 of its Markdown twin https://docs.aws.amazon.com/apigateway/latest/developerguide/apiportal-portals-access.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 4 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": [
           "apiportal:GetProduct",
           "apiportal:GetProductPage",
           "apiportal:GetProductApiPage"
         ],
         "Resource": [
           "arn:aws:apiportal:us-east-1:111122223333:products/product-id",
           "arn:aws:apiportal:us-east-1:111122223333:products/product-id/*"
         ]
       }
     ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `apiportal:AssociateManagedApis` | Grants permission to associate managed APIs with a product | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:CreateManagedApi` | Grants permission to create a managed API from a discovered API | Write | ManagedApi\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apiportal:CreatePortal` | Grants permission to create a portal | Write | Portal\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apiportal:CreatePortalPreview` | Grants permission to create a preview of a portal | Write | Portal\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:CreateProduct` | Grants permission to create a product | Write | Product\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apiportal:CreateProductApiPage` | Grants permission to create an API reference page in a product | Write | ProductApiPage\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apiportal:CreateProductPage` | Grants permission to create a documentation page in a product | Write | ProductPage\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apiportal:DeleteDiscoveryConfiguration` | Grants permission to delete the API discovery configuration for an account | Write | DiscoveryConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:DeleteManagedApi` | Grants permission to delete a managed API | Write | ManagedApi\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:DeleteOrganizationDiscoveryConfiguration` | Grants permission to delete the API discovery configuration for an organization | Write | OrganizationDiscoveryConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:DeletePortal` | Grants permission to delete a portal | Write | Portal\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:DeleteProduct` | Grants permission to delete a product | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:DeleteProductApiPage` | Grants permission to delete an API reference page from a product | Write | ProductApiPage\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:DeleteProductPage` | Grants permission to delete a documentation page from a product | Write | ProductPage\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:DeleteProductSharingPolicy` | Grants permission to delete the sharing policy of a product | Permissions management, Write | ProductSharingPolicy\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:DisassociateManagedApis` | Grants permission to disassociate managed APIs from a product | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:GetApiInventoryItem` | Grants permission to retrieve details of a discovered API in the API inventory | Read | not listed | not listed |
| `apiportal:GetDiscoveryConfiguration` | Grants permission to retrieve the API discovery configuration for an account | Read | DiscoveryConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:GetManagedApi` | Grants permission to retrieve a managed API | Read | ManagedApi\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:GetOrganizationDiscoveryConfiguration` | Grants permission to retrieve the API discovery configuration for an organization | Read | OrganizationDiscoveryConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:GetPortal` | Grants permission to retrieve a portal | Read | Portal\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:GetProduct` | Grants permission to retrieve a product | Read | Product\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:GetProductApiPage` | Grants permission to retrieve an API reference page in a product | Read | ProductApiPage\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:GetProductPage` | Grants permission to retrieve a documentation page in a product | Read | ProductPage\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:GetProductSharingPolicy` | Grants permission to retrieve the sharing policy of a product | Read | ProductSharingPolicy\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:ListApiInventoryItems` | Grants permission to list discovered APIs in the API inventory | List | not listed | not listed |
| `apiportal:ListDiscoveryStatuses` | Grants permission to list API discovery statuses | List | not listed | not listed |
| `apiportal:ListManagedApiEvents` | Grants permission to list API security events for a managed API | List | ManagedApi\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:ListManagedApis` | Grants permission to list managed APIs | List | not listed | not listed |
| `apiportal:ListPortals` | Grants permission to list portals | List | not listed | not listed |
| `apiportal:ListProductApiPages` | Grants permission to list the API reference pages in a product | List | Product\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:ListProductPages` | Grants permission to list the documentation pages in a product | List | Product\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:ListProducts` | Grants permission to list products | List | not listed | not listed |
| `apiportal:ListTagsForResource` | Grants permission to list the tags for an API Portal resource | Read | DiscoveryConfiguration, ManagedApi, OrganizationDiscoveryConfiguration, Portal, Product, ProductApiPage, ProductPage, ProductSharingPolicy | `aws:ResourceTag/${TagKey}` |
| `apiportal:PutDiscoveryConfiguration` | Grants permission to create or update the API discovery configuration for an account | Write | DiscoveryConfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apiportal:PutOrganizationDiscoveryConfiguration` | Grants permission to create or update the API discovery configuration for an organization | Write | OrganizationDiscoveryConfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apiportal:PutProductSharingPolicy` | Grants permission to create or update the sharing policy of a product | Permissions management, Write | ProductSharingPolicy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apiportal:StartDiscovery` | Grants permission to start API discovery for a discovery configuration | Write | DiscoveryConfiguration\*, OrganizationDiscoveryConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:StopDiscovery` | Grants permission to stop API discovery for a discovery configuration | Write | DiscoveryConfiguration\*, OrganizationDiscoveryConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:TagResource` | Grants permission to add tags to an API Portal resource | Tagging, Write | DiscoveryConfiguration, ManagedApi, OrganizationDiscoveryConfiguration, Portal, Product, ProductApiPage, ProductPage, ProductSharingPolicy | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apiportal:UntagResource` | Grants permission to remove tags from an API Portal resource | Tagging, Write | DiscoveryConfiguration, ManagedApi, OrganizationDiscoveryConfiguration, Portal, Product, ProductApiPage, ProductPage, ProductSharingPolicy | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apiportal:UpdatePortal` | Grants permission to update a portal | Write | Portal\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:UpdatePortalPublishStatus` | Grants permission to publish or unpublish a portal | Write | Portal\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:UpdateProduct` | Grants permission to update a product | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:UpdateProductApiPage` | Grants permission to update an API reference page in a product | Write | ProductApiPage\* | `aws:ResourceTag/${TagKey}` |
| `apiportal:UpdateProductPage` | Grants permission to update a documentation page in a product | Write | ProductPage\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `DiscoveryConfiguration` | `arn:${Partition}:apiportal:${Region}:${Account}:discoveryconfiguration` | `aws:ResourceTag/${TagKey}` |
| `ManagedApi` | `arn:${Partition}:apiportal:${Region}:${Account}:managedapis/${ManagedApiId}` | `aws:ResourceTag/${TagKey}` |
| `OrganizationDiscoveryConfiguration` | `arn:${Partition}:apiportal:${Region}:${Account}:orgdiscoveryconfiguration` | `aws:ResourceTag/${TagKey}` |
| `Portal` | `arn:${Partition}:apiportal:${Region}:${Account}:portals/${PortalId}` | `aws:ResourceTag/${TagKey}` |
| `Product` | `arn:${Partition}:apiportal:${Region}:${Account}:products/${ProductId}` | `aws:ResourceTag/${TagKey}` |
| `ProductApiPage` | `arn:${Partition}:apiportal:${Region}:${Account}:products/${ProductId}/apipages/${ProductApiPageId}` | `aws:ResourceTag/${TagKey}` |
| `ProductPage` | `arn:${Partition}:apiportal:${Region}:${Account}:products/${ProductId}/productpages/${ProductPageId}` | `aws:ResourceTag/${TagKey}` |
| `ProductSharingPolicy` | `arn:${Partition}:apiportal:${Region}:${Account}:products/${ProductId}/sharingpolicy` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateManagedApis` | not listed | `apiportal:AssociateManagedApis` |
| `CreateManagedApi` | not listed | `apiportal:CreateManagedApi`, `apiportal:TagResource` |
| `CreatePortal` | not listed | `apiportal:CreatePortal`, `apiportal:GetProduct`, `apiportal:TagResource` |
| `CreatePortalPreview` | not listed | `apiportal:CreatePortalPreview`, `apiportal:GetProduct` |
| `CreateProduct` | not listed | `apiportal:CreateProduct`, `apiportal:TagResource` |
| `CreateProductApiPage` | not listed | `apiportal:CreateProductApiPage`, `apiportal:TagResource` |
| `CreateProductPage` | not listed | `apiportal:CreateProductPage`, `apiportal:TagResource` |
| `DeleteDiscoveryConfiguration` | not listed | `apiportal:DeleteDiscoveryConfiguration` |
| `DeleteManagedApi` | not listed | `apiportal:DeleteManagedApi` |
| `DeleteOrganizationDiscoveryConfiguration` | not listed | `apiportal:DeleteOrganizationDiscoveryConfiguration` |
| `DeletePortal` | not listed | `apiportal:DeletePortal` |
| `DeleteProduct` | not listed | `apiportal:DeleteProduct` |
| `DeleteProductApiPage` | not listed | `apiportal:DeleteProductApiPage` |
| `DeleteProductPage` | not listed | `apiportal:DeleteProductPage` |
| `DeleteProductSharingPolicy` | not listed | `apiportal:DeleteProductSharingPolicy` |
| `DisassociateManagedApis` | not listed | `apiportal:DisassociateManagedApis` |
| `GetApiInventoryItem` | not listed | `apiportal:GetApiInventoryItem` |
| `GetDiscoveryConfiguration` | not listed | `apiportal:GetDiscoveryConfiguration` |
| `GetManagedApi` | not listed | `apiportal:GetManagedApi` |
| `GetOrganizationDiscoveryConfiguration` | not listed | `apiportal:GetOrganizationDiscoveryConfiguration` |
| `GetPortal` | not listed | `apiportal:GetPortal` |
| `GetProduct` | not listed | `apiportal:GetProduct` |
| `GetProductApiPage` | not listed | `apiportal:GetProductApiPage` |
| `GetProductPage` | not listed | `apiportal:GetProductPage` |
| `GetProductSharingPolicy` | not listed | `apiportal:GetProductSharingPolicy` |
| `ListApiInventoryItems` | not listed | `apiportal:ListApiInventoryItems` |
| `ListDiscoveryStatuses` | not listed | `apiportal:ListDiscoveryStatuses` |
| `ListManagedApiEvents` | not listed | `apiportal:ListManagedApiEvents` |
| `ListManagedApis` | not listed | `apiportal:ListManagedApis` |
| `ListPortals` | not listed | `apiportal:ListPortals` |
| `ListProductApiPages` | not listed | `apiportal:ListProductApiPages` |
| `ListProductPages` | not listed | `apiportal:ListProductPages` |
| `ListProducts` | not listed | `apiportal:ListProducts` |
| `ListTagsForResource` | not listed | `apiportal:ListTagsForResource` |
| `PutDiscoveryConfiguration` | not listed | `apiportal:PutDiscoveryConfiguration`, `apiportal:TagResource` |
| `PutOrganizationDiscoveryConfiguration` | not listed | `apiportal:PutOrganizationDiscoveryConfiguration`, `apiportal:TagResource` |
| `PutProductSharingPolicy` | not listed | `apiportal:PutProductSharingPolicy`, `apiportal:TagResource` |
| `StartDiscovery` | not listed | `apiportal:StartDiscovery` |
| `StopDiscovery` | not listed | `apiportal:StopDiscovery` |
| `TagResource` | not listed | `apiportal:TagResource` |
| `UntagResource` | not listed | `apiportal:UntagResource` |
| `UpdatePortal` | not listed | `apiportal:GetProduct`, `apiportal:UpdatePortal` |
| `UpdatePortalPublishStatus` | not listed | `apiportal:GetProduct`, `apiportal:UpdatePortalPublishStatus` |
| `UpdateProduct` | not listed | `apiportal:UpdateProduct` |
| `UpdateProductApiPage` | not listed | `apiportal:UpdateProductApiPage` |
| `UpdateProductPage` | not listed | `apiportal:UpdateProductPage` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apiportal.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/apigateway/latest/developerguide/apiportal-portals-access.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/apigateway/latest/developerguide/apiportal-portals-access.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 44-60 the Markdown twin wraps 4 placeholder values of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

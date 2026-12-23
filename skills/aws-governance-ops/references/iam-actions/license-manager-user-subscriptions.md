---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_license-manager-user-subscriptions.html
---

# AWS License Manager User Subscriptions IAM actions, resources and condition keys (`license-manager-user-subscriptions`)

## Signature / Usage

Use `license-manager-user-subscriptions:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `license-manager-user-subscriptions` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `license-manager-user-subscriptions:AssociateUser` | Grants permission to associate a subscribed user to an instance launched with license manager user subscriptions products | Write | identity-provider\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `license-manager-user-subscriptions:CreateLicenseServerEndpoint` | Grants permission to create a license server endpoint for a given server type for a given Identity Provider | Write | identity-provider\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `license-manager-user-subscriptions:DeleteLicenseServerEndpoint` | Grants permission to delete a license server endpoint for a given server type for a given Identity Provider | Write | identity-provider\*, license-server-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `license-manager-user-subscriptions:DeregisterIdentityProvider` | Grants permission to deregister Microsoft Active Directory with license-manager-user-subscriptions for a product | Write | identity-provider\* | `aws:ResourceTag/${TagKey}` |
| `license-manager-user-subscriptions:DisassociateUser` | Grants permission to disassociate a subscribed user from an instance launched with license manager user subscriptions products | Write | identity-provider\*, instance-user\* | `aws:ResourceTag/${TagKey}` |
| `license-manager-user-subscriptions:ListIdentityProviders` | Grants permission to list all the identity providers on license manager user subscriptions | List | not listed | not listed |
| `license-manager-user-subscriptions:ListInstances` | Grants permission to list all the instances launched with license manager user subscription products | List | not listed | not listed |
| `license-manager-user-subscriptions:ListLicenseServerEndpoints` | Grants permission to list license server endpoints | List | not listed | not listed |
| `license-manager-user-subscriptions:ListProductSubscriptions` | Grants permission to lists all the product subscriptions for a product and identity provider | List | identity-provider\* | `aws:ResourceTag/${TagKey}` |
| `license-manager-user-subscriptions:ListTagsForResource` | Grants permission to list tags for a selected resource | Read | identity-provider\*, instance-user\*, license-server-endpoint\*, product-subscription\* | `aws:ResourceTag/${TagKey}` |
| `license-manager-user-subscriptions:ListUserAssociations` | Grants permission to list all the users associated to an instance launched for a product | List | identity-provider\* | `aws:ResourceTag/${TagKey}` |
| `license-manager-user-subscriptions:RegisterIdentityProvider` | Grants permission to registers Microsoft Active Directory with license-manager-user-subscriptions for a product | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `license-manager-user-subscriptions:StartProductSubscription` | Grants permission to start product subscription for a user on a registered active directory for a product | Write | identity-provider\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `license-manager-user-subscriptions:StopProductSubscription` | Grants permission to stop product subscription for a user on a registered active directory for a product | Write | identity-provider\*, product-subscription\* | `aws:ResourceTag/${TagKey}` |
| `license-manager-user-subscriptions:TagResource` | Grants permission to tag a selected resource | Tagging, Write | identity-provider\*, instance-user\*, license-server-endpoint\*, product-subscription\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `license-manager-user-subscriptions:UntagResource` | Grants permission to untag a selected resource | Tagging, Write | identity-provider\*, instance-user\*, license-server-endpoint\*, product-subscription\* | `aws:ResourceTag/${TagKey}` |
| `license-manager-user-subscriptions:UpdateIdentityProviderSettings` | Grants permission to update the identity provider configuration | Write | identity-provider\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `identity-provider` | `arn:${Partition}:license-manager-user-subscriptions:${Region}:${Account}:identity-provider/${IdentityProviderId}` | `aws:ResourceTag/${TagKey}` |
| `instance-user` | `arn:${Partition}:license-manager-user-subscriptions:${Region}:${Account}:instance-user/${InstanceUserId}` | `aws:ResourceTag/${TagKey}` |
| `license-server-endpoint` | `arn:${Partition}:license-manager-user-subscriptions:${Region}:${Account}:license-server-endpoint/${LicenseServerEndpointId}` | `aws:ResourceTag/${TagKey}` |
| `product-subscription` | `arn:${Partition}:license-manager-user-subscriptions:${Region}:${Account}:product-subscription/${ProductSubscriptionId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateUser` | not listed | `license-manager-user-subscriptions:AssociateUser`, `license-manager-user-subscriptions:TagResource` |
| `CreateLicenseServerEndpoint` | not listed | `license-manager-user-subscriptions:CreateLicenseServerEndpoint`, `license-manager-user-subscriptions:TagResource` |
| `DeleteLicenseServerEndpoint` | not listed | `license-manager-user-subscriptions:DeleteLicenseServerEndpoint` |
| `DeregisterIdentityProvider` | not listed | `license-manager-user-subscriptions:DeregisterIdentityProvider` |
| `DisassociateUser` | not listed | `license-manager-user-subscriptions:DisassociateUser` |
| `ListIdentityProviders` | not listed | `license-manager-user-subscriptions:ListIdentityProviders` |
| `ListInstances` | not listed | `license-manager-user-subscriptions:ListInstances` |
| `ListLicenseServerEndpoints` | not listed | `license-manager-user-subscriptions:ListLicenseServerEndpoints` |
| `ListProductSubscriptions` | not listed | `license-manager-user-subscriptions:ListProductSubscriptions` |
| `ListTagsForResource` | not listed | `license-manager-user-subscriptions:ListTagsForResource` |
| `ListUserAssociations` | not listed | `license-manager-user-subscriptions:ListUserAssociations` |
| `RegisterIdentityProvider` | not listed | `license-manager-user-subscriptions:RegisterIdentityProvider`, `license-manager-user-subscriptions:TagResource` |
| `StartProductSubscription` | not listed | `license-manager-user-subscriptions:StartProductSubscription`, `license-manager-user-subscriptions:TagResource` |
| `StopProductSubscription` | not listed | `license-manager-user-subscriptions:StopProductSubscription` |
| `TagResource` | not listed | `license-manager-user-subscriptions:TagResource` |
| `UntagResource` | not listed | `license-manager-user-subscriptions:UntagResource` |
| `UpdateIdentityProviderSettings` | not listed | `license-manager-user-subscriptions:UpdateIdentityProviderSettings` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_license-manager-user-subscriptions.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS License Manager User Guide, the AWS License Manager API Reference, the License Manager Linux Subscriptions API Reference and the License Manager User Subscriptions API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `license-manager-user-subscriptions:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

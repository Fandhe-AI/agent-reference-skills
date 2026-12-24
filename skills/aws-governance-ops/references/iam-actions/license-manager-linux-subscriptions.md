---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_license-manager-linux-subscriptions.html
---

# AWS License Manager Linux Subscriptions Manager IAM actions, resources and condition keys (`license-manager-linux-subscriptions`)

## Signature / Usage

Use `license-manager-linux-subscriptions:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `license-manager-linux-subscriptions` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `license-manager-linux-subscriptions:DeregisterSubscriptionProvider` | Grants permission to permanently delete a subscription provider in AWS License Manager | Write | subscription-provider\* | `aws:ResourceTag/${TagKey}` |
| `license-manager-linux-subscriptions:GetRegisteredSubscriptionProvider` | Grants permission to get a subscription provider in AWS License Manager | Read | subscription-provider\* | `aws:ResourceTag/${TagKey}` |
| `license-manager-linux-subscriptions:GetServiceSettings` | Grants permission to get the service settings for Linux subscriptions in AWS License Manager | Read | not listed | not listed |
| `license-manager-linux-subscriptions:ListLinuxSubscriptionInstances` | Grants permission to list all instances with Linux subscriptions in AWS License Manager | Read | not listed | not listed |
| `license-manager-linux-subscriptions:ListLinuxSubscriptions` | Grants permission to list all Linux subscriptions in AWS License Manager | Read | not listed | not listed |
| `license-manager-linux-subscriptions:ListRegisteredSubscriptionProviders` | Grants permission to list subscription providers in AWS License Manager | Read | not listed | not listed |
| `license-manager-linux-subscriptions:ListTagsForResource` | Grants permission to list tags for a selected resource | Read | subscription-provider\* | `aws:ResourceTag/${TagKey}` |
| `license-manager-linux-subscriptions:RegisterSubscriptionProvider` | Grants permission to create a new subscription provider in AWS License Manager | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `license-manager-linux-subscriptions:TagResource` | Grants permission to tag a selected resource | Tagging, Write | subscription-provider\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `license-manager-linux-subscriptions:UntagResource` | Grants permission to untag a selected resource | Tagging, Write | subscription-provider\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `license-manager-linux-subscriptions:UpdateServiceSettings` | Grants permission to update the service settings for Linux subscriptions in AWS License Manager | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `subscription-provider` | `arn:${Partition}:license-manager-linux-subscriptions:${Region}:${Account}:subscription-provider/${SubscriptionProviderId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `DeregisterSubscriptionProvider` | not listed | `license-manager-linux-subscriptions:DeregisterSubscriptionProvider` |
| `GetRegisteredSubscriptionProvider` | not listed | `license-manager-linux-subscriptions:GetRegisteredSubscriptionProvider` |
| `GetServiceSettings` | not listed | `license-manager-linux-subscriptions:GetServiceSettings` |
| `ListLinuxSubscriptionInstances` | not listed | `license-manager-linux-subscriptions:ListLinuxSubscriptionInstances` |
| `ListLinuxSubscriptions` | not listed | `license-manager-linux-subscriptions:ListLinuxSubscriptions` |
| `ListRegisteredSubscriptionProviders` | not listed | `license-manager-linux-subscriptions:ListRegisteredSubscriptionProviders` |
| `ListTagsForResource` | not listed | `license-manager-linux-subscriptions:ListTagsForResource` |
| `RegisterSubscriptionProvider` | not listed | `license-manager-linux-subscriptions:RegisterSubscriptionProvider`, `license-manager-linux-subscriptions:TagResource` |
| `TagResource` | not listed | `license-manager-linux-subscriptions:TagResource` |
| `UntagResource` | not listed | `license-manager-linux-subscriptions:UntagResource` |
| `UpdateServiceSettings` | not listed | `license-manager-linux-subscriptions:UpdateServiceSettings` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_license-manager-linux-subscriptions.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS License Manager User Guide, the AWS License Manager API Reference, the License Manager Linux Subscriptions API Reference and the License Manager User Subscriptions API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `license-manager-linux-subscriptions:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

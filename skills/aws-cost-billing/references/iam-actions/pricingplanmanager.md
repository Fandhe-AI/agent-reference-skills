---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pricing-plan-manager.html
---

# AWS PricingPlanManager Service IAM actions, resources and condition keys (`pricingplanmanager`)

## Signature / Usage

Use `pricingplanmanager:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `pricingplanmanager` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `pricingplanmanager:ApprovePaidSubscription` | Grants permission to approve paid subscription | Write | not listed | not listed |
| `pricingplanmanager:AssociateResourcesToSubscription` | Grants permission to associate resources with a subscription | Write | not listed | not listed |
| `pricingplanmanager:CancelSubscription` | Grants permission to cancel a subscription | Write | not listed | not listed |
| `pricingplanmanager:CancelSubscriptionChange` | Grants permission to cancel a scheduled change for a subscription | Write | not listed | not listed |
| `pricingplanmanager:CreateSubscription` | Grants permission to create a subscription | Write | not listed | not listed |
| `pricingplanmanager:DisassociateResourcesFromSubscription` | Grants permission to disassociate resources from a subscription | Write | not listed | not listed |
| `pricingplanmanager:GetSubscription` | Grants permission to get the details for a subscription | Read | not listed | not listed |
| `pricingplanmanager:ListSubscriptions` | Grants permission to list subscriptions in your account | Read | not listed | not listed |
| `pricingplanmanager:UpdateSubscription` | Grants permission to update a subscription | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `subscription` | `arn:${Partition}:pricingplanmanager::${Account}:subscription/${SubscriptionId}` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ApprovePaidSubscription` | not listed | `pricingplanmanager:ApprovePaidSubscription` |
| `AssociateResourcesToSubscription` | not listed | `pricingplanmanager:AssociateResourcesToSubscription` |
| `CancelSubscription` | not listed | `pricingplanmanager:CancelSubscription` |
| `CancelSubscriptionChange` | not listed | `pricingplanmanager:CancelSubscriptionChange` |
| `CreateSubscription` | not listed | `pricingplanmanager:ApprovePaidSubscription`, `pricingplanmanager:CreateSubscription` |
| `DisassociateResourcesFromSubscription` | not listed | `pricingplanmanager:DisassociateResourcesFromSubscription` |
| `GetSubscription` | not listed | `pricingplanmanager:GetSubscription` |
| `ListSubscriptions` | not listed | `pricingplanmanager:ListSubscriptions` |
| `UpdateSubscription` | not listed | `pricingplanmanager:UpdateSubscription` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pricing-plan-manager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: the service's own guide is not published at the address that the Service Authorization Reference links: that IAM page (https://docs.aws.amazon.com/pricingplanmanager/userguide/security.html), its Markdown twin, the guide's index and its table of contents all return HTTP 404 (checked 2026-12-17), so no page of the service's own guide could be searched; none of the 655 pages of the IAM User Guide searched (Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `pricingplanmanager:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

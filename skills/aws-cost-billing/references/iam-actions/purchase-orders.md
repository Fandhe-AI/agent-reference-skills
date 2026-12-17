---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_purchase-orders.html
---

# AWS Purchase Orders Console IAM actions, resources and condition keys (`purchase-orders`)

## Signature / Usage

Use `purchase-orders:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `purchase-orders` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html (lines 527-540 of its Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "VisualEditor0",
            "Effect": "Allow",
            "Action": [
                "aws-portal:ViewBilling",
                "purchase-orders:*"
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
| `purchase-orders:AddPurchaseOrder` | Grants permission to add a new purchase order | Write | purchase-order\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `purchase-orders:DeletePurchaseOrder` | Grants permission to delete a purchase order | Write | purchase-order\* | `aws:ResourceTag/${TagKey}` |
| `purchase-orders:GetConsoleActionSetEnforced` | Grants permission to view whether existing or fine-grained IAM actions are being used to control authorization to Billing, Cost Management, and Account consoles | Read | not listed | not listed |
| `purchase-orders:GetPurchaseOrder` | Grants permission to get a purchase order | Read | purchase-order\* | `aws:ResourceTag/${TagKey}` |
| `purchase-orders:ListPurchaseOrderInvoices` | Grants permission to list purchase order invoices | List | purchase-order\* | `aws:ResourceTag/${TagKey}` |
| `purchase-orders:ListPurchaseOrders` | Grants permission to list all purchase orders for an account | List | not listed | not listed |
| `purchase-orders:ListTagsForResource` | Grants permission to list tags for a purchase order | Read | purchase-order | `aws:ResourceTag/${TagKey}` |
| `purchase-orders:ModifyPurchaseOrders` | Grants permission to modify purchase orders and details | Write | purchase-order\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `purchase-orders:TagResource` | Grants permission to tag purchase orders with given key value pairs | Tagging, Write | purchase-order\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `purchase-orders:UntagResource` | Grants permission to remove tags from a purchase order | Tagging, Write | purchase-order\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `purchase-orders:UpdateConsoleActionSetEnforced` | Grants permission to change whether existing or fine-grained IAM actions will be used to control authorization to Billing, Cost Management, and Account consoles | Write | not listed | not listed |
| `purchase-orders:UpdatePurchaseOrder` | Grants permission to update an existing purchase order | Write | purchase-order\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `purchase-orders:UpdatePurchaseOrderStatus` | Grants permission to set purchase order status | Write | purchase-order\* | `aws:ResourceTag/${TagKey}` |
| `purchase-orders:ViewPurchaseOrders` | Grants permission to view purchase orders and details | Read | purchase-order | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `purchase-order` | `arn:${Partition}:purchase-orders::${Account}:purchase-order/${ResourceName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the set of tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_purchase-orders.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pricing.html
---

# AWS Price List IAM actions, resources and condition keys (`pricing`)

## Signature / Usage

Use `pricing:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `pricing` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html (lines 386-403 of its Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "pricing:DescribeServices",
                "pricing:GetAttributeValues",
                "pricing:GetProducts",
                "pricing:GetPriceListFileUrl",
                "pricing:ListPriceLists"
            ],
            "Resource": [
                "*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `pricing:DescribeServices` | Grants permission to retrieve service details for all (paginated) services (if serviceCode is not set) or service detail for a particular service (if given serviceCode) | Read | not listed | not listed |
| `pricing:GetAttributeValues` | Grants permission to retrieve all (paginated) possible values for a given attribute | Read | not listed | not listed |
| `pricing:GetPriceListFileUrl` | Grants permission to retrieve the price list file URL for the given parameters | Read | not listed | not listed |
| `pricing:GetProducts` | Grants permission to retrieve all matching products with given search criteria | Read | not listed | not listed |
| `pricing:ListPriceLists` | Grants permission to list all (paginated) eligible price lists for the given parameters | Read | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `DescribeServices` | not listed | `pricing:DescribeServices` |
| `GetAttributeValues` | not listed | `pricing:GetAttributeValues` |
| `GetPriceListFileUrl` | not listed | `pricing:GetPriceListFileUrl` |
| `GetProducts` | not listed | `pricing:GetProducts` |
| `ListPriceLists` | not listed | `pricing:ListPriceLists` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pricing.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

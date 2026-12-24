---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_aws-catalog.html
---

# AWS Glue Data Catalog IAM actions, resources and condition keys (`aws-catalog`)

## Signature / Usage

Use `aws-catalog:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `aws-catalog` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/glue/latest/dg/catalog-auto-discovery.html (lines 36-74 of its Markdown twin https://docs.aws.amazon.com/glue/latest/dg/catalog-auto-discovery.md, retrieved 2026-12-23, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "aws-catalog:PutCatalogDiscovery",
                "aws-catalog:GetCatalogDiscovery"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "resource-explorer-2:CreateIndex"
            ],
            "Resource": "arn:aws:resource-explorer-2:*:*:index/*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "resource-explorer-2:CreateStreamingAccessForService"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "iam:CreateServiceLinkedRole"
            ],
            "Resource": "arn:aws:iam::*:role/aws-service-role/resource-explorer-2.amazonaws.com/AWSServiceRoleForResourceExplorer",
            "Condition": {
                "StringEquals": {
                    "iam:AWSServiceName": "resource-explorer-2.amazonaws.com"
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `aws-catalog:GetCatalogDiscovery` | Grants permission to retrieve the catalog discovery settings | Read | not listed | not listed |
| `aws-catalog:PutCatalogDiscovery` | Grants permission to update the catalog discovery settings | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_aws-catalog.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/glue/latest/dg/catalog-auto-discovery.html (retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/glue/latest/dg/catalog-auto-discovery.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

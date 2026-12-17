---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-data-exports.html
---

# AWS Billing And Cost Management Data Exports IAM actions, resources and condition keys (`bcm-data-exports`)

## Signature / Usage

Use `bcm-data-exports:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `bcm-data-exports` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/cur/latest/userguide/bcm-data-exports-access.html (lines 107-126 of its Markdown twin https://docs.aws.amazon.com/cur/latest/userguide/bcm-data-exports-access.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowCreateCur20AnyBillingView",
            "Effect": "Allow",
            "Action": "bcm-data-exports:CreateExport",
            "Resource": [
                "arn:aws:bcm-data-exports:*:*:table/COST_AND_USAGE_REPORT",
                "arn:aws:bcm-data-exports:*:*:export/*",
                "arn:aws:billing::*:billingview/*"
            ]
        },{
            "Sid": "CurDataAccess",
            "Effect": "Allow",
            "Action": "cur:PutReportDefinition",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `bcm-data-exports:CreateExport` | Grants permission to create an export | Write | billingview, table\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bcm-data-exports:DeleteExport` | Grants permission to delete an export | Write | export\* | `aws:ResourceTag/${TagKey}` |
| `bcm-data-exports:GetExecution` | Grants permission to get the execution of an export | Read | export\* | `aws:ResourceTag/${TagKey}` |
| `bcm-data-exports:GetExport` | Grants permission to get an export | Read | export\* | `aws:ResourceTag/${TagKey}` |
| `bcm-data-exports:GetTable` | Grants permission to get the details of a table | Read | table\* | not listed |
| `bcm-data-exports:ListExecutions` | Grants permission to list all executions of an export | List | export\* | `aws:ResourceTag/${TagKey}` |
| `bcm-data-exports:ListExports` | Grants permission to list all exports | List | not listed | not listed |
| `bcm-data-exports:ListTables` | Grants permission to list all available tables | List | not listed | not listed |
| `bcm-data-exports:ListTagsForResource` | Grants permission to list tags for a resource | Read | export\* | `aws:ResourceTag/${TagKey}` |
| `bcm-data-exports:TagResource` | Grants permission to tag a resource | Tagging, Write | export\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bcm-data-exports:UntagResource` | Grants permission to untag a resource | Tagging, Write | export\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bcm-data-exports:UpdateExport` | Grants permission to update an export | Write | billingview, export\*, table\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `billingview` | `arn:${Partition}:billing::${Account}:billingview/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `export` | `arn:${Partition}:bcm-data-exports:${Region}:${Account}:export/${Identifier}` | `aws:ResourceTag/${TagKey}` |
| `table` | `arn:${Partition}:bcm-data-exports:${Region}:${Account}:table/${Identifier}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateExport` | not listed | `bcm-data-exports:CreateExport`, `bcm-data-exports:TagResource`, `cost-optimization-hub:GetRecommendation`, `cost-optimization-hub:ListRecommendations`, `cur:PutReportDefinition`, `cur:PutReportDefinition`, `sustainability:GetCarbonFootprintSummary` |
| `DeleteExport` | not listed | `bcm-data-exports:DeleteExport` |
| `GetExecution` | not listed | `bcm-data-exports:GetExecution` |
| `GetExport` | not listed | `bcm-data-exports:GetExport` |
| `GetTable` | not listed | `bcm-data-exports:GetTable` |
| `ListExecutions` | not listed | `bcm-data-exports:ListExecutions` |
| `ListExports` | not listed | `bcm-data-exports:ListExports` |
| `ListTables` | not listed | `bcm-data-exports:ListTables` |
| `ListTagsForResource` | not listed | `bcm-data-exports:ListTagsForResource` |
| `TagResource` | not listed | `bcm-data-exports:TagResource` |
| `UntagResource` | not listed | `bcm-data-exports:UntagResource` |
| `UpdateExport` | not listed | `bcm-data-exports:UpdateExport` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-data-exports.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/cur/latest/userguide/bcm-data-exports-access.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/cur/latest/userguide/bcm-data-exports-access.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

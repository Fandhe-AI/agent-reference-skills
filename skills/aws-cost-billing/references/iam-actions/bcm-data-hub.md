---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-data-hub.html
---

# AWS Billing and Cost Management Data Hub IAM actions, resources and condition keys (`bcm-data-hub`)

## Signature / Usage

Use `bcm-data-hub:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `bcm-data-hub` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/security-iam.html (lines 202-212 of its Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/security-iam.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "DenyDataHubDatasetCreation",
            "Effect": "Deny",
            "Action": "bcm-data-hub:CreateDataset",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `bcm-data-hub:CancelQueryExecution` | Grants permission to cancel a query execution | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bcm-data-hub:CreateDataset` | Grants permission to create a dataset | Write | dataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bcm-data-hub:DeleteDataset` | Grants permission to delete a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bcm-data-hub:GetDataset` | Grants permission to get a dataset | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bcm-data-hub:GetDatasetSchema` | Grants permission to get a dataset schema | Read | not listed | not listed |
| `bcm-data-hub:GetQueryExecution` | Grants permission to get a query execution | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bcm-data-hub:GetQueryExecutionResults` | Grants permission to get query execution results | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bcm-data-hub:ListDatasets` | Grants permission to list datasets | List | not listed | not listed |
| `bcm-data-hub:ListQueryExecutions` | Grants permission to list query executions | List | not listed | not listed |
| `bcm-data-hub:ListTagsForResource` | Grants permission to list tags for a resource | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bcm-data-hub:StartQueryExecution` | Grants permission to start a query execution | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `bcm-data-hub:TagResource` | Grants permission to tag a resource | Tagging, Write | dataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bcm-data-hub:UntagResource` | Grants permission to untag a resource | Tagging, Write | dataset\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bcm-data-hub:UpdateDataset` | Grants permission to update a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `dataset` | `arn:${Partition}:bcm-data-hub:${Region}:${Account}:dataset/${Identifier}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-data-hub.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/security-iam.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/security-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

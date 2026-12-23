---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cur.html
---

# AWS Cost and Usage Report IAM actions, resources and condition keys (`cur`)

## Signature / Usage

Use `cur:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cur` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html (lines 491-511 of its Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ManageSampleReport",
            "Effect": "Allow",
			"Action": [
                "cur:PutReportDefinition", 
                "cur:DeleteReportDefinition",
                "cur:ModifyReportDefinition"
            ],
            "Resource": "arn:aws:cur:*:123456789012:definition/sample-report"
        },
        {
            "Sid": "DescribeReportDefs",
            "Effect": "Allow",
            "Action": "cur:DescribeReportDefinitions",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cur:DeleteReportDefinition` | Grants permission to delete Cost and Usage Report Definition | Write | cur\* | not listed |
| `cur:DescribeReportDefinitions` | Grants permission to get Cost and Usage Report Definitions | Read | not listed | not listed |
| `cur:ListTagsForResource` | Grants permission to list tags for a resource | Read | cur\* | `aws:ResourceTag/${TagKey}` |
| `cur:ModifyReportDefinition` | Grants permission to modify Cost and Usage Report Definition | Write | cur\* | not listed |
| `cur:PutReportDefinition` | Grants permission to write Cost and Usage Report Definition | Write | cur\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cur:TagResource` | Grants permission to tag a resource | Tagging, Write | cur\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cur:UntagResource` | Grants permission to untag a resource | Tagging, Write | cur\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cur:GetClassicReport` | Grants permission to get Bills CSV report | Read | not listed | not listed |
| `cur:GetClassicReportPreferences` | Grants permission to get the classic report enablement status for Usage Reports | Read | not listed | not listed |
| `cur:GetUsageReport` | Grants permission to get list of AWS services, usage type and operation for the Usage Report workflow. Allows or denies download of usage reports too | Read | not listed | not listed |
| `cur:PutClassicReportPreferences` | Grants permission to enable classic reports | Write | not listed | not listed |
| `cur:ValidateReportDestination` | Grants permission to validates if the s3 bucket exists with appropriate permissions for CUR delivery | Read | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `cur` | `arn:${Partition}:cur:${Region}:${Account}:definition/${ReportName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `DeleteReportDefinition` | not listed | `cur:DeleteReportDefinition` |
| `DescribeReportDefinitions` | not listed | `cur:DescribeReportDefinitions` |
| `ListTagsForResource` | not listed | `cur:ListTagsForResource` |
| `ModifyReportDefinition` | not listed | `cur:ModifyReportDefinition` |
| `PutReportDefinition` | not listed | `cur:PutReportDefinition`, `cur:TagResource` |
| `TagResource` | not listed | `cur:TagResource` |
| `UntagResource` | not listed | `cur:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cur.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

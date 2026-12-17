---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-dashboards.html
---

# AWS Billing and Cost Management Dashboards IAM actions, resources and condition keys (`bcm-dashboards`)

## Signature / Usage

Use `bcm-dashboards:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `bcm-dashboards` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/cost-management/latest/userguide/dashboards-getting-started.html (lines 68-83 of its Markdown twin https://docs.aws.amazon.com/cost-management/latest/userguide/dashboards-getting-started.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "bcm-dashboards:CreateDashboard",
                "bcm-dashboards:GetDashboard",
                "bcm-dashboards:UpdateDashboard",
                "bcm-dashboards:DeleteDashboard",
                "bcm-dashboards:ListDashboards"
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
| `bcm-dashboards:CreateDashboard` | Grants permission to create a dashboard | Write | not listed | not listed |
| `bcm-dashboards:CreateScheduledReport` | Grants permission to create a scheduled report | Write | not listed | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bcm-dashboards:DeleteDashboard` | Grants permission to delete a dashboard | Write | not listed | not listed |
| `bcm-dashboards:DeleteScheduledReport` | Grants permission to delete a scheduled report | Write | not listed | not listed |
| `bcm-dashboards:ExecuteScheduledReport` | Grants permission to execute a scheduled report | Write | not listed | not listed |
| `bcm-dashboards:GetDashboard` | Grants permission to get dashboard information | Read | not listed | not listed |
| `bcm-dashboards:GetResourcePolicy` | Grants permission to get the resource policy for a dashboard | Read | not listed | not listed |
| `bcm-dashboards:GetScheduledReport` | Grants permission to get scheduled report information | Read | not listed | not listed |
| `bcm-dashboards:ListDashboards` | Grants permission to list information about all of the dashboards for a user | Read | not listed | not listed |
| `bcm-dashboards:ListScheduledReports` | Grants permission to list information about all of the scheduled reports for a user | List | not listed | not listed |
| `bcm-dashboards:ListTagsForResource` | Grants permission to list all of the tags for a resource | Read | not listed | not listed |
| `bcm-dashboards:TagResource` | Grants permission to create a tag for a resource | Tagging, Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `bcm-dashboards:UntagResource` | Grants permission to remove a tag for a resource | Tagging, Write | not listed | `aws:TagKeys` |
| `bcm-dashboards:UpdateDashboard` | Grants permission to update an existing dashboard | Write | not listed | not listed |
| `bcm-dashboards:UpdateScheduledReport` | Grants permission to update an existing scheduled report | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `dashboard` | `arn:${Partition}:bcm-dashboards::${Account}:dashboard/${DashboardName}` | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `scheduled-report` | `arn:${Partition}:bcm-dashboards::${Account}:scheduled-report/${ScheduledReportName}` | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateDashboard` | not listed | `bcm-dashboards:CreateDashboard`, `bcm-dashboards:TagResource` |
| `CreateScheduledReport` | not listed | `bcm-dashboards:CreateScheduledReport`, `bcm-dashboards:TagResource`, `iam:PassRole` |
| `DeleteDashboard` | not listed | `bcm-dashboards:DeleteDashboard` |
| `DeleteScheduledReport` | not listed | `bcm-dashboards:DeleteScheduledReport` |
| `ExecuteScheduledReport` | not listed | `bcm-dashboards:ExecuteScheduledReport` |
| `GetDashboard` | not listed | `bcm-dashboards:GetDashboard` |
| `GetResourcePolicy` | not listed | `bcm-dashboards:GetResourcePolicy` |
| `GetScheduledReport` | not listed | `bcm-dashboards:GetScheduledReport` |
| `ListDashboards` | not listed | `bcm-dashboards:ListDashboards` |
| `ListScheduledReports` | not listed | `bcm-dashboards:ListScheduledReports` |
| `ListTagsForResource` | not listed | `bcm-dashboards:ListTagsForResource` |
| `TagResource` | not listed | `bcm-dashboards:TagResource` |
| `UntagResource` | not listed | `bcm-dashboards:UntagResource` |
| `UpdateDashboard` | not listed | `bcm-dashboards:UpdateDashboard` |
| `UpdateScheduledReport` | not listed | `bcm-dashboards:UpdateScheduledReport`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-dashboards.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/cost-management/latest/userguide/dashboards-getting-started.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/cost-management/latest/userguide/dashboards-getting-started.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

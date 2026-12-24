---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmonitor.html
---

# Amazon CloudWatch Network Synthetic Monitor IAM actions, resources and condition keys (`networkmonitor`)

## Signature / Usage

Use `networkmonitor:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `networkmonitor` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NW-permissions.html (lines 20-33 of its Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NW-permissions.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
"Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "cloudwatch:GetMetricData",
                "networkmonitor:Get*",
                "networkmonitor:List*"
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
| `networkmonitor:CreateMonitor` | Grants permission to create a monitor | Write | monitor\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkmonitor:CreateProbe` | Grants permission to create a probe | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `networkmonitor:DeleteMonitor` | Grants permission to delete a monitor | Write | monitor\* | `aws:ResourceTag/${TagKey}` |
| `networkmonitor:DeleteProbe` | Grants permission to delete a probe | Write | probe\* | `aws:ResourceTag/${TagKey}` |
| `networkmonitor:GetMonitor` | Grants permission to get information about a monitor | Read | monitor\* | `aws:ResourceTag/${TagKey}` |
| `networkmonitor:GetProbe` | Grants permission to get information about a probe | Read | probe\* | `aws:ResourceTag/${TagKey}` |
| `networkmonitor:ListMonitors` | Grants permission to list all monitors in an account and their statuses | List | not listed | not listed |
| `networkmonitor:ListTagsForResource` | Grants permission to list the tags for a resource | Read | monitor, probe | `aws:ResourceTag/${TagKey}` |
| `networkmonitor:TagResource` | Grants permission to add tags to a resource | Tagging, Write | monitor, probe | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkmonitor:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | monitor, probe | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkmonitor:UpdateMonitor` | Grants permission to update a monitor | Write | monitor\* | `aws:ResourceTag/${TagKey}` |
| `networkmonitor:UpdateProbe` | Grants permission to update a probe | Write | probe\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `monitor` | `arn:${Partition}:networkmonitor:${Region}:${Account}:monitor/${MonitorName}` | `aws:ResourceTag/${TagKey}` |
| `probe` | `arn:${Partition}:networkmonitor:${Region}:${Account}:probe/${ProbeId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateMonitor` | not listed | `networkmonitor:CreateMonitor`, `networkmonitor:TagResource` |
| `CreateProbe` | not listed | `networkmonitor:CreateProbe`, `networkmonitor:TagResource` |
| `DeleteMonitor` | not listed | `networkmonitor:DeleteMonitor` |
| `DeleteProbe` | not listed | `networkmonitor:DeleteProbe` |
| `GetMonitor` | not listed | `networkmonitor:GetMonitor` |
| `GetProbe` | not listed | `networkmonitor:GetProbe` |
| `ListMonitors` | not listed | `networkmonitor:ListMonitors` |
| `ListTagsForResource` | not listed | `networkmonitor:ListTagsForResource` |
| `TagResource` | not listed | `networkmonitor:TagResource` |
| `UntagResource` | not listed | `networkmonitor:UntagResource` |
| `UpdateMonitor` | not listed | `networkmonitor:UpdateMonitor` |
| `UpdateProbe` | not listed | `networkmonitor:UpdateProbe` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmonitor.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NW-permissions.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NW-permissions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

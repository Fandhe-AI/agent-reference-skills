---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rum.html
---

# AWS CloudWatch RUM IAM actions, resources and condition keys (`rum`)

## Signature / Usage

Use `rum:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `rum` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-get-started-authorization.html (lines 66-75 of its Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-get-started-authorization.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
  { 
   "Version":"2012-10-17",
   "Statement": [ 
     { 
       "Effect": "Allow",
       "Action": "rum:PutRumEvents",
       "Resource": "arn:aws:rum:us-east-2:123456789012:appmonitor/AppMonitorName"
     }
   ]
  }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `rum:BatchCreateRumMetricDefinitions` | Grants permission to create rum metric definitions | Write | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:BatchDeleteRumMetricDefinitions` | Grants permission to remove rum metric definitions | Write | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:BatchGetRumMetricDefinitions` | Grants permission to get rum metric definitions | Read | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:CreateAppMonitor` | Grants permission to create appMonitor metadata | Write | AppMonitorResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rum:DeleteAppMonitor` | Grants permission to delete appMonitor metadata | Write | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:DeleteResourcePolicy` | Grants permission to delete a resource policy attached to an app monitor | Write | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:DeleteRumMetricsDestination` | Grants permission to delete rum metrics destinations | Write | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:GetAppMonitor` | Grants permission to get appMonitor metadata | Read | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:GetAppMonitorData` | Grants permission to get appMonitor data | Read | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:GetResourcePolicy` | Grants permission to retrieve a resource policy attached to an app monitor | Read | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:ListAppMonitors` | Grants permission to list appMonitors metadata | List | not listed | not listed |
| `rum:ListRumMetricsDestinations` | Grants permission to list rum metrics destinations | Read | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:ListTagsForResource` | Grants permission to list tags for resources | Read | not listed | not listed |
| `rum:PutResourcePolicy` | Grants permission to attach a resource policy to an app monitor | Write | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:PutRumEvents` | Grants permission to put RUM events for appmonitor | Write | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:PutRumMetricsDestination` | Grants permission to put rum metrics destinations | Write | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:TagResource` | Grants permission to tag resources | Tagging, Write | AppMonitorResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rum:UntagResource` | Grants permission to untag resources | Tagging, Write | AppMonitorResource\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rum:UpdateAppMonitor` | Grants permission to update appmonitor metadata | Write | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |
| `rum:UpdateRumMetricDefinition` | Grants permission to update rum metric definition | Write | AppMonitorResource\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `AppMonitorResource` | `arn:${Partition}:rum:${Region}:${Account}:appmonitor/${Name}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed the request on behalf of the IAM principal | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource that make the request on behalf of the IAM principal | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request on behalf of the IAM principal | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchCreateRumMetricDefinitions` | not listed | `rum:BatchCreateRumMetricDefinitions` |
| `BatchDeleteRumMetricDefinitions` | not listed | `rum:BatchDeleteRumMetricDefinitions` |
| `BatchGetRumMetricDefinitions` | not listed | `rum:BatchGetRumMetricDefinitions` |
| `CreateAppMonitor` | not listed | `rum:CreateAppMonitor`, `rum:TagResource` |
| `DeleteAppMonitor` | not listed | `rum:DeleteAppMonitor` |
| `DeleteResourcePolicy` | not listed | `rum:DeleteResourcePolicy` |
| `DeleteRumMetricsDestination` | not listed | `rum:DeleteRumMetricsDestination` |
| `GetAppMonitor` | not listed | `rum:GetAppMonitor` |
| `GetAppMonitorData` | not listed | `rum:GetAppMonitorData` |
| `GetResourcePolicy` | not listed | `rum:GetResourcePolicy` |
| `ListAppMonitors` | not listed | `rum:ListAppMonitors` |
| `ListRumMetricsDestinations` | not listed | `rum:ListRumMetricsDestinations` |
| `ListTagsForResource` | not listed | `rum:ListTagsForResource` |
| `PutResourcePolicy` | not listed | `rum:PutResourcePolicy` |
| `PutRumEvents` | not listed | `rum:PutRumEvents` |
| `PutRumMetricsDestination` | not listed | `rum:PutRumMetricsDestination`, `iam:PassRole` |
| `TagResource` | not listed | `rum:TagResource` |
| `UntagResource` | not listed | `rum:UntagResource` |
| `UpdateAppMonitor` | not listed | `rum:UpdateAppMonitor` |
| `UpdateRumMetricDefinition` | not listed | `rum:UpdateRumMetricDefinition` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rum.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-get-started-authorization.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-get-started-authorization.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 66-75 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-2}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

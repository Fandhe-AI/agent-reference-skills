---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_internetmonitor.html
---

# Amazon CloudWatch Internet Monitor IAM actions, resources and condition keys (`internetmonitor`)

## Signature / Usage

Use `internetmonitor:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `internetmonitor` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account-Setup.html (lines 150-211 of its Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account-Setup.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
  {
      "Version":"2012-10-17",
      "Statement": [{
              "Effect": "Allow",
              "Action": [
                  "oam:CreateLink",
                  "oam:UpdateLink"
              ],
              "Resource": [
                  "arn:aws:oam:*:*:link/*",
                  "arn:aws:oam:*:*:sink/*"
              ]
          },
          {
              "Effect": "Allow",
              "Action": [
                  "oam:List*",
                  "oam:Get*"
              ],
              "Resource": "*"
          },
          {
              "Effect": "Allow",
              "Action": [
                  "oam:DeleteLink",
                  "oam:GetLink",
                  "oam:TagResource"
              ],
              "Resource": "arn:aws:oam:*:*:link/*"
          },
          {
              "Action": "cloudwatch:Link",
              "Effect": "Allow",
              "Resource": "*"
          },
          {
              "Action": "xray:Link",
              "Effect": "Allow",
              "Resource": "*"
          },
          {
              "Action": "logs:Link",
              "Effect": "Allow",
              "Resource": "*"
          },
          {
               "Action": "applicationinsights:Link",
               "Effect": "Allow",
               "Resource": "*"
          },
          {
               "Action": "internetmonitor:Link",
               "Effect": "Allow",
               "Resource": "*"
          },
          {
               "Action": "application-signals:Link",
               "Effect": "Allow",
               "Resource": "*"
          }
      ]
  }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `internetmonitor:CreateMonitor` | Grants permission to create a monitor | Write | Monitor\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `internetmonitor:DeleteMonitor` | Grants permission to delete a monitor | Write | Monitor\* | `aws:ResourceTag/${TagKey}` |
| `internetmonitor:GetHealthEvent` | Grants permission to get information about a health event for a specified monitor | Read | Monitor\* | `aws:ResourceTag/${TagKey}` |
| `internetmonitor:GetInternetEvent` | Grants permission to get information about a specified internet event | Read | InternetEvent\* | not listed |
| `internetmonitor:GetMonitor` | Grants permission to get information about a monitor | Read | Monitor\* | `aws:ResourceTag/${TagKey}` |
| `internetmonitor:GetQueryResults` | Grants permission to get results for a data query for a monitor | Read | Monitor\* | `aws:ResourceTag/${TagKey}` |
| `internetmonitor:GetQueryStatus` | Grants permission to get status for a data query for a monitor | Read | Monitor\* | `aws:ResourceTag/${TagKey}` |
| `internetmonitor:ListHealthEvents` | Grants permission to list all health events for a monitor | List | Monitor\* | `aws:ResourceTag/${TagKey}` |
| `internetmonitor:ListInternetEvents` | Grants permission to list all internet events | List | not listed | not listed |
| `internetmonitor:ListMonitors` | Grants permission to list all monitors in an account and their statuses | List | not listed | not listed |
| `internetmonitor:ListTagsForResource` | Grants permission to list the tags for a resource | Read | Monitor\* | `aws:ResourceTag/${TagKey}` |
| `internetmonitor:StartQuery` | Grants permission to start a data query for a monitor | Read | Monitor\* | `aws:ResourceTag/${TagKey}` |
| `internetmonitor:StopQuery` | Grants permission to stop a data query for a monitor | Read | Monitor\* | `aws:ResourceTag/${TagKey}` |
| `internetmonitor:TagResource` | Grants permission to add tags to a resource | Tagging, Write | Monitor\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `internetmonitor:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | Monitor\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `internetmonitor:UpdateMonitor` | Grants permission to update a monitor | Write | Monitor\* | `aws:ResourceTag/${TagKey}` |
| `internetmonitor:Link` | Grants permission to share Internet Monitor resources with a monitoring account | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `HealthEvent` | `arn:${Partition}:internetmonitor:${Region}:${Account}:monitor/${MonitorName}/health-event/${EventId}` | `aws:ResourceTag/${TagKey}` |
| `InternetEvent` | `arn:${Partition}:internetmonitor::${Account}:internet-event/${InternetEventId}` | not listed |
| `Monitor` | `arn:${Partition}:internetmonitor:${Region}:${Account}:monitor/${MonitorName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateMonitor` | not listed | `internetmonitor:CreateMonitor`, `internetmonitor:TagResource` |
| `DeleteMonitor` | not listed | `internetmonitor:DeleteMonitor` |
| `GetHealthEvent` | not listed | `internetmonitor:GetHealthEvent` |
| `GetInternetEvent` | not listed | `internetmonitor:GetInternetEvent` |
| `GetMonitor` | not listed | `internetmonitor:GetMonitor` |
| `GetQueryResults` | not listed | `internetmonitor:GetQueryResults` |
| `GetQueryStatus` | not listed | `internetmonitor:GetQueryStatus` |
| `ListHealthEvents` | not listed | `internetmonitor:ListHealthEvents` |
| `ListInternetEvents` | not listed | `internetmonitor:ListInternetEvents` |
| `ListMonitors` | not listed | `internetmonitor:ListMonitors` |
| `ListTagsForResource` | not listed | `internetmonitor:ListTagsForResource` |
| `StartQuery` | not listed | `internetmonitor:StartQuery` |
| `StopQuery` | not listed | `internetmonitor:StopQuery` |
| `TagResource` | not listed | `internetmonitor:TagResource` |
| `UntagResource` | not listed | `internetmonitor:UntagResource` |
| `UpdateMonitor` | not listed | `internetmonitor:UpdateMonitor` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_internetmonitor.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account-Setup.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account-Setup.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

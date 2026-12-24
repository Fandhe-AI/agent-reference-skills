---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkflowmonitor.html
---

# Network Flow Monitor IAM actions, resources and condition keys (`networkflowmonitor`)

## Signature / Usage

Use `networkflowmonitor:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `networkflowmonitor` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch-and-interface-VPC.html (lines 177-186 of its Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch-and-interface-VPC.md, retrieved 2026-12-24, verbatim: a VPC endpoint policy example, not an identity-based policy, from the service's own documentation):

```json
{
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": "*",
            "Action": "networkflowmonitor:Publish",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `networkflowmonitor:CreateMonitor` | Grants permission to create a monitor | Write | monitor\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkflowmonitor:CreatePerformanceMonitor` | Grants permission to create a performance monitor | Write | performancemonitor\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkflowmonitor:CreateScope` | Grants permission to create a scope | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `networkflowmonitor:DeleteMonitor` | Grants permission to delete a monitor | Write | monitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:DeletePerformanceMonitor` | Grants permission to delete a performance monitor | Write | performancemonitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:DeleteScope` | Grants permission to delete a scope | Write | scope\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:GetMonitor` | Grants permission to get information about a monitor | Read | monitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:GetMonitorScopeSuggestions` | Grants permission to get scope suggestions for a performance monitor | Read | performancemonitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:GetPerformanceMonitor` | Grants permission to get information about a performance monitor | Read | performancemonitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:GetQueryResultsMonitorTopContributors` | Grants permission to get the results of a query that retrieves top contributors data for a monitor | Read | monitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:GetQueryResultsPerformanceMonitor` | Grants permission to get the results of a performance monitor query | Read | performancemonitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:GetQueryResultsWorkloadInsightsTopContributors` | Grants permission to get the results of a query that retrieves top contributors for workload insights | Read | scope\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:GetQueryResultsWorkloadInsightsTopContributorsData` | Grants permission to get the results of a query that retrieves top contributors data points for workload insights | Read | scope\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:GetQueryStatusMonitorTopContributors` | Grants permission to get the status of a query that retrieves top contributors data for a monitor | Read | monitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:GetQueryStatusPerformanceMonitor` | Grants permission to get the status of a performance monitor query | Read | performancemonitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:GetQueryStatusWorkloadInsightsTopContributors` | Grants permission to get the status of a query that retrieves top contributors for workload insights | Read | scope\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:GetQueryStatusWorkloadInsightsTopContributorsData` | Grants permission to get the status of a query that retrieves top contributors data points for workload insights | Read | scope\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:GetScope` | Grants permission to get information about a scope | Read | scope\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:ListMonitors` | Grants permission to list all monitors in an account and their statuses | List | not listed | not listed |
| `networkflowmonitor:ListPerformanceMonitors` | Grants permission to list the performance monitors in an account | List | not listed | not listed |
| `networkflowmonitor:ListScopes` | Grants permission to get all scopes for an account | List | not listed | not listed |
| `networkflowmonitor:ListTagsForResource` | Grants permission to list the tags for a resource | Read | monitor, performancemonitor, scope | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:Publish` | Grants permission to publish a report | Write | not listed | not listed |
| `networkflowmonitor:StartQueryMonitorTopContributors` | Grants permission to start a query for retrieving top contributors data for a monitor | Write | monitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:StartQueryPerformanceMonitor` | Grants permission to start a query for a performance monitor | Write | performancemonitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:StartQueryWorkloadInsightsTopContributors` | Grants permission to start a query for retrieving top contributors data for workload insights | Write | scope\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:StartQueryWorkloadInsightsTopContributorsData` | Grants permission to start a query for retrieving top contributors data points for workload insights | Write | scope\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:StopQueryMonitorTopContributors` | Grants permission to stop a query for retrieving top contributors data for a monitor | Write | monitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:StopQueryPerformanceMonitor` | Grants permission to stop a query for a performance monitor | Write | performancemonitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:StopQueryWorkloadInsightsTopContributors` | Grants permission to stop a query for retrieving top contributors for workload insights | Write | scope\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:StopQueryWorkloadInsightsTopContributorsData` | Grants permission to stop a query for retrieving top contributors data points for workload insights | Write | scope\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:TagResource` | Grants permission to add tags to a resource | Tagging, Write | monitor, performancemonitor, scope | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkflowmonitor:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | monitor, performancemonitor, scope | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `networkflowmonitor:UpdateMonitor` | Grants permission to update a monitor | Write | monitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:UpdatePerformanceMonitor` | Grants permission to update a performance monitor | Write | performancemonitor\* | `aws:ResourceTag/${TagKey}` |
| `networkflowmonitor:UpdateScope` | Grants permission to update a scope | Write | scope\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `monitor` | `arn:${Partition}:networkflowmonitor:${Region}:${Account}:monitor/${MonitorName}` | `aws:ResourceTag/${TagKey}` |
| `performancemonitor` | `arn:${Partition}:networkflowmonitor:${Region}:${Account}:performancemonitor/${MonitorName}` | `aws:ResourceTag/${TagKey}` |
| `scope` | `arn:${Partition}:networkflowmonitor:${Region}:${Account}:scope/${ScopeId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateMonitor` | not listed | `networkflowmonitor:CreateMonitor`, `networkflowmonitor:TagResource` |
| `CreatePerformanceMonitor` | not listed | `networkflowmonitor:CreatePerformanceMonitor`, `networkflowmonitor:TagResource` |
| `CreateScope` | not listed | `networkflowmonitor:CreateScope`, `networkflowmonitor:TagResource` |
| `DeleteMonitor` | not listed | `networkflowmonitor:DeleteMonitor` |
| `DeletePerformanceMonitor` | not listed | `networkflowmonitor:DeletePerformanceMonitor` |
| `DeleteScope` | not listed | `networkflowmonitor:DeleteScope` |
| `GetMonitor` | not listed | `networkflowmonitor:GetMonitor` |
| `GetMonitorScopeSuggestions` | not listed | `networkflowmonitor:GetMonitorScopeSuggestions` |
| `GetPerformanceMonitor` | not listed | `networkflowmonitor:GetPerformanceMonitor` |
| `GetQueryResultsMonitorTopContributors` | not listed | `networkflowmonitor:GetQueryResultsMonitorTopContributors` |
| `GetQueryResultsPerformanceMonitor` | not listed | `networkflowmonitor:GetQueryResultsPerformanceMonitor` |
| `GetQueryResultsWorkloadInsightsTopContributors` | not listed | `networkflowmonitor:GetQueryResultsWorkloadInsightsTopContributors` |
| `GetQueryResultsWorkloadInsightsTopContributorsData` | not listed | `networkflowmonitor:GetQueryResultsWorkloadInsightsTopContributorsData` |
| `GetQueryStatusMonitorTopContributors` | not listed | `networkflowmonitor:GetQueryStatusMonitorTopContributors` |
| `GetQueryStatusPerformanceMonitor` | not listed | `networkflowmonitor:GetQueryStatusPerformanceMonitor` |
| `GetQueryStatusWorkloadInsightsTopContributors` | not listed | `networkflowmonitor:GetQueryStatusWorkloadInsightsTopContributors` |
| `GetQueryStatusWorkloadInsightsTopContributorsData` | not listed | `networkflowmonitor:GetQueryStatusWorkloadInsightsTopContributorsData` |
| `GetScope` | not listed | `networkflowmonitor:GetScope` |
| `ListMonitors` | not listed | `networkflowmonitor:ListMonitors` |
| `ListPerformanceMonitors` | not listed | `networkflowmonitor:ListPerformanceMonitors` |
| `ListScopes` | not listed | `networkflowmonitor:ListScopes` |
| `ListTagsForResource` | not listed | `networkflowmonitor:ListTagsForResource` |
| `StartQueryMonitorTopContributors` | not listed | `networkflowmonitor:StartQueryMonitorTopContributors` |
| `StartQueryPerformanceMonitor` | not listed | `networkflowmonitor:StartQueryPerformanceMonitor` |
| `StartQueryWorkloadInsightsTopContributors` | not listed | `networkflowmonitor:StartQueryWorkloadInsightsTopContributors` |
| `StartQueryWorkloadInsightsTopContributorsData` | not listed | `networkflowmonitor:StartQueryWorkloadInsightsTopContributorsData` |
| `StopQueryMonitorTopContributors` | not listed | `networkflowmonitor:StopQueryMonitorTopContributors` |
| `StopQueryPerformanceMonitor` | not listed | `networkflowmonitor:StopQueryPerformanceMonitor` |
| `StopQueryWorkloadInsightsTopContributors` | not listed | `networkflowmonitor:StopQueryWorkloadInsightsTopContributors` |
| `StopQueryWorkloadInsightsTopContributorsData` | not listed | `networkflowmonitor:StopQueryWorkloadInsightsTopContributorsData` |
| `TagResource` | not listed | `networkflowmonitor:TagResource` |
| `UntagResource` | not listed | `networkflowmonitor:UntagResource` |
| `UpdateMonitor` | not listed | `networkflowmonitor:UpdateMonitor` |
| `UpdatePerformanceMonitor` | not listed | `networkflowmonitor:UpdatePerformanceMonitor` |
| `UpdateScope` | not listed | `networkflowmonitor:UpdateScope` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkflowmonitor.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch-and-interface-VPC.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch-and-interface-VPC.md). The policy example in Signature / Usage (a VPC endpoint policy example, not an identity-based policy) is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

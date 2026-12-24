---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-signals.html
---

# Amazon CloudWatch Application Signals IAM actions, resources and condition keys (`application-signals`)

## Signature / Usage

Use `application-signals:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `application-signals` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Service-Application-Observability-for-AWS-GitHub-Action.html (lines 238-283 of its Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Service-Application-Observability-for-AWS-GitHub-Action.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "application-signals:ListServices",
                "application-signals:GetService",
                "application-signals:ListServiceOperations",
                "application-signals:ListServiceLevelObjectives",
                "application-signals:GetServiceLevelObjective",
                "application-signals:ListAuditFindings",
                "cloudwatch:DescribeAlarms",
                "cloudwatch:DescribeAlarmHistory",
                "cloudwatch:ListMetrics",
                "cloudwatch:GetMetricData",
                "cloudwatch:GetMetricStatistics",
                "logs:DescribeLogGroups",
                "logs:DescribeQueryDefinitions",
                "logs:ListLogAnomalyDetectors",
                "logs:ListAnomalies",
                "logs:StartQuery",
                "logs:StopQuery",
                "logs:GetQueryResults",
                "logs:FilterLogEvents",
                "xray:GetTraceSummaries",
                "xray:GetTraceSegmentDestination",
                "xray:BatchGetTraces",
                "xray:ListRetrievedTraces",
                "xray:StartTraceRetrieval",
                "servicequotas:GetServiceQuota",
                "synthetics:GetCanary",
                "synthetics:GetCanaryRuns",
                "s3:GetObject",
                "s3:ListBucket",
                "iam:GetRole",
                "iam:ListAttachedRolePolicies",
                "iam:GetPolicy",
                "iam:GetPolicyVersion",
                "bedrock:InvokeModel",
                "bedrock:InvokeModelWithResponseStream"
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
| `application-signals:BatchDeleteInstrumentationConfigurations` | Grants permission to batch delete instrumentation configurations | Write | instrumentationConfig\* | `aws:ResourceTag/${TagKey}` |
| `application-signals:BatchGetServiceLevelObjectiveBudgetReport` | Grants permission to batch retrieve a service level objective budget report | Read | slo\* | `aws:ResourceTag/${TagKey}` |
| `application-signals:BatchUpdateExclusionWindows` | Grants permission to add or remove exclusion windows from Amazon CloudWatch SLOs | Write | slo\* | `aws:ResourceTag/${TagKey}` |
| `application-signals:CreateInstrumentationConfiguration` | Grants permission to create an instrumentation configuration for dynamic instrumentation | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `application-signals:CreateServiceLevelObjective` | Grants permission to create a service level objective | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `application-signals:DeleteGroupingConfiguration` | Grants permission to delete a grouping configuration | Write | not listed | not listed |
| `application-signals:DeleteInstrumentationConfiguration` | Grants permission to delete an instrumentation configuration | Write | instrumentationConfig\* | `aws:ResourceTag/${TagKey}` |
| `application-signals:DeleteServiceLevelObjective` | Grants permission to delete a service level objective | Write | slo\* | `aws:ResourceTag/${TagKey}` |
| `application-signals:GetInstrumentationConfiguration` | Grants permission to retrieve an instrumentation configuration | Read | instrumentationConfig\* | `aws:ResourceTag/${TagKey}` |
| `application-signals:GetInstrumentationConfigurationStatus` | Grants permission to retrieve the status history of an instrumentation configuration | Read | instrumentationConfig\* | `aws:ResourceTag/${TagKey}` |
| `application-signals:GetService` | Grants permission to retrieve information about a service | Read | not listed | not listed |
| `application-signals:GetServiceLevelObjective` | Grants permission to retrieve information about service level objective | Read | slo\* | `aws:ResourceTag/${TagKey}` |
| `application-signals:ListAuditFindings` | Grants permission to list service auditing results | List | not listed | not listed |
| `application-signals:ListEntityEvents` | Grants permission to list events for an entity | List | not listed | not listed |
| `application-signals:ListGroupingAttributeDefinitions` | Grants permission to list grouping attribute configurations | List | not listed | not listed |
| `application-signals:ListInstrumentationConfigurations` | Grants permission to list instrumentation configurations | List | not listed | not listed |
| `application-signals:ListObservedEntities` | Grants permission to list entities associated with other entities | List | not listed | not listed |
| `application-signals:ListServiceDependencies` | Grants permission to list service dependencies | Read | not listed | not listed |
| `application-signals:ListServiceDependents` | Grants permission to list service dependents | Read | not listed | not listed |
| `application-signals:ListServiceLevelObjectiveExclusionWindows` | Grants permission to list exclusion windows for an Amazon CloudWatch SLO | List | slo\* | `aws:ResourceTag/${TagKey}` |
| `application-signals:ListServiceLevelObjectives` | Grants permission to list service level objectives | List | not listed | not listed |
| `application-signals:ListServiceOperations` | Grants permission to list service operations | Read | not listed | not listed |
| `application-signals:ListServiceStates` | Grants permission to list service states | List | not listed | not listed |
| `application-signals:ListServices` | Grants permission to list services | List | not listed | not listed |
| `application-signals:ListTagsForResource` | Grants permission to list tags for an Amazon CloudWatch Application Signals resource | Read | instrumentationConfig, slo | `aws:ResourceTag/${TagKey}` |
| `application-signals:PutGroupingConfiguration` | Grants permission to create or update a grouping configuration | Write | not listed | not listed |
| `application-signals:ReportInstrumentationConfigurationStatus` | Grants permission to report the status of instrumentation configurations | Write | instrumentationConfig\* | `aws:ResourceTag/${TagKey}` |
| `application-signals:StartDiscovery` | Grants permission to enable CloudWatch discovery | Write | not listed | not listed |
| `application-signals:TagResource` | Grants permission to add tags to an Amazon CloudWatch Application Signals resource | Tagging, Write | instrumentationConfig, slo | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `application-signals:UntagResource` | Grants permission to remove tags from an Amazon CloudWatch Application Signals resource | Tagging, Write | instrumentationConfig, slo | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `application-signals:UpdateServiceLevelObjective` | Grants permission to update a service level objective | Write | slo\* | `aws:ResourceTag/${TagKey}` |
| `application-signals:Link` | Grants permission to share Application Signals resources with a monitoring account | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `instrumentationConfig` | `arn:${Partition}:application-signals:${Region}:${Account}:instrumentationConfig/${Service}/${Environment}/${SignalType}/${LocationHash}` | `aws:ResourceTag/${TagKey}` |
| `slo` | `arn:${Partition}:application-signals:${Region}:${Account}:slo/${SloName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchDeleteInstrumentationConfigurations` | not listed | `application-signals:BatchDeleteInstrumentationConfigurations` |
| `BatchGetServiceLevelObjectiveBudgetReport` | not listed | `application-signals:BatchGetServiceLevelObjectiveBudgetReport` |
| `BatchUpdateExclusionWindows` | not listed | `application-signals:BatchUpdateExclusionWindows` |
| `CreateInstrumentationConfiguration` | not listed | `application-signals:CreateInstrumentationConfiguration`, `application-signals:TagResource` |
| `CreateServiceLevelObjective` | not listed | `application-signals:CreateServiceLevelObjective`, `application-signals:TagResource` |
| `DeleteGroupingConfiguration` | not listed | `application-signals:DeleteGroupingConfiguration` |
| `DeleteInstrumentationConfiguration` | not listed | `application-signals:DeleteInstrumentationConfiguration` |
| `DeleteServiceLevelObjective` | not listed | `application-signals:DeleteServiceLevelObjective` |
| `GetInstrumentationConfiguration` | not listed | `application-signals:GetInstrumentationConfiguration` |
| `GetInstrumentationConfigurationStatus` | not listed | `application-signals:GetInstrumentationConfigurationStatus` |
| `GetService` | not listed | `application-signals:GetService` |
| `GetServiceLevelObjective` | not listed | `application-signals:GetServiceLevelObjective` |
| `ListAuditFindings` | not listed | `application-signals:GetServiceLevelObjective`, `application-signals:ListAuditFindings`, `application-signals:ListServiceLevelObjectives` |
| `ListEntityEvents` | not listed | `application-signals:ListEntityEvents` |
| `ListGroupingAttributeDefinitions` | not listed | `application-signals:ListGroupingAttributeDefinitions` |
| `ListInstrumentationConfigurations` | not listed | `application-signals:ListInstrumentationConfigurations` |
| `ListServiceDependencies` | not listed | `application-signals:ListServiceDependencies` |
| `ListServiceDependents` | not listed | `application-signals:ListServiceDependents` |
| `ListServiceLevelObjectiveExclusionWindows` | not listed | `application-signals:ListServiceLevelObjectiveExclusionWindows` |
| `ListServiceLevelObjectives` | not listed | `application-signals:ListServiceLevelObjectives` |
| `ListServiceOperations` | not listed | `application-signals:ListServiceOperations` |
| `ListServiceStates` | not listed | `application-signals:ListServiceStates` |
| `ListServices` | not listed | `application-signals:ListServices` |
| `ListTagsForResource` | not listed | `application-signals:ListTagsForResource` |
| `PutGroupingConfiguration` | not listed | `application-signals:PutGroupingConfiguration` |
| `ReportInstrumentationConfigurationStatus` | not listed | `application-signals:ReportInstrumentationConfigurationStatus` |
| `StartDiscovery` | not listed | `application-signals:StartDiscovery` |
| `TagResource` | not listed | `application-signals:TagResource` |
| `UntagResource` | not listed | `application-signals:UntagResource` |
| `UpdateServiceLevelObjective` | not listed | `application-signals:UpdateServiceLevelObjective` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-signals.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Service-Application-Observability-for-AWS-GitHub-Action.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Service-Application-Observability-for-AWS-GitHub-Action.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

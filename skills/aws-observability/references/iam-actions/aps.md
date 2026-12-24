---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amp.html
---

# Amazon Managed Service for Prometheus IAM actions, resources and condition keys (`aps`)

## Signature / Usage

Use `aps:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `aps` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-onboard-ingest-metrics-OpenTelemetry.html (lines 76-90 of its Markdown twin https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-onboard-ingest-metrics-OpenTelemetry.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": [
                   "aps:RemoteWrite",
                   "aps:GetSeries",
                   "aps:GetLabels",
                   "aps:GetMetricMetadata"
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
| `aps:CreateAlertManagerAlerts` | Grants permission to create alerts | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:CreateAlertManagerDefinition` | Grants permission to create an alert manager definition | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:CreateAnomalyDetector` | Grants permission to create an anomaly detector | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:CreateLoggingConfiguration` | Grants permission to create a logging configuration | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:CreateQueryLoggingConfiguration` | Grants permission to create a query logging configuration | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:CreateRuleGroupsNamespace` | Grants permission to create a rule groups namespace | Write | rulegroupsnamespace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:CreateScraper` | Grants permission to create a scraper | Write | cluster\*, workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:CreateWorkspace` | Grants permission to create a workspace | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `aps:DeleteAlertManagerDefinition` | Grants permission to delete an alert manager definition | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DeleteAlertManagerSilence` | Grants permission to delete a silence | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DeleteAnomalyDetector` | Grants permission to delete an anomaly detector | Write | anomalydetector\*, workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DeleteLoggingConfiguration` | Grants permission to delete a logging configuration | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DeleteQueryLoggingConfiguration` | Grants permission to delete a query logging configuration | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DeleteResourcePolicy` | Grants permission to delete workspace resource policy | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DeleteRuleGroupsNamespace` | Grants permission to delete a rule groups namespace | Write | rulegroupsnamespace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DeleteScraper` | Grants permission to delete a scraper | Write | scraper\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DeleteScraperLoggingConfiguration` | Grants permission to delete a scraper logging configuration | Write | scraper\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DeleteWorkspace` | Grants permission to delete a workspace | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DescribeAlertManagerDefinition` | Grants permission to describe an alert manager definition | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DescribeAnomalyDetector` | Grants permission to describe an anomaly detector | Read | anomalydetector\*, workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DescribeLoggingConfiguration` | Grants permission to describe a logging configuration | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DescribeQueryLoggingConfiguration` | Grants permission to describe a query logging configuration | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DescribeResourcePolicy` | Grants permission to describe workspace resource policy | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DescribeRuleGroupsNamespace` | Grants permission to describe a rule groups namespace | Read | rulegroupsnamespace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DescribeScraper` | Grants permission to describe a scraper | Read | scraper\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DescribeScraperLoggingConfiguration` | Grants permission to describe a scraper logging configuration | Read | scraper\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DescribeWorkspace` | Grants permission to describe a workspace | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:DescribeWorkspaceConfiguration` | Grants permission to describe workspace configuration | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:GetAlertManagerSilence` | Grants permission to get a silence | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:GetAlertManagerStatus` | Grants permission to get current status of an alertmanager | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:GetDefaultScraperConfiguration` | Grants permission to get default scraper configuration | Read | not listed | not listed |
| `aps:GetLabels` | Grants permission to retrieve AMP workspace labels | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:GetMetricMetadata` | Grants permission to retrieve the metadata for AMP workspace metrics | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:GetSeries` | Grants permission to retrieve AMP workspace time series data | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:ListAlertManagerAlertGroups` | Grants permission to list groups | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:ListAlertManagerAlerts` | Grants permission to list alerts | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:ListAlertManagerReceivers` | Grants permission to list receivers | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:ListAlertManagerSilences` | Grants permission to list silences | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:ListAlerts` | Grants permission to list active alerts | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:ListAnomalyDetectors` | Grants permission to list anomaly detectors | List | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:ListRuleGroupsNamespaces` | Grants permission to list rule groups namespaces | List | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:ListRules` | Grants permission to list alerting and recording rules | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:ListScrapers` | Grants permission to list scrapers | List | not listed | not listed |
| `aps:ListTagsForResource` | Grants permission to list tags on an AMP resource | Read | anomalydetector, rulegroupsnamespace, scraper, workspace | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:ListWorkspaces` | Grants permission to list workspaces | List | not listed | not listed |
| `aps:PreviewAnomalyDetector` | Grants permission to preview anomaly detection on AMP workspace metrics | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:PutAlertManagerDefinition` | Grants permission to update an alert manager definition | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:PutAlertManagerSilences` | Grants permission to create or update a silence | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:PutAnomalyDetector` | Grants permission to update an anomaly detector | Write | anomalydetector\*, workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:PutResourcePolicy` | Grants permission to create and update workspace resource policy | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:PutRuleGroupsNamespace` | Grants permission to update a rule groups namespace | Write | rulegroupsnamespace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:QueryMetrics` | Grants permission to run a query on AMP workspace metrics | Read | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:RemoteWrite` | Grants permission to perform a remote write operation to initiate the streaming of metrics to AMP workspace | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:TagResource` | Grants permission to tag an AMP resource | Tagging, Write | anomalydetector, rulegroupsnamespace, scraper, workspace | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:UntagResource` | Grants permission to untag an AMP resource | Tagging, Write | anomalydetector, rulegroupsnamespace, scraper, workspace | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:UpdateLoggingConfiguration` | Grants permission to update a logging configuration | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:UpdateQueryLoggingConfiguration` | Grants permission to update a query logging configuration | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:UpdateScraper` | Grants permission to update a scraper | Write | scraper\*, workspace | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:UpdateScraperLoggingConfiguration` | Grants permission to put a scraper logging configuration | Write | scraper\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:UpdateWorkspaceAlias` | Grants permission to modify the alias of existing AMP workspace | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aps:UpdateWorkspaceConfiguration` | Grants permission to update workspace configuration | Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `anomalydetector` | `arn:${Partition}:aps:${Region}:${Account}:anomalydetector/${WorkspaceId}/${AnomalyDetectorId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cluster` | `arn:${Partition}:eks:${Region}:${Account}:cluster/${ClusterName}` | `aws:ResourceTag/${TagKey}` |
| `rulegroupsnamespace` | `arn:${Partition}:aps:${Region}:${Account}:rulegroupsnamespace/${WorkspaceId}/${Namespace}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `scraper` | `arn:${Partition}:aps:${Region}:${Account}:scraper/${ScraperId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `workspace` | `arn:${Partition}:aps:${Region}:${Account}:workspace/${WorkspaceId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access based on the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access based on the tags associated with the resource | String |
| `aws:TagKeys` | Filters access based on the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateAlertManagerDefinition` | not listed | `aps:CreateAlertManagerDefinition` |
| `CreateAnomalyDetector` | not listed | `aps:CreateAnomalyDetector`, `aps:TagResource` |
| `CreateLoggingConfiguration` | not listed | `aps:CreateLoggingConfiguration` |
| `CreateQueryLoggingConfiguration` | not listed | `aps:CreateQueryLoggingConfiguration` |
| `CreateRuleGroupsNamespace` | not listed | `aps:CreateRuleGroupsNamespace`, `aps:TagResource` |
| `CreateScraper` | not listed | `aps:CreateScraper`, `aps:TagResource`, `iam:PassRole` |
| `CreateWorkspace` | not listed | `aps:CreateWorkspace`, `aps:TagResource` |
| `DeleteAlertManagerDefinition` | not listed | `aps:DeleteAlertManagerDefinition` |
| `DeleteAnomalyDetector` | not listed | `aps:DeleteAnomalyDetector` |
| `DeleteLoggingConfiguration` | not listed | `aps:DeleteLoggingConfiguration` |
| `DeleteQueryLoggingConfiguration` | not listed | `aps:DeleteQueryLoggingConfiguration` |
| `DeleteResourcePolicy` | not listed | `aps:DeleteResourcePolicy` |
| `DeleteRuleGroupsNamespace` | not listed | `aps:DeleteRuleGroupsNamespace` |
| `DeleteScraper` | not listed | `aps:DeleteScraper` |
| `DeleteScraperLoggingConfiguration` | not listed | `aps:DeleteScraperLoggingConfiguration` |
| `DeleteWorkspace` | not listed | `aps:DeleteWorkspace` |
| `DescribeAlertManagerDefinition` | not listed | `aps:DescribeAlertManagerDefinition` |
| `DescribeAnomalyDetector` | not listed | `aps:DescribeAnomalyDetector` |
| `DescribeLoggingConfiguration` | not listed | `aps:DescribeLoggingConfiguration` |
| `DescribeQueryLoggingConfiguration` | not listed | `aps:DescribeQueryLoggingConfiguration` |
| `DescribeResourcePolicy` | not listed | `aps:DescribeResourcePolicy` |
| `DescribeRuleGroupsNamespace` | not listed | `aps:DescribeRuleGroupsNamespace` |
| `DescribeScraper` | not listed | `aps:DescribeScraper` |
| `DescribeScraperLoggingConfiguration` | not listed | `aps:DescribeScraperLoggingConfiguration` |
| `DescribeWorkspace` | not listed | `aps:DescribeWorkspace` |
| `DescribeWorkspaceConfiguration` | not listed | `aps:DescribeWorkspaceConfiguration` |
| `GetDefaultScraperConfiguration` | not listed | `aps:GetDefaultScraperConfiguration` |
| `ListAnomalyDetectors` | not listed | `aps:ListAnomalyDetectors` |
| `ListRuleGroupsNamespaces` | not listed | `aps:ListRuleGroupsNamespaces` |
| `ListScrapers` | not listed | `aps:ListScrapers` |
| `ListTagsForResource` | not listed | `aps:ListTagsForResource` |
| `ListWorkspaces` | not listed | `aps:ListWorkspaces` |
| `PutAlertManagerDefinition` | not listed | `aps:PutAlertManagerDefinition` |
| `PutAnomalyDetector` | not listed | `aps:PutAnomalyDetector` |
| `PutResourcePolicy` | not listed | `aps:PutResourcePolicy` |
| `PutRuleGroupsNamespace` | not listed | `aps:PutRuleGroupsNamespace` |
| `TagResource` | not listed | `aps:TagResource` |
| `UntagResource` | not listed | `aps:UntagResource` |
| `UpdateLoggingConfiguration` | not listed | `aps:UpdateLoggingConfiguration` |
| `UpdateQueryLoggingConfiguration` | not listed | `aps:UpdateQueryLoggingConfiguration` |
| `UpdateScraper` | not listed | `aps:UpdateScraper`, `iam:PassRole` |
| `UpdateScraperLoggingConfiguration` | not listed | `aps:UpdateScraperLoggingConfiguration` |
| `UpdateWorkspaceAlias` | not listed | `aps:UpdateWorkspaceAlias` |
| `UpdateWorkspaceConfiguration` | not listed | `aps:UpdateWorkspaceConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amp.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-onboard-ingest-metrics-OpenTelemetry.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-onboard-ingest-metrics-OpenTelemetry.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

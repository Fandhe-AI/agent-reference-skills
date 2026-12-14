---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devops-guru.html
---

# Amazon DevOps Guru IAM actions, resources and condition keys (`devops-guru`)

## Signature / Usage

Use `devops-guru:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `devops-guru` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/devops-guru/latest/userguide/security_iam_id-based-policy-examples.html (lines 337-421 of its Markdown twin https://docs.aws.amazon.com/devops-guru/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
				{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "DevOpsGuruReadOnlyAccess",
            "Effect": "Allow",
            "Action": [
                "devops-guru:DescribeAccountHealth",
                "devops-guru:DescribeAccountOverview",
                "devops-guru:DescribeAnomaly",
                "devops-guru:DescribeEventSourcesConfig",
                "devops-guru:DescribeFeedback",
                "devops-guru:DescribeInsight",
                "devops-guru:DescribeResourceCollectionHealth",
                "devops-guru:DescribeServiceIntegration",
                "devops-guru:GetCostEstimation",
                "devops-guru:GetResourceCollection",
                "devops-guru:ListAnomaliesForInsight",
                "devops-guru:ListEvents",
                "devops-guru:ListInsights",
                "devops-guru:ListAnomalousLogGroups",
                "devops-guru:ListMonitoredResources",
                "devops-guru:ListNotificationChannels",
                "devops-guru:ListRecommendations",
                "devops-guru:SearchInsights",
                "devops-guru:StartCostEstimation"
            ],
            "Resource": "*"
        },
        {
            "Sid": "CloudFormationListStacksAccess",
            "Effect": "Allow",
            "Action": [
                "cloudformation:DescribeStacks",
                "cloudformation:ListStacks"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "iam:GetRole"
            ],
            "Resource": "arn:aws:iam::*:role/aws-service-role/devops-guru.amazonaws.com/AWSServiceRoleForDevOpsGuru"
        },
        {
            "Sid": "CloudWatchGetMetricDataAccess",
            "Effect": "Allow",
            "Action": [
                "cloudwatch:GetMetricData"
            ],
            "Resource": "*"
        },
        {
            "Sid": "RDSDescribeDBInstancesAccess",
            "Effect": "Allow",
            "Action": [
                "rds:DescribeDBInstances"
            ],
            "Resource": "*"
        },
        {
            "Sid": "SnsListTopicsAccess",
            "Effect": "Allow",
            "Action": [
                "sns:ListTopics",
                "sns:ListSubscriptionsByTopic"
            ],
            "Resource": "*"
        },
        {
          "Sid": "CloudWatchLogsFilterLogEventsAccess",
          "Effect": "Allow",
          "Action": [
              "logs:FilterLogEvents"
          ],
          "Resource": "arn:aws:logs:*:*:log-group:*",
          "Condition": {
              "StringEquals": {
                  "aws:ResourceTag/DevOps-Guru-Analysis": "true"
              }
          }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `devops-guru:AddNotificationChannel` | Grants permission to add a notification channel to DevOps Guru | Write | topic\* | not listed |
| `devops-guru:DeleteInsight` | Grants permission to delete specified insight in your account | Write | not listed | not listed |
| `devops-guru:DescribeAccountHealth` | Grants permission to view the health of operations in your AWS account | Read | not listed | not listed |
| `devops-guru:DescribeAccountOverview` | Grants permission to view the health of operations within a time range in your AWS account | Read | not listed | not listed |
| `devops-guru:DescribeAnomaly` | Grants permission to list the details of a specified anomaly | Read | not listed | not listed |
| `devops-guru:DescribeEventSourcesConfig` | Grants permission to retrieve details about event sources for DevOps Guru | Read | not listed | not listed |
| `devops-guru:DescribeFeedback` | Grants permission to view the feedback details of a specified insight | Read | not listed | not listed |
| `devops-guru:DescribeInsight` | Grants permission to list the details of a specified insight | Read | not listed | not listed |
| `devops-guru:DescribeOrganizationHealth` | Grants permission to view the health of operations in your organization | Read | not listed | not listed |
| `devops-guru:DescribeOrganizationOverview` | Grants permission to view the health of operations within a time range in your organization | Read | not listed | not listed |
| `devops-guru:DescribeOrganizationResourceCollectionHealth` | Grants permission to view the health of operations for each AWS CloudFormation stack or AWS Services or accounts specified in DevOps Guru in your organization | Read | not listed | not listed |
| `devops-guru:DescribeResourceCollectionHealth` | Grants permission to view the health of operations for each AWS CloudFormation stack specified in DevOps Guru | Read | not listed | not listed |
| `devops-guru:DescribeServiceIntegration` | Grants permission to view the integration status of services that can be integrated with DevOps Guru | Read | not listed | not listed |
| `devops-guru:GetCostEstimation` | Grants permission to list service resource cost estimates | Read | not listed | not listed |
| `devops-guru:GetResourceCollection` | Grants permission to list AWS CloudFormation stacks that DevOps Guru is configured to use | Read | not listed | not listed |
| `devops-guru:ListAnomaliesForInsight` | Grants permission to list anomalies of a given insight in your account | List | not listed | `devops-guru:ServiceNames` |
| `devops-guru:ListAnomalousLogGroups` | Grants permission to list log anomalies of a given insight in your account | List | not listed | not listed |
| `devops-guru:ListEvents` | Grants permission to list resource events that are evaluated by DevOps Guru | List | not listed | not listed |
| `devops-guru:ListInsights` | Grants permission to list insights in your account | List | not listed | not listed |
| `devops-guru:ListMonitoredResources` | Grants permission to list resource monitored by DevOps Guru in your account | List | not listed | not listed |
| `devops-guru:ListNotificationChannels` | Grants permission to list notification channels configured for DevOps Guru in your account | List | not listed | not listed |
| `devops-guru:ListOrganizationInsights` | Grants permission to list insights in your organization | List | not listed | not listed |
| `devops-guru:ListRecommendations` | Grants permission to list a specified insight's recommendations | List | not listed | not listed |
| `devops-guru:PutFeedback` | Grants permission to submit a feedback to DevOps Guru | Write | not listed | not listed |
| `devops-guru:RemoveNotificationChannel` | Grants permission to remove a notification channel from DevOps Guru | Write | topic\* | not listed |
| `devops-guru:SearchInsights` | Grants permission to search insights in your account | List | not listed | `devops-guru:ServiceNames` |
| `devops-guru:SearchOrganizationInsights` | Grants permission to search insights in your organization | List | not listed | not listed |
| `devops-guru:StartCostEstimation` | Grants permission to start the creation of an estimate of the monthly cost | Read | not listed | not listed |
| `devops-guru:UpdateEventSourcesConfig` | Grants permission to update an event source for DevOps Guru | Write | not listed | not listed |
| `devops-guru:UpdateResourceCollection` | Grants permission to update the list of AWS CloudFormation stacks that are used to specify which AWS resources in your account are analyzed by DevOps Guru | Write | not listed | not listed |
| `devops-guru:UpdateServiceIntegration` | Grants permission to enable or disable a service that integrates with DevOps Guru | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `topic` | `arn:${Partition}:sns:${Region}:${Account}:${TopicName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `devops-guru:ServiceNames` | Filters access by API to restrict access to given AWS service names | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddNotificationChannel` | not listed | `devops-guru:AddNotificationChannel` |
| `DeleteInsight` | not listed | `devops-guru:DeleteInsight` |
| `DescribeAccountHealth` | not listed | `devops-guru:DescribeAccountHealth` |
| `DescribeAccountOverview` | not listed | `devops-guru:DescribeAccountOverview` |
| `DescribeAnomaly` | not listed | `devops-guru:DescribeAnomaly` |
| `DescribeEventSourcesConfig` | not listed | `devops-guru:DescribeEventSourcesConfig` |
| `DescribeFeedback` | not listed | `devops-guru:DescribeFeedback` |
| `DescribeInsight` | not listed | `devops-guru:DescribeInsight` |
| `DescribeOrganizationHealth` | not listed | `devops-guru:DescribeOrganizationHealth` |
| `DescribeOrganizationOverview` | not listed | `devops-guru:DescribeOrganizationOverview` |
| `DescribeOrganizationResourceCollectionHealth` | not listed | `devops-guru:DescribeOrganizationResourceCollectionHealth` |
| `DescribeResourceCollectionHealth` | not listed | `devops-guru:DescribeResourceCollectionHealth` |
| `DescribeServiceIntegration` | not listed | `devops-guru:DescribeServiceIntegration` |
| `GetCostEstimation` | not listed | `devops-guru:GetCostEstimation` |
| `GetResourceCollection` | not listed | `devops-guru:GetResourceCollection` |
| `ListAnomaliesForInsight` | not listed | `devops-guru:ListAnomaliesForInsight` |
| `ListAnomalousLogGroups` | not listed | `devops-guru:ListAnomalousLogGroups` |
| `ListEvents` | not listed | `devops-guru:ListEvents` |
| `ListInsights` | not listed | `devops-guru:ListInsights` |
| `ListMonitoredResources` | not listed | `devops-guru:ListMonitoredResources` |
| `ListNotificationChannels` | not listed | `devops-guru:ListNotificationChannels` |
| `ListOrganizationInsights` | not listed | `devops-guru:ListOrganizationInsights` |
| `ListRecommendations` | not listed | `devops-guru:ListRecommendations` |
| `PutFeedback` | not listed | `devops-guru:PutFeedback` |
| `RemoveNotificationChannel` | not listed | `devops-guru:RemoveNotificationChannel` |
| `SearchInsights` | not listed | `devops-guru:SearchInsights` |
| `SearchOrganizationInsights` | not listed | `devops-guru:SearchOrganizationInsights` |
| `StartCostEstimation` | not listed | `devops-guru:StartCostEstimation` |
| `UpdateEventSourcesConfig` | not listed | `devops-guru:UpdateEventSourcesConfig` |
| `UpdateResourceCollection` | not listed | `devops-guru:UpdateResourceCollection` |
| `UpdateServiceIntegration` | not listed | `devops-guru:UpdateServiceIntegration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devops-guru.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/devops-guru/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/devops-guru/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

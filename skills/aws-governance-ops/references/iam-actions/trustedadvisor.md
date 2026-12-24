---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_trustedadvisor.html
---

# AWS Trusted Advisor IAM actions, resources and condition keys (`trustedadvisor`)

## Signature / Usage

Use `trustedadvisor:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `trustedadvisor` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awssupport/latest/user/security-trusted-advisor.html (lines 144-157 of its Markdown twin https://docs.aws.amazon.com/awssupport/latest/user/security-trusted-advisor.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "trustedadvisor:Describe*",
                "trustedadvisor:Get*",
                "trustedadvisor:List*"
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
| `trustedadvisor:BatchUpdateRecommendationResourceExclusion` | Grants permission to update one or more exclusion status for a list of recommendation resources | Write | not listed | not listed |
| `trustedadvisor:DeleteNotificationConfigurationForDelegatedAdmin` | Grants permission to the organization management account to delete email notification preferences from a delegated administrator account for Trusted Advisor Priority | Write | not listed | not listed |
| `trustedadvisor:DescribeCheckItems` | Grants permission to view details for the check items | Read | checks\* | not listed |
| `trustedadvisor:DescribeCheckRefreshStatuses` | Grants permission to view the refresh statuses for AWS Trusted Advisor checks | Read | checks\* | not listed |
| `trustedadvisor:DescribeCheckSummaries` | Grants permission to view AWS Trusted Advisor check summaries | Read | checks\* | not listed |
| `trustedadvisor:DescribeChecks` | Grants permission to view details for AWS Trusted Advisor checks | Read | not listed | not listed |
| `trustedadvisor:DescribeNotificationConfigurations` | Grants permission to get your email notification preferences for Trusted Advisor Priority | Read | not listed | not listed |
| `trustedadvisor:DescribeRisk` | Grants permission to view risk details in AWS Trusted Advisor Priority | Read | not listed | not listed |
| `trustedadvisor:DescribeRiskResources` | Grants permission to view affected resources for a risk in AWS Trusted Advisor Priority | Read | not listed | not listed |
| `trustedadvisor:DescribeRisks` | Grants permission to view risks in AWS Trusted Advisor Priority | Read | not listed | not listed |
| `trustedadvisor:DownloadRisk` | Grants permission to download a file that contains details about the risk in AWS Trusted Advisor Priority | Read | not listed | not listed |
| `trustedadvisor:GetOrganizationRecommendation` | Grants permission to get a specific recommendation within an AWS Organization's organization. This API supports only prioritized recommendations | Read | not listed | not listed |
| `trustedadvisor:GetRecommendation` | Grants permission to get a specific Recommendation | Read | not listed | not listed |
| `trustedadvisor:ListChecks` | Grants permission to list a filterable set of Checks | List | not listed | not listed |
| `trustedadvisor:ListOrganizationRecommendationAccounts` | Grants permission to list the accounts that own the resources for an AWS Organization aggregate recommendation. This API only supports prioritized recommendations | List | not listed | not listed |
| `trustedadvisor:ListOrganizationRecommendationResources` | Grants permission to list Resources of a Recommendation within an AWS Organization. This API only supports prioritized recommendations | List | not listed | not listed |
| `trustedadvisor:ListOrganizationRecommendations` | Grants permission to list a filterable set of Recommendations within an AWS Organization. This API only supports prioritized recommendations | List | not listed | not listed |
| `trustedadvisor:ListRecommendationResources` | Grants permission to list Resources of a Recommendation | List | not listed | not listed |
| `trustedadvisor:ListRecommendations` | Grants permission to list a filterable set of Recommendations | List | not listed | not listed |
| `trustedadvisor:ListRecommendationsForResource` | Grants permission to list Recommendation of a Resource | List | not listed | not listed |
| `trustedadvisor:RefreshCheck` | Grants permission to refresh an AWS Trusted Advisor check | Write | checks\* | not listed |
| `trustedadvisor:UpdateNotificationConfigurations` | Grants permission to create or update your email notification preferences for Trusted Advisor Priority | Write | not listed | not listed |
| `trustedadvisor:UpdateOrganizationRecommendationLifecycle` | Grants permission to update the lifecyle of a Recommendation within an AWS Organization. This API only supports prioritized recommendations | Write | not listed | not listed |
| `trustedadvisor:UpdateRecommendationLifecycle` | Grants permission to update the lifecyle of a Recommendation. This API only supports prioritized recommendations | Write | not listed | not listed |
| `trustedadvisor:UpdateRiskStatus` | Grants permission to update the risk status in AWS Trusted Advisor Priority | Write | not listed | not listed |
| `trustedadvisor:DescribeAccount` | Grants permission to view the AWS Support plan and various AWS Trusted Advisor preferences | Read | not listed | not listed |
| `trustedadvisor:DescribeAccountAccess` | Grants permission to view if the AWS account has enabled or disabled AWS Trusted Advisor | Read | not listed | not listed |
| `trustedadvisor:DescribeCheckStatusHistoryChanges` | Grants permission to view the results and changed statuses for checks in the last 30 days | Read | checks\* | not listed |
| `trustedadvisor:DescribeNotificationPreferences` | Grants permission to view the notification preferences for the AWS account | Read | not listed | not listed |
| `trustedadvisor:DescribeOrganization` | Grants permission to view if the AWS account meets the requirements to enable the organizational view feature | Read | not listed | not listed |
| `trustedadvisor:DescribeOrganizationAccounts` | Grants permission to view the linked AWS accounts that are in the organization | Read | not listed | not listed |
| `trustedadvisor:DescribeReports` | Grants permission to view details for organizational view reports, such as the report name, runtime, date created, status, and format | Read | not listed | not listed |
| `trustedadvisor:DescribeServiceMetadata` | Grants permission to view information about organizational view reports, such as the AWS Regions, check categories, check names, and resource statuses | Read | not listed | not listed |
| `trustedadvisor:ExcludeCheckItems` | Grants permission to exclude recommendations for AWS Trusted Advisor checks | Write | checks\* | not listed |
| `trustedadvisor:GenerateReport` | Grants permission to create a report for AWS Trusted Advisor checks in your organization | Write | not listed | not listed |
| `trustedadvisor:IncludeCheckItems` | Grants permission to include recommendations for AWS Trusted Advisor checks | Write | checks\* | not listed |
| `trustedadvisor:ListAccountsForParent` | Grants permission to view, in the Trusted Advisor console, all of the accounts in an AWS organization that are contained by a root or organizational unit (OU) | Read | not listed | not listed |
| `trustedadvisor:ListOrganizationalUnitsForParent` | Grants permission to view, in the Trusted Advisor console, all of the organizational units (OUs) in a parent organizational unit or root | Read | not listed | not listed |
| `trustedadvisor:ListRoots` | Grants permission to view, in the Trusted Advisor console, all of the roots that are defined in an AWS organization | Read | not listed | not listed |
| `trustedadvisor:SetAccountAccess` | Grants permission to enable or disable AWS Trusted Advisor for the account | Write | not listed | not listed |
| `trustedadvisor:SetOrganizationAccess` | Grants permission to enable the organizational view feature for AWS Trusted Advisor | Write | not listed | not listed |
| `trustedadvisor:UpdateNotificationPreferences` | Grants permission to update notification preferences for AWS Trusted Advisor | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `checks` | `arn:${Partition}:trustedadvisor:${Region}:${Account}:checks/${CategoryCode}/${CheckId}` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchUpdateRecommendationResourceExclusion` | not listed | `trustedadvisor:BatchUpdateRecommendationResourceExclusion` |
| `GetOrganizationRecommendation` | not listed | `trustedadvisor:GetOrganizationRecommendation` |
| `GetRecommendation` | not listed | `trustedadvisor:DescribeCheckSummaries`, `trustedadvisor:GetRecommendation`, `support:DescribeTrustedAdvisorCheckSummaries` |
| `ListChecks` | not listed | `trustedadvisor:DescribeChecks`, `trustedadvisor:ListChecks`, `support:DescribeTrustedAdvisorChecks` |
| `ListOrganizationRecommendationAccounts` | not listed | `trustedadvisor:ListOrganizationRecommendationAccounts` |
| `ListOrganizationRecommendationResources` | not listed | `trustedadvisor:ListOrganizationRecommendationResources` |
| `ListOrganizationRecommendations` | not listed | `trustedadvisor:ListOrganizationRecommendations` |
| `ListRecommendationResources` | not listed | `trustedadvisor:DescribeCheckItems`, `trustedadvisor:ListRecommendationResources`, `support:DescribeTrustedAdvisorCheckResult` |
| `ListRecommendations` | not listed | `trustedadvisor:DescribeCheckSummaries`, `trustedadvisor:ListRecommendations`, `support:DescribeTrustedAdvisorCheckSummaries` |
| `ListRecommendationsForResource` | not listed | `trustedadvisor:DescribeCheckItems`, `trustedadvisor:ListRecommendationsForResource`, `support:DescribeTrustedAdvisorCheckResult` |
| `UpdateOrganizationRecommendationLifecycle` | not listed | `trustedadvisor:UpdateOrganizationRecommendationLifecycle` |
| `UpdateRecommendationLifecycle` | not listed | `trustedadvisor:UpdateRecommendationLifecycle` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_trustedadvisor.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awssupport/latest/user/security-trusted-advisor.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/awssupport/latest/user/security-trusted-advisor.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

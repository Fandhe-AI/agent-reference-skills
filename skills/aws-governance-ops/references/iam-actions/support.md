---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_support.html
---

# AWS Support IAM actions, resources and condition keys (`support`)

## Signature / Usage

Use `support:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `support` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awssupport/latest/user/large-attachments-permissions.html (lines 21-35 of its Markdown twin https://docs.aws.amazon.com/awssupport/latest/user/large-attachments-permissions.md, retrieved 2026-12-15, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "support:UploadAttachment",
        "support:AddAttachmentsToSet",
        "support:DownloadAttachment",
        "support:DescribeAttachment"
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
| `support:AddAttachmentsToSet` | Grants permission to add one or more attachments to an AWS Support case | Write | not listed | not listed |
| `support:AddCommunicationToCase` | Grants permission to add a customer communication to an AWS Support case | Write | not listed | not listed |
| `support:AddRelatedItemToCase` | Grants permission to add a related item to an AWS Support case. This is an internally managed function | Write | not listed | not listed |
| `support:CreateCase` | Grants permission to creates a new AWS Support case | Write | not listed | not listed |
| `support:DescribeAttachment` | Grants permission to describe attachment detail | Read | not listed | not listed |
| `support:DescribeCaseAttributes` | Grants permission to allow secondary services to read AWS Support case attributes.This is an internally managed function | Read | not listed | not listed |
| `support:DescribeCaseOptions` | Grants permission to describe the available options for a single AWS Support case. This is an internally managed function | Read | not listed | not listed |
| `support:DescribeCases` | Grants permission to list AWS Support cases that matches the given inputs | Read | not listed | not listed |
| `support:DescribeCommunication` | Grants permission to get a single communication and attachments for a single AWS Support case | Read | not listed | not listed |
| `support:DescribeCommunications` | Grants permission to list the communications and attachments for one or more AWS Support cases | Read | not listed | not listed |
| `support:DescribeCreateCaseOptions` | Grants permission to describes the available options for creating a support case | Read | not listed | not listed |
| `support:DescribeIssueTypes` | Grants permission to return issue types for AWS Support cases | Read | not listed | not listed |
| `support:DescribeRelatedItems` | Grants permission to list the related items for an AWS Support case. This is an internally managed function | Read | not listed | not listed |
| `support:DescribeServices` | Grants permission to list AWS services and categories that applies to each service | Read | not listed | not listed |
| `support:DescribeSeverityLevels` | Grants permission to list severity levels that can be assigned to an AWS Support case | Read | not listed | not listed |
| `support:DescribeSupportLevel` | Grants permission to return the support level for an AWS Account identifier | Read | not listed | not listed |
| `support:DescribeSupportedLanguages` | Grants permission to describes the available support languages for a given category code, service code and issue type | Read | not listed | not listed |
| `support:DescribeTrustedAdvisorCheckRefreshStatuses` | Grants permission to get the status of a Trusted Advisor refresh check based on a list of check identifiers | Read | not listed | not listed |
| `support:DescribeTrustedAdvisorCheckResult` | Grants permission to get the results of the Trusted Advisor check that has the specified check identifier | Read | not listed | not listed |
| `support:DescribeTrustedAdvisorCheckSummaries` | Grants permission to get the summaries of the results of the Trusted Advisor checks that have the specified check identifiers | Read | not listed | not listed |
| `support:DescribeTrustedAdvisorChecks` | Grants permission to get a list of all available Trusted Advisor checks, including name, identifier, category and description | Read | not listed | not listed |
| `support:DisconnectLiveContactForCase` | Grants permission to disconnect a live contact on AWS Support Center. This is an internally managed function | Write | not listed | not listed |
| `support:DownloadAttachment` | Grants permission to get a presigned URL to download an attachment from an AWS Support case | Read | not listed | not listed |
| `support:GetInteraction` | Grants permission to retrieve personalized troubleshooting assistance for account and technical issues for a specific interaction | Read | not listed | not listed |
| `support:InitiateCallForCase` | Grants permission to initiate a call on AWS Support Center. This is an internally managed function | Write | not listed | not listed |
| `support:InitiateChatForCase` | Grants permission to initiate a chat on AWS Support Center.This is an internally managed function | Write | not listed | not listed |
| `support:InitiateLiveContactForCase` | Grants permission to initiate a live contact on AWS Support Center. This is an internally managed function | Write | not listed | not listed |
| `support:ListInteractionEntries` | Grants permission to retrieve a list of entries within a specific interaction, including messages, status updates, or other relevant data points | Read | not listed | not listed |
| `support:ListInteractions` | Grants permission to retrieve a list of interactions, potentially with filters or pagination | Read | not listed | not listed |
| `support:PutCaseAttributes` | Grants permission to allow secondary services to attach attributes to AWS Support cases. This is an internally managed function | Write | not listed | not listed |
| `support:RateCaseCommunication` | Grants permission to rate an AWS Support case communication | Write | not listed | not listed |
| `support:RefreshTrustedAdvisorCheck` | Grants permission to requests a refresh of the Trusted Advisor check that has the specified check identifier | Write | not listed | not listed |
| `support:ResolveCase` | Grants permission to resolve an AWS Support case | Write | not listed | not listed |
| `support:ResolveInteraction` | Grants permission to mark a specific interaction as resolved by its unique identifier, indicating that the issue has been addressed and no further action is needed | Write | not listed | not listed |
| `support:SearchForCases` | Grants permission to return a list of AWS Support cases that matches the given inputs | Read | not listed | not listed |
| `support:SearchInteractions` | Grants permission to search interactions using filters | Read | not listed | not listed |
| `support:StartInteraction` | Grants permission to start a specific interaction to receive personalized troubleshooting assistance for account and technical issues | Write | not listed | not listed |
| `support:UpdateCaseSeverity` | Grants permission to update the severity for a single AWS Support case. This is an internally managed function | Write | not listed | not listed |
| `support:UpdateInteraction` | Grants permission to update a specific interaction to receive personalized troubleshooting assistance for account and technical issues | Write | not listed | not listed |
| `support:UploadAttachment` | Grants permission to get a presigned URL to upload an attachment to an AWS Support case | Write | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddAttachmentsToSet` | not listed | `support:AddAttachmentsToSet` |
| `AddCommunicationToCase` | not listed | `support:AddCommunicationToCase` |
| `CompleteAttachmentUpload` | not listed | `support:AddAttachmentsToSet`, `support:UploadAttachment` |
| `CreateCase` | not listed | `support:CreateCase` |
| `DescribeAttachment` | not listed | `support:DescribeAttachment` |
| `DescribeAttachmentUploadStatus` | not listed | `support:AddAttachmentsToSet`, `support:UploadAttachment` |
| `DescribeCases` | not listed | `support:DescribeCases` |
| `DescribeCommunications` | not listed | `support:DescribeCommunications` |
| `DescribeCreateCaseOptions` | not listed | `support:DescribeCreateCaseOptions` |
| `DescribeServices` | not listed | `support:DescribeServices` |
| `DescribeSeverityLevels` | not listed | `support:DescribeSeverityLevels` |
| `DescribeSupportedLanguages` | not listed | `support:DescribeSupportedLanguages` |
| `DescribeTrustedAdvisorCheckRefreshStatuses` | not listed | `support:DescribeTrustedAdvisorCheckRefreshStatuses` |
| `DescribeTrustedAdvisorCheckResult` | not listed | `support:DescribeTrustedAdvisorCheckResult`, `trustedadvisor:DescribeCheckItems`, `trustedadvisor:ListRecommendationResources`, `trustedadvisor:ListRecommendationsForResource` |
| `DescribeTrustedAdvisorCheckSummaries` | not listed | `support:DescribeTrustedAdvisorCheckSummaries`, `trustedadvisor:DescribeCheckSummaries`, `trustedadvisor:GetRecommendation`, `trustedadvisor:ListRecommendations` |
| `DescribeTrustedAdvisorChecks` | not listed | `support:DescribeTrustedAdvisorChecks`, `trustedadvisor:DescribeChecks`, `trustedadvisor:ListChecks` |
| `GetAttachmentDownloadLink` | not listed | `support:DescribeAttachment`, `support:DownloadAttachment` |
| `GetAttachmentUploadLinks` | not listed | `support:AddAttachmentsToSet`, `support:UploadAttachment` |
| `RefreshTrustedAdvisorCheck` | not listed | `support:RefreshTrustedAdvisorCheck` |
| `ResolveCase` | not listed | `support:ResolveCase` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_support.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awssupport/latest/user/large-attachments-permissions.html (retrieved 2026-12-15 as the Markdown twin https://docs.aws.amazon.com/awssupport/latest/user/large-attachments-permissions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

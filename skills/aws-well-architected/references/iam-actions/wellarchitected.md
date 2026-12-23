---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_wellarchitected.html
---

# AWS Well-Architected Tool IAM actions, resources and condition keys (`wellarchitected`)

## Signature / Usage

Use `wellarchitected:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `wellarchitected` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/wellarchitected/latest/userguide/security_iam_id-based-policy-examples.html (lines 132-144 of its Markdown twin https://docs.aws.amazon.com/wellarchitected/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement" : [  
     {
     "Effect" : "Allow",
     "Action" : [
          "wellarchitected:Get*",
          "wellarchitected:List*"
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
| `wellarchitected:AssociateLenses` | Grants permission to associate a lens to the specified workload | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:AssociateProfiles` | Grants permission to associate a profile to the specified workload | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:CreateAgentBasicProfile` | Grants permission to create a basic profile for the calling account | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `wellarchitected:CreateAgentContext` | Grants permission to create a context associated with a profile | Write | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:CreateAgentGoal` | Grants permission to create a goal associated with a profile | Write | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:CreateAgentOrganizationalProfile` | Grants permission to create an organizational profile for use with AWS Organizations integration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `wellarchitected:CreateAgentOrganizationalReport` | Grants permission to create an organizational report, a point-in-time snapshot of recommendations across all agent profiles in the AWS Organization | Write | not listed | not listed |
| `wellarchitected:CreateAgentProfile` | Grants permission to create an agent profile | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `wellarchitected:CreateLensShare` | Grants permission to an owner of a lens to share with other AWS accounts and IAM users | Write | lens\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:CreateLensVersion` | Grants permission to create a new lens version | Write | lens\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:CreateMilestone` | Grants permission to create a new milestone for the specified workload | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:CreateProfile` | Grants permission to create a new profile | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `wellarchitected:CreateProfileShare` | Grants permission to an owner of a profile to share with other AWS accounts and IAM users | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:CreateReviewTemplate` | Grants permission to create a new review template | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `wellarchitected:CreateTemplateShare` | Grants permission to an owner of a review template to share with other AWS accounts and IAM users | Write | review-template\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:CreateWorkload` | Grants permission to create a new workload | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `wellarchitected:JiraProjectKey` |
| `wellarchitected:CreateWorkloadShare` | Grants permission to share a workload with another account | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteAgentContext` | Grants permission to delete a context associated with a profile | Write | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteAgentGoal` | Grants permission to delete a goal associated with a profile | Write | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteAgentOrganizationalReport` | Grants permission to delete an organizational report and its associated artifacts | Write | not listed | not listed |
| `wellarchitected:DeleteAgentProfile` | Grants permission to delete an agent profile | Write | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteAgentProfilePolicy` | Grants permission to remove the resource-based policy from the specified agent profile | Write | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteAgentRecommendationPolicy` | Grants permission to remove the resource-based policy from the specified agent recommendation | Write | agent-recommendation\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteLens` | Grants permission to delete a lens | Write | lens\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteLensShare` | Grants permission to delete an existing lens share | Write | lens\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteProfile` | Grants permission to delete a profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteProfileShare` | Grants permission to delete an existing profile share | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteReviewTemplate` | Grants permission to delete an existing review template | Write | review-template\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteTemplateShare` | Grants permission to delete an existing review template share | Write | review-template\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteWorkload` | Grants permission to delete an existing workload | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DeleteWorkloadShare` | Grants permission to delete an existing workload share | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DisassociateLenses` | Grants permission to disassociate a lens from the specified workload | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:DisassociateProfiles` | Grants permission to disassociate a profile from the specified workload | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ExportLens` | Grants permission to export an existing lens | Read | lens\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetAgentContext` | Grants permission to get context associated with a profile | Read | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetAgentGoal` | Grants permission to get goal associated with a profile | Read | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetAgentOrganizationalReport` | Grants permission to retrieve metadata and current state for a single organizational report | Read | not listed | not listed |
| `wellarchitected:GetAgentOrganizationalReportData` | Grants permission to retrieve the data artifact for a completed organizational report as a short-lived presigned S3 URL | Read | not listed | not listed |
| `wellarchitected:GetAgentPreferences` | Grants permission to get the caller's complete set of Well-Architected Agent preferences | Read | not listed | not listed |
| `wellarchitected:GetAgentProfile` | Grants permission to get agent profile by profile arn | Read | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetAgentProfilePolicy` | Grants permission to retrieve the resource-based policy attached to the specified agent profile | Read | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetAgentRecommendation` | Grants permission to get a recommendation by recommendation ARN | Read | agent-recommendation\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetAgentRecommendationGeneration` | Grants permission to get a recommendation generation | Read | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetAgentRecommendationPolicy` | Grants permission to retrieve the resource-based policy attached to the specified agent recommendation | Read | agent-recommendation\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetAnswer` | Grants permission to retrieve the specified answer from the specified lens review | Read | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetConsolidatedReport` | Grants permission to get consolidated report metrics or to generate the consolidated report PDF in this account | Read | not listed | not listed |
| `wellarchitected:GetGlobalSettings` | Grants permission to get all settings for the account | Read | not listed | not listed |
| `wellarchitected:GetLens` | Grants permission to get an existing lens | Read | lens\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetLensReview` | Grants permission to retrieve the specified lens review of the specified workload | Read | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetLensReviewReport` | Grants permission to retrieve the report for the specified lens review | Read | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetLensVersionDifference` | Grants permission to get the difference between the specified lens version and latest available lens version | Read | lens\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetMilestone` | Grants permission to retrieve the specified milestone of the specified workload | Read | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetProfile` | Grants permission to retrieve the specified profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetProfileTemplate` | Grants permission to retrieve the specified profile template | Read | not listed | not listed |
| `wellarchitected:GetReviewTemplate` | Grants permission to retrieve the specified review template | Read | review-template\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetReviewTemplateAnswer` | Grants permission to retrieve the specified answer from the specified review template lens review | Read | review-template\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetReviewTemplateLensReview` | Grants permission to retrieve the specified lens review of the specified review template | Read | review-template\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:GetWorkload` | Grants permission to retrieve the specified workload | Read | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ImportLens` | Grants permission to import a new lens | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `wellarchitected:ListAgentContexts` | Grants permission to list contexts associated with a profile by filters on the fields | List | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListAgentGoals` | Grants permission to list goals associated with a profile by filters on the fields | List | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListAgentOrganizationalReports` | Grants permission to list organizational reports owned by the caller's account within the AWS Organization | List | not listed | not listed |
| `wellarchitected:ListAgentProfiles` | Grants permission to list agent profiles | List | not listed | not listed |
| `wellarchitected:ListAgentRecommendationGenerations` | Grants permission to list recommendation generations | List | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListAgentRecommendationItems` | Grants permission to list recommendation items associated with a recommendation | List | agent-recommendation\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListAgentRecommendations` | Grants permission to list recommendations by profile ARN | List | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListAnswers` | Grants permission to list the answers from the specified lens review | List | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListCheckDetails` | Grants permission to list the check-details for the workload | List | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListCheckSummaries` | Grants permission to list the check-summaries for the workload | List | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListLensReviewImprovements` | Grants permission to list the improvements of the specified lens review | List | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListLensReviews` | Grants permission to list the lens reviews of the specified workload | List | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListLensShares` | Grants permission to list all shares created for a lens | List | lens\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListLenses` | Grants permission to list the lenses available to this account | List | not listed | not listed |
| `wellarchitected:ListMilestones` | Grants permission to list the milestones of the specified workload | List | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListNotifications` | Grants permission to list notifications related to the account or specified resource | List | not listed | not listed |
| `wellarchitected:ListProfileNotifications` | Grants permission to list profile notifications related to specified resource | List | not listed | not listed |
| `wellarchitected:ListProfileShares` | Grants permission to list all shares created for a profile | List | profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListProfiles` | Grants permission to list the profiles available to this account | List | not listed | not listed |
| `wellarchitected:ListReviewTemplateAnswers` | Grants permission to list the answers from the specified review template lens review | List | review-template\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListReviewTemplates` | Grants permission to list the review templates available to this account | List | not listed | not listed |
| `wellarchitected:ListShareInvitations` | Grants permission to list the workload share invitations of the specified account or user | List | not listed | not listed |
| `wellarchitected:ListTagsForResource` | Grants permission to list tags for a Well-Architected resource | Read | agent-profile, agent-recommendation, lens, profile, review-template, workload | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListTemplateShares` | Grants permission to list all shares created for a review template | List | review-template\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListWorkloadShares` | Grants permission to list the workload shares of the specified workload | List | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ListWorkloads` | Grants permission to list the workloads in this account | List | not listed | not listed |
| `wellarchitected:PutAgentPreferences` | Grants permission to create or replace the caller's Well-Architected Agent preferences | Write | not listed | not listed |
| `wellarchitected:PutAgentProfilePolicy` | Grants permission to attach or replace a resource-based policy on the specified agent profile | Write | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:PutAgentRecommendationFeedback` | Grants permission to put feedback on a recommendation | Write | agent-recommendation\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:PutAgentRecommendationPolicy` | Grants permission to attach or replace a resource-based policy on the specified agent recommendation | Write | agent-recommendation\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:SendAgentOrganizationalReportDataToS3` | Grants permission to write the data artifact for a completed organizational report directly into a caller-owned S3 bucket | Write | not listed | not listed |
| `wellarchitected:StartAgentRecommendationGeneration` | Grants permission to start a recommendation generation process | Write | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:TagResource` | Grants permission to tag a Well-Architected resource | Tagging, Write | agent-profile, agent-recommendation, lens, profile, review-template, workload | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `wellarchitected:UntagResource` | Grants permission to untag a Well-Architected resource | Tagging, Write | agent-profile, agent-recommendation, lens, profile, review-template, workload | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `wellarchitected:UpdateAgentContext` | Grants permission to update a context associated with a profile | Write | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpdateAgentGoal` | Grants permission to update a goal associated with a profile | Write | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpdateAgentOrganizationalProfile` | Grants permission to update an organizational profile | Write | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpdateAgentProfile` | Grants permission to update an agent profile | Write | agent-profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpdateAgentRecommendationStatus` | Grants permission to update the status of a recommendation | Write | agent-recommendation\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpdateAnswer` | Grants permission to update properties of the specified answer | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpdateGlobalSettings` | Grants permission to manage all settings for the account | Write | not listed | `wellarchitected:JiraProjectKey` |
| `wellarchitected:UpdateIntegration` | Grants permission to update properties of the integration | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpdateLensReview` | Grants permission to update properties of the specified lens review | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpdateProfile` | Grants permission to update properties of the specified profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpdateReviewTemplate` | Grants permission to update properties of the specified review template | Write | review-template\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpdateReviewTemplateAnswer` | Grants permission to update properties of the specified review template answer | Write | review-template\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpdateReviewTemplateLensReview` | Grants permission to update properties of the specified review template lens review | Write | review-template\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpdateShareInvitation` | Grants permission to update status of the specified workload share invitation | Write | not listed | not listed |
| `wellarchitected:UpdateWorkload` | Grants permission to update properties of the specified workload | Write | workload\* | `aws:ResourceTag/${TagKey}`, `wellarchitected:JiraProjectKey` |
| `wellarchitected:UpdateWorkloadShare` | Grants permission to update properties of the specified workload share | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpgradeLensReview` | Grants permission to upgrade the specified lens review to use the latest version of the associated lens | Write | workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpgradeProfileVersion` | Grants permission to upgrade the specified workload to use the latest version of the associated profile | Write | profile\*, workload\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:UpgradeReviewTemplateLensReview` | Grants permission to upgrade the specified lens review of the specified review template | Write | review-template\* | `aws:ResourceTag/${TagKey}` |
| `wellarchitected:ConfigureIntegration` | Grants permission to configure the integration | Write | not listed | not listed |
| `wellarchitected:ListAgentContextSuggestions` | Grants permission to list application context suggestions for the calling account in the AWS Well-Architected Agent console | List | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `agent-profile` | `arn:${Partition}:wellarchitected:${Region}:${Account}:agent-profile/${ProfileName}` | `aws:ResourceTag/${TagKey}` |
| `agent-recommendation` | `arn:${Partition}:wellarchitected:${Region}:${Account}:agent-recommendation/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `lens` | `arn:${Partition}:wellarchitected:${Region}:${Account}:lens/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `profile` | `arn:${Partition}:wellarchitected:${Region}:${Account}:profile/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `review-template` | `arn:${Partition}:wellarchitected:${Region}:${Account}:review-template/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `workload` | `arn:${Partition}:wellarchitected:${Region}:${Account}:workload/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by tag keys in the request | ArrayOfString |
| `wellarchitected:JiraProjectKey` | Filters access by project key | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateLenses` | not listed | `wellarchitected:AssociateLenses` |
| `AssociateProfiles` | not listed | `wellarchitected:AssociateProfiles` |
| `CreateAgentBasicProfile` | not listed | `wellarchitected:CreateAgentBasicProfile`, `wellarchitected:TagResource` |
| `CreateAgentContext` | not listed | `wellarchitected:CreateAgentContext` |
| `CreateAgentGoal` | not listed | `wellarchitected:CreateAgentGoal` |
| `CreateAgentOrganizationalProfile` | not listed | `wellarchitected:CreateAgentOrganizationalProfile`, `wellarchitected:TagResource` |
| `CreateAgentOrganizationalReport` | not listed | `wellarchitected:CreateAgentOrganizationalReport` |
| `CreateAgentProfile` | not listed | `wellarchitected:CreateAgentProfile`, `wellarchitected:TagResource`, `iam:PassRole` |
| `CreateLensShare` | not listed | `wellarchitected:CreateLensShare` |
| `CreateLensVersion` | not listed | `wellarchitected:CreateLensVersion` |
| `CreateMilestone` | not listed | `wellarchitected:CreateMilestone` |
| `CreateProfile` | not listed | `wellarchitected:CreateProfile`, `wellarchitected:TagResource` |
| `CreateProfileShare` | not listed | `wellarchitected:CreateProfileShare` |
| `CreateReviewTemplate` | not listed | `wellarchitected:CreateReviewTemplate`, `wellarchitected:TagResource` |
| `CreateTemplateShare` | not listed | `wellarchitected:CreateTemplateShare` |
| `CreateWorkload` | not listed | `wellarchitected:CreateWorkload`, `wellarchitected:GetReviewTemplate`, `wellarchitected:GetReviewTemplateAnswer`, `wellarchitected:GetReviewTemplateLensReview`, `wellarchitected:ListReviewTemplateAnswers`, `wellarchitected:TagResource` |
| `CreateWorkloadShare` | not listed | `wellarchitected:CreateWorkloadShare` |
| `DeleteAgentContext` | not listed | `wellarchitected:DeleteAgentContext` |
| `DeleteAgentGoal` | not listed | `wellarchitected:DeleteAgentGoal` |
| `DeleteAgentOrganizationalReport` | not listed | `wellarchitected:DeleteAgentOrganizationalReport` |
| `DeleteAgentProfile` | not listed | `wellarchitected:DeleteAgentProfile` |
| `DeleteAgentProfilePolicy` | not listed | `wellarchitected:DeleteAgentProfilePolicy` |
| `DeleteAgentRecommendationPolicy` | not listed | `wellarchitected:DeleteAgentRecommendationPolicy` |
| `DeleteLens` | not listed | `wellarchitected:DeleteLens` |
| `DeleteLensShare` | not listed | `wellarchitected:DeleteLensShare` |
| `DeleteProfile` | not listed | `wellarchitected:DeleteProfile` |
| `DeleteProfileShare` | not listed | `wellarchitected:DeleteProfileShare` |
| `DeleteReviewTemplate` | not listed | `wellarchitected:DeleteReviewTemplate` |
| `DeleteTemplateShare` | not listed | `wellarchitected:DeleteTemplateShare` |
| `DeleteWorkload` | not listed | `wellarchitected:DeleteWorkload` |
| `DeleteWorkloadShare` | not listed | `wellarchitected:DeleteWorkloadShare` |
| `DisassociateLenses` | not listed | `wellarchitected:DisassociateLenses` |
| `DisassociateProfiles` | not listed | `wellarchitected:DisassociateProfiles` |
| `ExportLens` | not listed | `wellarchitected:ExportLens` |
| `GetAgentContext` | not listed | `wellarchitected:GetAgentContext` |
| `GetAgentGoal` | not listed | `wellarchitected:GetAgentGoal` |
| `GetAgentOrganizationalReport` | not listed | `wellarchitected:GetAgentOrganizationalReport` |
| `GetAgentOrganizationalReportData` | not listed | `wellarchitected:GetAgentOrganizationalReportData` |
| `GetAgentPreferences` | not listed | `wellarchitected:GetAgentPreferences` |
| `GetAgentProfile` | not listed | `wellarchitected:GetAgentProfile` |
| `GetAgentProfilePolicy` | not listed | `wellarchitected:GetAgentProfilePolicy` |
| `GetAgentRecommendation` | not listed | `wellarchitected:GetAgentRecommendation` |
| `GetAgentRecommendationGeneration` | not listed | `wellarchitected:GetAgentRecommendationGeneration` |
| `GetAgentRecommendationPolicy` | not listed | `wellarchitected:GetAgentRecommendationPolicy` |
| `GetAnswer` | not listed | `wellarchitected:GetAnswer` |
| `GetConsolidatedReport` | not listed | `wellarchitected:GetConsolidatedReport` |
| `GetGlobalSettings` | not listed | `wellarchitected:GetGlobalSettings` |
| `GetLens` | not listed | `wellarchitected:GetLens` |
| `GetLensReview` | not listed | `wellarchitected:GetLensReview` |
| `GetLensReviewReport` | not listed | `wellarchitected:GetLensReviewReport` |
| `GetLensVersionDifference` | not listed | `wellarchitected:GetLensVersionDifference` |
| `GetMilestone` | not listed | `wellarchitected:GetMilestone` |
| `GetProfile` | not listed | `wellarchitected:GetProfile` |
| `GetProfileTemplate` | not listed | `wellarchitected:GetProfileTemplate` |
| `GetReviewTemplate` | not listed | `wellarchitected:GetReviewTemplate` |
| `GetReviewTemplateAnswer` | not listed | `wellarchitected:GetReviewTemplateAnswer` |
| `GetReviewTemplateLensReview` | not listed | `wellarchitected:GetReviewTemplateLensReview` |
| `GetWorkload` | not listed | `wellarchitected:GetWorkload` |
| `ImportLens` | not listed | `wellarchitected:ImportLens`, `wellarchitected:TagResource` |
| `ListAgentContexts` | not listed | `wellarchitected:ListAgentContexts` |
| `ListAgentGoals` | not listed | `wellarchitected:ListAgentGoals` |
| `ListAgentOrganizationalReports` | not listed | `wellarchitected:ListAgentOrganizationalReports` |
| `ListAgentProfiles` | not listed | `wellarchitected:ListAgentProfiles` |
| `ListAgentRecommendationGenerations` | not listed | `wellarchitected:ListAgentRecommendationGenerations` |
| `ListAgentRecommendationItems` | not listed | `wellarchitected:ListAgentRecommendationItems` |
| `ListAgentRecommendations` | not listed | `wellarchitected:ListAgentRecommendations` |
| `ListAnswers` | not listed | `wellarchitected:ListAnswers` |
| `ListCheckDetails` | not listed | `wellarchitected:ListCheckDetails` |
| `ListCheckSummaries` | not listed | `wellarchitected:ListCheckSummaries` |
| `ListLensReviewImprovements` | not listed | `wellarchitected:ListLensReviewImprovements` |
| `ListLensReviews` | not listed | `wellarchitected:ListLensReviews` |
| `ListLensShares` | not listed | `wellarchitected:ListLensShares` |
| `ListLenses` | not listed | `wellarchitected:ListLenses` |
| `ListMilestones` | not listed | `wellarchitected:ListMilestones` |
| `ListNotifications` | not listed | `wellarchitected:ListNotifications` |
| `ListProfileNotifications` | not listed | `wellarchitected:ListProfileNotifications` |
| `ListProfileShares` | not listed | `wellarchitected:ListProfileShares` |
| `ListProfiles` | not listed | `wellarchitected:ListProfiles` |
| `ListReviewTemplateAnswers` | not listed | `wellarchitected:ListReviewTemplateAnswers` |
| `ListReviewTemplates` | not listed | `wellarchitected:ListReviewTemplates` |
| `ListShareInvitations` | not listed | `wellarchitected:ListShareInvitations` |
| `ListTagsForResource` | not listed | `wellarchitected:ListTagsForResource` |
| `ListTemplateShares` | not listed | `wellarchitected:ListTemplateShares` |
| `ListWorkloadShares` | not listed | `wellarchitected:ListWorkloadShares` |
| `ListWorkloads` | not listed | `wellarchitected:ListWorkloads` |
| `PutAgentPreferences` | not listed | `wellarchitected:PutAgentPreferences` |
| `PutAgentProfilePolicy` | not listed | `wellarchitected:PutAgentProfilePolicy` |
| `PutAgentRecommendationFeedback` | not listed | `wellarchitected:PutAgentRecommendationFeedback` |
| `PutAgentRecommendationPolicy` | not listed | `wellarchitected:PutAgentRecommendationPolicy` |
| `SendAgentOrganizationalReportDataToS3` | not listed | `wellarchitected:SendAgentOrganizationalReportDataToS3` |
| `StartAgentRecommendationGeneration` | not listed | `wellarchitected:StartAgentRecommendationGeneration` |
| `TagResource` | not listed | `wellarchitected:TagResource` |
| `UntagResource` | not listed | `wellarchitected:UntagResource` |
| `UpdateAgentContext` | not listed | `wellarchitected:UpdateAgentContext` |
| `UpdateAgentGoal` | not listed | `wellarchitected:UpdateAgentGoal` |
| `UpdateAgentOrganizationalProfile` | not listed | `wellarchitected:UpdateAgentOrganizationalProfile` |
| `UpdateAgentProfile` | not listed | `wellarchitected:UpdateAgentProfile`, `iam:PassRole` |
| `UpdateAgentRecommendationStatus` | not listed | `wellarchitected:UpdateAgentRecommendationStatus` |
| `UpdateAnswer` | not listed | `wellarchitected:UpdateAnswer` |
| `UpdateGlobalSettings` | not listed | `wellarchitected:UpdateGlobalSettings` |
| `UpdateIntegration` | not listed | `wellarchitected:UpdateIntegration` |
| `UpdateLensReview` | not listed | `wellarchitected:UpdateLensReview` |
| `UpdateProfile` | not listed | `wellarchitected:UpdateProfile` |
| `UpdateReviewTemplate` | not listed | `wellarchitected:UpdateReviewTemplate` |
| `UpdateReviewTemplateAnswer` | not listed | `wellarchitected:UpdateReviewTemplateAnswer` |
| `UpdateReviewTemplateLensReview` | not listed | `wellarchitected:UpdateReviewTemplateLensReview` |
| `UpdateShareInvitation` | not listed | `wellarchitected:UpdateShareInvitation` |
| `UpdateWorkload` | not listed | `wellarchitected:UpdateWorkload` |
| `UpdateWorkloadShare` | not listed | `wellarchitected:UpdateWorkloadShare` |
| `UpgradeLensReview` | not listed | `wellarchitected:UpgradeLensReview` |
| `UpgradeProfileVersion` | not listed | `wellarchitected:UpgradeProfileVersion` |
| `UpgradeReviewTemplateLensReview` | not listed | `wellarchitected:UpgradeReviewTemplateLensReview` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_wellarchitected.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/wellarchitected/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/wellarchitected/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)

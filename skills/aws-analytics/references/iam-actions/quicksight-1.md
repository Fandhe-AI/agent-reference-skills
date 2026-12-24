---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_quicksight.html
---

# Amazon QuickSight IAM actions, resources and condition keys (`quicksight`) (part 1/2)

## Signature / Usage

Use `quicksight:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `quicksight` from the Service Authorization Reference. This prefix is split into 2 pages; each page continues the tables of the previous one.

Snippet taken from https://docs.aws.amazon.com/quick/latest/userguide/monitoring-with-cloudwatch-logs.html (lines 65-73 of its Markdown twin https://docs.aws.amazon.com/quick/latest/userguide/monitoring-with-cloudwatch-logs.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [{
        "Sid": "QuicksightLogDeliveryPermissions",
        "Effect": "Allow",
        "Action": "quicksight:AllowVendedLogDeliveryForResource",
        "Resource": "*"
    }]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `quicksight:BatchCreateTopicReviewedAnswer` | Grants permission to create reviewed answers for a topic | Write | topic\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:BatchDeleteKnowledgeBase` | Grants permission to delete one or more knowledge bases | Write | knowledgeBase\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:BatchDeletePolicyAssignmentByPolicy` | Grants permission to remove a policy assignment from multiple principals | Write | custompermissions\*, limitsProfile\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:BatchDeleteTopicReviewedAnswer` | Grants permission to delete reviewed answers for a topic | Write | topic\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:BatchDescribeUserLimits` | Grants permission to describe the effective resource limits for users | Read | limitsProfile\* | not listed |
| `quicksight:BatchPutPolicyAssignmentByPolicy` | Grants permission to assign a policy to multiple principals | Write | custompermissions\*, limitsProfile\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:CancelIngestion` | Grants permission to cancel a SPICE ingestions on a dataset | Write | ingestion\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateAccountCustomization` | Grants permission to create an account customization for QuickSight account or namespace | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateAccountSubscription` | Grants permission to subscribe to QuickSight | Write | not listed | `quicksight:DirectoryType`, `quicksight:Edition` |
| `quicksight:CreateActionConnector` | Grants permission to create an action connector | Write | actionconnector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateAgent` | Grants permission to create an agent | Write | agent\* | not listed |
| `quicksight:CreateAnalysis` | Grants permission to create an analysis from a template | Write | analysis\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateApprovalPolicy` | Grants permission to create an approval policy for governed actions | Write | approvalPolicy\* | not listed |
| `quicksight:CreateBrand` | Grants permission to create an Amazon QuickSight brand | Write | brand\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateCustomPermissions` | Grants permission to create a QuickSight custom permissions resource | Write | custompermissions\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateDashboard` | Grants permission to create a QuickSight Dashboard | Write | dashboard\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateDataSet` | Grants permission to create a dataset | Write | datasource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateDataSource` | Grants permission to create a data source | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateDlpSetting` | Grants permission to create a DLP setting | Write | dlpSetting\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateFlow` | Grants permission to create a flow | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:CreateFolder` | Grants permission to create a QuickSight folder | Write | folder\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateFolderMembership` | Grants permission to add a QuickSight Dashboard, Analysis or Dataset to a QuickSight Folder | Write | analysis, dashboard, dataset, folder\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:CreateGroup` | Grants permission to create a QuickSight group | Write | group\* | not listed |
| `quicksight:CreateGroupMembership` | Grants permission to add a QuickSight user to a QuickSight group | Write | group\* | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `quicksight:UserName` |
| `quicksight:CreateIAMPolicyAssignment` | Grants permission to create an assignment with one specified IAM Policy ARN that will be assigned to specified groups or users of QuickSight | Write | assignment\* | not listed |
| `quicksight:CreateIngestion` | Grants permission to start a SPICE ingestion on a dataset | Write | ingestion\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateKnowledgeBase` | Grants permission to create a knowledge base | Write | datasource\*, knowledgeBase\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateKnowledgeBaseRefreshSchedule` | Grants permission to create a refresh schedule for a knowledge base | Write | knowledgeBase\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:CreateLimitsProfile` | Grants permission to create a limits profile | Write | limitsProfile\* | not listed |
| `quicksight:CreateNamespace` | Grants permission to create an QuickSight namespace | Write | namespace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateOAuthClientApplication` | Grants permission to create an OAuth client application | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateRefreshSchedule` | Grants permission to create a refresh schedule for a dataset | Write | refreshschedule\* | not listed |
| `quicksight:CreateRoleMembership` | Grants permission to add a group member to a role | Write | not listed | `quicksight:Group` |
| `quicksight:CreateSpace` | Grants permission to create a space | Write | space\* | not listed |
| `quicksight:CreateTemplate` | Grants permission to create a template | Write | template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateTemplateAlias` | Grants permission to create a template alias | Write | template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateTheme` | Grants permission to create a theme | Write | theme\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateThemeAlias` | Grants permission to create an alias for a theme version | Write | theme\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateTopic` | Grants permission to create a topic | Write | dataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateTopicRefreshSchedule` | Grants permission to create a refresh schedule for a topic | Write | topic\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:CreateVPCConnection` | Grants permission to create a vpc connection | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DeleteAccountCustomPermission` | Grants permission to remove the custom permission associated with an account | Write | not listed | not listed |
| `quicksight:DeleteAccountCustomization` | Grants permission to delete an account customization for QuickSight account or namespace | Write | customization\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteAccountSubscription` | Grants permission to delete a QuickSight account | Write | account\* | not listed |
| `quicksight:DeleteActionConnector` | Grants permission to delete an action connector | Write | actionconnector\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteAgent` | Grants permission to delete an agent | Write | agent\* | not listed |
| `quicksight:DeleteAnalysis` | Grants permission to delete an analysis | Write | analysis\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteApp` | Grants permission to delete a QuickSight app | Write | app\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteApprovalPolicy` | Grants permission to delete an approval policy | Write | approvalPolicy\* | not listed |
| `quicksight:DeleteBrand` | Grants permission to delete an Amazon QuickSight brand | Write | brand\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteBrandAssignment` | Grants permission to delete a brand assignment | Write | not listed | not listed |
| `quicksight:DeleteCustomPermissions` | Grants permission to delete a QuickSight custom permissions resource | Write | not listed | not listed |
| `quicksight:DeleteDashboard` | Grants permission to delete a QuickSight Dashboard | Write | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteDataSet` | Grants permission to delete a dataset | Write | dataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DeleteDataSetRefreshProperties` | Grants permission to delete dataset refresh properties for a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteDataSource` | Grants permission to delete a data source | Write | datasource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DeleteDefaultQBusinessApplication` | Grants permission to delete linked QBusiness application for QuickSight account | Write | not listed | not listed |
| `quicksight:DeleteDlpSetting` | Grants permission to delete a DLP setting | Write | dlpSetting\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteFlow` | Grants permission to delete a flow | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteFolder` | Grants permission to delete a QuickSight Folder | Write | folder\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteFolderMembership` | Grants permission to remove a QuickSight Dashboard, Analysis or Dataset from a QuickSight Folder | Write | analysis, dashboard, dataset, folder\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteGroup` | Grants permission to remove a user group from QuickSight | Write | group\* | not listed |
| `quicksight:DeleteGroupMembership` | Grants permission to remove a user from a group so that he/she is no longer a member of the group | Write | group\* | `quicksight:UserName` |
| `quicksight:DeleteIAMPolicyAssignment` | Grants permission to update an existing assignment | Write | assignment\* | not listed |
| `quicksight:DeleteIdentityPropagationConfig` | Grants permission to remove AWS services for trusted identity propagation in QuickSight | Write | not listed | not listed |
| `quicksight:DeleteKnowledgeBase` | Grants permission to delete a knowledge base | Write | knowledgeBase\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteKnowledgeBaseRefreshSchedule` | Grants permission to delete a refresh schedule for a knowledge base | Write | knowledgeBase\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteLimitsProfile` | Grants permission to delete a limits profile | Write | limitsProfile\* | not listed |
| `quicksight:DeleteNamespace` | Grants permission to delete a QuickSight namespace | Write | namespace\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteOAuthClientApplication` | Grants permission to delete an OAuth client application | Write | oauthClientApplication\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DeletePolicyAssignment` | Grants permission to remove a policy assignment from a principal | Write | custompermissions\*, limitsProfile\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteRefreshSchedule` | Grants permission to delete a refresh schedule for a dataset | Write | refreshschedule\* | not listed |
| `quicksight:DeleteRoleCustomPermission` | Grants permission to remove the custom permission associated with a role | Write | not listed | not listed |
| `quicksight:DeleteRoleMembership` | Grants permission to remove a group member from a role | Write | not listed | `quicksight:Group` |
| `quicksight:DeleteSpace` | Grants permission to delete a space | Write | space\* | not listed |
| `quicksight:DeleteTemplate` | Grants permission to delete a template | Write | template\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteTemplateAlias` | Grants permission to delete a template alias | Write | template\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteTheme` | Grants permission to delete a theme | Write | theme\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteThemeAlias` | Grants permission to delete the alias of a theme | Write | theme\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteTopic` | Grants permission to delete a topic | Write | topic\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DeleteTopicRefreshSchedule` | Grants permission to delete a refresh schedule for a topic | Write | topic\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteUser` | Grants permission to delete a QuickSight user, given the user name | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteUserByPrincipalId` | Grants permission to delete a user identified by its principal ID | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteUserCustomPermission` | Grants permission to remove the custom permission associated with a user | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteVPCConnection` | Grants permission to delete a vpc connection | Write | vpcconnection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DescribeAccountCustomPermission` | Grants permission to describe the custom permission associated with an account | Read | not listed | not listed |
| `quicksight:DescribeAccountCustomization` | Grants permission to describe an account customization for QuickSight account or namespace | Read | customization\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeAccountSettings` | Grants permission to describe the administrative account settings for QuickSight account | Read | not listed | not listed |
| `quicksight:DescribeAccountSubscription` | Grants permission to describe a QuickSight account | Read | account\* | not listed |
| `quicksight:DescribeActionConnector` | Grants permission to describe an action connector | Read | actionconnector\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeActionConnectorPermissions` | Grants permission to describe permissions for an action connector | Read | actionconnector\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeAgent` | Grants permission to describe an agent | Read | agent\* | not listed |
| `quicksight:DescribeAgentPermissions` | Grants permission to describe agent's permissions | Read | agent\* | not listed |
| `quicksight:DescribeAnalysis` | Grants permission to describe an analysis | Read | analysis\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeAnalysisPermissions` | Grants permission to describe permissions for an analysis | Read | analysis\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeApp` | Grants permission to describe a QuickSight app | Read | app\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeAppPermissions` | Grants permission to describe permissions for a QuickSight app | Read | app\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeApprovalPolicy` | Grants permission to describe an approval policy | Read | approvalPolicy\* | not listed |
| `quicksight:DescribeAssetBundleExportJob` | Grants permission to describe an asset bundle export job | Read | assetBundleExportJob\* | not listed |
| `quicksight:DescribeAssetBundleImportJob` | Grants permission to describe an asset bundle import job | Read | assetBundleImportJob\* | not listed |
| `quicksight:DescribeAutomationJob` | Grants permission to describe an automation job | Read | automationJob\* | not listed |
| `quicksight:DescribeBrand` | Grants permission to describe a brand | Read | brand\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeBrandAssignment` | Grants permission to describe a brand assignment | Read | not listed | not listed |
| `quicksight:DescribeBrandPublishedVersion` | Grants permission to describes the published version of the brand | Read | brand\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeCustomPermissions` | Grants permission to describe a custom permissions resource in a QuickSight account | Read | custompermissions\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeDashboard` | Grants permission to describe a QuickSight Dashboard | Read | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeDashboardPermissions` | Grants permission to describe permissions for a QuickSight Dashboard | Read | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeDashboardSnapshotJob` | Grants permission to describe a dashboard snapshot job | Read | dashboardSnapshotJob\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeDashboardSnapshotJobResult` | Grants permission to describe result of a dashboard snapshot job | Read | dashboardSnapshotJob\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeDashboardsQAConfiguration` | Grants permission to describe dashboards qa configuration | Read | not listed | not listed |
| `quicksight:DescribeDataSet` | Grants permission to describe a dataset | Read | dataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DescribeDataSetPermissions` | Grants permission to describe the resource policy of a dataset | Read | dataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DescribeDataSetRefreshProperties` | Grants permission to describe refresh properties for a dataset | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeDataSource` | Grants permission to describe a data source | Read | datasource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DescribeDataSourcePermissions` | Grants permission to describe the resource policy of a data source | Read | datasource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DescribeDefaultQBusinessApplication` | Grants permission to describe linked QBusiness application Id for QuickSight account | Read | not listed | not listed |
| `quicksight:DescribeDlpSetting` | Grants permission to describe a DLP setting | Read | dlpSetting\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeFlow` | Grants permission to describe a flow | Read | flow\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeFolder` | Grants permission to describe a QuickSight Folder | Read | folder\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeFolderPermissions` | Grants permission to describe permissions for a QuickSight Folder | Read | folder\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeFolderResolvedPermissions` | Grants permission to describe resolved permissions for a QuickSight Folder | Read | folder\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeGroup` | Grants permission to describe a QuickSight group | Read | group\* | not listed |
| `quicksight:DescribeGroupMembership` | Grants permission to describe a QuickSight group member | Read | group\* | `quicksight:UserName` |
| `quicksight:DescribeIAMPolicyAssignment` | Grants permission to describe an existing assignment | Read | assignment\* | not listed |
| `quicksight:DescribeIngestion` | Grants permission to describe a SPICE ingestion on a dataset | Read | ingestion\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DescribeIpRestriction` | Grants permission to describe the IP restrictions for QuickSight account | Read | not listed | not listed |
| `quicksight:DescribeKeyRegistration` | Grants permission to describe QuickSight key registration | Read | not listed | not listed |
| `quicksight:DescribeKnowledgeBase` | Grants permission to describe a knowledge base | Read | knowledgeBase\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeKnowledgeBasePermissions` | Grants permission to describe the resource policy of a knowledge base | Permissions management, Write | knowledgeBase\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeKnowledgeBaseRefreshSchedule` | Grants permission to describe a refresh schedule for a knowledge base | Read | knowledgeBase\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeLimitsProfile` | Grants permission to describe a limits profile | Read | limitsProfile\* | not listed |
| `quicksight:DescribeNamespace` | Grants permission to describe a QuickSight namespace | Read | namespace\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeOAuthClientApplication` | Grants permission to describe an OAuth client application | Read | oauthClientApplication\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DescribeQPersonalizationConfiguration` | Grants permission to describe a personalization configuration | Read | not listed | not listed |
| `quicksight:DescribeQuickSightQSearchConfiguration` | Grants permission to describe QuickSight Q Search configuration | Read | not listed | not listed |
| `quicksight:DescribeRefreshSchedule` | Grants permission to describe a refresh schedule for a dataset | Read | refreshschedule\* | not listed |
| `quicksight:DescribeResourcePermissions` | Grants permission to describe the QuickSight service role configuration for an account | Read | not listed | not listed |
| `quicksight:DescribeRoleCustomPermission` | Grants permission to describe the custom permission associated with a role | Read | not listed | not listed |
| `quicksight:DescribeSelfUpgradeConfiguration` | Grants permission to describe the administrative self upgrade configuration associated with an account | Read | not listed | not listed |
| `quicksight:DescribeSpace` | Grants permission to describe a space | Read | space\* | not listed |
| `quicksight:DescribeSpacePermissions` | Grants permission to describe permissions for a space | Permissions management, Write | space\* | not listed |
| `quicksight:DescribeTemplate` | Grants permission to describe a template | Read | template\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeTemplateAlias` | Grants permission to describe a template alias | Read | template\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeTemplatePermissions` | Grants permission to describe permissions for a template | Read | template\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeTheme` | Grants permission to describe a theme | Read | theme\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeThemeAlias` | Grants permission to describe a theme alias | Read | theme\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeThemePermissions` | Grants permission to describe permissions for a theme | Read | theme\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeTopic` | Grants permission to describe a topic | Read | topic\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DescribeTopicPermissions` | Grants permission to describe the resource policy of a topic | Permissions management, Write | topic\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DescribeTopicRefresh` | Grants permission to describe the refresh status of a topic | Read | topic\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:DescribeTopicRefreshSchedule` | Grants permission to describe a refresh schedule for a topic | Read | topic\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeUser` | Grants permission to describe a QuickSight user given the user name | Read | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeVPCConnection` | Grants permission to describe a vpc connection | Read | vpcconnection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:GenerateEmbedUrlForAnonymousUser` | Grants permission to generate a URL used to embed a QuickSight Dashboard or Q Topic for a user not registered with QuickSight | Write | dashboard, namespace\*, theme, topic | `aws:ResourceTag/${TagKey}`, `quicksight:AllowedEmbeddingDomains` |
| `quicksight:GenerateEmbedUrlForRegisteredUser` | Grants permission to generate a URL used to embed a QuickSight Dashboard for a user registered with QuickSight | Write | user\* | `aws:ResourceTag/${TagKey}`, `quicksight:AllowedEmbeddingDomains` |
| `quicksight:GenerateEmbedUrlForRegisteredUserWithIdentity` | Grants permission to generate a URL used to embed a QuickSight Experience for a user registered with QuickSight using Identity-enhanced role session | Write | not listed | `quicksight:AllowedEmbeddingDomains` |
| `quicksight:GetDashboardEmbedUrl` | Grants permission to get a URL used to embed a QuickSight Dashboard | Read | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:GetFlowMetadata` | Grants permission to get metadata for a flow | Read | flow\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:GetFlowPermissions` | Grants permission to get permissions for a flow | Read | flow\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:GetIdentityContext` | Grants permission to get identity context for a user | Read | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:GetPolicyAssignment` | Grants permission to describe the policy assigned to a principal for a policy type | Read | custompermissions\*, limitsProfile\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:GetSessionEmbedUrl` | Grants permission to get a URL to embed QuickSight console experience | Read | not listed | not listed |
| `quicksight:ListActionConnectors` | Grants permission to list action connectors | List | not listed | not listed |
| `quicksight:ListAgents` | Grants permission to list agents | List | agent\* | not listed |
| `quicksight:ListAnalyses` | Grants permission to list all analyses in an account | List | analysis\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListApprovalPolicies` | Grants permission to list approval policies | List | approvalPolicy\* | not listed |
| `quicksight:ListApps` | Grants permission to list all apps in a QuickSight account | List | app\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListAssetBundleExportJobs` | Grants permission to list all asset bundle export jobs | List | assetBundleExportJob\* | not listed |
| `quicksight:ListAssetBundleImportJobs` | Grants permission to list all asset bundle import jobs | List | assetBundleImportJob\* | not listed |
| `quicksight:ListBrands` | Grants permission to lists all brands in an Amazon QuickSight account | List | not listed | not listed |
| `quicksight:ListCustomPermissions` | Grants permission to list custom permissions resources in QuickSight account | List | not listed | not listed |
| `quicksight:ListDashboardVersions` | Grants permission to list all versions of a QuickSight Dashboard | List | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListDashboards` | Grants permission to list all Dashboards in a QuickSight Account | List | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListDataSets` | Grants permission to list all datasets | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:ListDataSources` | Grants permission to list all data sources | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:ListDlpSettings` | Grants permission to list DLP settings in an account | List | dlpSetting\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListFlows` | Grants permission to list all flows in an Amazon QuickSight account | List | not listed | not listed |
| `quicksight:ListFolderMembers` | Grants permission to list all members in a folder | Read | folder\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListFolders` | Grants permission to list all Folders in a QuickSight Account | List | folder\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListFoldersForResource` | Grants permission to list all Folders in which a QuickSight resource is a member | List | analysis, dashboard, dataset, datasource, topic | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListGroupMemberships` | Grants permission to list member users in a group | List | group\* | not listed |
| `quicksight:ListGroups` | Grants permission to list all user groups in QuickSight | List | group\* | not listed |
| `quicksight:ListIAMPolicyAssignments` | Grants permission to list all assignments in the current Amazon QuickSight account | List | assignment\* | not listed |
| `quicksight:ListIAMPolicyAssignmentsForUser` | Grants permission to list all assignments assigned to a user and the groups it belongs | List | assignment\* | not listed |
| `quicksight:ListIdentityPropagationConfigs` | Grants permission to list AWS services enabled for trusted identity propagation in QuickSight | List | not listed | not listed |
| `quicksight:ListIngestions` | Grants permission to list all SPICE ingestions on a dataset | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:ListKnowledgeBaseRefreshSchedules` | Grants permission to list all refresh schedules on a knowledge base | List | knowledgeBase\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListKnowledgeBases` | Grants permission to list all knowledge bases in an account | List | not listed | not listed |
| `quicksight:ListLimitsProfiles` | Grants permission to list limits profiles | List | limitsProfile\* | not listed |
| `quicksight:ListNamespaces` | Grants permission to lists all namespaces in a QuickSight account | List | not listed | not listed |
| `quicksight:ListOAuthClientApplications` | Grants permission to list OAuth client applications in an account | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:ListPrincipalsForPolicy` | Grants permission to list the principals assigned to a policy | List | custompermissions\*, limitsProfile\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListRefreshSchedules` | Grants permission to list all refresh schedules on a dataset | List | not listed | not listed |
| `quicksight:ListRoleMemberships` | Grants permission to list the members of a role | List | not listed | not listed |
| `quicksight:ListSelfUpgrades` | Grants permission to list all of the pending self upgrade requests associated with an account | List | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListSpaceResources` | Grants permission to list resources in a space | List | space\* | not listed |
| `quicksight:ListSpaces` | Grants permission to list spaces | List | not listed | not listed |
| `quicksight:ListTagsForResource` | Grants permission to list tags of a QuickSight resource | Read | accessControlApplication, actionconnector, analysis, app, brand, customization, custompermissions, dashboard, dataset, datasource, dlpSetting, emailCustomizationTemplate, flow, folder, inboundConnector, knowledgeBase, namespace, oauthClientApplication, template, theme, topic, user, vpcconnection | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListTemplateAliases` | Grants permission to list all aliases for a template | List | template\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListTemplateVersions` | Grants permission to list all versions of a template | List | template\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListTemplates` | Grants permission to list all templates in a QuickSight account | List | template\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListThemeAliases` | Grants permission to list all aliases of a theme | List | theme\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListThemeVersions` | Grants permission to list all versions of a theme | List | theme\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListThemes` | Grants permission to list all themes in an account | List | theme\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListTopicRefreshSchedules` | Grants permission to list all refresh schedules on a topic | List | not listed | not listed |
| `quicksight:ListTopicReviewedAnswers` | Grants permission to list all reviewed answers for topic | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:ListTopics` | Grants permission to list all topics | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:ListUserGroups` | Grants permission to list groups that a given user is a member of | List | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListUsers` | Grants permission to list all of the QuickSight users belonging to this account | List | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListVPCConnections` | Grants permission to list all vpc connections | List | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:PredictQAResults` | Grants permission to predict QA results | Read | dashboard, topic | `aws:ResourceTag/${TagKey}` |
| `quicksight:PutDataSetRefreshProperties` | Grants permission to put dataset refresh properties for a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:PutPolicyAssignment` | Grants permission to assign a policy to a principal | Write | custompermissions\*, limitsProfile\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:RegisterUser` | Grants permission to create a QuickSight user, whose identity is associated with the IAM identity/role specified in the request | Write | user\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `quicksight:IamArn`, `quicksight:SessionName` |
| `quicksight:RestoreAnalysis` | Grants permission to restore a deleted analysis | Write | analysis\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:SearchActionConnectors` | Grants permission to search action connectors | List | actionconnector\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:SearchAgents` | Grants permission to search agents | List | agent\* | not listed |
| `quicksight:SearchAnalyses` | Grants permission to search for a sub-set of analyses | List | analysis\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:SearchApps` | Grants permission to search for apps in a QuickSight account | List | app\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:SearchDashboards` | Grants permission to search for a sub-set of QuickSight Dashboards | List | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:SearchDataSets` | Grants permission to search for a sub-set of QuickSight DatSets | List | dataset\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:SearchDataSources` | Grants permission to search for a sub-set of QuickSight Data Sources | List | datasource\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:SearchFlows` | Grants permission to search flows in an Amazon QuickSight account | List | not listed | not listed |
| `quicksight:SearchFolders` | Grants permission to search for a sub-set of QuickSight Folders | Read | folder\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:SearchGroups` | Grants permission to search for a sub-set of QuickSight groups | List | group\* | not listed |
| `quicksight:SearchKnowledgeBases` | Grants permission to search for a sub-set of knowledge bases | List | not listed | not listed |
| `quicksight:SearchSpaces` | Grants permission to search spaces | List | not listed | not listed |
| `quicksight:SearchTopics` | Grants permission to search for a sub-set of topics | List | topic\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:StartAssetBundleExportJob` | Grants permission to start an asset bundle export job | Write | assetBundleExportJob\* | not listed |
| `quicksight:StartAssetBundleImportJob` | Grants permission to start an asset bundle import job | Write | assetBundleImportJob\* | not listed |
| `quicksight:StartAutomationJob` | Grants permission to start an automation job | Write | automation\* | not listed |
| `quicksight:StartDashboardSnapshotJob` | Grants permission to start a dashboard snapshot job | Write | dashboardSnapshotJob\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:StartDashboardSnapshotJobSchedule` | Grants permission to start a dashboard snapshot job schedule | Write | not listed | not listed |
| `quicksight:TagResource` | Grants permission to add tags to a QuickSight resource | Tagging, Write | accessControlApplication, actionconnector, analysis, app, brand, customization, custompermissions, dashboard, dataset, datasource, dlpSetting, emailCustomizationTemplate, flow, folder, inboundConnector, ingestion, knowledgeBase, namespace, oauthClientApplication, template, theme, topic, user, vpcconnection | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:UntagResource` | Grants permission to remove tags from a QuickSight resource | Tagging, Write | accessControlApplication, actionconnector, analysis, app, brand, customization, custompermissions, dashboard, dataset, datasource, dlpSetting, emailCustomizationTemplate, flow, folder, inboundConnector, ingestion, knowledgeBase, namespace, oauthClientApplication, template, theme, topic, user, vpcconnection | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:UpdateAccountCustomPermission` | Grants permission to update the custom permission associated with an account | Write | not listed | not listed |
| `quicksight:UpdateAccountCustomization` | Grants permission to update an account customization for QuickSight account or namespace | Write | customization\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateAccountSettings` | Grants permission to update the administrative account settings for QuickSight account | Write | not listed | not listed |
| `quicksight:UpdateActionConnector` | Grants permission to update an action connector | Write | actionconnector\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateActionConnectorPermissions` | Grants permission to update permissions for an action connector | Permissions management, Write | actionconnector\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateAgent` | Grants permission to update an agent | Write | agent\* | not listed |
| `quicksight:UpdateAgentPermissions` | Grants permission to update agent permissions | Permissions management, Write | agent\* | not listed |
| `quicksight:UpdateAnalysis` | Grants permission to update an analysis | Write | analysis\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateAnalysisPermissions` | Grants permission to update permissions for an analysis | Permissions management, Write | analysis\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateAppPermissions` | Grants permission to update permissions for a QuickSight app | Permissions management, Write | app\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateApplicationWithTokenExchangeGrant` | Grants permission to update QuickSight IAM Identity Center application with Token Exchange grant | Write | not listed | not listed |
| `quicksight:UpdateApprovalPolicy` | Grants permission to update an approval policy | Write | approvalPolicy\* | not listed |
| `quicksight:UpdateBrand` | Grants permission to update a brand | Write | brand\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateBrandAssignment` | Grants permission to update a brand assignment | Write | not listed | not listed |
| `quicksight:UpdateBrandPublishedVersion` | Grants permission to update the published version of a brand | Write | brand\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateCustomPermissions` | Grants permission to update a QuickSight custom permissions resource | Write | custompermissions\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateDashboard` | Grants permission to update a QuickSight Dashboard | Write | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateDashboardLinks` | Grants permission to update a QuickSight Dashboard's links | Write | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateDashboardPermissions` | Grants permission to update permissions for a QuickSight Dashboard | Permissions management, Write | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateDashboardPublishedVersion` | Grants permission to update a QuickSight Dashboard's Published Version | Write | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateDashboardsQAConfiguration` | Grants permission to update dashboards qa configuration | Write | not listed | not listed |
| `quicksight:UpdateDataSet` | Grants permission to update a dataset | Write | dataset\*, datasource | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:UpdateDataSetPermissions` | Grants permission to update the resource policy of a dataset | Permissions management, Write | dataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:UpdateDataSource` | Grants permission to update a data source | Write | datasource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:UpdateDataSourcePermissions` | Grants permission to update the resource policy of a data source | Permissions management, Write | datasource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:UpdateDefaultQBusinessApplication` | Grants permission to update linked QBusiness application Id for QuickSight account | Write | not listed | not listed |
| `quicksight:UpdateDlpSetting` | Grants permission to update a DLP setting | Write | dlpSetting\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateFlow` | Grants permission to update a flow | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateFlowPermissions` | Grants permission to update permissions for a flow | Permissions management, Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateFolder` | Grants permission to update a QuickSight Folder | Write | folder\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateFolderPermissions` | Grants permission to update permissions for a QuickSight Folder | Permissions management, Write | folder\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateGroup` | Grants permission to change group description | Write | group\* | not listed |
| `quicksight:UpdateIAMPolicyAssignment` | Grants permission to update an existing assignment | Write | assignment\* | not listed |
| `quicksight:UpdateIdentityPropagationConfig` | Grants permission to add and update AWS services for trusted identity propagation in QuickSight | Write | not listed | not listed |
| `quicksight:UpdateIpRestriction` | Grants permission to update the IP restrictions for QuickSight account | Write | not listed | not listed |
| `quicksight:UpdateKeyRegistration` | Grants permission to update QuickSight key registration | Write | not listed | not listed |
| `quicksight:UpdateKnowledgeBase` | Grants permission to update a knowledge base | Write | knowledgeBase\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateKnowledgeBasePermissions` | Grants permission to update the resource policy of a knowledge base | Permissions management, Write | knowledgeBase\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateKnowledgeBaseRefreshSchedule` | Grants permission to update a refresh schedule for a knowledge base | Write | knowledgeBase\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateLimitsProfile` | Grants permission to update a limits profile | Write | limitsProfile\* | not listed |
| `quicksight:UpdateOAuthClientApplication` | Grants permission to update an OAuth client application | Write | oauthClientApplication\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:UpdatePublicSharingSettings` | Grants permission to enable or disable public sharing on an account | Write | not listed | not listed |
| `quicksight:UpdateQPersonalizationConfiguration` | Grants permission to update a personalization configuration | Write | not listed | not listed |
| `quicksight:UpdateQuickSightQSearchConfiguration` | Grants permission to update QuickSight Q Search configuration | Write | not listed | not listed |
| `quicksight:UpdateRefreshSchedule` | Grants permission to update a refresh schedule for a dataset | Write | refreshschedule\* | not listed |
| `quicksight:UpdateResourcePermissions` | Grants permission to update resource permissions and the QuickSight service role configuration for an account | Write | not listed | not listed |
| `quicksight:UpdateRoleCustomPermission` | Grants permission to update the custom permission associated with a role | Write | not listed | not listed |
| `quicksight:UpdateSPICECapacityConfiguration` | Grants permission to update QuickSight SPICE capacity configuration | Write | not listed | not listed |
| `quicksight:UpdateSelfUpgrade` | Grants permission to take action on pending self upgrade requests associated with an account | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateSelfUpgradeConfiguration` | Grants permission to update the administrative self upgrade configuration associated with an account | Write | not listed | not listed |
| `quicksight:UpdateSpace` | Grants permission to update a space | Write | space\* | not listed |
| `quicksight:UpdateSpacePermissions` | Grants permission to update permissions for a space | Permissions management, Write | space\* | not listed |
| `quicksight:UpdateSpaceResources` | Grants permission to update resources in a space | Write | space\* | not listed |
| `quicksight:UpdateTemplate` | Grants permission to update a template | Write | template\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateTemplateAlias` | Grants permission to update a template alias | Write | template\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateTemplatePermissions` | Grants permission to update permissions for a template | Permissions management, Write | template\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateTheme` | Grants permission to update a theme | Write | theme\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateThemeAlias` | Grants permission to update the alias of a theme | Write | theme\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateThemePermissions` | Grants permission to update permissions for a theme | Permissions management, Write | theme\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateTopic` | Grants permission to update a topic | Write | dataset, topic\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:UpdateTopicPermissions` | Grants permission to update the resource policy of a topic | Permissions management, Write | topic\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:UpdateTopicRefreshSchedule` | Grants permission to update a refresh schedule for a topic | Write | topic\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateUser` | Grants permission to update an Amazon QuickSight user | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateUserCustomPermission` | Grants permission to update the custom permission associated with a user | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateVPCConnection` | Grants permission to update a vpc connection | Write | vpcconnection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:AccountConfigurations` | Grants permission to enable setting default access to AWS resources | Write | not listed | not listed |
| `quicksight:AllowVendedLogDeliveryForResource` | Grants permission to configure log delivery for QuickSuite instance | Permissions management, Write | not listed | not listed |
| `quicksight:AuthorizeOAuthAccess` | Grants permission to authorize OAuth 2.0 access for Amazon QuickSight clients | Write | not listed | not listed |
| `quicksight:BatchGetPreferences` | Grants permission to get user preferences | Read | not listed | not listed |
| `quicksight:BatchUpdatePreferences` | Grants permission to update user preferences | Write | not listed | not listed |
| `quicksight:CreateAccessControlApplication` | Grants permission to create an access control application | Write | accessControlApplication\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateAccessControlApplicationSecret` | Grants permission to create a client secret for an access control application | Write | accessControlApplication\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:CreateAdmin` | Grants permission to provision Amazon QuickSight administrators, authors, and readers | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:CreateEmailCustomizationTemplate` | Grants permission to create a QuickSight email customization template | Write | emailCustomizationTemplate\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateExtension` | Grants permission to create an extension | Write | extension\* | not listed |
| `quicksight:CreateExtensionAccess` | Grants permission to create an extension access | Write | extensionaccess\* | not listed |
| `quicksight:CreateInboundConnector` | Grants permission to create an inbound connector | Write | inboundConnector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:CreateOAuthToken` | Grants permission to issue OAuth 2.0 access and refresh tokens for Amazon QuickSight clients | Write | not listed | not listed |
| `quicksight:CreateReader` | Grants permission to provision Amazon QuickSight readers | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:CreateUser` | Grants permission to provision Amazon QuickSight authors and readers | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteAccessControlApplication` | Grants permission to delete an access control application | Write | accessControlApplication\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteAccessControlApplicationSecret` | Grants permission to delete a client secret from an access control application | Write | accessControlApplication\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteEmailCustomizationTemplate` | Grants permission to delete a QuickSight email customization template | Write | emailCustomizationTemplate\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DeleteExtension` | Grants permission to delete an extension | Write | extension\* | not listed |
| `quicksight:DeleteExtensionAccess` | Grants permission to delete an extension access | Write | extensionaccess\* | not listed |
| `quicksight:DeleteInboundConnector` | Grants permission to delete an inbound connector | Write | inboundConnector\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeAccessControlApplication` | Grants permission to describe an access control application | Read | accessControlApplication\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeChatConfiguration` | Grants permission to describe chat configuration | Read | not listed | not listed |
| `quicksight:DescribeDlpJob` | Grants permission to describe a DLP evaluation job | Read | dlpSetting\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeEmailCustomizationTemplate` | Grants permission to describe a QuickSight email customization template | Read | emailCustomizationTemplate\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeExtension` | Grants permission to describe an extension | Read | extension\* | not listed |
| `quicksight:DescribeExtensionAccess` | Grants permission to describe an extension access | Read | extensionaccess\* | not listed |
| `quicksight:DescribeExtensionPermissions` | Grants permission to describe the permissions of an extension | Read | extension\* | not listed |
| `quicksight:DescribeInboundConnector` | Grants permission to describe an inbound connector | Read | inboundConnector\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:DescribeQuickIndexCapacity` | Grants permission to describe index capacity | Read | not listed | not listed |
| `quicksight:GetAnonymousUserEmbedUrl` | Grants permission to get a URL used to embed a QuickSight Dashboard for a user not registered with QuickSight | Read | not listed | not listed |
| `quicksight:GetAuthCode` | Grants permission to get an auth code representing a QuickSight user | Read | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:GetCustomPermissionsSummary` | Grants permission to get information about the custom permissions in an account | Read | not listed | not listed |
| `quicksight:GetEffectiveCustomPermissions` | Grants permission to get the effective custom permissions for a principal | Read | not listed | not listed |
| `quicksight:GetGroupMapping` | Grants permission to use Amazon QuickSight, in Enterprise edition, to identify and display the Microsoft Active Directory (Microsoft Active Directory) directory groups that are mapped to roles in Amazon QuickSight | Read | not listed | not listed |
| `quicksight:ListAccessControlApplications` | Grants permission to list access control applications in an account | List | not listed | not listed |
| `quicksight:ListCustomPermissionAssignments` | Grants permission to list assignment information of the custom permission profile in an account | List | not listed | not listed |
| `quicksight:ListCustomerManagedKeys` | Grants permission to list all registered customer managed keys | List | not listed | not listed |
| `quicksight:ListDlpLabels` | Grants permission to list sensitivity labels available from a DLP provider | List | not listed | not listed |
| `quicksight:ListExtensionAccesses` | Grants permission to list extension accesses | List | not listed | not listed |
| `quicksight:ListExtensions` | Grants permission to list extensions | List | not listed | not listed |
| `quicksight:ListInboundConnectorApplicationAssociations` | Grants permission to list the access control applications associated with an inbound connector | List | inboundConnector\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:ListInboundConnectors` | Grants permission to list inbound connectors in an account | List | not listed | not listed |
| `quicksight:ListKMSKeysForUser` | Grants permission to list a user's KMS keys | List | not listed | not listed |
| `quicksight:ListUsersIndexCapacity` | Grants permission to list users index capacity | List | not listed | not listed |
| `quicksight:PassDataSet` | Grants permission to use a dataset for a template | Read | dataset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:PassDataSource` | Grants permission to use a data source for a data set | Read | datasource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:PassTopic` | Grants permission to use a topic for a template | Read | topic\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `quicksight:QuickSuiteUsageMetrics` | Grants permission to get QuickSuite usage metrics | Read | not listed | not listed |
| `quicksight:RegisterCustomerManagedKey` | Grants permission to register a customer managed key | Write | not listed | not listed |
| `quicksight:RemoveCustomerManagedKey` | Grants permission to remove a customer managed key | Write | not listed | not listed |
| `quicksight:RevokeOAuthToken` | Grants permission to revoke OAuth 2.0 tokens issued to Amazon QuickSight clients | Write | not listed | not listed |
| `quicksight:ScopeDownPolicy` | Grants permission to manage scoping policies for permissions to AWS resources | Write | not listed | not listed |
| `quicksight:SearchDirectoryGroups` | Grants permission to use Amazon QuickSight, in Enterprise edition, to display your Microsoft Active Directory directory groups so that you can choose which ones to map to roles in Amazon QuickSight | List | not listed | not listed |
| `quicksight:SearchUsers` | Grants permission to search the QuickSight users belonging to this account | List | user\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:SetGroupMapping` | Grants permission to use Amazon QuickSight, in Enterprise edition, to display your Microsoft Active Directory directory groups so that you can choose which ones to map to roles in Amazon QuickSight | Write | not listed | not listed |
| `quicksight:StartDlpJob` | Grants permission to start a DLP evaluation job | Write | dlpSetting\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:StartExtensionInstallation` | Grants permission to start installation of an extension | Write | extension\* | not listed |
| `quicksight:Subscribe` | Grants permission to subscribe to Amazon QuickSight, and also to allow the user to upgrade the subscription to Enterprise edition | Write | not listed | `quicksight:DirectoryType`, `quicksight:Edition` |
| `quicksight:UnpublishFlow` | Grants permission to unpublish a flow | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:Unsubscribe` | Grants permission to unsubscribe from Amazon QuickSight, which permanently deletes all users and their resources from Amazon QuickSight | Write | not listed | not listed |
| `quicksight:UpdateAccessControlApplication` | Grants permission to update an access control application | Write | accessControlApplication\* | `aws:ResourceTag/${TagKey}` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_quicksight.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/quick/latest/userguide/monitoring-with-cloudwatch-logs.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/quick/latest/userguide/monitoring-with-cloudwatch-logs.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 326 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.
- Other parts of this prefix: [quicksight-2.md](quicksight-2.md).

## Related

- [README](README.md)

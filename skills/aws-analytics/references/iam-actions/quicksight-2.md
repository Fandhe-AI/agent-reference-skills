---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_quicksight.html
---

# Amazon QuickSight IAM actions, resources and condition keys (`quicksight`) (part 2/2)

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

### Actions (continued)

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `quicksight:UpdateAccessControlApplicationSecret` | Grants permission to update a client secret for an access control application | Write | accessControlApplication\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateChatConfiguration` | Grants permission to update chat configuration | Write | not listed | not listed |
| `quicksight:UpdateEmailCustomizationTemplate` | Grants permission to update a QuickSight email customization template | Write | emailCustomizationTemplate\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateExtension` | Grants permission to update an extension | Write | extension\* | not listed |
| `quicksight:UpdateExtensionAccess` | Grants permission to update an extension access | Write | extensionaccess\* | not listed |
| `quicksight:UpdateExtensionPermissions` | Grants permission to update the permissions of an extension | Permissions management, Write | extension\* | not listed |
| `quicksight:UpdateInboundConnector` | Grants permission to update an inbound connector | Write | inboundConnector\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateInboundConnectorApplicationAssociations` | Grants permission to associate or disassociate access control applications with an inbound connector | Write | inboundConnector\* | `aws:ResourceTag/${TagKey}` |
| `quicksight:UpdateQuickIndexCapacity` | Grants permission to update index capacity | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `accessControlApplication` | `arn:${Partition}:quicksight:${Region}:${Account}:access-control-application/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `account` | `arn:${Partition}:quicksight:${Region}:${Account}:account/${ResourceId}` | not listed |
| `actionconnector` | `arn:${Partition}:quicksight:${Region}:${Account}:action-connector/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `agent` | `arn:${Partition}:quicksight:${Region}:${Account}:agent/${ResourceId}` | not listed |
| `analysis` | `arn:${Partition}:quicksight:${Region}:${Account}:analysis/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `app` | `arn:${Partition}:quicksight:${Region}:${Account}:app/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `approvalPolicy` | `arn:${Partition}:quicksight:${Region}:${Account}:approval-policy/${ResourceId}` | not listed |
| `assetBundleExportJob` | `arn:${Partition}:quicksight:${Region}:${Account}:asset-bundle-export-job/${ResourceId}` | not listed |
| `assetBundleImportJob` | `arn:${Partition}:quicksight:${Region}:${Account}:asset-bundle-import-job/${ResourceId}` | not listed |
| `assignment` | `arn:${Partition}:quicksight::${Account}:assignment/${ResourceId}` | not listed |
| `automation` | `arn:${Partition}:quicksight:${Region}:${Account}:automation-group/${AutomationGroupId}/automation/${ResourceId}` | not listed |
| `automationGroup` | `arn:${Partition}:quicksight:${Region}:${Account}:automation-group/${ResourceId}` | not listed |
| `automationJob` | `arn:${Partition}:quicksight:${Region}:${Account}:automation-group/${AutomationGroupId}/automation/${AutomationId}/job/${ResourceId}` | not listed |
| `brand` | `arn:${Partition}:quicksight:${Region}:${Account}:brand/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `customization` | `arn:${Partition}:quicksight:${Region}:${Account}:customization/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `custompermissions` | `arn:${Partition}:quicksight:${Region}:${Account}:custompermissions/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `dashboard` | `arn:${Partition}:quicksight:${Region}:${Account}:dashboard/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `dashboardSnapshotJob` | `arn:${Partition}:quicksight:${Region}:${Account}:dashboard/${DashboardId}/snapshot-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `dataset` | `arn:${Partition}:quicksight:${Region}:${Account}:dataset/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `datasource` | `arn:${Partition}:quicksight:${Region}:${Account}:datasource/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `dlpSetting` | `arn:${Partition}:quicksight:${Region}:${Account}:dlpsetting/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `emailCustomizationTemplate` | `arn:${Partition}:quicksight:${Region}:${Account}:email-customization-template/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `extension` | `arn:${Partition}:quicksight:${Region}:${Account}:extension/${ResourceId}` | not listed |
| `extensionaccess` | `arn:${Partition}:quicksight:${Region}:${Account}:extension-access/${ResourceId}` | not listed |
| `flow` | `arn:${Partition}:quicksight:${Region}:${Account}:flow/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `folder` | `arn:${Partition}:quicksight:${Region}:${Account}:folder/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `group` | `arn:${Partition}:quicksight:${Region}:${Account}:group/${ResourceId}` | not listed |
| `inboundConnector` | `arn:${Partition}:quicksight:${Region}:${Account}:inbound-connector/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `ingestion` | `arn:${Partition}:quicksight:${Region}:${Account}:dataset/${DatasetId}/ingestion/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `knowledgeBase` | `arn:${Partition}:quicksight:${Region}:${Account}:knowledge-base/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `limitsProfile` | `arn:${Partition}:quicksight:${Region}:${Account}:limits-profile/${ResourceId}` | not listed |
| `namespace` | `arn:${Partition}:quicksight:${Region}:${Account}:namespace/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `oauthClientApplication` | `arn:${Partition}:quicksight:${Region}:${Account}:oauthClientApplication/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `refreshschedule` | `arn:${Partition}:quicksight:${Region}:${Account}:dataset/${DatasetId}/refresh-schedule/${ResourceId}` | not listed |
| `space` | `arn:${Partition}:quicksight:${Region}:${Account}:space/${ResourceId}` | not listed |
| `template` | `arn:${Partition}:quicksight:${Region}:${Account}:template/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `theme` | `arn:${Partition}:quicksight:${Region}:${Account}:theme/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `topic` | `arn:${Partition}:quicksight:${Region}:${Account}:topic/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `user` | `arn:${Partition}:quicksight:${Region}:${Account}:user/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `vpcconnection` | `arn:${Partition}:quicksight:${Region}:${Account}:vpcConnection/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by tag keys | ArrayOfString |
| `quicksight:AllowedEmbeddingDomains` | Filters access by the allowed embedding domains | ArrayOfString |
| `quicksight:DirectoryType` | Filters access by the user management options | String |
| `quicksight:Edition` | Filters access by the edition of QuickSight | String |
| `quicksight:Group` | Filters access by QuickSight group ARN | ARN |
| `quicksight:IamArn` | Filters access by IAM user or role ARN | ARN |
| `quicksight:KmsKeyArns` | Filters access by KMS key ARNs | ArrayOfARN |
| `quicksight:SessionName` | Filters access by session name | String |
| `quicksight:UserName` | Filters access by user name | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchCreateTopicReviewedAnswer` | not listed | `quicksight:BatchCreateTopicReviewedAnswer` |
| `BatchDeleteKnowledgeBase` | not listed | `quicksight:BatchDeleteKnowledgeBase`, `quicksight:DeleteKnowledgeBase` |
| `BatchDeletePolicyAssignmentByPolicy` | not listed | `quicksight:BatchDeletePolicyAssignmentByPolicy` |
| `BatchDeleteTopicReviewedAnswer` | not listed | `quicksight:BatchDeleteTopicReviewedAnswer` |
| `BatchDescribeUserLimits` | not listed | `quicksight:BatchDescribeUserLimits` |
| `BatchPutPolicyAssignmentByPolicy` | not listed | `quicksight:BatchPutPolicyAssignmentByPolicy` |
| `CancelIngestion` | not listed | `quicksight:CancelIngestion` |
| `CreateAccessControlApplication` | not listed | `quicksight:CreateAccessControlApplication`, `quicksight:TagResource`, `iam:PassRole` |
| `CreateAccessControlApplicationSecret` | not listed | `quicksight:CreateAccessControlApplicationSecret` |
| `CreateAccountCustomization` | not listed | `quicksight:CreateAccountCustomization`, `quicksight:TagResource` |
| `CreateAccountSubscription` | not listed | `quicksight:CreateAccountSubscription`, `quicksight:Subscribe`, `quicksight:TagResource` |
| `CreateActionConnector` | not listed | `quicksight:CreateActionConnector`, `quicksight:TagResource`, `iam:PassRole` |
| `CreateAgent` | not listed | `quicksight:CreateAgent`, `quicksight:TagResource` |
| `CreateAnalysis` | not listed | `quicksight:CreateAnalysis`, `quicksight:CreateFolderMembership`, `quicksight:DescribeTemplate`, `quicksight:DescribeTheme`, `quicksight:PassDataSet`, `quicksight:PassTopic`, `quicksight:TagResource` |
| `CreateApprovalPolicy` | not listed | `quicksight:CreateApprovalPolicy` |
| `CreateBrand` | not listed | `quicksight:CreateBrand`, `quicksight:TagResource` |
| `CreateCustomPermissions` | not listed | `quicksight:CreateCustomPermissions`, `quicksight:TagResource` |
| `CreateDashboard` | not listed | `quicksight:CreateDashboard`, `quicksight:CreateFolderMembership`, `quicksight:DescribeTemplate`, `quicksight:DescribeTheme`, `quicksight:PassDataSet`, `quicksight:PassTopic`, `quicksight:TagResource` |
| `CreateDataSet` | not listed | `quicksight:CreateDataSet`, `quicksight:CreateFolderMembership`, `quicksight:PassDataSet`, `quicksight:PassDataSource`, `quicksight:TagResource` |
| `CreateDataSource` | not listed | `quicksight:CreateDataSource`, `quicksight:CreateFolderMembership`, `quicksight:TagResource`, `iam:PassRole` |
| `CreateDlpSetting` | not listed | `quicksight:CreateDlpSetting`, `quicksight:TagResource` |
| `CreateFlow` | not listed | `quicksight:CreateFlow`, `quicksight:TagResource` |
| `CreateFolder` | not listed | `quicksight:CreateFolder`, `quicksight:TagResource` |
| `CreateFolderMembership` | not listed | `quicksight:CreateFolderMembership`, `quicksight:UpdateAnalysisPermissions`, `quicksight:UpdateDashboardPermissions`, `quicksight:UpdateDataSetPermissions`, `quicksight:UpdateDataSourcePermissions`, `quicksight:UpdateTopicPermissions` |
| `CreateGroup` | not listed | `quicksight:CreateGroup` |
| `CreateGroupMembership` | not listed | `quicksight:CreateGroupMembership` |
| `CreateIAMPolicyAssignment` | not listed | `quicksight:CreateIAMPolicyAssignment` |
| `CreateInboundConnector` | not listed | `quicksight:CreateInboundConnector`, `quicksight:TagResource` |
| `CreateIngestion` | not listed | `quicksight:CreateIngestion` |
| `CreateKnowledgeBase` | not listed | `quicksight:CreateKnowledgeBase`, `quicksight:PassDataSource`, `quicksight:TagResource` |
| `CreateKnowledgeBaseRefreshSchedule` | not listed | `quicksight:CreateKnowledgeBaseRefreshSchedule`, `quicksight:PassDataSource` |
| `CreateLimitsProfile` | not listed | `quicksight:CreateLimitsProfile` |
| `CreateNamespace` | not listed | `quicksight:CreateNamespace`, `quicksight:TagResource` |
| `CreateOAuthClientApplication` | not listed | `quicksight:CreateOAuthClientApplication`, `quicksight:TagResource` |
| `CreateRefreshSchedule` | not listed | `quicksight:CreateRefreshSchedule` |
| `CreateRoleMembership` | not listed | `quicksight:CreateRoleMembership`, `quicksight:SetGroupMapping` |
| `CreateSpace` | not listed | `quicksight:CreateSpace`, `quicksight:TagResource` |
| `CreateTemplate` | not listed | `quicksight:CreateTemplate`, `quicksight:DescribeAnalysis`, `quicksight:DescribeTemplate`, `quicksight:TagResource` |
| `CreateTemplateAlias` | not listed | `quicksight:CreateTemplateAlias` |
| `CreateTheme` | not listed | `quicksight:CreateTheme`, `quicksight:TagResource` |
| `CreateThemeAlias` | not listed | `quicksight:CreateThemeAlias` |
| `CreateTopic` | not listed | `quicksight:CreateFolderMembership`, `quicksight:CreateTopic`, `quicksight:PassDataSet`, `quicksight:TagResource` |
| `CreateTopicRefreshSchedule` | not listed | `quicksight:CreateTopicRefreshSchedule` |
| `CreateTopicV2` | not listed | `quicksight:CreateFolderMembership`, `quicksight:CreateTopic`, `quicksight:PassDataSet`, `quicksight:TagResource` |
| `CreateVPCConnection` | not listed | `quicksight:CreateVPCConnection`, `quicksight:TagResource`, `iam:PassRole` |
| `DeleteAccessControlApplication` | not listed | `quicksight:DeleteAccessControlApplication` |
| `DeleteAccessControlApplicationSecret` | not listed | `quicksight:DeleteAccessControlApplicationSecret` |
| `DeleteAccountCustomPermission` | not listed | `quicksight:DeleteAccountCustomPermission` |
| `DeleteAccountCustomization` | not listed | `quicksight:DeleteAccountCustomization` |
| `DeleteAccountSubscription` | not listed | `quicksight:DeleteAccountSubscription`, `quicksight:Unsubscribe` |
| `DeleteActionConnector` | not listed | `quicksight:DeleteActionConnector` |
| `DeleteAgent` | not listed | `quicksight:DeleteAgent` |
| `DeleteAnalysis` | not listed | `quicksight:DeleteAnalysis` |
| `DeleteApp` | not listed | `quicksight:DeleteApp` |
| `DeleteApprovalPolicy` | not listed | `quicksight:DeleteApprovalPolicy` |
| `DeleteBrand` | not listed | `quicksight:DeleteBrand` |
| `DeleteBrandAssignment` | not listed | `quicksight:DeleteBrandAssignment` |
| `DeleteCustomPermissions` | not listed | `quicksight:DeleteCustomPermissions` |
| `DeleteDashboard` | not listed | `quicksight:DeleteDashboard` |
| `DeleteDataSet` | not listed | `quicksight:DeleteDataSet` |
| `DeleteDataSetRefreshProperties` | not listed | `quicksight:DeleteDataSetRefreshProperties` |
| `DeleteDataSource` | not listed | `quicksight:DeleteDataSource` |
| `DeleteDefaultQBusinessApplication` | not listed | `quicksight:DeleteDefaultQBusinessApplication` |
| `DeleteDlpSetting` | not listed | `quicksight:DeleteDlpSetting` |
| `DeleteFlow` | not listed | `quicksight:DeleteFlow` |
| `DeleteFolder` | not listed | `quicksight:DeleteFolder` |
| `DeleteFolderMembership` | not listed | `quicksight:DeleteFolderMembership`, `quicksight:UpdateAnalysisPermissions`, `quicksight:UpdateDashboardPermissions`, `quicksight:UpdateDataSetPermissions`, `quicksight:UpdateDataSourcePermissions`, `quicksight:UpdateTopicPermissions` |
| `DeleteGroup` | not listed | `quicksight:DeleteGroup` |
| `DeleteGroupMembership` | not listed | `quicksight:DeleteGroupMembership` |
| `DeleteIAMPolicyAssignment` | not listed | `quicksight:DeleteIAMPolicyAssignment` |
| `DeleteIdentityPropagationConfig` | not listed | `quicksight:DeleteIdentityPropagationConfig` |
| `DeleteInboundConnector` | not listed | `quicksight:DeleteInboundConnector` |
| `DeleteKnowledgeBase` | not listed | `quicksight:DeleteKnowledgeBase` |
| `DeleteKnowledgeBaseRefreshSchedule` | not listed | `quicksight:DeleteKnowledgeBaseRefreshSchedule` |
| `DeleteLimitsProfile` | not listed | `quicksight:DeleteLimitsProfile` |
| `DeleteNamespace` | not listed | `quicksight:DeleteNamespace` |
| `DeleteOAuthClientApplication` | not listed | `quicksight:DeleteOAuthClientApplication` |
| `DeletePolicyAssignment` | not listed | `quicksight:DeletePolicyAssignment` |
| `DeleteRefreshSchedule` | not listed | `quicksight:DeleteRefreshSchedule` |
| `DeleteRoleCustomPermission` | not listed | `quicksight:DeleteRoleCustomPermission` |
| `DeleteRoleMembership` | not listed | `quicksight:DeleteRoleMembership`, `quicksight:SetGroupMapping` |
| `DeleteSpace` | not listed | `quicksight:DeleteSpace` |
| `DeleteTemplate` | not listed | `quicksight:DeleteTemplate` |
| `DeleteTemplateAlias` | not listed | `quicksight:DeleteTemplateAlias` |
| `DeleteTheme` | not listed | `quicksight:DeleteTheme` |
| `DeleteThemeAlias` | not listed | `quicksight:DeleteThemeAlias` |
| `DeleteTopic` | not listed | `quicksight:DeleteTopic` |
| `DeleteTopicRefreshSchedule` | not listed | `quicksight:DeleteTopicRefreshSchedule` |
| `DeleteTopicV2` | not listed | `quicksight:DeleteTopic` |
| `DeleteUser` | not listed | `quicksight:DeleteUser` |
| `DeleteUserByPrincipalId` | not listed | `quicksight:DeleteUserByPrincipalId` |
| `DeleteUserCustomPermission` | not listed | `quicksight:DeleteUserCustomPermission`, `quicksight:UpdateUser` |
| `DeleteVPCConnection` | not listed | `quicksight:DeleteVPCConnection`, `iam:PassRole` |
| `DescribeAccessControlApplication` | not listed | `quicksight:DescribeAccessControlApplication` |
| `DescribeAccountCustomPermission` | not listed | `quicksight:DescribeAccountCustomPermission` |
| `DescribeAccountCustomization` | not listed | `quicksight:DescribeAccountCustomization` |
| `DescribeAccountSettings` | not listed | `quicksight:DescribeAccountSettings` |
| `DescribeAccountSubscription` | not listed | `quicksight:DescribeAccountSubscription` |
| `DescribeActionConnector` | not listed | `quicksight:DescribeActionConnector` |
| `DescribeActionConnectorPermissions` | not listed | `quicksight:DescribeActionConnectorPermissions` |
| `DescribeAgent` | not listed | `quicksight:DescribeAgent` |
| `DescribeAgentPermissions` | not listed | `quicksight:DescribeAgentPermissions` |
| `DescribeAnalysis` | not listed | `quicksight:DescribeAnalysis` |
| `DescribeAnalysisDefinition` | not listed | `quicksight:DescribeAnalysis` |
| `DescribeAnalysisPermissions` | not listed | `quicksight:DescribeAnalysisPermissions` |
| `DescribeApp` | not listed | `quicksight:DescribeApp` |
| `DescribeAppPermissions` | not listed | `quicksight:DescribeAppPermissions` |
| `DescribeApprovalPolicy` | not listed | `quicksight:DescribeApprovalPolicy` |
| `DescribeAssetBundleExportJob` | not listed | `quicksight:DescribeAssetBundleExportJob` |
| `DescribeAssetBundleImportJob` | not listed | `quicksight:DescribeAssetBundleImportJob` |
| `DescribeAutomationJob` | not listed | `quicksight:DescribeAutomationJob` |
| `DescribeBrand` | not listed | `quicksight:DescribeBrand` |
| `DescribeBrandAssignment` | not listed | `quicksight:DescribeBrandAssignment` |
| `DescribeBrandPublishedVersion` | not listed | `quicksight:DescribeBrandPublishedVersion` |
| `DescribeCustomPermissions` | not listed | `quicksight:DescribeCustomPermissions` |
| `DescribeDashboard` | not listed | `quicksight:DescribeDashboard` |
| `DescribeDashboardDefinition` | not listed | `quicksight:DescribeDashboard` |
| `DescribeDashboardPermissions` | not listed | `quicksight:DescribeDashboardPermissions` |
| `DescribeDashboardSnapshotJob` | not listed | `quicksight:DescribeDashboardSnapshotJob` |
| `DescribeDashboardSnapshotJobResult` | not listed | `quicksight:DescribeDashboardSnapshotJobResult` |
| `DescribeDashboardsQAConfiguration` | not listed | `quicksight:DescribeDashboardsQAConfiguration` |
| `DescribeDataSet` | not listed | `quicksight:DescribeDataSet` |
| `DescribeDataSetPermissions` | not listed | `quicksight:DescribeDataSetPermissions` |
| `DescribeDataSetRefreshProperties` | not listed | `quicksight:DescribeDataSetRefreshProperties` |
| `DescribeDataSource` | not listed | `quicksight:DescribeDataSource` |
| `DescribeDataSourcePermissions` | not listed | `quicksight:DescribeDataSourcePermissions` |
| `DescribeDefaultQBusinessApplication` | not listed | `quicksight:DescribeDefaultQBusinessApplication` |
| `DescribeDlpSetting` | not listed | `quicksight:DescribeDlpSetting` |
| `DescribeFlow` | not listed | `quicksight:DescribeFlow` |
| `DescribeFolder` | not listed | `quicksight:DescribeFolder` |
| `DescribeFolderPermissions` | not listed | `quicksight:DescribeFolderPermissions` |
| `DescribeFolderResolvedPermissions` | not listed | `quicksight:DescribeFolderResolvedPermissions` |
| `DescribeGroup` | not listed | `quicksight:DescribeGroup` |
| `DescribeGroupMembership` | not listed | `quicksight:DescribeGroupMembership` |
| `DescribeIAMPolicyAssignment` | not listed | `quicksight:DescribeIAMPolicyAssignment` |
| `DescribeInboundConnector` | not listed | `quicksight:DescribeInboundConnector` |
| `DescribeIngestion` | not listed | `quicksight:DescribeIngestion` |
| `DescribeIpRestriction` | not listed | `quicksight:DescribeIpRestriction` |
| `DescribeKeyRegistration` | not listed | `quicksight:DescribeKeyRegistration`, `quicksight:ListCustomerManagedKeys` |
| `DescribeKnowledgeBase` | not listed | `quicksight:DescribeKnowledgeBase` |
| `DescribeKnowledgeBasePermissions` | not listed | `quicksight:DescribeKnowledgeBasePermissions` |
| `DescribeKnowledgeBaseRefreshSchedule` | not listed | `quicksight:DescribeKnowledgeBaseRefreshSchedule` |
| `DescribeLimitsProfile` | not listed | `quicksight:DescribeLimitsProfile` |
| `DescribeNamespace` | not listed | `quicksight:DescribeNamespace` |
| `DescribeOAuthClientApplication` | not listed | `quicksight:DescribeOAuthClientApplication` |
| `DescribeQPersonalizationConfiguration` | not listed | `quicksight:DescribeQPersonalizationConfiguration` |
| `DescribeQuickSightQSearchConfiguration` | not listed | `quicksight:DescribeQuickSightQSearchConfiguration` |
| `DescribeRefreshSchedule` | not listed | `quicksight:DescribeRefreshSchedule` |
| `DescribeRoleCustomPermission` | not listed | `quicksight:DescribeRoleCustomPermission` |
| `DescribeSelfUpgradeConfiguration` | not listed | `quicksight:DescribeSelfUpgradeConfiguration` |
| `DescribeSpace` | not listed | `quicksight:DescribeSpace` |
| `DescribeSpacePermissions` | not listed | `quicksight:DescribeSpacePermissions` |
| `DescribeTemplate` | not listed | `quicksight:DescribeTemplate` |
| `DescribeTemplateAlias` | not listed | `quicksight:DescribeTemplateAlias` |
| `DescribeTemplateDefinition` | not listed | `quicksight:DescribeTemplate` |
| `DescribeTemplatePermissions` | not listed | `quicksight:DescribeTemplatePermissions` |
| `DescribeTheme` | not listed | `quicksight:DescribeTheme` |
| `DescribeThemeAlias` | not listed | `quicksight:DescribeThemeAlias` |
| `DescribeThemePermissions` | not listed | `quicksight:DescribeThemePermissions` |
| `DescribeTopic` | not listed | `quicksight:DescribeTopic` |
| `DescribeTopicPermissions` | not listed | `quicksight:DescribeTopicPermissions` |
| `DescribeTopicPermissionsV2` | not listed | `quicksight:DescribeTopicPermissions` |
| `DescribeTopicRefresh` | not listed | `quicksight:DescribeTopicRefresh` |
| `DescribeTopicRefreshSchedule` | not listed | `quicksight:DescribeTopicRefreshSchedule` |
| `DescribeTopicV2` | not listed | `quicksight:DescribeTopic` |
| `DescribeUser` | not listed | `quicksight:DescribeUser` |
| `DescribeVPCConnection` | not listed | `quicksight:DescribeVPCConnection` |
| `GenerateEmbedUrlForAnonymousUser` | not listed | `quicksight:GenerateEmbedUrlForAnonymousUser` |
| `GenerateEmbedUrlForRegisteredUser` | not listed | `quicksight:GenerateEmbedUrlForRegisteredUser` |
| `GenerateEmbedUrlForRegisteredUserWithIdentity` | not listed | `quicksight:GenerateEmbedUrlForRegisteredUserWithIdentity` |
| `GetDashboardEmbedUrl` | not listed | `quicksight:GetAnonymousUserEmbedUrl`, `quicksight:GetAuthCode`, `quicksight:GetDashboardEmbedUrl` |
| `GetFlowMetadata` | not listed | `quicksight:GetFlowMetadata` |
| `GetFlowPermissions` | not listed | `quicksight:GetFlowPermissions` |
| `GetIdentityContext` | not listed | `quicksight:GetIdentityContext` |
| `GetPolicyAssignment` | not listed | `quicksight:GetPolicyAssignment` |
| `GetSessionEmbedUrl` | not listed | `quicksight:GetAuthCode`, `quicksight:GetSessionEmbedUrl` |
| `ListAccessControlApplications` | not listed | `quicksight:ListAccessControlApplications` |
| `ListActionConnectors` | not listed | `quicksight:ListActionConnectors` |
| `ListAgents` | not listed | `quicksight:ListAgents` |
| `ListAnalyses` | not listed | `quicksight:ListAnalyses` |
| `ListApprovalPolicies` | not listed | `quicksight:ListApprovalPolicies` |
| `ListApps` | not listed | `quicksight:ListApps` |
| `ListAssetBundleExportJobs` | not listed | `quicksight:ListAssetBundleExportJobs` |
| `ListAssetBundleImportJobs` | not listed | `quicksight:ListAssetBundleImportJobs` |
| `ListBrands` | not listed | `quicksight:ListBrands` |
| `ListCustomPermissions` | not listed | `quicksight:ListCustomPermissions` |
| `ListDashboardVersions` | not listed | `quicksight:ListDashboardVersions` |
| `ListDashboards` | not listed | `quicksight:ListDashboards` |
| `ListDataSets` | not listed | `quicksight:ListDataSets` |
| `ListDataSources` | not listed | `quicksight:ListDataSources` |
| `ListDlpSettings` | not listed | `quicksight:ListDlpSettings` |
| `ListFlows` | not listed | `quicksight:ListFlows` |
| `ListFolderMembers` | not listed | `quicksight:ListFolderMembers` |
| `ListFolders` | not listed | `quicksight:ListFolders` |
| `ListFoldersForResource` | not listed | `quicksight:ListFoldersForResource` |
| `ListGroupMemberships` | not listed | `quicksight:ListGroupMemberships` |
| `ListGroups` | not listed | `quicksight:ListGroups` |
| `ListIAMPolicyAssignments` | not listed | `quicksight:ListIAMPolicyAssignments` |
| `ListIAMPolicyAssignmentsForUser` | not listed | `quicksight:ListIAMPolicyAssignmentsForUser` |
| `ListIdentityPropagationConfigs` | not listed | `quicksight:ListIdentityPropagationConfigs` |
| `ListInboundConnectorApplicationAssociations` | not listed | `quicksight:ListInboundConnectorApplicationAssociations` |
| `ListInboundConnectors` | not listed | `quicksight:ListInboundConnectors` |
| `ListIngestions` | not listed | `quicksight:ListIngestions` |
| `ListKnowledgeBaseRefreshSchedules` | not listed | `quicksight:ListKnowledgeBaseRefreshSchedules` |
| `ListKnowledgeBases` | not listed | `quicksight:ListKnowledgeBases` |
| `ListLimitsProfiles` | not listed | `quicksight:ListLimitsProfiles` |
| `ListNamespaces` | not listed | `quicksight:ListNamespaces` |
| `ListOAuthClientApplications` | not listed | `quicksight:ListOAuthClientApplications` |
| `ListPrincipalsForPolicy` | not listed | `quicksight:ListPrincipalsForPolicy` |
| `ListRefreshSchedules` | not listed | `quicksight:ListRefreshSchedules` |
| `ListRoleMemberships` | not listed | `quicksight:GetGroupMapping`, `quicksight:ListRoleMemberships` |
| `ListSelfUpgrades` | not listed | `quicksight:ListSelfUpgrades` |
| `ListSpaceResources` | not listed | `quicksight:ListSpaceResources` |
| `ListSpaces` | not listed | `quicksight:ListSpaces` |
| `ListTagsForResource` | not listed | `quicksight:ListTagsForResource` |
| `ListTemplateAliases` | not listed | `quicksight:ListTemplateAliases` |
| `ListTemplateVersions` | not listed | `quicksight:ListTemplateVersions` |
| `ListTemplates` | not listed | `quicksight:ListTemplates` |
| `ListThemeAliases` | not listed | `quicksight:ListThemeAliases` |
| `ListThemeVersions` | not listed | `quicksight:ListThemeVersions` |
| `ListThemes` | not listed | `quicksight:ListThemes` |
| `ListTopicRefreshSchedules` | not listed | `quicksight:ListTopicRefreshSchedules` |
| `ListTopicReviewedAnswers` | not listed | `quicksight:ListTopicReviewedAnswers` |
| `ListTopics` | not listed | `quicksight:ListTopics` |
| `ListTopicsV2` | not listed | `quicksight:ListTopics` |
| `ListUserGroups` | not listed | `quicksight:ListUserGroups` |
| `ListUsers` | not listed | `quicksight:ListUsers` |
| `ListUsersIndexCapacity` | not listed | `quicksight:ListUsersIndexCapacity` |
| `ListVPCConnections` | not listed | `quicksight:ListVPCConnections` |
| `PredictQAResults` | not listed | `quicksight:PredictQAResults` |
| `PutDataSetRefreshProperties` | not listed | `quicksight:PutDataSetRefreshProperties` |
| `PutPolicyAssignment` | not listed | `quicksight:PutPolicyAssignment` |
| `RegisterUser` | not listed | `quicksight:RegisterUser`, `quicksight:TagResource` |
| `RestoreAnalysis` | not listed | `quicksight:CreateFolderMembership`, `quicksight:ListFoldersForResource`, `quicksight:RestoreAnalysis` |
| `SearchActionConnectors` | not listed | `quicksight:SearchActionConnectors` |
| `SearchAgents` | not listed | `quicksight:SearchAgents` |
| `SearchAnalyses` | not listed | `quicksight:SearchAnalyses` |
| `SearchApps` | not listed | `quicksight:SearchApps` |
| `SearchDashboards` | not listed | `quicksight:SearchDashboards` |
| `SearchDataSets` | not listed | `quicksight:SearchDataSets` |
| `SearchDataSources` | not listed | `quicksight:SearchDataSources` |
| `SearchFlows` | not listed | `quicksight:SearchFlows` |
| `SearchFolders` | not listed | `quicksight:SearchFolders` |
| `SearchGroups` | not listed | `quicksight:SearchGroups` |
| `SearchKnowledgeBases` | not listed | `quicksight:SearchKnowledgeBases` |
| `SearchSpaces` | not listed | `quicksight:SearchSpaces` |
| `SearchTopics` | not listed | `quicksight:SearchTopics` |
| `SearchTopicsV2` | not listed | `quicksight:SearchTopics` |
| `StartAssetBundleExportJob` | not listed | `quicksight:StartAssetBundleExportJob` |
| `StartAssetBundleImportJob` | not listed | `quicksight:StartAssetBundleImportJob` |
| `StartAutomationJob` | not listed | `quicksight:StartAutomationJob` |
| `StartDashboardSnapshotJob` | not listed | `quicksight:StartDashboardSnapshotJob` |
| `StartDashboardSnapshotJobSchedule` | not listed | `quicksight:StartDashboardSnapshotJobSchedule` |
| `TagResource` | not listed | `quicksight:TagResource` |
| `UntagResource` | not listed | `quicksight:UntagResource` |
| `UpdateAccessControlApplication` | not listed | `quicksight:UpdateAccessControlApplication` |
| `UpdateAccessControlApplicationSecret` | not listed | `quicksight:UpdateAccessControlApplicationSecret` |
| `UpdateAccountCustomPermission` | not listed | `quicksight:UpdateAccountCustomPermission` |
| `UpdateAccountCustomization` | not listed | `quicksight:UpdateAccountCustomization` |
| `UpdateAccountSettings` | not listed | `quicksight:UpdateAccountSettings` |
| `UpdateActionConnector` | not listed | `quicksight:UpdateActionConnector`, `iam:PassRole` |
| `UpdateActionConnectorPermissions` | not listed | `quicksight:UpdateActionConnectorPermissions` |
| `UpdateAgent` | not listed | `quicksight:UpdateAgent` |
| `UpdateAgentPermissions` | not listed | `quicksight:UpdateAgentPermissions` |
| `UpdateAnalysis` | not listed | `quicksight:DescribeTemplate`, `quicksight:DescribeTheme`, `quicksight:PassDataSet`, `quicksight:PassTopic`, `quicksight:UpdateAnalysis` |
| `UpdateAnalysisPermissions` | not listed | `quicksight:UpdateAnalysisPermissions` |
| `UpdateAppPermissions` | not listed | `quicksight:UpdateAppPermissions` |
| `UpdateApplicationWithTokenExchangeGrant` | not listed | `quicksight:UpdateApplicationWithTokenExchangeGrant` |
| `UpdateApprovalPolicy` | not listed | `quicksight:UpdateApprovalPolicy` |
| `UpdateBrand` | not listed | `quicksight:UpdateBrand` |
| `UpdateBrandAssignment` | not listed | `quicksight:UpdateBrandAssignment` |
| `UpdateBrandPublishedVersion` | not listed | `quicksight:UpdateBrandPublishedVersion` |
| `UpdateCustomPermissions` | not listed | `quicksight:UpdateCustomPermissions` |
| `UpdateDashboard` | not listed | `quicksight:DescribeTemplate`, `quicksight:DescribeTheme`, `quicksight:PassDataSet`, `quicksight:PassTopic`, `quicksight:UpdateDashboard` |
| `UpdateDashboardLinks` | not listed | `quicksight:UpdateDashboardLinks` |
| `UpdateDashboardPermissions` | not listed | `quicksight:UpdateDashboardPermissions` |
| `UpdateDashboardPublishedVersion` | not listed | `quicksight:UpdateDashboardPublishedVersion` |
| `UpdateDashboardsQAConfiguration` | not listed | `quicksight:UpdateDashboardsQAConfiguration` |
| `UpdateDataSet` | not listed | `quicksight:PassDataSet`, `quicksight:PassDataSource`, `quicksight:UpdateDataSet` |
| `UpdateDataSetPermissions` | not listed | `quicksight:UpdateDataSetPermissions` |
| `UpdateDataSource` | not listed | `quicksight:UpdateDataSource`, `iam:PassRole` |
| `UpdateDataSourcePermissions` | not listed | `quicksight:UpdateDataSourcePermissions` |
| `UpdateDefaultQBusinessApplication` | not listed | `quicksight:UpdateDefaultQBusinessApplication` |
| `UpdateDlpSetting` | not listed | `quicksight:UpdateDlpSetting` |
| `UpdateFlow` | not listed | `quicksight:UpdateFlow` |
| `UpdateFlowPermissions` | not listed | `quicksight:UpdateFlowPermissions` |
| `UpdateFolder` | not listed | `quicksight:UpdateFolder` |
| `UpdateFolderPermissions` | not listed | `quicksight:UpdateFolderPermissions` |
| `UpdateGroup` | not listed | `quicksight:UpdateGroup` |
| `UpdateIAMPolicyAssignment` | not listed | `quicksight:UpdateIAMPolicyAssignment` |
| `UpdateIdentityPropagationConfig` | not listed | `quicksight:UpdateIdentityPropagationConfig` |
| `UpdateInboundConnector` | not listed | `quicksight:UpdateInboundConnector` |
| `UpdateInboundConnectorApplicationAssociations` | not listed | `quicksight:UpdateInboundConnectorApplicationAssociations` |
| `UpdateIpRestriction` | not listed | `quicksight:UpdateIpRestriction` |
| `UpdateKeyRegistration` | not listed | `quicksight:RegisterCustomerManagedKey`, `quicksight:RemoveCustomerManagedKey`, `quicksight:UpdateKeyRegistration` |
| `UpdateKnowledgeBase` | not listed | `quicksight:UpdateKnowledgeBase` |
| `UpdateKnowledgeBasePermissions` | not listed | `quicksight:UpdateKnowledgeBasePermissions` |
| `UpdateKnowledgeBaseRefreshSchedule` | not listed | `quicksight:PassDataSource`, `quicksight:UpdateKnowledgeBaseRefreshSchedule` |
| `UpdateLimitsProfile` | not listed | `quicksight:UpdateLimitsProfile` |
| `UpdateOAuthClientApplication` | not listed | `quicksight:UpdateOAuthClientApplication` |
| `UpdatePublicSharingSettings` | not listed | `quicksight:UpdatePublicSharingSettings` |
| `UpdateQPersonalizationConfiguration` | not listed | `quicksight:UpdateQPersonalizationConfiguration` |
| `UpdateQuickSightQSearchConfiguration` | not listed | `quicksight:UpdateQuickSightQSearchConfiguration` |
| `UpdateRefreshSchedule` | not listed | `quicksight:UpdateRefreshSchedule` |
| `UpdateResourcePermissions` | not listed | `quicksight:UpdateResourcePermissions`, `iam:PassRole` |
| `UpdateRoleCustomPermission` | not listed | `quicksight:UpdateRoleCustomPermission` |
| `UpdateSPICECapacityConfiguration` | not listed | `quicksight:UpdateSPICECapacityConfiguration` |
| `UpdateSelfUpgrade` | not listed | `quicksight:UpdateSelfUpgrade` |
| `UpdateSelfUpgradeConfiguration` | not listed | `quicksight:UpdateSelfUpgradeConfiguration` |
| `UpdateSpace` | not listed | `quicksight:UpdateSpace` |
| `UpdateSpacePermissions` | not listed | `quicksight:UpdateSpacePermissions` |
| `UpdateSpaceResources` | not listed | `quicksight:UpdateSpaceResources` |
| `UpdateTemplate` | not listed | `quicksight:DescribeAnalysis`, `quicksight:DescribeTemplate`, `quicksight:UpdateTemplate` |
| `UpdateTemplateAlias` | not listed | `quicksight:UpdateTemplateAlias` |
| `UpdateTemplatePermissions` | not listed | `quicksight:UpdateTemplatePermissions` |
| `UpdateTheme` | not listed | `quicksight:UpdateTheme` |
| `UpdateThemeAlias` | not listed | `quicksight:UpdateThemeAlias` |
| `UpdateThemePermissions` | not listed | `quicksight:UpdateThemePermissions` |
| `UpdateTopic` | not listed | `quicksight:PassDataSet`, `quicksight:UpdateTopic` |
| `UpdateTopicPermissions` | not listed | `quicksight:UpdateTopicPermissions` |
| `UpdateTopicPermissionsV2` | not listed | `quicksight:UpdateTopicPermissions` |
| `UpdateTopicRefreshSchedule` | not listed | `quicksight:UpdateTopicRefreshSchedule` |
| `UpdateTopicV2` | not listed | `quicksight:PassDataSet`, `quicksight:UpdateTopic` |
| `UpdateUser` | not listed | `quicksight:UpdateUser` |
| `UpdateUserCustomPermission` | not listed | `quicksight:UpdateUser`, `quicksight:UpdateUserCustomPermission` |
| `UpdateVPCConnection` | not listed | `quicksight:UpdateVPCConnection`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_quicksight.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/quick/latest/userguide/monitoring-with-cloudwatch-logs.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/quick/latest/userguide/monitoring-with-cloudwatch-logs.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 326 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.
- Other parts of this prefix: [quicksight-1.md](quicksight-1.md).

## Related

- [README](README.md)

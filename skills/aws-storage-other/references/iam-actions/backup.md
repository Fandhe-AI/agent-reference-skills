---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup.html
---

# AWS Backup IAM actions, resources and condition keys (`backup`)

## Signature / Usage

Use `backup:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `backup` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/aws-backup/latest/devguide/create-cross-account-backup.html (lines 37-52 of its Markdown twin https://docs.aws.amazon.com/aws-backup/latest/devguide/create-cross-account-backup.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
  {
    "Statement": [
      {
        "Sid": "BackupVaultCopyPermissions",
        "Effect": "Allow",
        "Action": "backup:CopyFromBackupVault",
        "Resource": "*"
      },
      {
        "Sid": "BackupVaultPermissions",
        "Effect": "Allow",
        "Action": "backup:CopyIntoBackupVault",
        "Resource": "arn:aws:backup:*:*:backup-vault:*"
      }
    ]
  }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `backup:AssociateBackupVaultMpaApprovalTeam` | Grants permission to associate an MPA approval team with a backup vault | Write | backupVault\* | `aws:ResourceTag/${TagKey}`, `backup:MpaApprovalTeamArn` |
| `backup:CancelLegalHold` | Grants permission to cancel a legal hold | Write | legalHold\* | `aws:ResourceTag/${TagKey}` |
| `backup:CreateBackupAccessPoint` | Grants permission to create a new backup access point | Write | recoveryPoint\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup:CreateBackupPlan` | Grants permission to create a new backup plan | Write | backupPlan\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup:CreateBackupSelection` | Grants permission to create a new resource assignment in a backup plan | Write | backupPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:CreateBackupVault` | Grants permission to create a new backup vault | Write | backupVault\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup:CreateFramework` | Grants permission to create a new framework | Write | framework\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup:CreateLegalHold` | Grants permission to create a new legal hold | Write | legalHold\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup:CreateLocalBackupVault` | Grants permission to create a new local backup vault for a backup appliance | Write | backupVault\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup:CreateLogicallyAirGappedBackupVault` | Grants permission to create a new logically air-gapped backup vault, a logical container where backups are stored | Write | backupVault\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `backup:MaxRetentionDays`, `backup:MinRetentionDays` |
| `backup:CreateReportPlan` | Grants permission to create a new report plan | Write | reportPlan\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `backup:FrameworkArns` |
| `backup:CreateRestoreAccessBackupVault` | Grants permission to create a restore access backup vault | Write | backupVault\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup:CreateRestoreTestingPlan` | Grants permission to create a new restore testing plan | Write | restoreTestingPlan\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup:CreateRestoreTestingSelection` | Grants permission to create a new resource assignment in a restore testing plan | Write | restoreTestingPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:CreateTieringConfiguration` | Grants permission to create a new tiering configuration | Write | tieringConfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup:DeleteBackupAccessPoint` | Grants permission to delete the backup access point | Write | backupAccessPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:DeleteBackupPlan` | Grants permission to delete a backup plan | Write | backupPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:DeleteBackupSelection` | Grants permission to delete a resource assignment from a backup plan | Write | backupPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:DeleteBackupVault` | Grants permission to delete a backup vault | Write | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:DeleteBackupVaultAccessPolicy` | Grants permission to delete backup vault access policy | Permissions management, Write | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:DeleteBackupVaultLockConfiguration` | Grants permission to remove the lock configuration from a backup vault | Write | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:DeleteBackupVaultNotifications` | Grants permission to remove the notifications from a backup vault | Write | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:DeleteFramework` | Grants permission to delete a framework | Write | framework\* | `aws:ResourceTag/${TagKey}` |
| `backup:DeleteRecoveryPoint` | Grants permission to delete a recovery point from a backup vault | Write | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:DeleteReportPlan` | Grants permission to delete a report plan | Write | reportPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:DeleteRestoreTestingPlan` | Grants permission to delete a restore testing plan | Write | restoreTestingPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:DeleteRestoreTestingSelection` | Grants permission to delete a resource assignment from a restore testing plan | Write | restoreTestingPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:DeleteTieringConfiguration` | Grants permission to delete a tiering configuration | Write | tieringConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `backup:DescribeBackupAccessPoint` | Grants permission to return information about the specified backup access point | Read | backupAccessPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:DescribeBackupJob` | Grants permission to describe a backup job | Read | not listed | not listed |
| `backup:DescribeBackupVault` | Grants permission to describe a new backup vault with the specified name | Read | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:DescribeCopyJob` | Grants permission to describe a copy job | Read | not listed | not listed |
| `backup:DescribeFramework` | Grants permission to describe a framework with the specified name | Read | framework\* | `aws:ResourceTag/${TagKey}` |
| `backup:DescribeGlobalSettings` | Grants permission to describe global settings | Read | not listed | not listed |
| `backup:DescribeProtectedResource` | Grants permission to describe a protected resource | Read | not listed | not listed |
| `backup:DescribeRecoveryPoint` | Grants permission to describe a recovery point | Read | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:DescribeRegionSettings` | Grants permission to describe region settings | Read | not listed | not listed |
| `backup:DescribeReportJob` | Grants permission to describe a report job | Read | not listed | not listed |
| `backup:DescribeReportPlan` | Grants permission to describe a report plan with the specified name | Read | reportPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:DescribeRestoreJob` | Grants permission to describe a restore job | Read | not listed | not listed |
| `backup:DescribeScanJob` | Grants permission to describe a scan job | Read | not listed | not listed |
| `backup:DisassociateBackupVaultMpaApprovalTeam` | Grants permission to disassociate an MPA approval team from a backup vault | Write | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:DisassociateRecoveryPoint` | Grants permission to disassociate a recovery point from a backup vault | Write | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:DisassociateRecoveryPointFromParent` | Grants permission to disassociate a recovery point from its parent | Write | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:ExportBackupPlanTemplate` | Grants permission to export a backup plan as a JSON | Read | not listed | not listed |
| `backup:GetBackupPlan` | Grants permission to get a backup plan | Read | backupPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:GetBackupPlanFromJSON` | Grants permission to transform a JSON to a backup plan | Read | not listed | not listed |
| `backup:GetBackupPlanFromTemplate` | Grants permission to transform a template to a backup plan | Read | not listed | not listed |
| `backup:GetBackupSelection` | Grants permission to get a backup plan resource assignment | Read | backupPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:GetBackupVaultAccessPolicy` | Grants permission to get backup vault access policy | Read | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:GetBackupVaultNotifications` | Grants permission to get backup vault notifications | Read | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:GetLegalHold` | Grants permission to get a legal hold | Read | legalHold\* | `aws:ResourceTag/${TagKey}` |
| `backup:GetPITRMalwareScanResults` | Grants permission to get point-in-time recovery (PITR) malware scan results | Read | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:GetRecoveryPointIndexDetails` | Grants permission to get indexing details for a recovery point | Read | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:GetRecoveryPointRestoreMetadata` | Grants permission to get recovery point restore metadata | Read | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:GetRestoreJobMetadata` | Grants permission to get the restore metadata associated with a restore job | Read | not listed | not listed |
| `backup:GetRestoreTestingInferredMetadata` | Grants permission to get inferred metadata generated by restore testing | Read | not listed | not listed |
| `backup:GetRestoreTestingPlan` | Grants permission to get a restore testing plan | Read | restoreTestingPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:GetRestoreTestingSelection` | Grants permission to get a restore testing plan resource assignment | Read | restoreTestingPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:GetSupportedResourceTypes` | Grants permission to get supported resource types | Read | not listed | not listed |
| `backup:GetTieringConfiguration` | Grants permission to describe a tiering configuration | Read | tieringConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `backup:ListBackupAccessPoints` | Grants permission to list backup access points in the caller's account | List | not listed | not listed |
| `backup:ListBackupAccessPointsByRecoveryPoint` | Grants permission to list backup access points associated with a recovery point | List | not listed | not listed |
| `backup:ListBackupAccessPointsByResource` | Grants permission to list backup access points associated with a resource | List | not listed | not listed |
| `backup:ListBackupJobSummaries` | Grants permission to list backup job summaries | List | not listed | not listed |
| `backup:ListBackupJobs` | Grants permission to list backup jobs | List | not listed | not listed |
| `backup:ListBackupPlanTemplates` | Grants permission to list backup plan templates provided by AWS Backup | List | not listed | not listed |
| `backup:ListBackupPlanVersions` | Grants permission to list backup plan versions | List | backupPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:ListBackupPlans` | Grants permission to list backup plans | List | not listed | not listed |
| `backup:ListBackupSelections` | Grants permission to list resource assignments for a specific backup plan | List | backupPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:ListBackupVaults` | Grants permission to list backup vaults | List | not listed | not listed |
| `backup:ListCopyJobSummaries` | Grants permission to list copy job summaries | List | not listed | not listed |
| `backup:ListCopyJobs` | Grants permission to list copy jobs | List | not listed | not listed |
| `backup:ListFrameworks` | Grants permission to list frameworks | List | not listed | not listed |
| `backup:ListIndexedRecoveryPoints` | Grants permission to get list indexed recovery points | List | not listed | not listed |
| `backup:ListLegalHolds` | Grants permission to list legal holds | List | not listed | not listed |
| `backup:ListProtectedResources` | Grants permission to list protected resources by AWS Backup | List | not listed | not listed |
| `backup:ListProtectedResourcesByBackupVault` | Grants permission to list protected resources inside a backup vault | List | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:ListRecoveryPointsByBackupVault` | Grants permission to list recovery points inside a backup vault | List | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:ListRecoveryPointsByLegalHold` | Grants permission to list recovery points by legal hold | List | legalHold\* | `aws:ResourceTag/${TagKey}` |
| `backup:ListRecoveryPointsByResource` | Grants permission to list recovery points for a resource | List | not listed | not listed |
| `backup:ListReportJobs` | Grants permission to list report jobs | List | not listed | not listed |
| `backup:ListReportPlans` | Grants permission to list report plans | List | not listed | not listed |
| `backup:ListRestoreAccessBackupVaults` | Grants permission to list a restore access backup vaults associated with a backup vault | List | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:ListRestoreJobSummaries` | Grants permission to list restore job summaries | List | not listed | not listed |
| `backup:ListRestoreJobs` | Grants permission to list restore jobs | List | not listed | not listed |
| `backup:ListRestoreJobsByProtectedResource` | Grants permission to list restore jobs for a protected resource | List | not listed | not listed |
| `backup:ListRestoreTestingPlans` | Grants permission to list restore testing plans | List | not listed | not listed |
| `backup:ListRestoreTestingSelections` | Grants permission to list resource assignments for a specific restore testing plan | List | restoreTestingPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:ListScanJobSummaries` | Grants permission to list scan job summaries | List | not listed | not listed |
| `backup:ListScanJobs` | Grants permission to list scan jobs | List | not listed | not listed |
| `backup:ListTags` | Grants permission to list tags for a resource | Read | backupAccessPoint, backupPlan, backupVault, framework, legalHold, recoveryPoint, reportPlan, restoreTestingPlan, tieringConfiguration | `aws:ResourceTag/${TagKey}` |
| `backup:ListTieringConfigurations` | Grants permission to list tiering configurations | List | not listed | not listed |
| `backup:PutBackupVaultAccessPolicy` | Grants permission to add an access policy to the backup vault | Permissions management, Write | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:PutBackupVaultLockConfiguration` | Grants permission to add a lock configuration to the backup vault | Write | backupVault\* | `aws:ResourceTag/${TagKey}`, `backup:ChangeableForDays`, `backup:MaxRetentionDays`, `backup:MinRetentionDays` |
| `backup:PutBackupVaultNotifications` | Grants permission to add an SNS topic to the backup vault | Write | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:PutRestoreValidationResult` | Grants permission to put a restore validation result | Write | not listed | not listed |
| `backup:RevokeRestoreAccessBackupVault` | Grants permission to revoke a restore access backup vault | Write | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:StartBackupJob` | Grants permission to start a new backup job | Write | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:StartCopyJob` | Grants permission to copy a backup from a source backup vault to a destination backup vault | Write | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:StartReportJob` | Grants permission to start a new report job | Write | reportPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:StartRestoreJob` | Grants permission to start a new restore job | Write | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:StartScanJob` | Grants permission to start a new scan job | Write | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:StopBackupJob` | Grants permission to stop a backup job | Write | not listed | not listed |
| `backup:TagResource` | Grants permission to tag a resource | Tagging, Write | backupAccessPoint, backupPlan, backupVault, framework, legalHold, recoveryPoint, reportPlan, restoreTestingPlan, tieringConfiguration | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup:UntagResource` | Grants permission to untag a resource | Tagging, Write | backupAccessPoint, backupPlan, backupVault, framework, legalHold, recoveryPoint, reportPlan, restoreTestingPlan, tieringConfiguration | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup:UpdateBackupPlan` | Grants permission to update a backup plan | Write | backupPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:UpdateFramework` | Grants permission to update a framework | Write | framework\* | `aws:ResourceTag/${TagKey}` |
| `backup:UpdateGlobalSettings` | Grants permission to update the current global settings for the AWS Account | Write | not listed | not listed |
| `backup:UpdateRecoveryPointIndexSettings` | Grants permission to update recovery point index settings | Write | recoveryPoint\* | `aws:ResourceTag/${TagKey}`, `backup:Index` |
| `backup:UpdateRecoveryPointLifecycle` | Grants permission to update the lifecycle of the recovery point | Write | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `backup:UpdateRegionSettings` | Grants permission to update the current service opt-in settings for the Region | Write | not listed | not listed |
| `backup:UpdateReportPlan` | Grants permission to update a report plan | Write | reportPlan\* | `aws:ResourceTag/${TagKey}`, `backup:FrameworkArns` |
| `backup:UpdateRestoreTestingPlan` | Grants permission to update a restore testing plan | Write | restoreTestingPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:UpdateRestoreTestingSelection` | Grants permission to update a resource assignment in a restore testing plan | Write | restoreTestingPlan\* | `aws:ResourceTag/${TagKey}` |
| `backup:UpdateTieringConfiguration` | Grants permission to update a tiering configuration | Write | tieringConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `backup:CopyFromBackupVault` | Grants permission to copy from a backup vault | Write | recoveryPoint\* | `aws:ResourceTag/${TagKey}`, `backup:CopyTargetOrgPaths`, `backup:CopyTargets` |
| `backup:CopyIntoBackupVault` | Grants permission to copy into a backup vault | Write | backupVault\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `backup:DeleteBackupVaultSharingPolicy` | Grants permission to delete backup vault sharing policy | Permissions management, Write | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:GetBackupVaultSharingPolicy` | Grants permission to get backup vault sharing policy | Read | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:ListIndexedRecoveryPointsForSearch` | Grants permission to list indexed recovery points to search | Permissions management, Write | not listed | not listed |
| `backup:PutBackupVaultSharingPolicy` | Grants permission to add a sharing policy to the backup vault | Permissions management, Write | backupVault\* | `aws:ResourceTag/${TagKey}` |
| `backup:SearchRecoveryPoint` | Grants permission to search a recovery point | Permissions management, Write | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `backupAccessPoint` | `arn:${Partition}:backup:${Region}:${Account}:accesspoint/${AccessPointName}` | `aws:ResourceTag/${TagKey}` |
| `backupPlan` | `arn:${Partition}:backup:${Region}:${Account}:backup-plan:${BackupPlanId}` | `aws:ResourceTag/${TagKey}` |
| `backupVault` | `arn:${Partition}:backup:${Region}:${Account}:backup-vault:${BackupVaultName}` | `aws:ResourceTag/${TagKey}` |
| `framework` | `arn:${Partition}:backup:${Region}:${Account}:framework:${FrameworkName}-${FrameworkId}` | `aws:ResourceTag/${TagKey}` |
| `legalHold` | `arn:${Partition}:backup:${Region}:${Account}:legal-hold:${LegalHoldId}` | `aws:ResourceTag/${TagKey}` |
| `recoveryPoint` | `arn:${Partition}:${Vendor}:${Region}:*:${ResourceType}:${RecoveryPointId}` | `aws:ResourceTag/${TagKey}` |
| `reportPlan` | `arn:${Partition}:backup:${Region}:${Account}:report-plan:${ReportPlanName}-${ReportPlanId}` | `aws:ResourceTag/${TagKey}` |
| `restoreTestingPlan` | `arn:${Partition}:backup:${Region}:${Account}:restore-testing-plan:${RestoreTestingPlanName}-${RestoreTestingPlanId}` | `aws:ResourceTag/${TagKey}` |
| `tieringConfiguration` | `arn:${Partition}:backup:${Region}:${Account}:tiering-configuration:${TieringConfigurationName}-${TieringConfigurationId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |
| `backup:ChangeableForDays` | Filters access by the value of the ChangeableForDays parameter | Numeric |
| `backup:CopyTargetOrgPaths` | Filters access by the organization unit | ArrayOfString |
| `backup:CopyTargets` | Filters access by the ARN of a backup vault | ArrayOfARN |
| `backup:FrameworkArns` | Filters access by the Framework ARNs | ArrayOfARN |
| `backup:Index` | Filters access by the value of Index parameter | String |
| `backup:MaxRetentionDays` | Filters access by the value of the MaxRetentionDays parameter | Numeric |
| `backup:MinRetentionDays` | Filters access by the value of the MinRetentionDays parameter | Numeric |
| `backup:MpaApprovalTeamArn` | Filters access by the MPA Approval Team ARN of a backup vault | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateBackupVaultMpaApprovalTeam` | not listed | `backup:AssociateBackupVaultMpaApprovalTeam` |
| `CancelLegalHold` | not listed | `backup:CancelLegalHold` |
| `CreateBackupAccessPoint` | not listed | `backup:CreateBackupAccessPoint`, `backup:TagResource` |
| `CreateBackupPlan` | not listed | `backup:CreateBackupPlan`, `backup:TagResource`, `iam:PassRole` |
| `CreateBackupSelection` | not listed | `backup:CreateBackupSelection`, `iam:PassRole` |
| `CreateBackupVault` | not listed | `backup:CreateBackupVault`, `backup:TagResource` |
| `CreateFramework` | not listed | `backup:CreateFramework`, `backup:TagResource` |
| `CreateLegalHold` | not listed | `backup:CreateLegalHold`, `backup:TagResource` |
| `CreateLogicallyAirGappedBackupVault` | not listed | `backup:CreateLogicallyAirGappedBackupVault`, `backup:TagResource` |
| `CreateReportPlan` | not listed | `backup:CreateReportPlan`, `backup:TagResource` |
| `CreateRestoreAccessBackupVault` | not listed | `backup:CreateRestoreAccessBackupVault`, `backup:TagResource` |
| `CreateRestoreTestingPlan` | not listed | `backup:CreateRestoreTestingPlan`, `backup:TagResource` |
| `CreateRestoreTestingSelection` | not listed | `backup:CreateRestoreTestingSelection`, `iam:PassRole` |
| `CreateTieringConfiguration` | not listed | `backup:CreateTieringConfiguration`, `backup:TagResource` |
| `DeleteBackupAccessPoint` | not listed | `backup:DeleteBackupAccessPoint` |
| `DeleteBackupPlan` | not listed | `backup:DeleteBackupPlan` |
| `DeleteBackupSelection` | not listed | `backup:DeleteBackupSelection` |
| `DeleteBackupVault` | not listed | `backup:DeleteBackupVault` |
| `DeleteBackupVaultAccessPolicy` | not listed | `backup:DeleteBackupVaultAccessPolicy` |
| `DeleteBackupVaultLockConfiguration` | not listed | `backup:DeleteBackupVaultLockConfiguration` |
| `DeleteBackupVaultNotifications` | not listed | `backup:DeleteBackupVaultNotifications` |
| `DeleteFramework` | not listed | `backup:DeleteFramework` |
| `DeleteRecoveryPoint` | not listed | `backup:DeleteRecoveryPoint` |
| `DeleteReportPlan` | not listed | `backup:DeleteReportPlan` |
| `DeleteRestoreTestingPlan` | not listed | `backup:DeleteRestoreTestingPlan` |
| `DeleteRestoreTestingSelection` | not listed | `backup:DeleteRestoreTestingSelection` |
| `DeleteTieringConfiguration` | not listed | `backup:DeleteTieringConfiguration` |
| `DescribeBackupAccessPoint` | not listed | `backup:DescribeBackupAccessPoint` |
| `DescribeBackupJob` | not listed | `backup:DescribeBackupJob` |
| `DescribeBackupVault` | not listed | `backup:DescribeBackupVault` |
| `DescribeCopyJob` | not listed | `backup:DescribeCopyJob` |
| `DescribeFramework` | not listed | `backup:DescribeFramework` |
| `DescribeGlobalSettings` | not listed | `backup:DescribeGlobalSettings` |
| `DescribeProtectedResource` | not listed | `backup:DescribeProtectedResource` |
| `DescribeRecoveryPoint` | not listed | `backup:DescribeRecoveryPoint` |
| `DescribeRegionSettings` | not listed | `backup:DescribeRegionSettings` |
| `DescribeReportJob` | not listed | `backup:DescribeReportJob` |
| `DescribeReportPlan` | not listed | `backup:DescribeReportPlan` |
| `DescribeRestoreJob` | not listed | `backup:DescribeRestoreJob` |
| `DescribeScanJob` | not listed | `backup:DescribeScanJob` |
| `DisassociateBackupVaultMpaApprovalTeam` | not listed | `backup:DisassociateBackupVaultMpaApprovalTeam` |
| `DisassociateRecoveryPoint` | not listed | `backup:DisassociateRecoveryPoint` |
| `DisassociateRecoveryPointFromParent` | not listed | `backup:DisassociateRecoveryPointFromParent` |
| `ExportBackupPlanTemplate` | not listed | `backup:ExportBackupPlanTemplate` |
| `GetBackupPlan` | not listed | `backup:GetBackupPlan` |
| `GetBackupPlanFromJSON` | not listed | `backup:GetBackupPlanFromJSON` |
| `GetBackupPlanFromTemplate` | not listed | `backup:GetBackupPlanFromTemplate` |
| `GetBackupSelection` | not listed | `backup:GetBackupSelection` |
| `GetBackupVaultAccessPolicy` | not listed | `backup:GetBackupVaultAccessPolicy` |
| `GetBackupVaultNotifications` | not listed | `backup:GetBackupVaultNotifications` |
| `GetLegalHold` | not listed | `backup:GetLegalHold` |
| `GetPITRMalwareScanResults` | not listed | `backup:GetPITRMalwareScanResults` |
| `GetRecoveryPointIndexDetails` | not listed | `backup:GetRecoveryPointIndexDetails` |
| `GetRecoveryPointRestoreMetadata` | not listed | `backup:GetRecoveryPointRestoreMetadata` |
| `GetRestoreJobMetadata` | not listed | `backup:GetRestoreJobMetadata` |
| `GetRestoreTestingInferredMetadata` | not listed | `backup:GetRestoreTestingInferredMetadata` |
| `GetRestoreTestingPlan` | not listed | `backup:GetRestoreTestingPlan` |
| `GetRestoreTestingSelection` | not listed | `backup:GetRestoreTestingSelection` |
| `GetSupportedResourceTypes` | not listed | `backup:GetSupportedResourceTypes` |
| `GetTieringConfiguration` | not listed | `backup:GetTieringConfiguration` |
| `ListBackupAccessPoints` | not listed | `backup:ListBackupAccessPoints` |
| `ListBackupAccessPointsByRecoveryPoint` | not listed | `backup:ListBackupAccessPointsByRecoveryPoint` |
| `ListBackupAccessPointsByResource` | not listed | `backup:ListBackupAccessPointsByResource` |
| `ListBackupJobSummaries` | not listed | `backup:ListBackupJobSummaries` |
| `ListBackupJobs` | not listed | `backup:ListBackupJobs` |
| `ListBackupPlanTemplates` | not listed | `backup:ListBackupPlanTemplates` |
| `ListBackupPlanVersions` | not listed | `backup:ListBackupPlanVersions` |
| `ListBackupPlans` | not listed | `backup:ListBackupPlans` |
| `ListBackupSelections` | not listed | `backup:ListBackupSelections` |
| `ListBackupVaults` | not listed | `backup:ListBackupVaults` |
| `ListCopyJobSummaries` | not listed | `backup:ListCopyJobSummaries` |
| `ListCopyJobs` | not listed | `backup:ListCopyJobs` |
| `ListFrameworks` | not listed | `backup:ListFrameworks` |
| `ListIndexedRecoveryPoints` | not listed | `backup:ListIndexedRecoveryPoints` |
| `ListLegalHolds` | not listed | `backup:ListLegalHolds` |
| `ListProtectedResources` | not listed | `backup:ListProtectedResources` |
| `ListProtectedResourcesByBackupVault` | not listed | `backup:ListProtectedResourcesByBackupVault` |
| `ListRecoveryPointsByBackupVault` | not listed | `backup:ListRecoveryPointsByBackupVault` |
| `ListRecoveryPointsByLegalHold` | not listed | `backup:ListRecoveryPointsByLegalHold` |
| `ListRecoveryPointsByResource` | not listed | `backup:ListRecoveryPointsByResource` |
| `ListReportJobs` | not listed | `backup:ListReportJobs` |
| `ListReportPlans` | not listed | `backup:ListReportPlans` |
| `ListRestoreAccessBackupVaults` | not listed | `backup:ListRestoreAccessBackupVaults` |
| `ListRestoreJobSummaries` | not listed | `backup:ListRestoreJobSummaries` |
| `ListRestoreJobs` | not listed | `backup:ListRestoreJobs` |
| `ListRestoreJobsByProtectedResource` | not listed | `backup:ListRestoreJobsByProtectedResource` |
| `ListRestoreTestingPlans` | not listed | `backup:ListRestoreTestingPlans` |
| `ListRestoreTestingSelections` | not listed | `backup:ListRestoreTestingSelections` |
| `ListScanJobSummaries` | not listed | `backup:ListScanJobSummaries` |
| `ListScanJobs` | not listed | `backup:ListScanJobs` |
| `ListTags` | not listed | `backup:ListTags` |
| `ListTieringConfigurations` | not listed | `backup:ListTieringConfigurations` |
| `PutBackupVaultAccessPolicy` | not listed | `backup:PutBackupVaultAccessPolicy` |
| `PutBackupVaultLockConfiguration` | not listed | `backup:PutBackupVaultLockConfiguration` |
| `PutBackupVaultNotifications` | not listed | `backup:PutBackupVaultNotifications` |
| `PutRestoreValidationResult` | not listed | `backup:PutRestoreValidationResult` |
| `RevokeRestoreAccessBackupVault` | not listed | `backup:RevokeRestoreAccessBackupVault` |
| `StartBackupJob` | not listed | `backup:StartBackupJob`, `iam:PassRole` |
| `StartCopyJob` | not listed | `backup:StartCopyJob`, `iam:PassRole` |
| `StartReportJob` | not listed | `backup:StartReportJob` |
| `StartRestoreJob` | not listed | `backup:StartRestoreJob`, `iam:PassRole` |
| `StartScanJob` | not listed | `backup:StartScanJob`, `iam:PassRole` |
| `StopBackupJob` | not listed | `backup:StopBackupJob` |
| `TagResource` | not listed | `backup:TagResource` |
| `UntagResource` | not listed | `backup:UntagResource` |
| `UpdateBackupPlan` | not listed | `backup:UpdateBackupPlan`, `iam:PassRole` |
| `UpdateFramework` | not listed | `backup:UpdateFramework` |
| `UpdateGlobalSettings` | not listed | `backup:UpdateGlobalSettings` |
| `UpdateRecoveryPointIndexSettings` | not listed | `backup:UpdateRecoveryPointIndexSettings`, `iam:PassRole` |
| `UpdateRecoveryPointLifecycle` | not listed | `backup:UpdateRecoveryPointLifecycle` |
| `UpdateRegionSettings` | not listed | `backup:UpdateRegionSettings` |
| `UpdateReportPlan` | not listed | `backup:UpdateReportPlan` |
| `UpdateRestoreTestingPlan` | not listed | `backup:UpdateRestoreTestingPlan` |
| `UpdateRestoreTestingSelection` | not listed | `backup:UpdateRestoreTestingSelection`, `iam:PassRole` |
| `UpdateTieringConfiguration` | not listed | `backup:UpdateTieringConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/aws-backup/latest/devguide/create-cross-account-backup.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/aws-backup/latest/devguide/create-cross-account-backup.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/aws-backup/latest/devguide/create-cross-account-backup.html): it allows `backup:CopyFromBackupVault` on `*` and `backup:CopyIntoBackupVault` on `arn:aws:backup:*:*:backup-vault:*` (backup vaults in any Region and account). Narrow the `Resource` of `backup:CopyIntoBackupVault` to the destination vaults you use. `backup:CopyFromBackupVault` takes the `recoveryPoint` resource type (see the actions table), so narrow its `Resource` to the source recovery points, not to the destination vaults. The example has no `Version` element in the source page. The page states that a cross-account copy also needs the permission in the access policy of the destination vault.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 115 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)

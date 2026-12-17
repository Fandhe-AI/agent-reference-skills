# AWS Backup API (backup)

| Name | Description | Path |
|---|---|---|
| `AssociateBackupVaultMpaApprovalTeam` | Associates an MPA approval team with a backup vault. | [operations-1.md](operations-1.md#associatebackupvaultmpaapprovalteam) |
| `CancelLegalHold` | Removes the specified legal hold on a recovery point. | [operations-1.md](operations-1.md#cancellegalhold) |
| `CreateBackupAccessPoint` | Creates a backup access point for an Amazon S3 recovery point. | [operations-1.md](operations-1.md#createbackupaccesspoint) |
| `CreateBackupPlan` | Creates a backup plan using a backup plan name and backup rules. | [operations-1.md](operations-1.md#createbackupplan) |
| `CreateBackupSelection` | Creates a JSON document that specifies a set of resources to assign to a backup plan. | [operations-1.md](operations-1.md#createbackupselection) |
| `CreateBackupVault` | Creates a logical container where backups are stored. | [operations-1.md](operations-1.md#createbackupvault) |
| `CreateFramework` | Creates a framework with one or more controls. | [operations-1.md](operations-1.md#createframework) |
| `CreateLegalHold` | Creates a legal hold on a recovery point (backup). | [operations-1.md](operations-1.md#createlegalhold) |
| `CreateLocalBackupVault` | Creates a local backup vault for a backup appliance. | [operations-1.md](operations-1.md#createlocalbackupvault) |
| `CreateLogicallyAirGappedBackupVault` | Creates a logical container to where backups may be copied. | [operations-1.md](operations-1.md#createlogicallyairgappedbackupvault) |
| `CreateReportPlan` | Creates a report plan. | [operations-1.md](operations-1.md#createreportplan) |
| `CreateRestoreAccessBackupVault` | Creates a restore access backup vault that provides temporary access to recovery points in a logically air-gapped ... | [operations-1.md](operations-1.md#createrestoreaccessbackupvault) |
| `CreateRestoreTestingPlan` | Creates a restore testing plan. | [operations-1.md](operations-1.md#createrestoretestingplan) |
| `CreateRestoreTestingSelection` | This request can be sent after CreateRestoreTestingPlan request returns successfully. | [operations-1.md](operations-1.md#createrestoretestingselection) |
| `CreateTieringConfiguration` | Creates a tiering configuration. | [operations-1.md](operations-1.md#createtieringconfiguration) |
| `DeleteBackupAccessPoint` | Deletes a backup access point. | [operations-1.md](operations-1.md#deletebackupaccesspoint) |
| `DeleteBackupPlan` | Deletes a backup plan. | [operations-1.md](operations-1.md#deletebackupplan) |
| `DeleteBackupSelection` | Deletes the resource selection associated with a backup plan that is specified by the `SelectionId`. | [operations-1.md](operations-1.md#deletebackupselection) |
| `DeleteBackupVault` | Deletes the backup vault identified by its name. | [operations-1.md](operations-1.md#deletebackupvault) |
| `DeleteBackupVaultAccessPolicy` | Deletes the policy document that manages permissions on a backup vault. | [operations-1.md](operations-1.md#deletebackupvaultaccesspolicy) |
| `DeleteBackupVaultLockConfiguration` | Deletes Backup Vault Lock from a backup vault specified by a backup vault name. | [operations-1.md](operations-1.md#deletebackupvaultlockconfiguration) |
| `DeleteBackupVaultNotifications` | Deletes event notifications for the specified backup vault. | [operations-1.md](operations-1.md#deletebackupvaultnotifications) |
| `DeleteFramework` | Deletes the framework specified by a framework name. | [operations-1.md](operations-1.md#deleteframework) |
| `DeleteRecoveryPoint` | Deletes the recovery point specified by a recovery point ID. | [operations-1.md](operations-1.md#deleterecoverypoint) |
| `DeleteReportPlan` | Deletes the report plan specified by a report plan name. | [operations-1.md](operations-1.md#deletereportplan) |
| `DeleteRestoreTestingPlan` | This request deletes the specified restore testing plan. | [operations-1.md](operations-1.md#deleterestoretestingplan) |
| `DeleteRestoreTestingSelection` | Input the Restore Testing Plan name and Restore Testing Selection name. | [operations-1.md](operations-1.md#deleterestoretestingselection) |
| `DeleteTieringConfiguration` | Deletes the tiering configuration specified by a tiering configuration name. | [operations-1.md](operations-1.md#deletetieringconfiguration) |
| `DescribeBackupAccessPoint` | Returns metadata about a backup access point, including its status and the details of the underlying Amazon S3 access ... | [operations-1.md](operations-1.md#describebackupaccesspoint) |
| `DescribeBackupJob` | Returns backup job details for the specified `BackupJobId`. | [operations-1.md](operations-1.md#describebackupjob) |
| `DescribeBackupVault` | Returns metadata about a backup vault specified by its name. | [operations-1.md](operations-1.md#describebackupvault) |
| `DescribeCopyJob` | Returns metadata associated with creating a copy of a resource. | [operations-1.md](operations-1.md#describecopyjob) |
| `DescribeFramework` | Returns the framework details for the specified `FrameworkName`. | [operations-1.md](operations-1.md#describeframework) |
| `DescribeGlobalSettings` | Describes whether the Amazon Web Services account has enabled different cross-account management options, including ... | [operations-1.md](operations-1.md#describeglobalsettings) |
| `DescribeProtectedResource` | Returns information about a saved resource, including the last time it was backed up, its Amazon Resource Name (ARN), ... | [operations-1.md](operations-1.md#describeprotectedresource) |
| `DescribeRecoveryPoint` | Returns metadata associated with a recovery point, including ID, status, encryption, and lifecycle. | [operations-1.md](operations-1.md#describerecoverypoint) |
| `DescribeRegionSettings` | Returns the current service opt-in settings for the Region. | [operations-1.md](operations-1.md#describeregionsettings) |
| `DescribeReportJob` | Returns the details associated with creating a report as specified by its `ReportJobId`. | [operations-1.md](operations-1.md#describereportjob) |
| `DescribeReportPlan` | Returns a list of all report plans for an Amazon Web Services account and Amazon Web Services Region. | [operations-1.md](operations-1.md#describereportplan) |
| `DescribeRestoreJob` | Returns metadata associated with a restore job that is specified by a job ID. | [operations-1.md](operations-1.md#describerestorejob) |
| `DescribeScanJob` | Returns scan job details for the specified ScanJobID. | [operations-1.md](operations-1.md#describescanjob) |
| `DisassociateBackupVaultMpaApprovalTeam` | Removes the association between an MPA approval team and a backup vault, disabling the MPA approval workflow for ... | [operations-1.md](operations-1.md#disassociatebackupvaultmpaapprovalteam) |
| `DisassociateRecoveryPoint` | Deletes the specified continuous backup recovery point from Backup and releases control of that continuous backup to ... | [operations-1.md](operations-1.md#disassociaterecoverypoint) |
| `DisassociateRecoveryPointFromParent` | This action to a specific child (nested) recovery point removes the relationship between the specified recovery point ... | [operations-1.md](operations-1.md#disassociaterecoverypointfromparent) |
| `ExportBackupPlanTemplate` | Returns the backup plan that is specified by the plan ID as a backup template. | [operations-1.md](operations-1.md#exportbackupplantemplate) |
| `GetBackupPlan` | Returns `BackupPlan` details for the specified `BackupPlanId`. | [operations-1.md](operations-1.md#getbackupplan) |
| `GetBackupPlanFromJSON` | Returns a valid JSON document specifying a backup plan or an error. | [operations-1.md](operations-1.md#getbackupplanfromjson) |
| `GetBackupPlanFromTemplate` | Returns the template specified by its `templateId` as a backup plan. | [operations-1.md](operations-1.md#getbackupplanfromtemplate) |
| `GetBackupSelection` | Returns selection metadata and a document in JSON format that specifies a list of resources that are associated with a ... | [operations-1.md](operations-1.md#getbackupselection) |
| `GetBackupVaultAccessPolicy` | Returns the access policy document that is associated with the named backup vault. | [operations-1.md](operations-1.md#getbackupvaultaccesspolicy) |
| `GetBackupVaultNotifications` | Returns event notifications for the specified backup vault. | [operations-1.md](operations-1.md#getbackupvaultnotifications) |
| `GetLegalHold` | This action returns details for a specified legal hold. | [operations-1.md](operations-1.md#getlegalhold) |
| `GetPITRMalwareScanResults` | Returns the malware scan results for a specified point in time within a continuous (point-in-time recovery) backup. | [operations-1.md](operations-1.md#getpitrmalwarescanresults) |
| `GetRecoveryPointIndexDetails` | This operation returns the metadata and details specific to the backup index associated with the specified recovery ... | [operations-1.md](operations-1.md#getrecoverypointindexdetails) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `backup`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `backup`. | [shapes-2.md](shapes-2.md) |

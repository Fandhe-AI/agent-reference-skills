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
| `GetRecoveryPointRestoreMetadata` | Returns a set of metadata key-value pairs that were used to create the backup. | [operations-2.md](operations-2.md#getrecoverypointrestoremetadata) |
| `GetRestoreJobMetadata` | This request returns the metadata for the specified restore job. | [operations-2.md](operations-2.md#getrestorejobmetadata) |
| `GetRestoreTestingInferredMetadata` | This request returns the minimal required set of metadata needed to start a restore job with secure default settings. | [operations-2.md](operations-2.md#getrestoretestinginferredmetadata) |
| `GetRestoreTestingPlan` | Returns `RestoreTestingPlan` details for the specified `RestoreTestingPlanName`. | [operations-2.md](operations-2.md#getrestoretestingplan) |
| `GetRestoreTestingSelection` | Returns RestoreTestingSelection, which displays resources and elements of the restore testing plan. | [operations-2.md](operations-2.md#getrestoretestingselection) |
| `GetSupportedResourceTypes` | Returns the Amazon Web Services resource types supported by Backup. | [operations-2.md](operations-2.md#getsupportedresourcetypes) |
| `GetTieringConfiguration` | Returns `TieringConfiguration` details for the specified `TieringConfigurationName`. | [operations-2.md](operations-2.md#gettieringconfiguration) |
| `ListBackupAccessPoints` | Returns a list of the backup access points in your account and Region. | [operations-2.md](operations-2.md#listbackupaccesspoints) |
| `ListBackupAccessPointsByRecoveryPoint` | Returns the backup access points associated with the specified recovery point. | [operations-2.md](operations-2.md#listbackupaccesspointsbyrecoverypoint) |
| `ListBackupAccessPointsByResource` | Returns the backup access points associated with the specified resource, such as an Amazon S3 bucket. | [operations-2.md](operations-2.md#listbackupaccesspointsbyresource) |
| `ListBackupJobSummaries` | This is a request for a summary of backup jobs created or running within the most recent 14 days. | [operations-2.md](operations-2.md#listbackupjobsummaries) |
| `ListBackupJobs` | Returns a list of existing backup jobs for an authenticated account for the last 30 days. | [operations-2.md](operations-2.md#listbackupjobs) |
| `ListBackupPlanTemplates` | Lists the backup plan templates. | [operations-2.md](operations-2.md#listbackupplantemplates) |
| `ListBackupPlanVersions` | Returns version metadata of your backup plans, including Amazon Resource Names (ARNs), backup plan IDs, creation and ... | [operations-2.md](operations-2.md#listbackupplanversions) |
| `ListBackupPlans` | Lists the active backup plans for the account. | [operations-2.md](operations-2.md#listbackupplans) |
| `ListBackupSelections` | Returns an array containing metadata of the resources associated with the target backup plan. | [operations-2.md](operations-2.md#listbackupselections) |
| `ListBackupVaults` | Returns a list of recovery point storage containers along with information about them. | [operations-2.md](operations-2.md#listbackupvaults) |
| `ListCopyJobSummaries` | This request obtains a list of copy jobs created or running within the the most recent 14 days. | [operations-2.md](operations-2.md#listcopyjobsummaries) |
| `ListCopyJobs` | Returns metadata about your copy jobs. | [operations-2.md](operations-2.md#listcopyjobs) |
| `ListFrameworks` | Returns a list of all frameworks for an Amazon Web Services account and Amazon Web Services Region. | [operations-2.md](operations-2.md#listframeworks) |
| `ListIndexedRecoveryPoints` | This operation returns a list of recovery points that have an associated index, belonging to the specified account. | [operations-2.md](operations-2.md#listindexedrecoverypoints) |
| `ListLegalHolds` | This action returns metadata about active and previous legal holds. | [operations-2.md](operations-2.md#listlegalholds) |
| `ListProtectedResources` | Returns an array of resources with recovery points created by Backup (regardless of the recovery point's status), ... | [operations-2.md](operations-2.md#listprotectedresources) |
| `ListProtectedResourcesByBackupVault` | This request lists the protected resources corresponding to each backup vault. | [operations-2.md](operations-2.md#listprotectedresourcesbybackupvault) |
| `ListRecoveryPointsByBackupVault` | Returns detailed information about the recovery points stored in a backup vault. | [operations-2.md](operations-2.md#listrecoverypointsbybackupvault) |
| `ListRecoveryPointsByLegalHold` | This action returns recovery point ARNs (Amazon Resource Names) of the specified legal hold. | [operations-2.md](operations-2.md#listrecoverypointsbylegalhold) |
| `ListRecoveryPointsByResource` | The information about the recovery points of the type specified by a resource Amazon Resource Name (ARN). | [operations-2.md](operations-2.md#listrecoverypointsbyresource) |
| `ListReportJobs` | Returns details about your report jobs. | [operations-2.md](operations-2.md#listreportjobs) |
| `ListReportPlans` | Returns a list of your report plans. | [operations-2.md](operations-2.md#listreportplans) |
| `ListRestoreAccessBackupVaults` | Returns a list of restore access backup vaults associated with a specified backup vault. | [operations-2.md](operations-2.md#listrestoreaccessbackupvaults) |
| `ListRestoreJobSummaries` | This request obtains a summary of restore jobs created or running within the the most recent 14 days. | [operations-2.md](operations-2.md#listrestorejobsummaries) |
| `ListRestoreJobs` | Returns a list of jobs that Backup initiated to restore a saved resource, including details about the recovery process. | [operations-2.md](operations-2.md#listrestorejobs) |
| `ListRestoreJobsByProtectedResource` | This returns restore jobs that contain the specified protected resource. | [operations-2.md](operations-2.md#listrestorejobsbyprotectedresource) |
| `ListRestoreTestingPlans` | Returns a list of restore testing plans. | [operations-2.md](operations-2.md#listrestoretestingplans) |
| `ListRestoreTestingSelections` | Returns a list of restore testing selections. | [operations-2.md](operations-2.md#listrestoretestingselections) |
| `ListScanJobSummaries` | This is a request for a summary of scan jobs created or running within the most recent 14 days. | [operations-2.md](operations-2.md#listscanjobsummaries) |
| `ListScanJobs` | Returns a list of existing scan jobs for an authenticated account for the last 30 days. | [operations-2.md](operations-2.md#listscanjobs) |
| `ListTags` | Returns the tags assigned to the resource, such as a target recovery point, backup plan, or backup vault. | [operations-2.md](operations-2.md#listtags) |
| `ListTieringConfigurations` | Returns a list of tiering configurations. | [operations-2.md](operations-2.md#listtieringconfigurations) |
| `PutBackupVaultAccessPolicy` | Sets a resource-based policy that is used to manage access permissions on the target backup vault. | [operations-2.md](operations-2.md#putbackupvaultaccesspolicy) |
| `PutBackupVaultLockConfiguration` | Applies Backup Vault Lock to a backup vault, preventing attempts to delete any recovery point stored in or created in a ... | [operations-2.md](operations-2.md#putbackupvaultlockconfiguration) |
| `PutBackupVaultNotifications` | Turns on notifications on a backup vault for the specified topic and events. | [operations-2.md](operations-2.md#putbackupvaultnotifications) |
| `PutRestoreValidationResult` | This request allows you to send your independent self-run restore test validation results. | [operations-2.md](operations-2.md#putrestorevalidationresult) |
| `RevokeRestoreAccessBackupVault` | Revokes access to a restore access backup vault, removing the ability to restore from its recovery points and ... | [operations-2.md](operations-2.md#revokerestoreaccessbackupvault) |
| `StartBackupJob` | Starts an on-demand backup job for the specified resource. | [operations-2.md](operations-2.md#startbackupjob) |
| `StartCopyJob` | Starts a job to create a one-time copy of the specified resource. | [operations-2.md](operations-2.md#startcopyjob) |
| `StartReportJob` | Starts an on-demand report job for the specified report plan. | [operations-2.md](operations-2.md#startreportjob) |
| `StartRestoreJob` | Recovers the saved resource identified by an Amazon Resource Name (ARN). | [operations-2.md](operations-2.md#startrestorejob) |
| `StartScanJob` | Starts scanning jobs for specific resources. | [operations-2.md](operations-2.md#startscanjob) |
| `StopBackupJob` | Attempts to cancel a job to create a one-time backup of a resource. | [operations-2.md](operations-2.md#stopbackupjob) |
| `TagResource` | Assigns a set of key-value pairs to a resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes a set of key-value pairs from a recovery point, backup plan, or backup vault identified by an Amazon Resource ... | [operations-2.md](operations-2.md#untagresource) |
| `UpdateBackupPlan` | Updates the specified backup plan. | [operations-2.md](operations-2.md#updatebackupplan) |
| `UpdateFramework` | Updates the specified framework. | [operations-2.md](operations-2.md#updateframework) |
| `UpdateGlobalSettings` | Updates whether the Amazon Web Services account has enabled different cross-account management options, including ... | [operations-3.md](operations-3.md#updateglobalsettings) |
| `UpdateRecoveryPointIndexSettings` | This operation updates the settings of a recovery point index. | [operations-3.md](operations-3.md#updaterecoverypointindexsettings) |
| `UpdateRecoveryPointLifecycle` | Sets the transition lifecycle of a recovery point. | [operations-3.md](operations-3.md#updaterecoverypointlifecycle) |
| `UpdateRegionSettings` | Updates the current service opt-in settings for the Region. | [operations-3.md](operations-3.md#updateregionsettings) |
| `UpdateReportPlan` | Updates the specified report plan. | [operations-3.md](operations-3.md#updatereportplan) |
| `UpdateRestoreTestingPlan` | This request will send changes to your specified restore testing plan. | [operations-3.md](operations-3.md#updaterestoretestingplan) |
| `UpdateRestoreTestingSelection` | Updates the specified restore testing selection. | [operations-3.md](operations-3.md#updaterestoretestingselection) |
| `UpdateTieringConfiguration` | This request will send changes to your specified tiering configuration. | [operations-3.md](operations-3.md#updatetieringconfiguration) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `backup`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `backup`. | [shapes-2.md](shapes-2.md) |

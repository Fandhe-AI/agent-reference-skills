---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup/service/2018-11-15/backup-2018-11-15.json
---

# AWS Backup operations (backup) (part 3/3)

## Signature / Usage

Operations of `backup` (sdkId `Backup`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateGlobalSettings`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /global-settings HTTP/1.1
```

## Options / Props

### `UpdateGlobalSettings`

- Updates whether the Amazon Web Services account has enabled different cross-account management options, including cross-account backup, multi-party approval, and delegated administrator. Returns an error if the account is not an Organizations management account. Use the `DescribeGlobalSettings` API to determine the current settings.
- HTTP: `PUT /global-settings` (success 200)
- CLI: `aws backup update-global-settings`
- boto3: `update_global_settings` (client `backup`)
- IAM actions: `backup:UpdateGlobalSettings`

Request (`UpdateGlobalSettingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalSettings` | map<string, string> | body | no |  | Inputs can include:<br>A value for `isCrossAccountBackupEnabled`. Values can be true or false. Example: `update-global-settings --global-settings isCrossAccountBackupEnabled=false`.<br>A value for Multi-party approval, styled as `isMpaEnabled`. Values can be true or false. Example: `update-global-settings --global-settings isMpaEnabled=false`.<br>A value for Backup Service-Linked Role creation, styled as `isDelegatedAdministratorEnabled`. Values can be true or false. Example: `update-global-settings --global-settings isDelegatedAdministratorEnabled=false`. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateRecoveryPointIndexSettings`

- This operation updates the settings of a recovery point index.<br>Required: BackupVaultName, RecoveryPointArn, and IAMRoleArn
- HTTP: `POST /backup-vaults/{BackupVaultName}/recovery-points/{RecoveryPointArn}/index` (success 200)
- CLI: `aws backup update-recovery-point-index-settings`
- boto3: `update_recovery_point_index_settings` (client `backup`)
- IAM actions: `backup:UpdateRecoveryPointIndexSettings`, `iam:PassRole`
- Idempotent

Request (`UpdateRecoveryPointIndexSettingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Region where they are created.<br>Accepted characters include lowercase letters, numbers, and hyphens. |
| `RecoveryPointArn` | string | uri | yes |  | An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `IamRoleArn` | string | body | no |  | This specifies the IAM role ARN used for this operation.<br>For example, arn:aws:iam::123456789012:role/S3Access |
| `Index` | [Index](shapes-1.md#index) | body | yes |  | Index can have 1 of 2 possible values, either `ENABLED` or `DISABLED`.<br>To create a backup index for an eligible `ACTIVE` recovery point that does not yet have a backup index, set value to `ENABLED`.<br>To delete a backup index, set value to `DISABLED`. |

Response (`UpdateRecoveryPointIndexSettingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultName` | string | body | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Region where they are created. |
| `RecoveryPointArn` | string | body |  | An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `IndexStatus` | [IndexStatus](shapes-1.md#indexstatus) | body |  | This is the current status for the backup index associated with the specified recovery point.<br>Statuses are: `PENDING` \| `ACTIVE` \| `FAILED` \| `DELETING`<br>A recovery point with an index that has the status of `ACTIVE` can be included in a search. |
| `Index` | [Index](shapes-1.md#index) | body |  | Index can have 1 of 2 possible values, either `ENABLED` or `DISABLED`.<br>A value of `ENABLED` means a backup index for an eligible `ACTIVE` recovery point has been created.<br>A value of `DISABLED` means a backup index was deleted. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateRecoveryPointLifecycle`

- Sets the transition lifecycle of a recovery point.<br>The lifecycle defines when a protected resource is transitioned to cold storage and when it expires. Backup transitions and expires backups automatically according to the lifecycle that you define.<br>Resource types that can transition to cold storage are listed in the [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource) table. Backup ignores this expression for other resource types.<br>Backups transitioned to cold storage must be stored in cold storage for a minimum of 90 days. Therefore, the “retention” setting must be 90 days greater than the “transition to cold after days” setting. The “transition to cold after days” setting cannot be changed after a backup has been transitioned to cold.<br>Important:<br>If your lifecycle currently uses the parameters `DeleteAfterDays` and `MoveToColdStorageAfterDays`, include these parameters and their values when you call this operation. Not including them may result in your plan updating with null values.<br>This operation does not support continuous backups.
- HTTP: `POST /backup-vaults/{BackupVaultName}/recovery-points/{RecoveryPointArn}` (success 200)
- CLI: `aws backup update-recovery-point-lifecycle`
- boto3: `update_recovery_point_lifecycle` (client `backup`)
- IAM actions: `backup:UpdateRecoveryPointLifecycle`
- Idempotent

Request (`UpdateRecoveryPointLifecycleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `RecoveryPointArn` | string | uri | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `Lifecycle` | [Lifecycle](shapes-1.md#lifecycle) | body | no |  | The lifecycle defines when a protected resource is transitioned to cold storage and when it expires. Backup transitions and expires backups automatically according to the lifecycle that you define.<br>Backups transitioned to cold storage must be stored in cold storage for a minimum of 90 days. Therefore, the “retention” setting must be 90 days greater than the “transition to cold after days” setting. The “transition to cold after days” setting cannot be changed after a backup has been transitioned to cold. |

Response (`UpdateRecoveryPointLifecycleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultArn` | string | body |  | An ARN that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `RecoveryPointArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `Lifecycle` | [Lifecycle](shapes-1.md#lifecycle) | body |  | The lifecycle defines when a protected resource is transitioned to cold storage and when it expires. Backup transitions and expires backups automatically according to the lifecycle that you define.<br>Backups transitioned to cold storage must be stored in cold storage for a minimum of 90 days. Therefore, the “retention” setting must be 90 days greater than the “transition to cold after days” setting. The “transition to cold after days” setting cannot be changed after a backup has been transitioned to cold.<br>Resource types that can transition to cold storage are listed in the [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource) table. Backup ignores this expression for other resource types. |
| `CalculatedLifecycle` | [CalculatedLifecycle](shapes-1.md#calculatedlifecycle) | body |  | A `CalculatedLifecycle` object containing `DeleteAt` and `MoveToColdStorageAt` timestamps. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateRegionSettings`

- Updates the current service opt-in settings for the Region.<br>Use the `DescribeRegionSettings` API to determine the resource types that are supported.
- HTTP: `PUT /account-settings` (success 200)
- CLI: `aws backup update-region-settings`
- boto3: `update_region_settings` (client `backup`)
- IAM actions: `backup:UpdateRegionSettings`

Request (`UpdateRegionSettingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceTypeOptInPreference` | map<string, boolean> | body | no |  | Updates the list of services along with the opt-in preferences for the Region.<br>If resource assignments are only based on tags, then service opt-in settings are applied. If a resource type is explicitly assigned to a backup plan, such as Amazon S3, Amazon EC2, or Amazon RDS, it will be included in the backup even if the opt-in is not enabled for that particular service. If both a resource type and tags are specified in a resource assignment, the resource type specified in the backup plan takes priority over the tag condition. Service opt-in settings are disregarded in this situation. |
| `ResourceTypeManagementPreference` | map<string, boolean> | body | no |  | Enables or disables full Backup management of backups for a resource type. To enable full Backup management for DynamoDB along with [Backup's advanced DynamoDB backup features](https://docs.aws.amazon.com/aws-backup/latest/devguide/advanced-ddb-backup.html), follow the procedure to [enable advanced DynamoDB backup programmatically](https://docs.aws.amazon.com/aws-backup/latest/devguide/advanced-ddb-backup.html#advanced-ddb-backup-enable-cli). |
| `ResourceTypeOptInIncremental` | map<string, boolean> | body | no |  | Specifies whether you opt in to incremental backups for each resource type in the Region. Opt in when you want to reduce backup storage and backup time for large resources that change infrequently. Incremental backup opt-in is currently available for Amazon DynamoDB.<br>To view your current incremental backup settings, use the `DescribeRegionSettings` API. For the resource types that each Backup feature supports, see the [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource) table. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateReportPlan`

- Updates the specified report plan.
- HTTP: `PUT /audit/report-plans/{ReportPlanName}` (success 200)
- CLI: `aws backup update-report-plan`
- boto3: `update_report_plan` (client `backup`)
- IAM actions: `backup:UpdateReportPlan`
- Idempotent

Request (`UpdateReportPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReportPlanName` | string | uri | yes | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of the report plan. This name is between 1 and 256 characters, starting with a letter, and consisting of letters (a-z, A-Z), numbers (0-9), and underscores (\_). |
| `ReportPlanDescription` | string | body | no | length 0..1024; pattern `\S` | An optional description of the report plan with a maximum 1,024 characters. |
| `ReportDeliveryChannel` | [ReportDeliveryChannel](shapes-1.md#reportdeliverychannel) | body | no |  | The information about where to deliver your reports, specifically your Amazon S3 bucket name, S3 key prefix, and the formats of your reports. |
| `ReportSetting` | [ReportSetting](shapes-1.md#reportsetting) | body | no |  | The report template for the report. Reports are built using a report template. The report templates are:<br>`RESOURCE_COMPLIANCE_REPORT \| CONTROL_COMPLIANCE_REPORT \| BACKUP_JOB_REPORT \| COPY_JOB_REPORT \| RESTORE_JOB_REPORT`<br>If the report template is `RESOURCE_COMPLIANCE_REPORT` or `CONTROL_COMPLIANCE_REPORT`, this API resource also describes the report coverage by Amazon Web Services Regions and frameworks. |
| `IdempotencyToken` | string | body | no |  | A customer-chosen string that you can use to distinguish between otherwise identical calls to `UpdateReportPlanInput`. Retrying a successful request with the same idempotency token results in a success message with no action taken. |

Response (`UpdateReportPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReportPlanName` | string | body | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of the report plan. |
| `ReportPlanArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `CreationTime` | timestamp | body |  | The date and time that a report plan is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateRestoreTestingPlan`

- This request will send changes to your specified restore testing plan. `RestoreTestingPlanName` cannot be updated after it is created.<br>`RecoveryPointSelection` can contain:<br>- `Algorithm`<br>- `ExcludeVaults`<br>- `IncludeVaults`<br>- `RecoveryPointTypes`<br>- `SelectionWindowDays`
- HTTP: `PUT /restore-testing/plans/{RestoreTestingPlanName}` (success 200)
- CLI: `aws backup update-restore-testing-plan`
- boto3: `update_restore_testing_plan` (client `backup`)
- IAM actions: `backup:UpdateRestoreTestingPlan`
- Idempotent

Request (`UpdateRestoreTestingPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RestoreTestingPlan` | [RestoreTestingPlanForUpdate](shapes-1.md#restoretestingplanforupdate) | body | yes |  | Specifies the body of a restore testing plan. |
| `RestoreTestingPlanName` | string | uri | yes |  | The name of the restore testing plan name. |

Response (`UpdateRestoreTestingPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | body |  | The time the resource testing plan was created. |
| `RestoreTestingPlanArn` | string | body |  | Unique ARN (Amazon Resource Name) of the restore testing plan. |
| `RestoreTestingPlanName` | string | body |  | The name cannot be changed after creation. The name consists of only alphanumeric characters and underscores. Maximum length is 50. |
| `UpdateTime` | timestamp | body |  | The time the update completed for the restore testing plan. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateRestoreTestingSelection`

- Updates the specified restore testing selection.<br>Most elements except the `RestoreTestingSelectionName` can be updated with this request.<br>You can use either protected resource ARNs or conditions, but not both.
- HTTP: `PUT /restore-testing/plans/{RestoreTestingPlanName}/selections/{RestoreTestingSelectionName}` (success 200)
- CLI: `aws backup update-restore-testing-selection`
- boto3: `update_restore_testing_selection` (client `backup`)
- IAM actions: `backup:UpdateRestoreTestingSelection`, `iam:PassRole`
- Idempotent

Request (`UpdateRestoreTestingSelectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RestoreTestingPlanName` | string | uri | yes |  | The restore testing plan name is required to update the indicated testing plan. |
| `RestoreTestingSelection` | [RestoreTestingSelectionForUpdate](shapes-1.md#restoretestingselectionforupdate) | body | yes |  | To update your restore testing selection, you can use either protected resource ARNs or conditions, but not both. That is, if your selection has `ProtectedResourceArns`, requesting an update with the parameter `ProtectedResourceConditions` will be unsuccessful. |
| `RestoreTestingSelectionName` | string | uri | yes |  | The required restore testing selection name of the restore testing selection you wish to update. |

Response (`UpdateRestoreTestingSelectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | body |  | The time the resource testing selection was updated successfully. |
| `RestoreTestingPlanArn` | string | body |  | Unique string that is the name of the restore testing plan. |
| `RestoreTestingPlanName` | string | body |  | The restore testing plan with which the updated restore testing selection is associated. |
| `RestoreTestingSelectionName` | string | body |  | The returned restore testing selection name. |
| `UpdateTime` | timestamp | body |  | The time the update completed for the restore testing selection. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateTieringConfiguration`

- This request will send changes to your specified tiering configuration. `TieringConfigurationName` cannot be updated after it is created.<br>`ResourceSelection` can contain:<br>- `Resources`<br>- `TieringDownSettingsInDays`<br>- `ResourceType`
- HTTP: `PUT /tiering-configurations/{TieringConfigurationName}` (success 200)
- CLI: `aws backup update-tiering-configuration`
- boto3: `update_tiering_configuration` (client `backup`)
- IAM actions: `backup:UpdateTieringConfiguration`
- Idempotent

Request (`UpdateTieringConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TieringConfigurationName` | string | uri | yes | pattern `^[a-zA-Z0-9_]{1,200}$` | The name of a tiering configuration to update. |
| `TieringConfiguration` | [TieringConfigurationInputForUpdate](shapes-2.md#tieringconfigurationinputforupdate) | body | yes |  | Specifies the body of a tiering configuration. |

Response (`UpdateTieringConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TieringConfigurationArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies the updated tiering configuration. |
| `TieringConfigurationName` | string | body | pattern `^[a-zA-Z0-9_]{1,200}$` | This unique string is the name of the tiering configuration. |
| `CreationTime` | timestamp | body |  | The date and time a tiering configuration was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087AM. |
| `LastUpdatedTime` | timestamp | body |  | The date and time a tiering configuration was updated, in Unix format and Coordinated Universal Time (UTC). The value of `LastUpdatedTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087AM. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup/service/2018-11-15/backup-2018-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/backup/2018-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/backup/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

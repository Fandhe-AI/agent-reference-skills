---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup/service/2018-11-15/backup-2018-11-15.json
---

# AWS Backup operations (backup) (part 2/3)

## Signature / Usage

Operations of `backup` (sdkId `Backup`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetRecoveryPointRestoreMetadata`, built from the `smithy.api#http` trait; no values or body.

```http
GET /backup-vaults/{BackupVaultName}/recovery-points/{RecoveryPointArn}/restore-metadata HTTP/1.1
```

## Options / Props

### `GetRecoveryPointRestoreMetadata`

- Returns a set of metadata key-value pairs that were used to create the backup.
- HTTP: `GET /backup-vaults/{BackupVaultName}/recovery-points/{RecoveryPointArn}/restore-metadata` (success 200)
- CLI: `aws backup get-recovery-point-restore-metadata`
- boto3: `get_recovery_point_restore_metadata` (client `backup`)
- IAM actions: `backup:GetRecoveryPointRestoreMetadata`
- Idempotent

Request (`GetRecoveryPointRestoreMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `RecoveryPointArn` | string | uri | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `BackupVaultAccountId` | string | query `backupVaultAccountId` | no | pattern `^[0-9]{12}$` | The account ID of the specified backup vault. |

Response (`GetRecoveryPointRestoreMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultArn` | string | body |  | An ARN that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `RecoveryPointArn` | string | body |  | An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `RestoreMetadata` | map<string, string> | body | sensitive | The set of metadata key-value pairs that describe the original configuration of the backed-up resource. These values vary depending on the service that is being restored. |
| `ResourceType` | string | body | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The resource type of the recovery point. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetRestoreJobMetadata`

- This request returns the metadata for the specified restore job.
- HTTP: `GET /restore-jobs/{RestoreJobId}/metadata` (success 200)
- CLI: `aws backup get-restore-job-metadata`
- boto3: `get_restore_job_metadata` (client `backup`)
- IAM actions: `backup:GetRestoreJobMetadata`

Request (`GetRestoreJobMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RestoreJobId` | string | uri | yes |  | This is a unique identifier of a restore job within Backup. |

Response (`GetRestoreJobMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RestoreJobId` | string | body |  | This is a unique identifier of a restore job within Backup. |
| `Metadata` | map<string, string> | body | sensitive | This contains the metadata of the specified backup job. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetRestoreTestingInferredMetadata`

- This request returns the minimal required set of metadata needed to start a restore job with secure default settings. `BackupVaultName` and `RecoveryPointArn` are required parameters. `BackupVaultAccountId` is an optional parameter.
- HTTP: `GET /restore-testing/inferred-metadata` (success 200)
- CLI: `aws backup get-restore-testing-inferred-metadata`
- boto3: `get_restore_testing_inferred_metadata` (client `backup`)
- IAM actions: `backup:GetRestoreTestingInferredMetadata`

Request (`GetRestoreTestingInferredMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultAccountId` | string | query `BackupVaultAccountId` | no |  | The account ID of the specified backup vault. |
| `BackupVaultName` | string | query `BackupVaultName` | yes |  | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web ServicesRegion where they are created. They consist of letters, numbers, and hyphens. |
| `RecoveryPointArn` | string | query `RecoveryPointArn` | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |

Response (`GetRestoreTestingInferredMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InferredMetadata` | map<string, string> | body |  | This is a string map of the metadata inferred from the request. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetRestoreTestingPlan`

- Returns `RestoreTestingPlan` details for the specified `RestoreTestingPlanName`. The details are the body of a restore testing plan in JSON format, in addition to plan metadata.
- HTTP: `GET /restore-testing/plans/{RestoreTestingPlanName}` (success 200)
- CLI: `aws backup get-restore-testing-plan`
- boto3: `get_restore_testing_plan` (client `backup`)
- IAM actions: `backup:GetRestoreTestingPlan`

Request (`GetRestoreTestingPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RestoreTestingPlanName` | string | uri | yes |  | Required unique name of the restore testing plan. |

Response (`GetRestoreTestingPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RestoreTestingPlan` | [RestoreTestingPlanForGet](shapes-1.md#restoretestingplanforget) | body |  | Specifies the body of a restore testing plan. Includes `RestoreTestingPlanName`. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetRestoreTestingSelection`

- Returns RestoreTestingSelection, which displays resources and elements of the restore testing plan.
- HTTP: `GET /restore-testing/plans/{RestoreTestingPlanName}/selections/{RestoreTestingSelectionName}` (success 200)
- CLI: `aws backup get-restore-testing-selection`
- boto3: `get_restore_testing_selection` (client `backup`)
- IAM actions: `backup:GetRestoreTestingSelection`

Request (`GetRestoreTestingSelectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RestoreTestingPlanName` | string | uri | yes |  | Required unique name of the restore testing plan. |
| `RestoreTestingSelectionName` | string | uri | yes |  | Required unique name of the restore testing selection. |

Response (`GetRestoreTestingSelectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RestoreTestingSelection` | [RestoreTestingSelectionForGet](shapes-1.md#restoretestingselectionforget) | body |  | Unique name of the restore testing selection. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetSupportedResourceTypes`

- Returns the Amazon Web Services resource types supported by Backup.
- HTTP: `GET /supported-resource-types` (success 200)
- CLI: `aws backup get-supported-resource-types`
- boto3: `get_supported_resource_types` (client `backup`)
- IAM actions: `backup:GetSupportedResourceTypes`

Request: none

Response (`GetSupportedResourceTypesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceTypes` | list<string> | body |  | Contains a string with the supported Amazon Web Services resource types:<br>- `Aurora` for Amazon Aurora<br>- `CloudFormation` for CloudFormation<br>- `DocumentDB` for Amazon DocumentDB (with MongoDB compatibility)<br>- `DynamoDB` for Amazon DynamoDB<br>- `EBS` for Amazon Elastic Block Store<br>- `EC2` for Amazon Elastic Compute Cloud<br>- `EFS` for Amazon Elastic File System<br>- `EKS` for Amazon Elastic Kubernetes Service<br>- `FSx` for Amazon FSx<br>- `Neptune` for Amazon Neptune<br>- `RDS` for Amazon Relational Database Service<br>- `Redshift` for Amazon Redshift<br>- `S3` for Amazon Simple Storage Service (Amazon S3)<br>- `SAP HANA on Amazon EC2` for SAP HANA databases on Amazon Elastic Compute Cloud instances<br>- `Storage Gateway` for Storage Gateway<br>- `Timestream` for Amazon Timestream<br>- `VirtualMachine` for VMware virtual machines |

Errors: [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetTieringConfiguration`

- Returns `TieringConfiguration` details for the specified `TieringConfigurationName`. The details are the body of a tiering configuration in JSON format, in addition to configuration metadata.
- HTTP: `GET /tiering-configurations/{TieringConfigurationName}` (success 200)
- CLI: `aws backup get-tiering-configuration`
- boto3: `get_tiering_configuration` (client `backup`)
- IAM actions: `backup:GetTieringConfiguration`
- Idempotent

Request (`GetTieringConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TieringConfigurationName` | string | uri | yes | pattern `^[a-zA-Z0-9_]{1,200}$` | The unique name of a tiering configuration. |

Response (`GetTieringConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TieringConfiguration` | [TieringConfiguration](shapes-2.md#tieringconfiguration) | body |  | Specifies the body of a tiering configuration. Includes `TieringConfigurationName`. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListBackupAccessPoints`

- Returns a list of the backup access points in your account and Region.
- HTTP: `GET /backup-access-point` (success 200)
- CLI: `aws backup list-backup-access-points`
- boto3: `list_backup_access_points` (client `backup`)
- IAM actions: `backup:ListBackupAccessPoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BackupAccessPoints`, pageSize `MaxResults`
- Read-only

Request (`ListBackupAccessPointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..100; model default `100` | The maximum number of items to be returned. |
| `NextToken` | string | query `NextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Response (`ListBackupAccessPointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupAccessPoints` | list<[ListAccessPointsMember](shapes-1.md#listaccesspointsmember)> | body |  | A list of backup access points, each containing metadata such as its name, ARN, status, and associated recovery point. |
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListBackupAccessPointsByRecoveryPoint`

- Returns the backup access points associated with the specified recovery point.<br>If you own the recovery point and have shared it with other accounts, the response includes backup access points created by those accounts.
- HTTP: `POST /backup-access-point/recovery-point/{RecoveryPointArn}` (success 200)
- CLI: `aws backup list-backup-access-points-by-recovery-point`
- boto3: `list_backup_access_points_by_recovery_point` (client `backup`)
- IAM actions: `backup:ListBackupAccessPointsByRecoveryPoint`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BackupAccessPoints`, pageSize `MaxResults`
- Read-only

Request (`ListBackupAccessPointsByRecoveryPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..100; model default `100` | The maximum number of items to be returned. |
| `NextToken` | string | query `NextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `RecoveryPointArn` | string | uri | yes | pattern `^(arn:aws[a-z-]*:[a-z-\d]+:[a-z-\d]+:).+$` | The Amazon Resource Name (ARN) of the recovery point whose backup access points you want to list. |

Response (`ListBackupAccessPointsByRecoveryPointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupAccessPoints` | list<[ListAccessPointsMember](shapes-1.md#listaccesspointsmember)> | body |  | A list of backup access points, each containing metadata such as its name, ARN, status, and associated recovery point. |
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListBackupAccessPointsByResource`

- Returns the backup access points associated with the specified resource, such as an Amazon S3 bucket.
- HTTP: `POST /backup-access-point/resource/{ResourceArn}` (success 200)
- CLI: `aws backup list-backup-access-points-by-resource`
- boto3: `list_backup_access_points_by_resource` (client `backup`)
- IAM actions: `backup:ListBackupAccessPointsByResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BackupAccessPoints`, pageSize `MaxResults`
- Read-only

Request (`ListBackupAccessPointsByResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..100; model default `100` | The maximum number of items to be returned. |
| `NextToken` | string | query `NextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `ResourceArn` | string | uri | yes | pattern `^(arn:aws[a-z-]*:[a-z-\d]+:).+$` | The Amazon Resource Name (ARN) of the resource whose backup access points you want to list. |

Response (`ListBackupAccessPointsByResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupAccessPoints` | list<[ListAccessPointsMember](shapes-1.md#listaccesspointsmember)> | body |  | A list of backup access points, each containing metadata such as its name, ARN, status, and associated recovery point. |
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListBackupJobSummaries`

- This is a request for a summary of backup jobs created or running within the most recent 14 days. You can include parameters AccountID, State, ResourceType, MessageCategory, AggregationPeriod, MaxResults, or NextToken to filter results.<br>This request returns a summary that contains Region, Account, State, ResourceType, MessageCategory, StartTime, EndTime, and Count of included jobs.
- HTTP: `GET /audit/backup-job-summaries` (success 200)
- CLI: `aws backup list-backup-job-summaries`
- boto3: `list_backup_job_summaries` (client `backup`)
- IAM actions: `backup:ListBackupJobSummaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListBackupJobSummariesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | query `AccountId` | no | pattern `^[0-9]{12}$` | Returns the job count for the specified account.<br>If the request is sent from a member account or an account not part of Amazon Web Services Organizations, jobs within requestor's account will be returned.<br>Root, admin, and delegated administrator accounts can use the value ANY to return job counts from every account in the organization.<br>`AGGREGATE_ALL` aggregates job counts from all accounts within the authenticated organization, then returns the sum. |
| `State` | [BackupJobStatus](shapes-1.md#backupjobstatus) | query `State` | no |  | This parameter returns the job count for jobs with the specified state.<br>The the value ANY returns count of all states.<br>`AGGREGATE_ALL` aggregates job counts for all states and returns the sum.<br>`Completed with issues` is a status found only in the Backup console. For API, this status refers to jobs with a state of `COMPLETED` and a `MessageCategory` with a value other than `SUCCESS`; that is, the status is completed but comes with a status message. To obtain the job count for `Completed with issues`, run two GET requests, and subtract the second, smaller number:<br>GET /audit/backup-job-summaries?AggregationPeriod=FOURTEEN_DAYS&State=COMPLETED<br>GET /audit/backup-job-summaries?AggregationPeriod=FOURTEEN_DAYS&MessageCategory=SUCCESS&State=COMPLETED |
| `ResourceType` | string | query `ResourceType` | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | Returns the job count for the specified resource type. Use request `GetSupportedResourceTypes` to obtain strings for supported resource types.<br>The the value ANY returns count of all resource types.<br>`AGGREGATE_ALL` aggregates job counts for all resource types and returns the sum.<br>The type of Amazon Web Services resource to be backed up; for example, an Amazon Elastic Block Store (Amazon EBS) volume or an Amazon Relational Database Service (Amazon RDS) database. |
| `MessageCategory` | string | query `MessageCategory` | no |  | This parameter returns the job count for the specified message category.<br>Example accepted strings include `AccessDenied`, `Success`, and `InvalidParameters`. See [Monitoring](https://docs.aws.amazon.com/aws-backup/latest/devguide/monitoring.html) for a list of accepted MessageCategory strings.<br>The the value ANY returns count of all message categories.<br>`AGGREGATE_ALL` aggregates job counts for all message categories and returns the sum. |
| `AggregationPeriod` | [AggregationPeriod](shapes-1.md#aggregationperiod) | query `AggregationPeriod` | no |  | The period for the returned results.<br>- `ONE_DAY` - The daily job count for the prior 14 days.<br>- `SEVEN_DAYS` - The aggregated job count for the prior 7 days.<br>- `FOURTEEN_DAYS` - The aggregated job count for prior 14 days. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The maximum number of items to be returned.<br>The value is an integer. Range of accepted values is from 1 to 500. |
| `NextToken` | string | query `NextToken` | no |  | The next item following a partial list of returned resources. For example, if a request is made to return `MaxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Response (`ListBackupJobSummariesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupJobSummaries` | list<[BackupJobSummary](shapes-1.md#backupjobsummary)> | body |  | The summary information. |
| `AggregationPeriod` | string | body |  | The period for the returned results.<br>- `ONE_DAY` - The daily job count for the prior 14 days.<br>- `SEVEN_DAYS` - The aggregated job count for the prior 7 days.<br>- `FOURTEEN_DAYS` - The aggregated job count for prior 14 days. |
| `NextToken` | string | body |  | The next item following a partial list of returned resources. For example, if a request is made to return `MaxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListBackupJobs`

- Returns a list of existing backup jobs for an authenticated account for the last 30 days. For a longer period of time, consider using these [monitoring tools](https://docs.aws.amazon.com/aws-backup/latest/devguide/monitoring.html).
- HTTP: `GET /backup-jobs` (success 200)
- CLI: `aws backup list-backup-jobs`
- boto3: `list_backup_jobs` (client `backup`)
- IAM actions: `backup:ListBackupJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BackupJobs`, pageSize `MaxResults`
- Idempotent

Request (`ListBackupJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |
| `ByResourceArn` | string | query `resourceArn` | no |  | Returns only backup jobs that match the specified resource Amazon Resource Name (ARN). |
| `ByState` | [BackupJobState](shapes-1.md#backupjobstate) | query `state` | no |  | Returns only backup jobs that are in the specified state.<br>`Completed with issues` is a status found only in the Backup console. For API, this status refers to jobs with a state of `COMPLETED` and a `MessageCategory` with a value other than `SUCCESS`; that is, the status is completed but comes with a status message.<br>To obtain the job count for `Completed with issues`, run two GET requests, and subtract the second, smaller number:<br>GET /backup-jobs/?state=COMPLETED<br>GET /backup-jobs/?messageCategory=SUCCESS&state=COMPLETED |
| `ByBackupVaultName` | string | query `backupVaultName` | no | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | Returns only backup jobs that will be stored in the specified backup vault. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `ByCreatedBefore` | timestamp | query `createdBefore` | no |  | Returns only backup jobs that were created before the specified date. |
| `ByCreatedAfter` | timestamp | query `createdAfter` | no |  | Returns only backup jobs that were created after the specified date. |
| `ByResourceType` | string | query `resourceType` | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | Returns only backup jobs for the specified resources:<br>- `Aurora` for Amazon Aurora<br>- `CloudFormation` for CloudFormation<br>- `DocumentDB` for Amazon DocumentDB (with MongoDB compatibility)<br>- `DynamoDB` for Amazon DynamoDB<br>- `EBS` for Amazon Elastic Block Store<br>- `EC2` for Amazon Elastic Compute Cloud<br>- `EFS` for Amazon Elastic File System<br>- `EKS` for Amazon Elastic Kubernetes Service<br>- `FSx` for Amazon FSx<br>- `Neptune` for Amazon Neptune<br>- `RDS` for Amazon Relational Database Service<br>- `Redshift` for Amazon Redshift<br>- `S3` for Amazon Simple Storage Service (Amazon S3)<br>- `SAP HANA on Amazon EC2` for SAP HANA databases on Amazon Elastic Compute Cloud instances<br>- `Storage Gateway` for Storage Gateway<br>- `Timestream` for Amazon Timestream<br>- `VirtualMachine` for VMware virtual machines |
| `ByAccountId` | string | query `accountId` | no | pattern `^[0-9]{12}$` | The account ID to list the jobs from. Returns only backup jobs associated with the specified account ID.<br>If used from an Organizations management account, passing `*` returns all jobs across the organization. |
| `ByCompleteAfter` | timestamp | query `completeAfter` | no |  | Returns only backup jobs completed after a date expressed in Unix format and Coordinated Universal Time (UTC). |
| `ByCompleteBefore` | timestamp | query `completeBefore` | no |  | Returns only backup jobs completed before a date expressed in Unix format and Coordinated Universal Time (UTC). |
| `ByParentJobId` | string | query `parentJobId` | no |  | This is a filter to list child (nested) jobs based on parent job ID. |
| `ByMessageCategory` | string | query `messageCategory` | no |  | This is an optional parameter that can be used to filter out jobs with a MessageCategory which matches the value you input.<br>Example strings may include `AccessDenied`, `SUCCESS`, `AGGREGATE_ALL`, and `InvalidParameters`.<br>View [Monitoring](https://docs.aws.amazon.com/aws-backup/latest/devguide/monitoring.html)<br>The wildcard () returns count of all message categories.<br>`AGGREGATE_ALL` aggregates job counts for all message categories and returns the sum. |

Response (`ListBackupJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupJobs` | list<[BackupJob](shapes-1.md#backupjob)> | body |  | An array of structures containing metadata about your backup jobs returned in JSON format. |
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListBackupPlanTemplates`

- Lists the backup plan templates.
- HTTP: `GET /backup/template/plans` (success 200)
- CLI: `aws backup list-backup-plan-templates`
- boto3: `list_backup_plan_templates` (client `backup`)
- IAM actions: `backup:ListBackupPlanTemplates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BackupPlanTemplatesList`, pageSize `MaxResults`

Request (`ListBackupPlanTemplatesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to return. |

Response (`ListBackupPlanTemplatesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `BackupPlanTemplatesList` | list<[BackupPlanTemplatesListMember](shapes-1.md#backupplantemplateslistmember)> | body |  | An array of template list items containing metadata about your saved templates. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListBackupPlanVersions`

- Returns version metadata of your backup plans, including Amazon Resource Names (ARNs), backup plan IDs, creation and deletion dates, plan names, and version IDs.
- HTTP: `GET /backup/plans/{BackupPlanId}/versions` (success 200)
- CLI: `aws backup list-backup-plan-versions`
- boto3: `list_backup_plan_versions` (client `backup`)
- IAM actions: `backup:ListBackupPlanVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BackupPlanVersionsList`, pageSize `MaxResults`
- Idempotent

Request (`ListBackupPlanVersionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupPlanId` | string | uri | yes |  | Uniquely identifies a backup plan. |
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |

Response (`ListBackupPlanVersionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `BackupPlanVersionsList` | list<[BackupPlansListMember](shapes-1.md#backupplanslistmember)> | body |  | An array of version list items containing metadata about your backup plans. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListBackupPlans`

- Lists the active backup plans for the account.
- HTTP: `GET /backup/plans` (success 200)
- CLI: `aws backup list-backup-plans`
- boto3: `list_backup_plans` (client `backup`)
- IAM actions: `backup:ListBackupPlans`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BackupPlansList`, pageSize `MaxResults`
- Idempotent

Request (`ListBackupPlansInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |
| `IncludeDeleted` | boolean | query `includeDeleted` | no |  | A Boolean value with a default value of `FALSE` that returns deleted backup plans when set to `TRUE`. |

Response (`ListBackupPlansOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `BackupPlansList` | list<[BackupPlansListMember](shapes-1.md#backupplanslistmember)> | body |  | Information about the backup plans. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListBackupSelections`

- Returns an array containing metadata of the resources associated with the target backup plan.
- HTTP: `GET /backup/plans/{BackupPlanId}/selections` (success 200)
- CLI: `aws backup list-backup-selections`
- boto3: `list_backup_selections` (client `backup`)
- IAM actions: `backup:ListBackupSelections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BackupSelectionsList`, pageSize `MaxResults`
- Idempotent

Request (`ListBackupSelectionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupPlanId` | string | uri | yes |  | Uniquely identifies a backup plan. |
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |

Response (`ListBackupSelectionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `BackupSelectionsList` | list<[BackupSelectionsListMember](shapes-1.md#backupselectionslistmember)> | body |  | An array of backup selection list items containing metadata about each resource in the list. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListBackupVaults`

- Returns a list of recovery point storage containers along with information about them.
- HTTP: `GET /backup-vaults` (success 200)
- CLI: `aws backup list-backup-vaults`
- boto3: `list_backup_vaults` (client `backup`)
- IAM actions: `backup:ListBackupVaults`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BackupVaultList`, pageSize `MaxResults`
- Idempotent

Request (`ListBackupVaultsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ByVaultType` | [VaultType](shapes-2.md#vaulttype) | query `vaultType` | no |  | This parameter will sort the list of vaults by vault type. |
| `ByShared` | boolean | query `shared` | no | model default `false` | This parameter will sort the list of vaults by shared vaults. |
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |

Response (`ListBackupVaultsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultList` | list<[BackupVaultListMember](shapes-2.md#backupvaultlistmember)> | body |  | An array of backup vault list members containing vault metadata, including Amazon Resource Name (ARN), display name, creation date, number of saved recovery points, and encryption information if the resources saved in the backup vault are encrypted. |
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListCopyJobSummaries`

- This request obtains a list of copy jobs created or running within the the most recent 14 days. You can include parameters AccountID, State, ResourceType, MessageCategory, AggregationPeriod, MaxResults, or NextToken to filter results.<br>This request returns a summary that contains Region, Account, State, RestourceType, MessageCategory, StartTime, EndTime, and Count of included jobs.
- HTTP: `GET /audit/copy-job-summaries` (success 200)
- CLI: `aws backup list-copy-job-summaries`
- boto3: `list_copy_job_summaries` (client `backup`)
- IAM actions: `backup:ListCopyJobSummaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListCopyJobSummariesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | query `AccountId` | no | pattern `^[0-9]{12}$` | Returns the job count for the specified account.<br>If the request is sent from a member account or an account not part of Amazon Web Services Organizations, jobs within requestor's account will be returned.<br>Root, admin, and delegated administrator accounts can use the value ANY to return job counts from every account in the organization.<br>`AGGREGATE_ALL` aggregates job counts from all accounts within the authenticated organization, then returns the sum. |
| `State` | [CopyJobStatus](shapes-1.md#copyjobstatus) | query `State` | no |  | This parameter returns the job count for jobs with the specified state.<br>The the value ANY returns count of all states.<br>`AGGREGATE_ALL` aggregates job counts for all states and returns the sum. |
| `ResourceType` | string | query `ResourceType` | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | Returns the job count for the specified resource type. Use request `GetSupportedResourceTypes` to obtain strings for supported resource types.<br>The the value ANY returns count of all resource types.<br>`AGGREGATE_ALL` aggregates job counts for all resource types and returns the sum.<br>The type of Amazon Web Services resource to be backed up; for example, an Amazon Elastic Block Store (Amazon EBS) volume or an Amazon Relational Database Service (Amazon RDS) database. |
| `MessageCategory` | string | query `MessageCategory` | no |  | This parameter returns the job count for the specified message category.<br>Example accepted strings include `AccessDenied`, `Success`, and `InvalidParameters`. See [Monitoring](https://docs.aws.amazon.com/aws-backup/latest/devguide/monitoring.html) for a list of accepted MessageCategory strings.<br>The the value ANY returns count of all message categories.<br>`AGGREGATE_ALL` aggregates job counts for all message categories and returns the sum. |
| `AggregationPeriod` | [AggregationPeriod](shapes-1.md#aggregationperiod) | query `AggregationPeriod` | no |  | The period for the returned results.<br>- `ONE_DAY` - The daily job count for the prior 14 days.<br>- `SEVEN_DAYS` - The aggregated job count for the prior 7 days.<br>- `FOURTEEN_DAYS` - The aggregated job count for prior 14 days. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | This parameter sets the maximum number of items to be returned.<br>The value is an integer. Range of accepted values is from 1 to 500. |
| `NextToken` | string | query `NextToken` | no |  | The next item following a partial list of returned resources. For example, if a request is made to return `MaxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Response (`ListCopyJobSummariesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CopyJobSummaries` | list<[CopyJobSummary](shapes-1.md#copyjobsummary)> | body |  | This return shows a summary that contains Region, Account, State, ResourceType, MessageCategory, StartTime, EndTime, and Count of included jobs. |
| `AggregationPeriod` | string | body |  | The period for the returned results.<br>- `ONE_DAY` - The daily job count for the prior 14 days.<br>- `SEVEN_DAYS` - The aggregated job count for the prior 7 days.<br>- `FOURTEEN_DAYS` - The aggregated job count for prior 14 days. |
| `NextToken` | string | body |  | The next item following a partial list of returned resources. For example, if a request is made to return `MaxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListCopyJobs`

- Returns metadata about your copy jobs.
- HTTP: `GET /copy-jobs` (success 200)
- CLI: `aws backup list-copy-jobs`
- boto3: `list_copy_jobs` (client `backup`)
- IAM actions: `backup:ListCopyJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CopyJobs`, pageSize `MaxResults`

Request (`ListCopyJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return MaxResults number of items, NextToken allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |
| `ByResourceArn` | string | query `resourceArn` | no |  | Returns only copy jobs that match the specified resource Amazon Resource Name (ARN). |
| `ByState` | [CopyJobState](shapes-1.md#copyjobstate) | query `state` | no |  | Returns only copy jobs that are in the specified state. |
| `ByCreatedBefore` | timestamp | query `createdBefore` | no |  | Returns only copy jobs that were created before the specified date. |
| `ByCreatedAfter` | timestamp | query `createdAfter` | no |  | Returns only copy jobs that were created after the specified date. |
| `ByResourceType` | string | query `resourceType` | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | Returns only backup jobs for the specified resources:<br>- `Aurora` for Amazon Aurora<br>- `CloudFormation` for CloudFormation<br>- `DocumentDB` for Amazon DocumentDB (with MongoDB compatibility)<br>- `DynamoDB` for Amazon DynamoDB<br>- `EBS` for Amazon Elastic Block Store<br>- `EC2` for Amazon Elastic Compute Cloud<br>- `EFS` for Amazon Elastic File System<br>- `EKS` for Amazon Elastic Kubernetes Service<br>- `FSx` for Amazon FSx<br>- `Neptune` for Amazon Neptune<br>- `RDS` for Amazon Relational Database Service<br>- `Redshift` for Amazon Redshift<br>- `S3` for Amazon Simple Storage Service (Amazon S3)<br>- `SAP HANA on Amazon EC2` for SAP HANA databases on Amazon Elastic Compute Cloud instances<br>- `Storage Gateway` for Storage Gateway<br>- `Timestream` for Amazon Timestream<br>- `VirtualMachine` for VMware virtual machines |
| `ByDestinationVaultArn` | string | query `destinationVaultArn` | no |  | An Amazon Resource Name (ARN) that uniquely identifies a source backup vault to copy from; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `ByAccountId` | string | query `accountId` | no | pattern `^[0-9]{12}$` | The account ID to list the jobs from. Returns only copy jobs associated with the specified account ID. |
| `ByCompleteBefore` | timestamp | query `completeBefore` | no |  | Returns only copy jobs completed before a date expressed in Unix format and Coordinated Universal Time (UTC). |
| `ByCompleteAfter` | timestamp | query `completeAfter` | no |  | Returns only copy jobs completed after a date expressed in Unix format and Coordinated Universal Time (UTC). |
| `ByParentJobId` | string | query `parentJobId` | no |  | This is a filter to list child (nested) jobs based on parent job ID. |
| `ByMessageCategory` | string | query `messageCategory` | no |  | This is an optional parameter that can be used to filter out jobs with a MessageCategory which matches the value you input.<br>Example strings may include `AccessDenied`, `SUCCESS`, `AGGREGATE_ALL`, and `INVALIDPARAMETERS`.<br>View [Monitoring](https://docs.aws.amazon.com/aws-backup/latest/devguide/monitoring.html) for a list of accepted strings.<br>The the value ANY returns count of all message categories.<br>`AGGREGATE_ALL` aggregates job counts for all message categories and returns the sum. |
| `BySourceRecoveryPointArn` | string | query `sourceRecoveryPointArn` | no |  | Filters copy jobs by the specified source recovery point ARN. |

Response (`ListCopyJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CopyJobs` | list<[CopyJob](shapes-1.md#copyjob)> | body |  | An array of structures containing metadata about your copy jobs returned in JSON format. |
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return MaxResults number of items, NextToken allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListFrameworks`

- Returns a list of all frameworks for an Amazon Web Services account and Amazon Web Services Region.
- HTTP: `GET /audit/frameworks` (success 200)
- CLI: `aws backup list-frameworks`
- boto3: `list_frameworks` (client `backup`)
- IAM actions: `backup:ListFrameworks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListFrameworksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The number of desired results from 1 to 1000. Optional. If unspecified, the query will return 1 MB of data. |
| `NextToken` | string | query `NextToken` | no |  | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListFrameworksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Frameworks` | list<[Framework](shapes-1.md#framework)> | body |  | The frameworks with details for each framework, including the framework name, Amazon Resource Name (ARN), description, number of controls, creation time, and deployment status. |
| `NextToken` | string | body |  | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListIndexedRecoveryPoints`

- This operation returns a list of recovery points that have an associated index, belonging to the specified account.<br>Optional parameters you can include are: MaxResults; NextToken; SourceResourceArns; CreatedBefore; CreatedAfter; and ResourceType.
- HTTP: `GET /indexes/recovery-point` (success 200)
- CLI: `aws backup list-indexed-recovery-points`
- boto3: `list_indexed_recovery_points` (client `backup`)
- IAM actions: `backup:ListIndexedRecoveryPoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IndexedRecoveryPoints`, pageSize `MaxResults`
- Idempotent

Request (`ListIndexedRecoveryPointsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned recovery points.<br>For example, if a request is made to return `MaxResults` number of indexed recovery points, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of resource list items to be returned. |
| `SourceResourceArn` | string | query `sourceResourceArn` | no |  | A string of the Amazon Resource Name (ARN) that uniquely identifies the source resource. |
| `CreatedBefore` | timestamp | query `createdBefore` | no |  | Returns only indexed recovery points that were created before the specified date. |
| `CreatedAfter` | timestamp | query `createdAfter` | no |  | Returns only indexed recovery points that were created after the specified date. |
| `ResourceType` | string | query `resourceType` | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | Returns a list of indexed recovery points for the specified resource type(s).<br>Accepted values include:<br>- `EBS` for Amazon Elastic Block Store<br>- `S3` for Amazon Simple Storage Service (Amazon S3) |
| `IndexStatus` | [IndexStatus](shapes-1.md#indexstatus) | query `indexStatus` | no |  | Include this parameter to filter the returned list by the indicated statuses.<br>Accepted values: `PENDING` \| `ACTIVE` \| `FAILED` \| `DELETING`<br>A recovery point with an index that has the status of `ACTIVE` can be included in a search. |

Response (`ListIndexedRecoveryPointsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IndexedRecoveryPoints` | list<[IndexedRecoveryPoint](shapes-1.md#indexedrecoverypoint)> | body |  | This is a list of recovery points that have an associated index, belonging to the specified account. |
| `NextToken` | string | body |  | The next item following a partial list of returned recovery points.<br>For example, if a request is made to return `MaxResults` number of indexed recovery points, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListLegalHolds`

- This action returns metadata about active and previous legal holds.
- HTTP: `GET /legal-holds` (success 200)
- CLI: `aws backup list-legal-holds`
- boto3: `list_legal_holds` (client `backup`)
- IAM actions: `backup:ListLegalHolds`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LegalHolds`, pageSize `MaxResults`
- Idempotent

Request (`ListLegalHoldsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned resources. For example, if a request is made to return `MaxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of resource list items to be returned. |

Response (`ListLegalHoldsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The next item following a partial list of returned resources. For example, if a request is made to return `MaxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `LegalHolds` | list<[LegalHold](shapes-1.md#legalhold)> | body |  | This is an array of returned legal holds, both active and previous. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListProtectedResources`

- Returns an array of resources with recovery points created by Backup (regardless of the recovery point's [status](https://docs.aws.amazon.com/aws-backup/latest/devguide/API_DescribeRecoveryPoint.html#Backup-DescribeRecoveryPoint-response-Status)), including the time the resource was saved, an Amazon Resource Name (ARN) of the resource, and a resource type.
- HTTP: `GET /resources` (success 200)
- CLI: `aws backup list-protected-resources`
- boto3: `list_protected_resources` (client `backup`)
- IAM actions: `backup:ListProtectedResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Results`, pageSize `MaxResults`
- Idempotent

Request (`ListProtectedResourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |

Response (`ListProtectedResourcesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Results` | list<[ProtectedResource](shapes-1.md#protectedresource)> | body |  | An array of resources successfully backed up by Backup including the time the resource was saved, an Amazon Resource Name (ARN) of the resource, and a resource type. |
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListProtectedResourcesByBackupVault`

- This request lists the protected resources corresponding to each backup vault.
- HTTP: `GET /backup-vaults/{BackupVaultName}/resources` (success 200)
- CLI: `aws backup list-protected-resources-by-backup-vault`
- boto3: `list_protected_resources_by_backup_vault` (client `backup`)
- IAM actions: `backup:ListProtectedResourcesByBackupVault`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Results`, pageSize `MaxResults`

Request (`ListProtectedResourcesByBackupVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The list of protected resources by backup vault within the vault(s) you specify by name. |
| `BackupVaultAccountId` | string | query `backupVaultAccountId` | no | pattern `^[0-9]{12}$` | The list of protected resources by backup vault within the vault(s) you specify by account ID. |
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |

Response (`ListProtectedResourcesByBackupVaultOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Results` | list<[ProtectedResource](shapes-1.md#protectedresource)> | body |  | These are the results returned for the request ListProtectedResourcesByBackupVault. |
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListRecoveryPointsByBackupVault`

- Returns detailed information about the recovery points stored in a backup vault.
- HTTP: `GET /backup-vaults/{BackupVaultName}/recovery-points` (success 200)
- CLI: `aws backup list-recovery-points-by-backup-vault`
- boto3: `list_recovery_points_by_backup_vault` (client `backup`)
- IAM actions: `backup:ListRecoveryPointsByBackupVault`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RecoveryPoints`, pageSize `MaxResults`
- Idempotent

Request (`ListRecoveryPointsByBackupVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created.<br>Note:<br>Backup vault name might not be available when a supported service creates the backup. |
| `BackupVaultAccountId` | string | query `backupVaultAccountId` | no | pattern `^[0-9]{12}$` | This parameter will sort the list of recovery points by account ID. |
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |
| `ByResourceArn` | string | query `resourceArn` | no |  | Returns only recovery points that match the specified resource Amazon Resource Name (ARN). |
| `ByResourceType` | string | query `resourceType` | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | Returns only recovery points that match the specified resource type(s):<br>- `Aurora` for Amazon Aurora<br>- `CloudFormation` for CloudFormation<br>- `DocumentDB` for Amazon DocumentDB (with MongoDB compatibility)<br>- `DynamoDB` for Amazon DynamoDB<br>- `EBS` for Amazon Elastic Block Store<br>- `EC2` for Amazon Elastic Compute Cloud<br>- `EFS` for Amazon Elastic File System<br>- `EKS` for Amazon Elastic Kubernetes Service<br>- `FSx` for Amazon FSx<br>- `Neptune` for Amazon Neptune<br>- `RDS` for Amazon Relational Database Service<br>- `Redshift` for Amazon Redshift<br>- `S3` for Amazon Simple Storage Service (Amazon S3)<br>- `SAP HANA on Amazon EC2` for SAP HANA databases on Amazon Elastic Compute Cloud instances<br>- `Storage Gateway` for Storage Gateway<br>- `Timestream` for Amazon Timestream<br>- `VirtualMachine` for VMware virtual machines |
| `ByBackupPlanId` | string | query `backupPlanId` | no |  | Returns only recovery points that match the specified backup plan ID. |
| `ByCreatedBefore` | timestamp | query `createdBefore` | no |  | Returns only recovery points that were created before the specified timestamp. |
| `ByCreatedAfter` | timestamp | query `createdAfter` | no |  | Returns only recovery points that were created after the specified timestamp. |
| `ByParentRecoveryPointArn` | string | query `parentRecoveryPointArn` | no |  | This returns only recovery points that match the specified parent (composite) recovery point Amazon Resource Name (ARN). |

Response (`ListRecoveryPointsByBackupVaultOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `RecoveryPoints` | list<[RecoveryPointByBackupVault](shapes-2.md#recoverypointbybackupvault)> | body |  | An array of objects that contain detailed information about recovery points saved in a backup vault. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListRecoveryPointsByLegalHold`

- This action returns recovery point ARNs (Amazon Resource Names) of the specified legal hold.
- HTTP: `GET /legal-holds/{LegalHoldId}/recovery-points` (success 200)
- CLI: `aws backup list-recovery-points-by-legal-hold`
- boto3: `list_recovery_points_by_legal_hold` (client `backup`)
- IAM actions: `backup:ListRecoveryPointsByLegalHold`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RecoveryPoints`, pageSize `MaxResults`
- Idempotent

Request (`ListRecoveryPointsByLegalHoldInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LegalHoldId` | string | uri | yes |  | The ID of the legal hold. |
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned resources. For example, if a request is made to return `MaxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of resource list items to be returned. |

Response (`ListRecoveryPointsByLegalHoldOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RecoveryPoints` | list<[RecoveryPointMember](shapes-1.md#recoverypointmember)> | body |  | The recovery points. |
| `NextToken` | string | body |  | The next item following a partial list of returned resources. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListRecoveryPointsByResource`

- The information about the recovery points of the type specified by a resource Amazon Resource Name (ARN).<br>Note:<br>For Amazon EFS and Amazon EC2, this action only lists recovery points created by Backup.
- HTTP: `GET /resources/{ResourceArn}/recovery-points` (success 200)
- CLI: `aws backup list-recovery-points-by-resource`
- boto3: `list_recovery_points_by_resource` (client `backup`)
- IAM actions: `backup:ListRecoveryPointsByResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RecoveryPoints`, pageSize `MaxResults`
- Idempotent

Request (`ListRecoveryPointsByResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | An ARN that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned.<br>Note:<br>Amazon RDS requires a value of at least 20. |
| `ManagedByAWSBackupOnly` | boolean | query `managedByAWSBackupOnly` | no | model default `false` | This attribute filters recovery points based on ownership.<br>If this is set to `TRUE`, the response will contain recovery points associated with the selected resources that are managed by Backup.<br>If this is set to `FALSE`, the response will contain all recovery points associated with the selected resource, except for EBS snapshots copied within the same Region and account.<br>Type: Boolean |

Response (`ListRecoveryPointsByResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `RecoveryPoints` | list<[RecoveryPointByResource](shapes-2.md#recoverypointbyresource)> | body |  | An array of objects that contain detailed information about recovery points of the specified resource type.<br>Note:<br>Only Amazon EFS and Amazon EC2 recovery points return BackupVaultName. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListReportJobs`

- Returns details about your report jobs.
- HTTP: `GET /audit/report-jobs` (success 200)
- CLI: `aws backup list-report-jobs`
- boto3: `list_report_jobs` (client `backup`)
- IAM actions: `backup:ListReportJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListReportJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ByReportPlanName` | string | query `ReportPlanName` | no | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | Returns only report jobs with the specified report plan name. |
| `ByCreationBefore` | timestamp | query `CreationBefore` | no |  | Returns only report jobs that were created before the date and time specified in Unix format and Coordinated Universal Time (UTC). For example, the value 1516925490 represents Friday, January 26, 2018 12:11:30 AM. |
| `ByCreationAfter` | timestamp | query `CreationAfter` | no |  | Returns only report jobs that were created after the date and time specified in Unix format and Coordinated Universal Time (UTC). For example, the value 1516925490 represents Friday, January 26, 2018 12:11:30 AM. |
| `ByStatus` | string | query `Status` | no |  | Returns only report jobs that are in the specified status. The statuses are:<br>`CREATED \| RUNNING \| COMPLETED \| FAILED \| COMPLETED_WITH_ISSUES`<br>Please note that only scanning jobs finish with state completed with issues. For backup jobs this is a console interpretation of a job that finishes in completed state and has a status message. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The number of desired results from 1 to 1000. Optional. If unspecified, the query will return 1 MB of data. |
| `NextToken` | string | query `NextToken` | no |  | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListReportJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReportJobs` | list<[ReportJob](shapes-1.md#reportjob)> | body |  | Details about your report jobs in JSON format. |
| `NextToken` | string | body |  | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListReportPlans`

- Returns a list of your report plans. For detailed information about a single report plan, use `DescribeReportPlan`.
- HTTP: `GET /audit/report-plans` (success 200)
- CLI: `aws backup list-report-plans`
- boto3: `list_report_plans` (client `backup`)
- IAM actions: `backup:ListReportPlans`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListReportPlansInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The number of desired results from 1 to 1000. Optional. If unspecified, the query will return 1 MB of data. |
| `NextToken` | string | query `NextToken` | no |  | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListReportPlansOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReportPlans` | list<[ReportPlan](shapes-1.md#reportplan)> | body |  | The report plans with detailed information for each plan. This information includes the Amazon Resource Name (ARN), report plan name, description, settings, delivery channel, deployment status, creation time, and last times the report plan attempted to and successfully ran. |
| `NextToken` | string | body |  | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListRestoreAccessBackupVaults`

- Returns a list of restore access backup vaults associated with a specified backup vault.
- HTTP: `GET /logically-air-gapped-backup-vaults/{BackupVaultName}/restore-access-backup-vaults` (success 200)
- CLI: `aws backup list-restore-access-backup-vaults`
- boto3: `list_restore_access_backup_vaults` (client `backup`)
- IAM actions: `backup:ListRestoreAccessBackupVaults`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RestoreAccessBackupVaults`, pageSize `MaxResults`

Request (`ListRestoreAccessBackupVaultsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of the backup vault for which to list associated restore access backup vaults. |
| `NextToken` | string | query `nextToken` | no |  | The pagination token from a previous request to retrieve the next set of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to return in the response. |

Response (`ListRestoreAccessBackupVaultsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The pagination token to use in a subsequent request to retrieve the next set of results. |
| `RestoreAccessBackupVaults` | list<[RestoreAccessBackupVaultListMember](shapes-2.md#restoreaccessbackupvaultlistmember)> | body |  | A list of restore access backup vaults associated with the specified backup vault. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListRestoreJobSummaries`

- This request obtains a summary of restore jobs created or running within the the most recent 14 days. You can include parameters AccountID, State, ResourceType, AggregationPeriod, MaxResults, or NextToken to filter results.<br>This request returns a summary that contains Region, Account, State, RestourceType, MessageCategory, StartTime, EndTime, and Count of included jobs.
- HTTP: `GET /audit/restore-job-summaries` (success 200)
- CLI: `aws backup list-restore-job-summaries`
- boto3: `list_restore_job_summaries` (client `backup`)
- IAM actions: `backup:ListRestoreJobSummaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListRestoreJobSummariesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | query `AccountId` | no | pattern `^[0-9]{12}$` | Returns the job count for the specified account.<br>If the request is sent from a member account or an account not part of Amazon Web Services Organizations, jobs within requestor's account will be returned.<br>Root, admin, and delegated administrator accounts can use the value ANY to return job counts from every account in the organization.<br>`AGGREGATE_ALL` aggregates job counts from all accounts within the authenticated organization, then returns the sum. |
| `State` | [RestoreJobState](shapes-1.md#restorejobstate) | query `State` | no |  | This parameter returns the job count for jobs with the specified state.<br>The the value ANY returns count of all states.<br>`AGGREGATE_ALL` aggregates job counts for all states and returns the sum. |
| `ResourceType` | string | query `ResourceType` | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | Returns the job count for the specified resource type. Use request `GetSupportedResourceTypes` to obtain strings for supported resource types.<br>The the value ANY returns count of all resource types.<br>`AGGREGATE_ALL` aggregates job counts for all resource types and returns the sum.<br>The type of Amazon Web Services resource to be backed up; for example, an Amazon Elastic Block Store (Amazon EBS) volume or an Amazon Relational Database Service (Amazon RDS) database. |
| `AggregationPeriod` | [AggregationPeriod](shapes-1.md#aggregationperiod) | query `AggregationPeriod` | no |  | The period for the returned results.<br>- `ONE_DAY` - The daily job count for the prior 14 days.<br>- `SEVEN_DAYS` - The aggregated job count for the prior 7 days.<br>- `FOURTEEN_DAYS` - The aggregated job count for prior 14 days. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | This parameter sets the maximum number of items to be returned.<br>The value is an integer. Range of accepted values is from 1 to 500. |
| `NextToken` | string | query `NextToken` | no |  | The next item following a partial list of returned resources. For example, if a request is made to return `MaxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Response (`ListRestoreJobSummariesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RestoreJobSummaries` | list<[RestoreJobSummary](shapes-1.md#restorejobsummary)> | body |  | This return contains a summary that contains Region, Account, State, ResourceType, MessageCategory, StartTime, EndTime, and Count of included jobs. |
| `AggregationPeriod` | string | body |  | The period for the returned results.<br>- `ONE_DAY` - The daily job count for the prior 14 days.<br>- `SEVEN_DAYS` - The aggregated job count for the prior 7 days.<br>- `FOURTEEN_DAYS` - The aggregated job count for prior 14 days. |
| `NextToken` | string | body |  | The next item following a partial list of returned resources. For example, if a request is made to return `MaxResults` number of resources, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListRestoreJobs`

- Returns a list of jobs that Backup initiated to restore a saved resource, including details about the recovery process.
- HTTP: `GET /restore-jobs` (success 200)
- CLI: `aws backup list-restore-jobs`
- boto3: `list_restore_jobs` (client `backup`)
- IAM actions: `backup:ListRestoreJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RestoreJobs`, pageSize `MaxResults`
- Idempotent

Request (`ListRestoreJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |
| `ByAccountId` | string | query `accountId` | no | pattern `^[0-9]{12}$` | The account ID to list the jobs from. Returns only restore jobs associated with the specified account ID. |
| `ByResourceType` | string | query `resourceType` | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | Include this parameter to return only restore jobs for the specified resources:<br>- `Aurora` for Amazon Aurora<br>- `CloudFormation` for CloudFormation<br>- `DocumentDB` for Amazon DocumentDB (with MongoDB compatibility)<br>- `DynamoDB` for Amazon DynamoDB<br>- `EBS` for Amazon Elastic Block Store<br>- `EC2` for Amazon Elastic Compute Cloud<br>- `EFS` for Amazon Elastic File System<br>- `EKS` for Amazon Elastic Kubernetes Service<br>- `FSx` for Amazon FSx<br>- `Neptune` for Amazon Neptune<br>- `RDS` for Amazon Relational Database Service<br>- `Redshift` for Amazon Redshift<br>- `S3` for Amazon Simple Storage Service (Amazon S3)<br>- `SAP HANA on Amazon EC2` for SAP HANA databases on Amazon Elastic Compute Cloud instances<br>- `Storage Gateway` for Storage Gateway<br>- `Timestream` for Amazon Timestream<br>- `VirtualMachine` for VMware virtual machines |
| `ByCreatedBefore` | timestamp | query `createdBefore` | no |  | Returns only restore jobs that were created before the specified date. |
| `ByCreatedAfter` | timestamp | query `createdAfter` | no |  | Returns only restore jobs that were created after the specified date. |
| `ByStatus` | [RestoreJobStatus](shapes-1.md#restorejobstatus) | query `status` | no |  | Returns only restore jobs associated with the specified job status. |
| `ByCompleteBefore` | timestamp | query `completeBefore` | no |  | Returns only copy jobs completed before a date expressed in Unix format and Coordinated Universal Time (UTC). |
| `ByCompleteAfter` | timestamp | query `completeAfter` | no |  | Returns only copy jobs completed after a date expressed in Unix format and Coordinated Universal Time (UTC). |
| `ByRestoreTestingPlanArn` | string | query `restoreTestingPlanArn` | no |  | This returns only restore testing jobs that match the specified resource Amazon Resource Name (ARN). |
| `ByParentJobId` | string | query `parentJobId` | no |  | This is a filter to list child (nested) restore jobs based on parent restore job ID. |

Response (`ListRestoreJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RestoreJobs` | list<[RestoreJobsListMember](shapes-1.md#restorejobslistmember)> | body |  | An array of objects that contain detailed information about jobs to restore saved resources. |
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListRestoreJobsByProtectedResource`

- This returns restore jobs that contain the specified protected resource.<br>You must include `ResourceArn`. You can optionally include `NextToken`, `ByStatus`, `MaxResults`, `ByRecoveryPointCreationDateAfter` , and `ByRecoveryPointCreationDateBefore`.
- HTTP: `GET /resources/{ResourceArn}/restore-jobs` (success 200)
- CLI: `aws backup list-restore-jobs-by-protected-resource`
- boto3: `list_restore_jobs_by_protected_resource` (client `backup`)
- IAM actions: `backup:ListRestoreJobsByProtectedResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RestoreJobs`, pageSize `MaxResults`

Request (`ListRestoreJobsByProtectedResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | Returns only restore jobs that match the specified resource Amazon Resource Name (ARN). |
| `ByStatus` | [RestoreJobStatus](shapes-1.md#restorejobstatus) | query `status` | no |  | Returns only restore jobs associated with the specified job status. |
| `ByRecoveryPointCreationDateAfter` | timestamp | query `recoveryPointCreationDateAfter` | no |  | Returns only restore jobs of recovery points that were created after the specified date. |
| `ByRecoveryPointCreationDateBefore` | timestamp | query `recoveryPointCreationDateBefore` | no |  | Returns only restore jobs of recovery points that were created before the specified date. |
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request ismade to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |

Response (`ListRestoreJobsByProtectedResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RestoreJobs` | list<[RestoreJobsListMember](shapes-1.md#restorejobslistmember)> | body |  | An array of objects that contain detailed information about jobs to restore saved resources.> |
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows youto return more items in your list starting at the location pointed to by the next token |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListRestoreTestingPlans`

- Returns a list of restore testing plans.
- HTTP: `GET /restore-testing/plans` (success 200)
- CLI: `aws backup list-restore-testing-plans`
- boto3: `list_restore_testing_plans` (client `backup`)
- IAM actions: `backup:ListRestoreTestingPlans`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RestoreTestingPlans`, pageSize `MaxResults`

Request (`ListRestoreTestingPlansInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The maximum number of items to be returned. |
| `NextToken` | string | query `NextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the nexttoken. |

Response (`ListRestoreTestingPlansOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the nexttoken. |
| `RestoreTestingPlans` | list<[RestoreTestingPlanForList](shapes-1.md#restoretestingplanforlist)> | body |  | This is a returned list of restore testing plans. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListRestoreTestingSelections`

- Returns a list of restore testing selections. Can be filtered by `MaxResults` and `RestoreTestingPlanName`.
- HTTP: `GET /restore-testing/plans/{RestoreTestingPlanName}/selections` (success 200)
- CLI: `aws backup list-restore-testing-selections`
- boto3: `list_restore_testing_selections` (client `backup`)
- IAM actions: `backup:ListRestoreTestingSelections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RestoreTestingSelections`, pageSize `MaxResults`

Request (`ListRestoreTestingSelectionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The maximum number of items to be returned. |
| `NextToken` | string | query `NextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the nexttoken. |
| `RestoreTestingPlanName` | string | uri | yes |  | Returns restore testing selections by the specified restore testing plan name. |

Response (`ListRestoreTestingSelectionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the nexttoken. |
| `RestoreTestingSelections` | list<[RestoreTestingSelectionForList](shapes-1.md#restoretestingselectionforlist)> | body |  | The returned restore testing selections associated with the restore testing plan. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListScanJobSummaries`

- This is a request for a summary of scan jobs created or running within the most recent 14 days.
- HTTP: `GET /audit/scan-job-summaries` (success 200)
- CLI: `aws backup list-scan-job-summaries`
- boto3: `list_scan_job_summaries` (client `backup`)
- IAM actions: `backup:ListScanJobSummaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScanJobSummaries`, pageSize `MaxResults`

Request (`ListScanJobSummariesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | query `AccountId` | no | pattern `^[0-9]{12}$` | Returns the job count for the specified account.<br>If the request is sent from a member account or an account not part of Amazon Web Services Organizations, jobs within requestor's account will be returned.<br>Root, admin, and delegated administrator accounts can use the value `ANY` to return job counts from every account in the organization.<br>`AGGREGATE_ALL` aggregates job counts from all accounts within the authenticated organization, then returns the sum. |
| `ResourceType` | string | query `ResourceType` | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | Returns the job count for the specified resource type. Use request `GetSupportedResourceTypes` to obtain strings for supported resource types.<br>The the value `ANY` returns count of all resource types.<br>`AGGREGATE_ALL` aggregates job counts for all resource types and returns the sum. |
| `MalwareScanner` | [MalwareScanner](shapes-1.md#malwarescanner) | query `MalwareScanner` | no |  | Returns only the scan jobs for the specified malware scanner. Currently the only MalwareScanner is `GUARDDUTY`. But the field also supports `ANY`, and `AGGREGATE_ALL`. |
| `ScanResultStatus` | [ScanResultStatus](shapes-1.md#scanresultstatus) | query `ScanResultStatus` | no |  | Returns only the scan jobs for the specified scan results. |
| `State` | [ScanJobStatus](shapes-1.md#scanjobstatus) | query `State` | no |  | Returns only the scan jobs for the specified scanning job state. |
| `AggregationPeriod` | [AggregationPeriod](shapes-1.md#aggregationperiod) | query `AggregationPeriod` | no |  | The period for the returned results.<br>- `ONE_DAY`The daily job count for the prior 1 day.<br>- `SEVEN_DAYS`The daily job count for the prior 7 days.<br>- `FOURTEEN_DAYS`The daily job count for the prior 14 days. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The maximum number of items to be returned.<br>The value is an integer. Range of accepted values is from 1 to 500. |
| `NextToken` | string | query `NextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Response (`ListScanJobSummariesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScanJobSummaries` | list<[ScanJobSummary](shapes-1.md#scanjobsummary)> | body |  | The summary information. |
| `AggregationPeriod` | string | body |  | The period for the returned results.<br>- `ONE_DAY`The daily job count for the prior 1 day.<br>- `SEVEN_DAYS`The daily job count for the prior 7 days.<br>- `FOURTEEN_DAYS`The daily job count for the prior 14 days.<br>Valid Values: `'ONE_DAY'` \| `'SEVEN_DAYS'` \| `'FOURTEEN_DAYS'` |
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListScanJobs`

- Returns a list of existing scan jobs for an authenticated account for the last 30 days.
- HTTP: `GET /scan/jobs` (success 200)
- CLI: `aws backup list-scan-jobs`
- boto3: `list_scan_jobs` (client `backup`)
- IAM actions: `backup:ListScanJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScanJobs`, pageSize `MaxResults`
- Idempotent

Request (`ListScanJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ByAccountId` | string | query `ByAccountId` | no |  | The account ID to list the jobs from. Returns only backup jobs associated with the specified account ID.<br>If used from an Amazon Web Services Organizations management account, passing `*` returns all jobs across the organization.<br>Pattern: `^[0-9]{12}$` |
| `ByBackupVaultName` | string | query `ByBackupVaultName` | no |  | Returns only scan jobs that will be stored in the specified backup vault. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created.<br>Pattern: `^[a-zA-Z0-9\-\_\.]{2,50}$` |
| `ByCompleteAfter` | timestamp | query `ByCompleteAfter` | no |  | Returns only scan jobs completed after a date expressed in Unix format and Coordinated Universal Time (UTC). |
| `ByCompleteBefore` | timestamp | query `ByCompleteBefore` | no |  | Returns only backup jobs completed before a date expressed in Unix format and Coordinated Universal Time (UTC). |
| `ByMalwareScanner` | [MalwareScanner](shapes-1.md#malwarescanner) | query `ByMalwareScanner` | no |  | Returns only the scan jobs for the specified malware scanner. Currently only supports `GUARDDUTY`. |
| `ByRecoveryPointArn` | string | query `ByRecoveryPointArn` | no |  | Returns only the scan jobs that are ran against the specified recovery point. |
| `ByResourceArn` | string | query `ByResourceArn` | no |  | Returns only scan jobs that match the specified resource Amazon Resource Name (ARN). |
| `ByResourceType` | [ScanResourceType](shapes-1.md#scanresourcetype) | query `ByResourceType` | no |  | Returns restore testing selections by the specified restore testing plan name.<br>- `EBS`for Amazon Elastic Block Store<br>- `EC2`for Amazon Elastic Compute Cloud<br>- `S3`for Amazon Simple Storage Service (Amazon S3)<br>Pattern: `^[a-zA-Z0-9\-\_\.]{1,50}$` |
| `ByScanResultStatus` | [ScanResultStatus](shapes-1.md#scanresultstatus) | query `ByScanResultStatus` | no |  | Returns only the scan jobs for the specified scan results:<br>- `THREATS_FOUND`<br>- `NO_THREATS_FOUND` |
| `ByState` | [ScanState](shapes-1.md#scanstate) | query `ByState` | no |  | Returns only the scan jobs for the specified scanning job state. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The maximum number of items to be returned.<br>Valid Range: Minimum value of 1. Maximum value of 1000. |
| `NextToken` | string | query `NextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Response (`ListScanJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `ScanJobs` | list<[ScanJob](shapes-1.md#scanjob)> | body |  | An array of structures containing metadata about your scan jobs returned in JSON format. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListTags`

- Returns the tags assigned to the resource, such as a target recovery point, backup plan, or backup vault.<br>This operation returns results depending on the resource type used in the value for `resourceArn`. For example, recovery points of Amazon DynamoDB with Advanced Settings have an ARN (Amazon Resource Name) that begins with `arn:aws:backup`. Recovery points (backups) of DynamoDB without Advanced Settings enabled have an ARN that begins with `arn:aws:dynamodb`.<br>When this operation is called and when you include values of `resourceArn` that have an ARN other than `arn:aws:backup`, it may return one of the exceptions listed below. To prevent this exception, include only values representing resource types that are fully managed by Backup. These have an ARN that begins `arn:aws:backup` and they are noted in the [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource) table.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws backup list-tags`
- boto3: `list_tags` (client `backup`)
- IAM actions: `backup:ListTags`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Idempotent

Request (`ListTagsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the type of resource. Valid targets for `ListTags` are recovery points, backup plans, and backup vaults. |
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |

Response (`ListTagsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |
| `Tags` | map<string, string> | body | sensitive | Information about the tags. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListTieringConfigurations`

- Returns a list of tiering configurations.
- HTTP: `GET /tiering-configurations` (success 200)
- CLI: `aws backup list-tiering-configurations`
- boto3: `list_tiering_configurations` (client `backup`)
- IAM actions: `backup:ListTieringConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TieringConfigurations`, pageSize `MaxResults`
- Idempotent

Request (`ListTieringConfigurationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of items to be returned. |
| `NextToken` | string | query `nextToken` | no |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Response (`ListTieringConfigurationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TieringConfigurations` | list<[TieringConfigurationsListMember](shapes-2.md#tieringconfigurationslistmember)> | body |  | An array of tiering configurations returned by the `ListTieringConfigurations` call. |
| `NextToken` | string | body |  | The next item following a partial list of returned items. For example, if a request is made to return `MaxResults` number of items, `NextToken` allows you to return more items in your list starting at the location pointed to by the next token. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `PutBackupVaultAccessPolicy`

- Sets a resource-based policy that is used to manage access permissions on the target backup vault. Requires a backup vault name and an access policy document in JSON format.
- HTTP: `PUT /backup-vaults/{BackupVaultName}/access-policy` (success 200)
- CLI: `aws backup put-backup-vault-access-policy`
- boto3: `put_backup_vault_access_policy` (client `backup`)
- IAM actions: `backup:PutBackupVaultAccessPolicy`
- Idempotent

Request (`PutBackupVaultAccessPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `Policy` | string | body | no |  | The backup vault access policy document in JSON format. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `PutBackupVaultLockConfiguration`

- Applies Backup Vault Lock to a backup vault, preventing attempts to delete any recovery point stored in or created in a backup vault. Vault Lock also prevents attempts to update the lifecycle policy that controls the retention period of any recovery point currently stored in a backup vault. If specified, Vault Lock enforces a minimum and maximum retention period for future backup and copy jobs that target a backup vault.<br>Note:<br>Backup Vault Lock has been assessed by Cohasset Associates for use in environments that are subject to SEC 17a-4, CFTC, and FINRA regulations. For more information about how Backup Vault Lock relates to these regulations, see the [Cohasset Associates Compliance Assessment.](https://docs.aws.amazon.com/aws-backup/latest/devguide/samples/cohassetreport.zip)<br>For more information, see [Backup Vault Lock](https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html).
- HTTP: `PUT /backup-vaults/{BackupVaultName}/vault-lock` (success 200)
- CLI: `aws backup put-backup-vault-lock-configuration`
- boto3: `put_backup_vault_lock_configuration` (client `backup`)
- IAM actions: `backup:PutBackupVaultLockConfiguration`
- Idempotent

Request (`PutBackupVaultLockConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The Backup Vault Lock configuration that specifies the name of the backup vault it protects. |
| `MinRetentionDays` | long | body | no |  | The Backup Vault Lock configuration that specifies the minimum retention period that the vault retains its recovery points. This setting can be useful if, for example, your organization's policies require you to retain certain data for at least seven years (2555 days).<br>This parameter is required when a vault lock is created through CloudFormation; otherwise, this parameter is optional. If this parameter is not specified, Vault Lock will not enforce a minimum retention period.<br>If this parameter is specified, any backup or copy job to the vault must have a lifecycle policy with a retention period equal to or longer than the minimum retention period. If the job's retention period is shorter than that minimum retention period, then the vault fails that backup or copy job, and you should either modify your lifecycle settings or use a different vault. The shortest minimum retention period you can specify is 1 day. Recovery points already saved in the vault prior to Vault Lock are not affected. |
| `MaxRetentionDays` | long | body | no |  | The Backup Vault Lock configuration that specifies the maximum retention period that the vault retains its recovery points. This setting can be useful if, for example, your organization's policies require you to destroy certain data after retaining it for four years (1460 days).<br>If this parameter is not included, Vault Lock does not enforce a maximum retention period on the recovery points in the vault. If this parameter is included without a value, Vault Lock will not enforce a maximum retention period.<br>If this parameter is specified, any backup or copy job to the vault must have a lifecycle policy with a retention period equal to or shorter than the maximum retention period. If the job's retention period is longer than that maximum retention period, then the vault fails the backup or copy job, and you should either modify your lifecycle settings or use a different vault. The longest maximum retention period you can specify is 36500 days (approximately 100 years). Recovery points already saved in the vault prior to Vault Lock are not affected. |
| `ChangeableForDays` | long | body | no |  | The Backup Vault Lock configuration that specifies the number of days before the lock date. For example, setting `ChangeableForDays` to 30 on Jan. 1, 2022 at 8pm UTC will set the lock date to Jan. 31, 2022 at 8pm UTC.<br>Backup enforces a 72-hour cooling-off period before Vault Lock takes effect and becomes immutable. Therefore, you must set `ChangeableForDays` to 3 or greater.<br>The maximum value you can specify is 36,500 days (approximately 100 years).<br>Before the lock date, you can delete Vault Lock from the vault using `DeleteBackupVaultLockConfiguration` or change the Vault Lock configuration using `PutBackupVaultLockConfiguration`. On and after the lock date, the Vault Lock becomes immutable and cannot be changed or deleted.<br>If this parameter is not specified, you can delete Vault Lock from the vault using `DeleteBackupVaultLockConfiguration` or change the Vault Lock configuration using `PutBackupVaultLockConfiguration` at any time. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `PutBackupVaultNotifications`

- Turns on notifications on a backup vault for the specified topic and events.
- HTTP: `PUT /backup-vaults/{BackupVaultName}/notification-configuration` (success 200)
- CLI: `aws backup put-backup-vault-notifications`
- boto3: `put_backup_vault_notifications` (client `backup`)
- IAM actions: `backup:PutBackupVaultNotifications`
- Idempotent

Request (`PutBackupVaultNotificationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `SNSTopicArn` | string | body | yes |  | The Amazon Resource Name (ARN) that specifies the topic for a backup vault’s events; for example, `arn:aws:sns:us-west-2:111122223333:MyVaultTopic`. |
| `BackupVaultEvents` | list<[BackupVaultEvent](shapes-1.md#backupvaultevent)> | body | yes |  | An array of events that indicate the status of jobs to back up resources to the backup vault. For the list of supported events, common use cases, and code samples, see [Notification options with Backup](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-notifications.html). |
| `ReportsInS3` | [ReportsInS3Configuration](shapes-1.md#reportsins3configuration) | body | no |  | The configuration for delivering file-level error reports to an Amazon S3 bucket. A file-level error report lists the individual files that Backup could not back up or restore during a job.<br>This parameter is supported only for local backup vaults. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `PutRestoreValidationResult`

- This request allows you to send your independent self-run restore test validation results. `RestoreJobId` and `ValidationStatus` are required. Optionally, you can input a `ValidationStatusMessage`.
- HTTP: `PUT /restore-jobs/{RestoreJobId}/validations` (success 204)
- CLI: `aws backup put-restore-validation-result`
- boto3: `put_restore_validation_result` (client `backup`)
- IAM actions: `backup:PutRestoreValidationResult`
- Idempotent

Request (`PutRestoreValidationResultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RestoreJobId` | string | uri | yes |  | This is a unique identifier of a restore job within Backup. |
| `ValidationStatus` | [RestoreValidationStatus](shapes-1.md#restorevalidationstatus) | body | yes |  | The status of your restore validation. |
| `ValidationStatusMessage` | string | body | no |  | This is an optional message string you can input to describe the validation status for the restore test validation. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `RevokeRestoreAccessBackupVault`

- Revokes access to a restore access backup vault, removing the ability to restore from its recovery points and permanently deleting the vault.
- HTTP: `DELETE /logically-air-gapped-backup-vaults/{BackupVaultName}/restore-access-backup-vaults/{RestoreAccessBackupVaultArn}` (success 200)
- CLI: `aws backup revoke-restore-access-backup-vault`
- boto3: `revoke_restore_access_backup_vault` (client `backup`)
- IAM actions: `backup:RevokeRestoreAccessBackupVault`

Request (`RevokeRestoreAccessBackupVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of the source backup vault associated with the restore access backup vault to be revoked. |
| `RestoreAccessBackupVaultArn` | string | uri | yes |  | The ARN of the restore access backup vault to revoke. |
| `RequesterComment` | string | query `requesterComment` | no | sensitive | A comment explaining the reason for revoking access to the restore access backup vault. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `StartBackupJob`

- Starts an on-demand backup job for the specified resource.
- HTTP: `PUT /backup-jobs` (success 200)
- CLI: `aws backup start-backup-job`
- boto3: `start_backup_job` (client `backup`)
- IAM actions: `backup:StartBackupJob`, `iam:PassRole`
- Idempotent

Request (`StartBackupJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | body | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `LogicallyAirGappedBackupVaultArn` | string | body | no |  | The ARN of a logically air-gapped vault. ARN must be in the same account and Region. If provided, supported fully managed resources back up directly to logically air-gapped vault, while other supported resources create a temporary (billable) snapshot in backup vault, then copy it to logically air-gapped vault. Unsupported resources only back up to the specified backup vault. |
| `ResourceArn` | string | body | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `IamRoleArn` | string | body | yes |  | Specifies the IAM role ARN used to create the target recovery point; for example, `arn:aws:iam::123456789012:role/S3Access`. |
| `IdempotencyToken` | string | body | no |  | A customer-chosen string that you can use to distinguish between otherwise identical calls to `StartBackupJob`. Retrying a successful request with the same idempotency token results in a success message with no action taken. |
| `StartWindowMinutes` | long | body | no |  | A value in minutes after a backup is scheduled before a job will be canceled if it doesn't start successfully. This value is optional, and the default is 8 hours. If this value is included, it must be at least 60 minutes to avoid errors.<br>This parameter has a maximum value of 100 years (52,560,000 minutes).<br>During the start window, the backup job status remains in `CREATED` status until it has successfully begun or until the start window time has run out. If within the start window time Backup receives an error that allows the job to be retried, Backup will automatically retry to begin the job at least every 10 minutes until the backup successfully begins (the job status changes to `RUNNING`) or until the job status changes to `EXPIRED` (which is expected to occur when the start window time is over). |
| `CompleteWindowMinutes` | long | body | no |  | A value in minutes during which a successfully started backup must complete, or else Backup will cancel the job. This value is optional. This value begins counting down from when the backup was scheduled. It does not add additional time for `StartWindowMinutes`, or if the backup started later than scheduled.<br>Like `StartWindowMinutes`, this parameter has a maximum value of 100 years (52,560,000 minutes). |
| `Lifecycle` | [Lifecycle](shapes-1.md#lifecycle) | body | no |  | The lifecycle defines when a protected resource is transitioned to cold storage and when it expires. Backup will transition and expire backups automatically according to the lifecycle that you define.<br>Backups transitioned to cold storage must be stored in cold storage for a minimum of 90 days. Therefore, the “retention” setting must be 90 days greater than the “transition to cold after days” setting. The “transition to cold after days” setting cannot be changed after a backup has been transitioned to cold.<br>Resource types that can transition to cold storage are listed in the [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource) table. Backup ignores this expression for other resource types.<br>This parameter has a maximum value of 100 years (36,500 days). |
| `RecoveryPointTags` | map<string, string> | body | no | sensitive | The tags to assign to the resources. |
| `BackupOptions` | map<string, string> | body | no |  | The backup option for a selected resource. This option is only available for Windows Volume Shadow Copy Service (VSS) backup jobs.<br>Valid values: Set to `"WindowsVSS":"enabled"` to enable the `WindowsVSS` backup option and create a Windows VSS backup. Set to `"WindowsVSS""disabled"` to create a regular backup. The `WindowsVSS` option is not enabled by default. |
| `Index` | [Index](shapes-1.md#index) | body | no |  | Include this parameter to enable index creation if your backup job has a resource type that supports backup indexes.<br>Resource types that support backup indexes include:<br>- `EBS` for Amazon Elastic Block Store<br>- `S3` for Amazon Simple Storage Service (Amazon S3)<br>Index can have 1 of 2 possible values, either `ENABLED` or `DISABLED`.<br>To create a backup index for an eligible `ACTIVE` recovery point that does not yet have a backup index, set value to `ENABLED`.<br>To delete a backup index, set value to `DISABLED`. |

Response (`StartBackupJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupJobId` | string | body |  | Uniquely identifies a request to Backup to back up a resource. |
| `RecoveryPointArn` | string | body |  | Note: This field is only returned for Amazon EFS and Advanced DynamoDB resources.<br>An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `CreationDate` | timestamp | body |  | The date and time that a backup job is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `IsParent` | boolean | body | model default `false` | This is a returned boolean value indicating this is a parent (composite) backup job. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `StartCopyJob`

- Starts a job to create a one-time copy of the specified resource.<br>Does not support continuous backups.<br>See [Copy job retry](https://docs.aws.amazon.com/aws-backup/latest/devguide/recov-point-create-a-copy.html#backup-copy-retry) for information on how Backup retries copy job operations.
- HTTP: `PUT /copy-jobs` (success 200)
- CLI: `aws backup start-copy-job`
- boto3: `start_copy_job` (client `backup`)
- IAM actions: `backup:StartCopyJob`, `iam:PassRole`
- Idempotent

Request (`StartCopyJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RecoveryPointArn` | string | body | yes |  | An ARN that uniquely identifies a recovery point to use for the copy job; for example, arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45. |
| `SourceBackupVaultName` | string | body | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical source container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `DestinationBackupVaultArn` | string | body | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a destination backup vault to copy to; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `IamRoleArn` | string | body | yes |  | Specifies the IAM role ARN used to copy the target recovery point; for example, `arn:aws:iam::123456789012:role/S3Access`. |
| `IdempotencyToken` | string | body | no |  | A customer-chosen string that you can use to distinguish between otherwise identical calls to `StartCopyJob`. Retrying a successful request with the same idempotency token results in a success message with no action taken. |
| `Lifecycle` | [Lifecycle](shapes-1.md#lifecycle) | body | no |  |  |

Response (`StartCopyJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CopyJobId` | string | body |  | Uniquely identifies a copy job. |
| `CreationDate` | timestamp | body |  | The date and time that a copy job is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `IsParent` | boolean | body | model default `false` | This is a returned boolean value indicating this is a parent (composite) copy job. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `StartReportJob`

- Starts an on-demand report job for the specified report plan.
- HTTP: `POST /audit/report-jobs/{ReportPlanName}` (success 200)
- CLI: `aws backup start-report-job`
- boto3: `start_report_job` (client `backup`)
- IAM actions: `backup:StartReportJob`
- Idempotent

Request (`StartReportJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReportPlanName` | string | uri | yes | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of a report plan. |
| `IdempotencyToken` | string | body | no |  | A customer-chosen string that you can use to distinguish between otherwise identical calls to `StartReportJobInput`. Retrying a successful request with the same idempotency token results in a success message with no action taken. |

Response (`StartReportJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReportJobId` | string | body |  | The identifier of the report job. A unique, randomly generated, Unicode, UTF-8 encoded string that is at most 1,024 bytes long. The report job ID cannot be edited. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `StartRestoreJob`

- Recovers the saved resource identified by an Amazon Resource Name (ARN).
- HTTP: `PUT /restore-jobs` (success 200)
- CLI: `aws backup start-restore-job`
- boto3: `start_restore_job` (client `backup`)
- IAM actions: `backup:StartRestoreJob`, `iam:PassRole`
- Idempotent

Request (`StartRestoreJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RecoveryPointArn` | string | body | yes |  | An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `Metadata` | map<string, string> | body | yes | sensitive | A set of metadata key-value pairs.<br>You can get configuration metadata about a resource at the time it was backed up by calling `GetRecoveryPointRestoreMetadata`. However, values in addition to those provided by `GetRecoveryPointRestoreMetadata` might be required to restore a resource. For example, you might need to provide a new resource name if the original already exists.<br>For more information about the metadata for each resource, see the following:<br>- [Metadata for Amazon Aurora](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-aur.html#aur-restore-cli)<br>- [Metadata for Amazon DocumentDB](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-docdb.html#docdb-restore-cli)<br>- [Metadata for CloudFormation](https://docs.aws.amazon.com/aws-backup/latest/devguide/restore-application-stacks.html#restoring-cfn-cli)<br>- [Metadata for Amazon DynamoDB](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-dynamodb.html#ddb-restore-cli)<br>- [Metadata for Amazon EBS](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-ebs.html#ebs-restore-cli)<br>- [Metadata for Amazon EC2](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-ec2.html#restoring-ec2-cli)<br>- [Metadata for Amazon EFS](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-efs.html#efs-restore-cli)<br>- [Metadata for Amazon EKS](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-eks.html#eks-restore-backup-section)<br>- [Metadata for Amazon FSx](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-fsx.html#fsx-restore-cli)<br>- [Metadata for Amazon Neptune](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-nep.html#nep-restore-cli)<br>- [Metadata for Amazon RDS](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-rds.html#rds-restore-cli)<br>- [Metadata for Amazon Redshift](https://docs.aws.amazon.com/aws-backup/latest/devguide/redshift-restores.html#redshift-restore-api)<br>- [Metadata for Storage Gateway](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-storage-gateway.html#restoring-sgw-cli)<br>- [Metadata for Amazon S3](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-s3.html#s3-restore-cli)<br>- [Metadata for Amazon Timestream](https://docs.aws.amazon.com/aws-backup/latest/devguide/timestream-restore.html#timestream-restore-api)<br>- [Metadata for virtual machines](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-vm.html#vm-restore-cli) |
| `IamRoleArn` | string | body | no |  | The Amazon Resource Name (ARN) of the IAM role that Backup uses to create the target resource; for example: `arn:aws:iam::123456789012:role/S3Access`. |
| `IdempotencyToken` | string | body | no |  | A customer-chosen string that you can use to distinguish between otherwise identical calls to `StartRestoreJob`. Retrying a successful request with the same idempotency token results in a success message with no action taken. |
| `ResourceType` | string | body | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | Starts a job to restore a recovery point for one of the following resources:<br>- `Aurora` - Amazon Aurora<br>- `DocumentDB` - Amazon DocumentDB<br>- `CloudFormation` - CloudFormation<br>- `DynamoDB` - Amazon DynamoDB<br>- `EBS` - Amazon Elastic Block Store<br>- `EC2` - Amazon Elastic Compute Cloud<br>- `EFS` - Amazon Elastic File System<br>- `EKS` - Amazon Elastic Kubernetes Service<br>- `FSx` - Amazon FSx<br>- `Neptune` - Amazon Neptune<br>- `RDS` - Amazon Relational Database Service<br>- `Redshift` - Amazon Redshift<br>- `Storage Gateway` - Storage Gateway<br>- `S3` - Amazon Simple Storage Service<br>- `Timestream` - Amazon Timestream<br>- `VirtualMachine` - Virtual machines |
| `CopySourceTagsToRestoredResource` | boolean | body | no | model default `false` | This is an optional parameter. If this equals `True`, tags included in the backup will be copied to the restored resource.<br>This can only be applied to backups created through Backup. |

Response (`StartRestoreJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RestoreJobId` | string | body |  | Uniquely identifies the job that restores a recovery point. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `StartScanJob`

- Starts scanning jobs for specific resources.
- HTTP: `PUT /scan/job` (success 201)
- CLI: `aws backup start-scan-job`
- boto3: `start_scan_job` (client `backup`)
- IAM actions: `backup:StartScanJob`, `iam:PassRole`
- Idempotent

Request (`StartScanJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | body | yes |  | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created.<br>Pattern: `^[a-zA-Z0-9\-\_]{2,50}$` |
| `ContinuousScanEndTime` | timestamp | body | no |  | The point in time the scan job will scan up to for a continuous backup. |
| `IamRoleArn` | string | body | yes |  | Specifies the IAM role ARN used to create the target recovery point; for example, `arn:aws:iam::123456789012:role/S3Access`. |
| `IdempotencyToken` | string | body | no |  | A customer-chosen string that you can use to distinguish between otherwise identical calls to `StartScanJob`. Retrying a successful request with the same idempotency token results in a success message with no action taken. |
| `MalwareScanner` | [MalwareScanner](shapes-1.md#malwarescanner) | body | yes |  | Specifies the malware scanner used during the scan job. Currently only supports `GUARDDUTY`. |
| `RecoveryPointArn` | string | body | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a recovery point. This is your target recovery point for a full scan. If you are running an incremental scan, this will be your a recovery point which has been created after your base recovery point selection. |
| `ScanBaseRecoveryPointArn` | string | body | no |  | An ARN that uniquely identifies the base recovery point to be used for incremental scanning. |
| `ScanMode` | [ScanMode](shapes-1.md#scanmode) | body | yes |  | Specifies the scan type use for the scan job.<br>Includes:<br>- `FULL_SCAN` will scan the entire data lineage within the backup.<br>- `INCREMENTAL_SCAN` will scan the data difference between the target recovery point and base recovery point ARN. |
| `ScannerRoleArn` | string | body | yes |  | Specified the IAM scanner role ARN. |

Response (`StartScanJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreationDate` | timestamp | body |  | The date and time that a backup job is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `ScanJobId` | string | body |  | Uniquely identifies a request to Backup to back up a resource. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `StopBackupJob`

- Attempts to cancel a job to create a one-time backup of a resource.<br>This action is not supported for the following services:<br>- Amazon Aurora<br>- Amazon DocumentDB (with MongoDB compatibility)<br>- Amazon FSx for Lustre<br>- Amazon FSx for NetApp ONTAP<br>- Amazon FSx for OpenZFS<br>- Amazon FSx for Windows File Server<br>- Amazon Neptune<br>- SAP HANA databases on Amazon EC2 instances<br>- Amazon RDS
- HTTP: `POST /backup-jobs/{BackupJobId}` (success 200)
- CLI: `aws backup stop-backup-job`
- boto3: `stop_backup_job` (client `backup`)
- IAM actions: `backup:StopBackupJob`

Request (`StopBackupJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupJobId` | string | uri | yes |  | Uniquely identifies a request to Backup to back up a resource. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `TagResource`

- Assigns a set of key-value pairs to a resource.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws backup tag-resource`
- boto3: `tag_resource` (client `backup`)
- IAM actions: `backup:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The ARN that uniquely identifies the resource. |
| `Tags` | map<string, string> | body | yes | sensitive | Key-value pairs that are used to help organize your resources. You can assign your own metadata to the resources you create. For clarity, this is the structure to assign tags: `[{"Key":"string","Value":"string"}]`. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UntagResource`

- Removes a set of key-value pairs from a recovery point, backup plan, or backup vault identified by an Amazon Resource Name (ARN)<br>This API is not supported for recovery points for resource types including Aurora, Amazon DocumentDB. Amazon EBS, Amazon FSx, Neptune, and Amazon RDS.
- HTTP: `POST /untag/{ResourceArn}` (success 200)
- CLI: `aws backup untag-resource`
- boto3: `untag_resource` (client `backup`)
- IAM actions: `backup:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | An ARN that uniquely identifies a resource. The format of the ARN depends on the type of the tagged resource.<br>ARNs that do not include `backup` are incompatible with tagging. `TagResource` and `UntagResource` with invalid ARNs will result in an error. Acceptable ARN content can include `arn:aws:backup:us-east`. Invalid ARN content may look like `arn:aws:ec2:us-east`. |
| `TagKeyList` | list<string> | body | yes | sensitive | The keys to identify which key-value tags to remove from a resource. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateBackupPlan`

- Updates the specified backup plan. The new version is uniquely identified by its ID.
- HTTP: `POST /backup/plans/{BackupPlanId}` (success 200)
- CLI: `aws backup update-backup-plan`
- boto3: `update_backup_plan` (client `backup`)
- IAM actions: `backup:UpdateBackupPlan`, `iam:PassRole`
- Idempotent

Request (`UpdateBackupPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupPlanId` | string | uri | yes |  | The ID of the backup plan. |
| `BackupPlan` | [BackupPlanInput](shapes-1.md#backupplaninput) | body | yes |  | The body of a backup plan. Includes a `BackupPlanName` and one or more sets of `Rules`. |

Response (`UpdateBackupPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanId` | string | body |  | Uniquely identifies a backup plan. |
| `BackupPlanArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a backup plan; for example, `arn:aws:backup:us-east-1:123456789012:plan:8F81F553-3A74-4A3F-B93D-B3360DC80C50`. |
| `CreationDate` | timestamp | body |  | The date and time a backup plan is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `VersionId` | string | body |  | Unique, randomly generated, Unicode, UTF-8 encoded strings that are at most 1,024 bytes long. Version Ids cannot be edited. |
| `AdvancedBackupSettings` | list<[AdvancedBackupSetting](shapes-1.md#advancedbackupsetting)> | body |  | Contains a list of `BackupOptions` for each resource type. |
| `ScanSettings` | list<[ScanSetting](shapes-1.md#scansetting)> | body |  | Contains your scanning configuration for the backup plan and includes the Malware scanner, your selected resources, and scanner role. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateFramework`

- Updates the specified framework.
- HTTP: `PUT /audit/frameworks/{FrameworkName}` (success 200)
- CLI: `aws backup update-framework`
- boto3: `update_framework` (client `backup`)
- IAM actions: `backup:UpdateFramework`
- Idempotent

Request (`UpdateFrameworkInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FrameworkName` | string | uri | yes | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of a framework. This name is between 1 and 256 characters, starting with a letter, and consisting of letters (a-z, A-Z), numbers (0-9), and underscores (\_). |
| `FrameworkDescription` | string | body | no | length 0..1024; pattern `\S` | An optional description of the framework with a maximum 1,024 characters. |
| `FrameworkControls` | list<[FrameworkControl](shapes-1.md#frameworkcontrol)> | body | no |  | The controls that make up the framework. Each control in the list has a name, input parameters, and scope. |
| `IdempotencyToken` | string | body | no |  | A customer-chosen string that you can use to distinguish between otherwise identical calls to `UpdateFrameworkInput`. Retrying a successful request with the same idempotency token results in a success message with no action taken. |

Response (`UpdateFrameworkOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FrameworkName` | string | body | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of a framework. This name is between 1 and 256 characters, starting with a letter, and consisting of letters (a-z, A-Z), numbers (0-9), and underscores (\_). |
| `FrameworkArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `CreationTime` | timestamp | body |  | The date and time that a framework is created, in ISO 8601 representation. The value of `CreationTime` is accurate to milliseconds. For example, 2020-07-10T15:00:00.000-08:00 represents the 10th of July 2020 at 3:00 PM 8 hours behind UTC. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup/service/2018-11-15/backup-2018-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/backup/2018-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/backup/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

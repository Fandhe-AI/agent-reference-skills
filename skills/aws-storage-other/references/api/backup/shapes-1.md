---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/backup/service/2018-11-15/backup-2018-11-15.json
---

# AWS Backup data types (backup) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `backup`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/backup/service/2018-11-15/backup-2018-11-15.json#L1744-L1754 (shape `ConditionType`, lines 1744-1754 of the model file, verbatim):

```json
    "com.amazonaws.backup#ConditionType": {
      "type": "enum",
      "members": {
        "STRINGEQUALS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "STRINGEQUALS"
          }
        }
      }
    },
```

## Options / Props

### AccessPointStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `CREATING` |  |
| `DELETING` |  |
| `DISASSOCIATED` |  |
| `DISASSOCIATING` |  |
| `EXPIRED` |  |
| `FAILED` |  |

### AdvancedBackupSetting

- Kind: structure
- The backup options for each resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | Specifies an object containing resource type and backup options. The only supported resource type is Amazon EC2 instances with Windows Volume Shadow Copy Service (VSS). For a CloudFormation example, see the [sample CloudFormation template to enable Windows VSS](https://docs.aws.amazon.com/aws-backup/latest/devguide/integrate-cloudformation-with-aws-backup.html) in the Backup User Guide.<br>Valid values: `EC2`. |
| `BackupOptions` | map<string, string> | no |  | Specifies the backup option for a selected resource. This option is available for Windows VSS backup jobs and S3 backups.<br>Valid values:<br>Set to `"WindowsVSS":"enabled"` to enable the `WindowsVSS` backup option and create a Windows VSS backup.<br>Set to `"WindowsVSS":"disabled"` to create a regular backup. The `WindowsVSS` option is not enabled by default.<br>For S3 backups, set to `"BackupACLs":"disabled"` to exclude ACLs from the backup, or `"BackupObjectTags":"disabled"` to exclude object tags from the backup. By default, both ACLs and object tags are included in S3 backups.<br>If you specify an invalid option, you get an `InvalidParameterValueException` exception.<br>For more information about Windows VSS backups, see [Creating a VSS-Enabled Windows Backup](https://docs.aws.amazon.com/aws-backup/latest/devguide/windows-backups.html). |

### AggregatedScanResult

- Kind: structure
- Contains aggregated scan results across multiple scan operations, providing a summary of scan status and findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailedScan` | boolean | no |  | A Boolean value indicating whether any of the aggregated scans failed. |
| `Findings` | list<[ScanFinding](shapes-1.md#scanfinding)> | no |  | An array of findings discovered across all aggregated scans. |
| `LastComputed` | timestamp | no |  | The timestamp when the aggregated scan result was last computed, in Unix format and Coordinated Universal Time (UTC). |

### AggregationPeriod

- Kind: enum

| Value | Description |
|---|---|
| `ONE_DAY` |  |
| `SEVEN_DAYS` |  |
| `FOURTEEN_DAYS` |  |

### AlreadyExistsException

- Kind: structure (error, client)
- The required resource already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |
| `CreatorRequestId` | string | no |  |  |
| `Arn` | string | no |  |  |
| `Type` | string | no |  |  |
| `Context` | string | no |  |  |

### BackupJob

- Kind: structure
- Contains detailed information about a backup job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The account ID that owns the backup job. |
| `BackupJobId` | string | no |  | Uniquely identifies a request to Backup to back up a resource. |
| `BackupVaultName` | string | no | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `BackupVaultArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `VaultType` | string | no |  | The type of backup vault where the recovery point is stored. Valid values are `BACKUP_VAULT` for standard backup vaults, `LOGICALLY_AIR_GAPPED_BACKUP_VAULT` for logically air-gapped vaults, and `LOCAL_BACKUP_VAULT` for local backup vaults on a backup appliance. |
| `VaultLockState` | string | no |  | The lock state of the backup vault. For logically air-gapped vaults, this indicates whether the vault is locked in compliance mode. Valid values include `LOCKED` and `UNLOCKED`. |
| `RecoveryPointArn` | string | no |  | An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `RecoveryPointLifecycle` | [Lifecycle](shapes-1.md#lifecycle) | no |  |  |
| `EncryptionKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the KMS key used to encrypt the backup. This can be a customer-managed key or an Amazon Web Services managed key, depending on the vault configuration. |
| `IsEncrypted` | boolean | no | model default `false` | A boolean value indicating whether the backup is encrypted. All backups in Backup are encrypted, but this field indicates the encryption status for transparency. |
| `ResourceArn` | string | no |  | An ARN that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `CreationDate` | timestamp | no |  | The date and time a backup job is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CompletionDate` | timestamp | no |  | The date and time a job to create a backup job is completed, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `State` | [BackupJobState](shapes-1.md#backupjobstate) | no |  | The current state of a backup job. |
| `StatusMessage` | string | no |  | A detailed message explaining the status of the job to back up a resource. |
| `PercentDone` | string | no |  | Contains an estimated percentage complete of a job at the time the job status was queried. |
| `BackupSizeInBytes` | long | no |  | The size, in bytes, of a backup (recovery point).<br>This value can render differently depending on the resource type as Backup pulls in data information from other Amazon Web Services services. For example, the value returned may show a value of `0`, which may differ from the anticipated value.<br>The expected behavior for values by resource type are described as follows:<br>- Amazon Aurora, Amazon DocumentDB, and Amazon Neptune do not have this value populate from the operation `GetBackupJobStatus`.<br>- For Amazon DynamoDB with advanced features, this value refers to the size of the recovery point (backup).<br>- Amazon EC2 and Amazon EBS show volume size (provisioned storage) returned as part of this value. Amazon EBS does not return backup size information; snapshot size will have the same value as the original resource that was backed up.<br>- For Amazon EFS, this value refers to the delta bytes transferred during a backup.<br>- For Amazon EKS, this value refers to the size of your nested EKS recovery point.<br>- Amazon FSx does not populate this value from the operation `GetBackupJobStatus` for FSx file systems.<br>- An Amazon RDS instance will show as `0`.<br>- For virtual machines running VMware, this value is passed to Backup through an asynchronous workflow, which can mean this displayed value can under-represent the actual backup size. |
| `IamRoleArn` | string | no |  | Specifies the IAM role ARN used to create the target recovery point. IAM roles other than the default role must include either `AWSBackup` or `AwsBackup` in the role name. For example, `arn:aws:iam::123456789012:role/AWSBackupRDSAccess`. Role names without those strings lack permissions to perform backup jobs. |
| `CreatedBy` | [RecoveryPointCreator](shapes-1.md#recoverypointcreator) | no |  | Contains identifying information about the creation of a backup job, including the `BackupPlanArn`, `BackupPlanId`, `BackupPlanVersion`, and `BackupRuleId` of the backup plan used to create it. |
| `ExpectedCompletionDate` | timestamp | no |  | The date and time a job to back up resources is expected to be completed, in Unix format and Coordinated Universal Time (UTC). The value of `ExpectedCompletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `StartBy` | timestamp | no |  | Specifies the time in Unix format and Coordinated Universal Time (UTC) when a backup job must be started before it is canceled. The value is calculated by adding the start window to the scheduled time. So if the scheduled time were 6:00 PM and the start window is 2 hours, the `StartBy` time would be 8:00 PM on the date specified. The value of `StartBy` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `ResourceType` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The type of Amazon Web Services resource to be backed up; for example, an Amazon Elastic Block Store (Amazon EBS) volume or an Amazon Relational Database Service (Amazon RDS) database. For Windows Volume Shadow Copy Service (VSS) backups, the only supported resource type is Amazon EC2. |
| `BytesTransferred` | long | no |  | The size in bytes transferred to a backup vault at the time that the job status was queried. |
| `BackupOptions` | map<string, string> | no |  | Specifies the backup option for a selected resource. This option is only available for Windows Volume Shadow Copy Service (VSS) backup jobs.<br>Valid values: Set to `"WindowsVSS":"enabled"` to enable the `WindowsVSS` backup option and create a Windows VSS backup. Set to `"WindowsVSS":"disabled"` to create a regular backup. If you specify an invalid option, you get an `InvalidParameterValueException` exception. |
| `BackupType` | string | no |  | Represents the type of backup for a backup job. |
| `ParentJobId` | string | no |  | This uniquely identifies a request to Backup to back up a resource. The return will be the parent (composite) job ID. |
| `IsParent` | boolean | no | model default `false` | This is a boolean value indicating this is a parent (composite) backup job. |
| `ResourceName` | string | no |  | The non-unique name of the resource that belongs to the specified backup. |
| `InitiationDate` | timestamp | no |  | The date on which the backup job was initiated. |
| `MessageCategory` | string | no |  | This parameter is the job count for the specified message category.<br>Example strings may include `AccessDenied`, `SUCCESS`, `AGGREGATE_ALL`, and `INVALIDPARAMETERS`. See [Monitoring](https://docs.aws.amazon.com/aws-backup/latest/devguide/monitoring.html) for a list of MessageCategory strings.<br>The the value ANY returns count of all message categories.<br>`AGGREGATE_ALL` aggregates job counts for all message categories and returns the sum. |

### BackupJobState

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `PENDING` |  |
| `RUNNING` |  |
| `ABORTING` |  |
| `ABORTED` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `EXPIRED` |  |
| `PARTIAL` |  |

### BackupJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `PENDING` |  |
| `RUNNING` |  |
| `ABORTING` |  |
| `ABORTED` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `EXPIRED` |  |
| `PARTIAL` |  |
| `AGGREGATE_ALL` |  |
| `ANY` |  |

### BackupJobSummary

- Kind: structure
- This is a summary of jobs created or running within the most recent 14 days.<br>The returned summary may contain the following: Region, Account, State, RestourceType, MessageCategory, StartTime, EndTime, and Count of included jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no |  | The Amazon Web Services Regions within the job summary. |
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The account ID that owns the jobs within the summary. |
| `State` | [BackupJobStatus](shapes-1.md#backupjobstatus) | no |  | This value is job count for jobs with the specified state. |
| `ResourceType` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | This value is the job count for the specified resource type. The request `GetSupportedResourceTypes` returns strings for supported resource types. |
| `MessageCategory` | string | no |  | This parameter is the job count for the specified message category.<br>Example strings include `AccessDenied`, `Success`, and `InvalidParameters`. See [Monitoring](https://docs.aws.amazon.com/aws-backup/latest/devguide/monitoring.html) for a list of MessageCategory strings.<br>The the value ANY returns count of all message categories.<br>`AGGREGATE_ALL` aggregates job counts for all message categories and returns the sum. |
| `Count` | integer | no | model default `0` | The value as a number of jobs in a job summary. |
| `StartTime` | timestamp | no |  | The value of time in number format of a job start time.<br>This value is the time in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `EndTime` | timestamp | no |  | The value of time in number format of a job end time.<br>This value is the time in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |

### BackupPlan

- Kind: structure
- Contains an optional backup plan display name and an array of `BackupRule` objects, each of which specifies a backup rule. Each rule in a backup plan is a separate scheduled task and can back up a different selection of Amazon Web Services resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanName` | string | yes |  | The display name of a backup plan. Must contain only alphanumeric or '-\_.' special characters.<br>If this is set in the console, it can contain 1 to 50 characters; if this is set through CLI or API, it can contain 1 to 200 characters. |
| `Rules` | list<[BackupRule](shapes-1.md#backuprule)> | yes |  | An array of `BackupRule` objects, each of which specifies a scheduled task that is used to back up a selection of resources. |
| `AdvancedBackupSettings` | list<[AdvancedBackupSetting](shapes-1.md#advancedbackupsetting)> | no |  | Contains a list of `BackupOptions` for each resource type. |
| `ScanSettings` | list<[ScanSetting](shapes-1.md#scansetting)> | no |  | Contains your scanning configuration for the backup plan and includes the Malware scanner, your selected resources, and scanner role. |

### BackupPlanInput

- Kind: structure
- Contains an optional backup plan display name and an array of `BackupRule` objects, each of which specifies a backup rule. Each rule in a backup plan is a separate scheduled task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanName` | string | yes |  | The display name of a backup plan. Must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `Rules` | list<[BackupRuleInput](shapes-1.md#backupruleinput)> | yes |  | An array of `BackupRule` objects, each of which specifies a scheduled task that is used to back up a selection of resources. |
| `AdvancedBackupSettings` | list<[AdvancedBackupSetting](shapes-1.md#advancedbackupsetting)> | no |  | Specifies a list of `BackupOptions` for each resource type. These settings are only available for Windows Volume Shadow Copy Service (VSS) backup jobs. |
| `ScanSettings` | list<[ScanSetting](shapes-1.md#scansetting)> | no |  | Contains your scanning configuration for the backup rule and includes the malware scanner, and scan mode of either full or incremental. |

### BackupPlanTemplatesListMember

- Kind: structure
- An object specifying metadata associated with a backup plan template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanTemplateId` | string | no |  | Uniquely identifies a stored backup plan template. |
| `BackupPlanTemplateName` | string | no |  | The optional display name of a backup plan template. |

### BackupPlansListMember

- Kind: structure
- Contains metadata about a backup plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a backup plan; for example, `arn:aws:backup:us-east-1:123456789012:plan:8F81F553-3A74-4A3F-B93D-B3360DC80C50`. |
| `BackupPlanId` | string | no |  | Uniquely identifies a backup plan. |
| `CreationDate` | timestamp | no |  | The date and time a resource backup plan is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `DeletionDate` | timestamp | no |  | The date and time a backup plan is deleted, in Unix format and Coordinated Universal Time (UTC). The value of `DeletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `VersionId` | string | no |  | Unique, randomly generated, Unicode, UTF-8 encoded strings that are at most 1,024 bytes long. Version IDs cannot be edited. |
| `BackupPlanName` | string | no |  | The display name of a saved backup plan. |
| `CreatorRequestId` | string | no |  | A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. This parameter is optional.<br>If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `LastExecutionDate` | timestamp | no |  | The last time this backup plan was run. A date and time, in Unix format and Coordinated Universal Time (UTC). The value of `LastExecutionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `AdvancedBackupSettings` | list<[AdvancedBackupSetting](shapes-1.md#advancedbackupsetting)> | no |  | Contains a list of `BackupOptions` for a resource type. |

### BackupRule

- Kind: structure
- Specifies a scheduled task used to back up a selection of resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | yes | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | A display name for a backup rule. Must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `TargetBackupVaultName` | string | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `TargetLogicallyAirGappedBackupVaultArn` | string | no |  | The ARN of a logically air-gapped vault. ARN must be in the same account and Region. If provided, supported fully managed resources back up directly to logically air-gapped vault, while other supported resources create a temporary (billable) snapshot in backup vault, then copy it to logically air-gapped vault. Unsupported resources only back up to the specified backup vault. |
| `ScheduleExpression` | string | no |  | A cron expression in UTC specifying when Backup initiates a backup job. When no CRON expression is provided, Backup will use the default expression `cron(0 5 ? * * *)`.<br>For more information about Amazon Web Services cron expressions, see [Schedule Expressions for Rules](https://docs.aws.amazon.com/AmazonCloudWatch/latest/events/ScheduledEvents.html) in the Amazon CloudWatch Events User Guide.<br>Two examples of Amazon Web Services cron expressions are `15 * ? * * *` (take a backup every hour at 15 minutes past the hour) and `0 12 * * ? *` (take a backup every day at 12 noon UTC).<br>For a table of examples, click the preceding link and scroll down the page. |
| `StartWindowMinutes` | long | no |  | A value in minutes after a backup is scheduled before a job will be canceled if it doesn't start successfully. This value is optional. If this value is included, it must be at least 60 minutes to avoid errors.<br>During the start window, the backup job status remains in `CREATED` status until it has successfully begun or until the start window time has run out. If within the start window time Backup receives an error that allows the job to be retried, Backup will automatically retry to begin the job at least every 10 minutes until the backup successfully begins (the job status changes to `RUNNING`) or until the job status changes to `EXPIRED` (which is expected to occur when the start window time is over). |
| `CompletionWindowMinutes` | long | no |  | A value in minutes after a backup job is successfully started before it must be completed or it will be canceled by Backup. This value is optional. |
| `Lifecycle` | [Lifecycle](shapes-1.md#lifecycle) | no |  | The lifecycle defines when a protected resource is transitioned to cold storage and when it expires. Backup transitions and expires backups automatically according to the lifecycle that you define.<br>Backups transitioned to cold storage must be stored in cold storage for a minimum of 90 days. Therefore, the “retention” setting must be 90 days greater than the “transition to cold after days” setting. The “transition to cold after days” setting cannot be changed after a backup has been transitioned to cold.<br>Resource types that can transition to cold storage are listed in the [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource) table. Backup ignores this expression for other resource types. |
| `RecoveryPointTags` | map<string, string> | no | sensitive | The tags that are assigned to resources that are associated with this rule when restored from backup. |
| `RuleId` | string | no |  | Uniquely identifies a rule that is used to schedule the backup of a selection of resources. |
| `CopyActions` | list<[CopyAction](shapes-1.md#copyaction)> | no |  | An array of `CopyAction` objects, which contains the details of the copy operation. |
| `EnableContinuousBackup` | boolean | no |  | Specifies whether Backup creates continuous backups. True causes Backup to create continuous backups capable of point-in-time restore (PITR). False (or not specified) causes Backup to create snapshot backups. |
| `ScheduleExpressionTimezone` | string | no |  | The timezone in which the schedule expression is set. By default, ScheduleExpressions are in UTC. You can modify this to a specified timezone. |
| `IndexActions` | list<[IndexAction](shapes-1.md#indexaction)> | no |  | IndexActions is an array you use to specify how backup data should be indexed.<br>eEach BackupRule can have 0 or 1 IndexAction, as each backup can have up to one index associated with it.<br>Within the array is ResourceType. Only one will be accepted for each BackupRule. |
| `ScanActions` | list<[ScanAction](shapes-1.md#scanaction)> | no |  | Contains your scanning configuration for the backup rule and includes the malware scanner, and scan mode of either full or incremental. |
| `LocalBackupConfiguration` | [LocalBackupConfiguration](shapes-1.md#localbackupconfiguration) | no |  | Contains the backup settings for resources that you register with a backup appliance. These settings apply only to registered resources, which always back up to the local backup vault of their appliance. For other resources, Backup ignores this setting. |

### BackupRuleInput

- Kind: structure
- Specifies a scheduled task used to back up a selection of resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | yes | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | A display name for a backup rule. Must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `TargetBackupVaultName` | string | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `TargetLogicallyAirGappedBackupVaultArn` | string | no |  | The ARN of a logically air-gapped vault. ARN must be in the same account and Region. If provided, supported fully managed resources back up directly to logically air-gapped vault, while other supported resources create a temporary (billable) snapshot in backup vault, then copy it to logically air-gapped vault. Unsupported resources only back up to the specified backup vault. |
| `ScheduleExpression` | string | no |  | A CRON expression in UTC specifying when Backup initiates a backup job. When no CRON expression is provided, Backup will use the default expression `cron(0 5 ? * * *)`. |
| `StartWindowMinutes` | long | no |  | A value in minutes after a backup is scheduled before a job will be canceled if it doesn't start successfully. This value is optional. If this value is included, it must be at least 60 minutes to avoid errors.<br>This parameter has a maximum value of 100 years (52,560,000 minutes).<br>During the start window, the backup job status remains in `CREATED` status until it has successfully begun or until the start window time has run out. If within the start window time Backup receives an error that allows the job to be retried, Backup will automatically retry to begin the job at least every 10 minutes until the backup successfully begins (the job status changes to `RUNNING`) or until the job status changes to `EXPIRED` (which is expected to occur when the start window time is over). |
| `CompletionWindowMinutes` | long | no |  | A value in minutes after a backup job is successfully started before it must be completed or it will be canceled by Backup. This value is optional. |
| `Lifecycle` | [Lifecycle](shapes-1.md#lifecycle) | no |  | The lifecycle defines when a protected resource is transitioned to cold storage and when it expires. Backup will transition and expire backups automatically according to the lifecycle that you define.<br>Backups transitioned to cold storage must be stored in cold storage for a minimum of 90 days. Therefore, the “retention” setting must be 90 days greater than the “transition to cold after days” setting. The “transition to cold after days” setting cannot be changed after a backup has been transitioned to cold storage.<br>Resource types that can transition to cold storage are listed in the [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource) table. Backup ignores this expression for other resource types.<br>This parameter has a maximum value of 100 years (36,500 days). |
| `RecoveryPointTags` | map<string, string> | no | sensitive | The tags to assign to the resources. |
| `CopyActions` | list<[CopyAction](shapes-1.md#copyaction)> | no |  | An array of `CopyAction` objects, which contains the details of the copy operation. |
| `EnableContinuousBackup` | boolean | no |  | Specifies whether Backup creates continuous backups. True causes Backup to create continuous backups capable of point-in-time restore (PITR). False (or not specified) causes Backup to create snapshot backups. |
| `ScheduleExpressionTimezone` | string | no |  | The timezone in which the schedule expression is set. By default, ScheduleExpressions are in UTC. You can modify this to a specified timezone. |
| `IndexActions` | list<[IndexAction](shapes-1.md#indexaction)> | no |  | There can up to one IndexAction in each BackupRule, as each backup can have 0 or 1 backup index associated with it.<br>Within the array is ResourceTypes. Only 1 resource type will be accepted for each BackupRule. Valid values:<br>- `EBS` for Amazon Elastic Block Store<br>- `S3` for Amazon Simple Storage Service (Amazon S3) |
| `ScanActions` | list<[ScanAction](shapes-1.md#scanaction)> | no |  | Contains your scanning configuration for the backup rule and includes the malware scanner, and scan mode of either full or incremental. |
| `LocalBackupConfiguration` | [LocalBackupConfiguration](shapes-1.md#localbackupconfiguration) | no |  | Contains the backup settings for resources that you register with a backup appliance. These settings apply only to registered resources, which always back up to the local backup vault of their appliance. For other resources, Backup ignores this setting.<br>If you don't specify this setting, local backups are copied to the target backup vault of the rule and are retained in the local backup vault for the number of days in the rule's `Lifecycle`. For snapshot backups, Backup also deletes a local backup earlier if a newer backup of the same resource exists in the local backup vault and the copy to the target backup vault has completed successfully. |

### BackupSelection

- Kind: structure
- Used to specify a set of resources to a backup plan.<br>We recommend that you specify conditions, tags, or resources to include or exclude. Otherwise, Backup attempts to select all supported and opted-in storage resources, which could have unintended cost implications.<br>For more information, see [Assigning resources programmatically](https://docs.aws.amazon.com/aws-backup/latest/devguide/assigning-resources.html#assigning-resources-json).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectionName` | string | yes | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The display name of a resource selection document. Must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `IamRoleArn` | string | yes |  | The ARN of the IAM role that Backup uses to authenticate when backing up the target resource; for example, `arn:aws:iam::123456789012:role/S3Access`. |
| `Resources` | list<string> | no |  | The Amazon Resource Names (ARNs) of the resources to assign to a backup plan. The maximum number of ARNs is 500 without wildcards, or 30 ARNs with wildcards.<br>If you need to assign many resources to a backup plan, consider a different resource selection strategy, such as assigning all resources of a resource type or refining your resource selection using tags.<br>If you specify multiple ARNs, the resources much match any of the ARNs (OR logic).<br>Note:<br>When using wildcards in ARN patterns for backup selections, the asterisk (\*) must appear at the end of the ARN string (prefix pattern). For example, `arn:aws:s3:::my-bucket-*` is valid, but `arn:aws:s3:::*-logs` is not supported. |
| `ListOfTags` | list<[Condition](shapes-1.md#condition)> | no |  | The conditions that you define to assign resources to your backup plans using tags. For example, `"StringEquals": { "ConditionKey": "backup", "ConditionValue": "daily"}`.<br>`ListOfTags` supports only `StringEquals`. Condition operators are case sensitive.<br>If you specify multiple conditions, the resources much match any of the conditions (OR logic). |
| `NotResources` | list<string> | no |  | The Amazon Resource Names (ARNs) of the resources to exclude from a backup plan. The maximum number of ARNs is 500 without wildcards, or 30 ARNs with wildcards.<br>If you need to exclude many resources from a backup plan, consider a different resource selection strategy, such as assigning only one or a few resource types or refining your resource selection using tags. |
| `Conditions` | [Conditions](shapes-1.md#conditions) | no |  | The conditions that you define to assign resources to your backup plans using tags. For example, `"StringEquals": { "ConditionKey": "aws:ResourceTag/backup", "ConditionValue": "daily" }`.<br>`Conditions` supports `StringEquals`, `StringLike`, `StringNotEquals`, and `StringNotLike`. Condition operators are case sensitive.<br>If you specify multiple conditions, the resources much match all conditions (AND logic). |

### BackupSelectionsListMember

- Kind: structure
- Contains metadata about a `BackupSelection` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectionId` | string | no |  | Uniquely identifies a request to assign a set of resources to a backup plan. |
| `SelectionName` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The display name of a resource selection document. |
| `BackupPlanId` | string | no |  | Uniquely identifies a backup plan. |
| `CreationDate` | timestamp | no |  | The date and time a backup plan is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CreatorRequestId` | string | no |  | A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. This parameter is optional.<br>If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `IamRoleArn` | string | no |  | Specifies the IAM role Amazon Resource Name (ARN) to create the target recovery point; for example, `arn:aws:iam::123456789012:role/S3Access`. |

### BackupVaultEvent

- Kind: enum

| Value | Description |
|---|---|
| `BACKUP_JOB_STARTED` |  |
| `BACKUP_JOB_COMPLETED` |  |
| `BACKUP_JOB_SUCCESSFUL` |  |
| `BACKUP_JOB_FAILED` |  |
| `BACKUP_JOB_EXPIRED` |  |
| `RESTORE_JOB_STARTED` |  |
| `RESTORE_JOB_COMPLETED` |  |
| `RESTORE_JOB_SUCCESSFUL` |  |
| `RESTORE_JOB_FAILED` |  |
| `COPY_JOB_STARTED` |  |
| `COPY_JOB_SUCCESSFUL` |  |
| `COPY_JOB_FAILED` |  |
| `RECOVERY_POINT_MODIFIED` |  |
| `BACKUP_PLAN_CREATED` |  |
| `BACKUP_PLAN_MODIFIED` |  |
| `S3_BACKUP_OBJECT_FAILED` |  |
| `S3_RESTORE_OBJECT_FAILED` |  |
| `CONTINUOUS_BACKUP_INTERRUPTED` |  |
| `RECOVERY_POINT_INDEX_COMPLETED` |  |
| `RECOVERY_POINT_INDEX_DELETED` |  |
| `RECOVERY_POINT_INDEXING_FAILED` |  |
| `EKS_RESTORE_OBJECT_FAILED` |  |
| `EKS_RESTORE_OBJECT_SKIPPED` |  |
| `EKS_BACKUP_OBJECT_FAILED` |  |
| `EKS_RESTORE_MODIFICATION_SUCCESS` |  |
| `EKS_RESTORE_MODIFICATION_FAILED` |  |
| `LOG_BACKUP_PENDING` |  |
| `LOG_BACKUP_CAPTURING` |  |
| `LOG_BACKUP_NOT_CAPTURING` |  |
| `LOG_BACKUP_UNKNOWN` |  |
| `LOG_BACKUP_RANGE_BREAK` |  |
| `ACCESS_POINT_AVAILABLE` |  |
| `ACCESS_POINT_CREATION_FAILED` |  |
| `ACCESS_POINT_DELETED` |  |
| `ACCESS_POINT_DELETION_FAILED` |  |
| `ACCESS_POINT_EXPIRED` |  |
| `ACCESS_POINT_DISASSOCIATED` |  |

### CalculatedLifecycle

- Kind: structure
- Contains `DeleteAt` and `MoveToColdStorageAt` timestamps, which are used to specify a lifecycle for a recovery point.<br>The lifecycle defines when a protected resource is transitioned to cold storage and when it expires. Backup transitions and expires backups automatically according to the lifecycle that you define.<br>Backups transitioned to cold storage must be stored in cold storage for a minimum of 90 days. Therefore, the “retention” setting must be 90 days greater than the “transition to cold after days” setting. The “transition to cold after days” setting cannot be changed after a backup has been transitioned to cold.<br>Resource types that can transition to cold storage are listed in the [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource) table. Backup ignores this expression for other resource types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MoveToColdStorageAt` | timestamp | no |  | A timestamp that specifies when to transition a recovery point to cold storage. |
| `DeleteAt` | timestamp | no |  | A timestamp that specifies when to delete a recovery point. |

### Condition

- Kind: structure
- Contains an array of triplets made up of a condition type (such as `StringEquals`), a key, and a value. Used to filter resources using their tags and assign them to a backup plan. Case sensitive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionType` | [ConditionType](shapes-1.md#conditiontype) | yes |  | An operation applied to a key-value pair used to assign resources to your backup plan. Condition only supports `StringEquals`. For more flexible assignment options, including `StringLike` and the ability to exclude resources from your backup plan, use `Conditions` (with an "s" on the end) for your [`BackupSelection`](https://docs.aws.amazon.com/aws-backup/latest/devguide/API_BackupSelection.html). |
| `ConditionKey` | string | yes |  | The key in a key-value pair. For example, in the tag `Department: Accounting`, `Department` is the key. |
| `ConditionValue` | string | yes |  | The value in a key-value pair. For example, in the tag `Department: Accounting`, `Accounting` is the value. |

### ConditionParameter

- Kind: structure
- Includes information about tags you define to assign tagged resources to a backup plan.<br>Include the prefix `aws:ResourceTag` in your tags. For example, `"aws:ResourceTag/TagKey1": "Value1"`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionKey` | string | no |  | The key in a key-value pair. For example, in the tag `Department: Accounting`, `Department` is the key. |
| `ConditionValue` | string | no |  | The value in a key-value pair. For example, in the tag `Department: Accounting`, `Accounting` is the value. |

### ConditionType

- Kind: enum

| Value | Description |
|---|---|
| `STRINGEQUALS` |  |

### Conditions

- Kind: structure
- Contains information about which resources to include or exclude from a backup plan using their tags. Conditions are case sensitive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringEquals` | list<[ConditionParameter](shapes-1.md#conditionparameter)> | no |  | Filters the values of your tagged resources for only those resources that you tagged with the same value. Also called "exact matching." |
| `StringNotEquals` | list<[ConditionParameter](shapes-1.md#conditionparameter)> | no |  | Filters the values of your tagged resources for only those resources that you tagged that do not have the same value. Also called "negated matching." |
| `StringLike` | list<[ConditionParameter](shapes-1.md#conditionparameter)> | no |  | Filters the values of your tagged resources for matching tag values with the use of a wildcard character (\*) anywhere in the string. For example, "prod\*" or "\*rod\*" matches the tag value "production". |
| `StringNotLike` | list<[ConditionParameter](shapes-1.md#conditionparameter)> | no |  | Filters the values of your tagged resources for non-matching tag values with the use of a wildcard character (\*) anywhere in the string. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Backup can't perform the action that you requested until it finishes performing a previous action. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |
| `Type` | string | no |  |  |
| `Context` | string | no |  |  |

### ControlInputParameter

- Kind: structure
- The parameters for a control. A control can have zero, one, or more than one parameter. An example of a control with two parameters is: "backup plan frequency is at least `daily` and the retention period is at least `1 year`". The first parameter is `daily`. The second parameter is `1 year`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no |  | The name of a parameter, for example, `BackupPlanFrequency`. |
| `ParameterValue` | string | no |  | The value of parameter, for example, `hourly`. |

### ControlScope

- Kind: structure
- A framework consists of one or more controls. Each control has its own control scope. The control scope can include one or more resource types, a combination of a tag key and value, or a combination of one resource type and one resource ID. If no scope is specified, evaluations for the rule are triggered when any resource in your recording group changes in configuration.<br>Note:<br>To set a control scope that includes all of a particular resource, leave the `ControlScope` empty or do not pass it when calling `CreateFramework`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceResourceIds` | list<string> | no | length 1..100 | The ID of the only Amazon Web Services resource that you want your control scope to contain. |
| `ComplianceResourceTypes` | list<string> | no |  | Describes whether the control scope includes one or more types of resources, such as `EFS` or `RDS`. |
| `Tags` | map<string, string> | no |  | The tag key-value pair applied to those Amazon Web Services resources that you want to trigger an evaluation for a rule. A maximum of one key-value pair can be provided. The tag value is optional, but it cannot be an empty string if you are creating or editing a framework from the console (though the value can be an empty string when included in a CloudFormation template).<br>The structure to assign a tag is: `[{"Key":"string","Value":"string"}]`. |

### CopyAction

- Kind: structure
- The details of the copy operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Lifecycle` | [Lifecycle](shapes-1.md#lifecycle) | no |  |  |
| `DestinationBackupVaultArn` | string | yes |  | An Amazon Resource Name (ARN) that uniquely identifies the destination backup vault for the copied backup. For example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |

### CopyJob

- Kind: structure
- Contains detailed information about a copy job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The account ID that owns the copy job. |
| `CopyJobId` | string | no |  | Uniquely identifies a copy job. |
| `SourceBackupVaultArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a source copy vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `SourceRecoveryPointArn` | string | no |  | An ARN that uniquely identifies a source recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `DestinationBackupVaultArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a destination copy vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `DestinationVaultType` | string | no |  | The type of destination backup vault where the copied recovery point is stored. Valid values are `BACKUP_VAULT` for standard backup vaults and `LOGICALLY_AIR_GAPPED_BACKUP_VAULT` for logically air-gapped vaults. |
| `DestinationVaultLockState` | string | no |  | The lock state of the destination backup vault. For logically air-gapped vaults, this indicates whether the vault is locked in compliance mode. Valid values include `LOCKED` and `UNLOCKED`. |
| `DestinationRecoveryPointArn` | string | no |  | An ARN that uniquely identifies a destination recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `DestinationEncryptionKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the KMS key used to encrypt the copied backup in the destination vault. This can be a customer-managed key or an Amazon Web Services managed key. |
| `DestinationRecoveryPointLifecycle` | [Lifecycle](shapes-1.md#lifecycle) | no |  |  |
| `ResourceArn` | string | no |  | The Amazon Web Services resource to be copied; for example, an Amazon Elastic Block Store (Amazon EBS) volume or an Amazon Relational Database Service (Amazon RDS) database. |
| `CreationDate` | timestamp | no |  | The date and time a copy job is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CompletionDate` | timestamp | no |  | The date and time a copy job is completed, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `State` | [CopyJobState](shapes-1.md#copyjobstate) | no |  | The current state of a copy job. |
| `StatusMessage` | string | no |  | A detailed message explaining the status of the job to copy a resource. |
| `BackupSizeInBytes` | long | no |  | The size, in bytes, of a copy job. |
| `IamRoleArn` | string | no |  | Specifies the IAM role ARN used to copy the target recovery point; for example, `arn:aws:iam::123456789012:role/S3Access`. |
| `CreatedBy` | [RecoveryPointCreator](shapes-1.md#recoverypointcreator) | no |  |  |
| `CreatedByBackupJobId` | string | no |  | The backup job ID that initiated this copy job. Only applicable to scheduled copy jobs and automatic copy jobs to logically air-gapped vault. |
| `ResourceType` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The type of Amazon Web Services resource to be copied; for example, an Amazon Elastic Block Store (Amazon EBS) volume or an Amazon Relational Database Service (Amazon RDS) database. |
| `ParentJobId` | string | no |  | This uniquely identifies a request to Backup to copy a resource. The return will be the parent (composite) job ID. |
| `IsParent` | boolean | no | model default `false` | This is a boolean value indicating this is a parent (composite) copy job. |
| `CompositeMemberIdentifier` | string | no |  | The identifier of a resource within a composite group, such as nested (child) recovery point belonging to a composite (parent) stack. The ID is transferred from the [logical ID](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resources-section-structure.html#resources-section-structure-syntax) within a stack. |
| `NumberOfChildJobs` | long | no |  | The number of child (nested) copy jobs. |
| `ChildJobsInState` | map<[CopyJobState](shapes-1.md#copyjobstate), long> | no |  | This returns the statistics of the included child (nested) copy jobs. |
| `ResourceName` | string | no |  | The non-unique name of the resource that belongs to the specified backup. |
| `MessageCategory` | string | no |  | This parameter is the job count for the specified message category.<br>Example strings may include `AccessDenied`, `SUCCESS`, `AGGREGATE_ALL`, and `InvalidParameters`. See [Monitoring](https://docs.aws.amazon.com/aws-backup/latest/devguide/monitoring.html) for a list of MessageCategory strings.<br>The the value ANY returns count of all message categories.<br>`AGGREGATE_ALL` aggregates job counts for all message categories and returns the sum |

### CopyJobState

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `RUNNING` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `PARTIAL` |  |

### CopyJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `RUNNING` |  |
| `ABORTING` |  |
| `ABORTED` |  |
| `COMPLETING` |  |
| `COMPLETED` |  |
| `FAILING` |  |
| `FAILED` |  |
| `PARTIAL` |  |
| `AGGREGATE_ALL` |  |
| `ANY` |  |

### CopyJobSummary

- Kind: structure
- This is a summary of copy jobs created or running within the most recent 14 days.<br>The returned summary may contain the following: Region, Account, State, RestourceType, MessageCategory, StartTime, EndTime, and Count of included jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no |  | The Amazon Web Services Regions within the job summary. |
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The account ID that owns the jobs within the summary. |
| `State` | [CopyJobStatus](shapes-1.md#copyjobstatus) | no |  | This value is job count for jobs with the specified state. |
| `ResourceType` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | This value is the job count for the specified resource type. The request `GetSupportedResourceTypes` returns strings for supported resource types |
| `MessageCategory` | string | no |  | This parameter is the job count for the specified message category.<br>Example strings include `AccessDenied`, `Success`, and `InvalidParameters`. See [Monitoring](https://docs.aws.amazon.com/aws-backup/latest/devguide/monitoring.html) for a list of MessageCategory strings.<br>The the value ANY returns count of all message categories.<br>`AGGREGATE_ALL` aggregates job counts for all message categories and returns the sum. |
| `Count` | integer | no | model default `0` | The value as a number of jobs in a job summary. |
| `StartTime` | timestamp | no |  | The value of time in number format of a job start time.<br>This value is the time in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `EndTime` | timestamp | no |  | The value of time in number format of a job end time.<br>This value is the time in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |

### DateRange

- Kind: structure
- This is a resource filter containing FromDate: DateTime and ToDate: DateTime. Both values are required. Future DateTime values are not permitted.<br>The date and time are in Unix format and Coordinated Universal Time (UTC), and it is accurate to milliseconds ((milliseconds are optional). For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromDate` | timestamp | yes |  | This value is the beginning date, inclusive.<br>The date and time are in Unix format and Coordinated Universal Time (UTC), and it is accurate to milliseconds (milliseconds are optional). |
| `ToDate` | timestamp | yes |  | This value is the end date, inclusive.<br>The date and time are in Unix format and Coordinated Universal Time (UTC), and it is accurate to milliseconds (milliseconds are optional). |

### DependencyFailureException

- Kind: structure (error, server)
- A dependent Amazon Web Services service or resource returned an error to the Backup service, and the action cannot be completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |
| `Type` | string | no |  |  |
| `Context` | string | no |  |  |

### EncryptionKeyType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_OWNED_KMS_KEY` |  |
| `CUSTOMER_MANAGED_KMS_KEY` |  |

### Framework

- Kind: structure
- Contains detailed information about a framework. Frameworks contain controls, which evaluate and report on your backup events and resources. Frameworks generate daily compliance results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FrameworkName` | string | no | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of a framework. This name is between 1 and 256 characters, starting with a letter, and consisting of letters (a-z, A-Z), numbers (0-9), and underscores (\_). |
| `FrameworkArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `FrameworkDescription` | string | no | length 0..1024; pattern `\S` | An optional description of the framework with a maximum 1,024 characters. |
| `NumberOfControls` | integer | no | model default `0` | The number of controls contained by the framework. |
| `CreationTime` | timestamp | no |  | The date and time that a framework is created, in ISO 8601 representation. The value of `CreationTime` is accurate to milliseconds. For example, 2020-07-10T15:00:00.000-08:00 represents the 10th of July 2020 at 3:00 PM 8 hours behind UTC. |
| `DeploymentStatus` | string | no |  | The deployment status of a framework. The statuses are:<br>`CREATE_IN_PROGRESS \| UPDATE_IN_PROGRESS \| DELETE_IN_PROGRESS \| COMPLETED \| FAILED` |

### FrameworkControl

- Kind: structure
- Contains detailed information about all of the controls of a framework. Each framework must contain at least one control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ControlName` | string | yes |  | The name of a control. This name is between 1 and 256 characters. |
| `ControlInputParameters` | list<[ControlInputParameter](shapes-1.md#controlinputparameter)> | no |  | The name/value pairs. |
| `ControlScope` | [ControlScope](shapes-1.md#controlscope) | no |  | The scope of a control. The control scope defines what the control will evaluate. Three examples of control scopes are: a specific backup plan, all backup plans with a specific tag, or all backup plans.<br>For more information, see [`ControlScope`.](https://docs.aws.amazon.com/aws-backup/latest/devguide/API_ControlScope.html) |

### Index

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### IndexAction

- Kind: structure
- This is an optional array within a BackupRule.<br>IndexAction consists of one ResourceTypes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceTypes` | list<string> | no |  | 0 or 1 index action will be accepted for each BackupRule.<br>Valid values:<br>- `EBS` for Amazon Elastic Block Store<br>- `S3` for Amazon Simple Storage Service (Amazon S3) |

### IndexStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACTIVE` |  |
| `FAILED` |  |
| `DELETING` |  |

### IndexedRecoveryPoint

- Kind: structure
- This is a recovery point that has an associated backup index.<br>Only recovery points with a backup index can be included in a search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecoveryPointArn` | string | no |  | An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45` |
| `SourceResourceArn` | string | no |  | A string of the Amazon Resource Name (ARN) that uniquely identifies the source resource. |
| `IamRoleArn` | string | no |  | This specifies the IAM role ARN used for this operation.<br>For example, arn:aws:iam::123456789012:role/S3Access |
| `BackupCreationDate` | timestamp | no |  | The date and time that a backup was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `ResourceType` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The resource type of the indexed recovery point.<br>- `EBS` for Amazon Elastic Block Store<br>- `S3` for Amazon Simple Storage Service (Amazon S3) |
| `IndexCreationDate` | timestamp | no |  | The date and time that a backup index was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `IndexStatus` | [IndexStatus](shapes-1.md#indexstatus) | no |  | This is the current status for the backup index associated with the specified recovery point.<br>Statuses are: `PENDING` \| `ACTIVE` \| `FAILED` \| `DELETING`<br>A recovery point with an index that has the status of `ACTIVE` can be included in a search. |
| `IndexStatusMessage` | string | no |  | A string in the form of a detailed message explaining the status of a backup index associated with the recovery point. |
| `BackupVaultArn` | string | no |  | An ARN that uniquely identifies the backup vault where the recovery point index is stored.<br>For example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |

### InvalidParameterValueException

- Kind: structure (error, client)
- Indicates that something is wrong with a parameter's value. For example, the value is out of range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |
| `Type` | string | no |  |  |
| `Context` | string | no |  |  |

### InvalidRequestException

- Kind: structure (error, client)
- Indicates that something is wrong with the input to the request. For example, a parameter is of the wrong type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |
| `Type` | string | no |  |  |
| `Context` | string | no |  |  |

### InvalidResourceStateException

- Kind: structure (error, client)
- Backup is already performing an action on this recovery point. It can't perform the action you requested until the first action finishes. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |
| `Type` | string | no |  |  |
| `Context` | string | no |  |  |

### KeyValue

- Kind: structure
- Pair of two related strings. Allowed characters are letters, white space, and numbers that can be represented in UTF-8 and the following characters: `+ - = . _ : /`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes |  | The tag key (String). The key can't start with `aws:`.<br>Length Constraints: Minimum length of 1. Maximum length of 128.<br>Pattern: `^(?![aA]{1}[wW]{1}[sS]{1}:)([\p{L}\p{Z}\p{N}_.:/=+\-@]+)$` |
| `Value` | string | yes |  | The value of the key.<br>Length Constraints: Maximum length of 256.<br>Pattern: `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` |

### LatestMpaApprovalTeamUpdate

- Kind: structure
- Contains information about the latest update to an MPA approval team association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MpaSessionArn` | string | no |  | The ARN of the MPA session associated with this update. |
| `Status` | [MpaSessionStatus](shapes-1.md#mpasessionstatus) | no |  | The current status of the MPA approval team update. |
| `StatusMessage` | string | no |  | A message describing the current status of the MPA approval team update. |
| `InitiationDate` | timestamp | no |  | The date and time when the MPA approval team update was initiated. |
| `ExpiryDate` | timestamp | no |  | The date and time when the MPA approval team update will expire. |

### LatestRevokeRequest

- Kind: structure
- Contains information about the latest request to revoke access to a backup vault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MpaSessionArn` | string | no |  | The ARN of the MPA session associated with this revoke request. |
| `Status` | [MpaRevokeSessionStatus](shapes-1.md#mparevokesessionstatus) | no |  | The current status of the revoke request. |
| `StatusMessage` | string | no |  | A message describing the current status of the revoke request. |
| `InitiationDate` | timestamp | no |  | The date and time when the revoke request was initiated. |
| `ExpiryDate` | timestamp | no |  | The date and time when the revoke request will expire. |

### LegalHold

- Kind: structure
- A legal hold is an administrative tool that helps prevent backups from being deleted while under a hold. While the hold is in place, backups under a hold cannot be deleted and lifecycle policies that would alter the backup status (such as transition to cold storage) are delayed until the legal hold is removed. A backup can have more than one legal hold. Legal holds are applied to one or more backups (also known as recovery points). These backups can be filtered by resource types and by resource IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Title` | string | no |  | The title of a legal hold. |
| `Status` | [LegalHoldStatus](shapes-1.md#legalholdstatus) | no |  | The status of the legal hold. |
| `Description` | string | no |  | The description of a legal hold. |
| `LegalHoldId` | string | no |  | The ID of the legal hold. |
| `LegalHoldArn` | string | no |  | The Amazon Resource Name (ARN) of the legal hold; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `CreationDate` | timestamp | no |  | The time when the legal hold was created. |
| `CancellationDate` | timestamp | no |  | The time when the legal hold was cancelled. |

### LegalHoldStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `CANCELING` |  |
| `CANCELED` |  |

### Lifecycle

- Kind: structure
- Specifies the time period, in days, before a recovery point transitions to cold storage or is deleted.<br>Backups transitioned to cold storage must be stored in cold storage for a minimum of 90 days. Therefore, on the console, the retention setting must be 90 days greater than the transition to cold after days setting. The transition to cold after days setting can't be changed after a backup has been transitioned to cold.<br>Resource types that can transition to cold storage are listed in the [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource) table. Backup ignores this expression for other resource types.<br>To remove the existing lifecycle and retention periods and keep your recovery points indefinitely, specify -1 for `MoveToColdStorageAfterDays` and `DeleteAfterDays`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MoveToColdStorageAfterDays` | long | no |  | The number of days after creation that a recovery point is moved to cold storage. |
| `DeleteAfterDays` | long | no |  | The number of days after creation that a recovery point is deleted. This value must be at least 90 days after the number of days specified in `MoveToColdStorageAfterDays`. |
| `OptInToArchiveForSupportedResources` | boolean | no |  | If the value is true, your backup plan transitions supported resources to archive (cold) storage tier in accordance with your lifecycle settings. |
| `DeleteAfterEvent` | [LifecycleDeleteAfterEvent](shapes-1.md#lifecycledeleteafterevent) | no |  | The event after which a recovery point is deleted. A recovery point with both `DeleteAfterDays` and `DeleteAfterEvent` will delete after whichever condition is satisfied first. Not valid as an input.<br>Valid values: `DELETE_AFTER_COPY` \| `DELETE_AFTER_NEXT_BACKUP`. |

### LifecycleDeleteAfterEvent

- Kind: enum

| Value | Description |
|---|---|
| `DELETE_AFTER_COPY` |  |
| `DELETE_AFTER_NEXT_BACKUP` |  |

### LimitExceededException

- Kind: structure (error, client)
- A limit in the request has been exceeded; for example, a maximum number of items allowed in a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |
| `Type` | string | no |  |  |
| `Context` | string | no |  |  |

### ListAccessPointsMember

- Kind: structure
- Contains metadata about a backup access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessPointArn` | string | yes | pattern `^(arn:aws[a-z-]*:backup:[a-z-\d]+:\d{12}:accesspoint/)[\da-z]{1}[\da-z-]{1,48}[\da-z]{1}(?<!-s3alias)(?<!-ext-s3alias)$` | The Amazon Resource Name (ARN) that uniquely identifies the backup access point. |
| `AccessPointMetadata` | map<string, string> | yes | sensitive | Metadata for the backup access point. After the backup access point reaches the `AVAILABLE` status, this map contains `S3AccessPointArn` and `S3AccessPointAlias`, which you use with standard Amazon S3 read APIs to access the backup data. For continuous recovery points, this map also contains `AccessPointInTime` (in format `2021-11-27T03:30:27Z`). The access point provides access to the content present in the backup at that specific time. |
| `BackupVaultArn` | string | no |  | The Amazon Resource Name (ARN) of the backup vault that contains the recovery point. |
| `BackupVaultName` | string | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of the backup vault that contains the recovery point. |
| `CreationTime` | timestamp | yes |  | The date and time that the backup access point was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `Name` | string | yes | length 3..50; pattern `^[\da-z]{1}[\da-z-]{1,48}[\da-z]{1}(?<!-s3alias)(?<!-ext-s3alias)$` | The name of the backup access point. |
| `RecoveryPointArn` | string | yes | pattern `^(arn:aws[a-z-]*:[a-z-\d]+:[a-z-\d]+:).+$` | The Amazon Resource Name (ARN) of the recovery point that the backup access point provides access to. |
| `ResourceArn` | string | yes | pattern `^(arn:aws[a-z-]*:[a-z-\d]+:).+$` | The Amazon Resource Name (ARN) of the resource that was backed up, such as an Amazon S3 bucket. |
| `ResourceType` | string | yes |  | The type of Amazon Web Services resource associated with the recovery point. For example, `S3` for Amazon Simple Storage Service. |
| `Status` | [AccessPointStatus](shapes-1.md#accesspointstatus) | yes |  | The current status of the backup access point. |
| `StatusMessage` | string | no |  | A message that provides additional detail about the status of the backup access point, such as the reason a creation or deletion attempt failed. |

### LocalBackupConfiguration

- Kind: structure
- Specifies how Backup handles backups of resources that you register with a backup appliance. Backups of these resources are stored in the local backup vault of the appliance. By default, Backup then copies each backup to the target backup vault of the backup rule.<br>Retention that you set here applies only to the backup in the local backup vault. It doesn't apply to copies in other vaults. Local backup vaults don't support cold storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupToLocalVaultOnly` | boolean | no |  | If the value is true, Backup stores backups only in the local backup vault of the appliance and doesn't copy them to the target backup vault of the backup rule. The default is false. |
| `DeleteAfterDays` | long | yes |  | The number of days after creation that a backup in the local backup vault is deleted. This retention period applies only to the local backup, not to its copies in other backup vaults. |
| `DeleteAfterNextBackup` | boolean | no |  | If the value is true, Backup deletes a backup in the local backup vault only when both of the following are true: a newer backup of the same resource exists in the same local backup vault, and the scheduled copy of the backup to the target backup vault has completed successfully. If `BackupToLocalVaultOnly` is true, there is no copy, so only the first condition applies. The backup is also deleted when the `DeleteAfterDays` retention period ends, whichever happens first.<br>This setting applies only to snapshot backups. Log backups follow the `DeleteAfterDays` retention period. |

### MalwareScanner

- Kind: enum

| Value | Description |
|---|---|
| `GUARDDUTY` |  |

### MissingParameterValueException

- Kind: structure (error, client)
- Indicates that a required parameter is missing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |
| `Type` | string | no |  |  |
| `Context` | string | no |  |  |

### MpaRevokeSessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `FAILED` |  |

### MpaSessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `APPROVED` |  |
| `FAILED` |  |

### ProtectedResource

- Kind: structure
- A structure that contains information about a backed-up resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `ResourceType` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The type of Amazon Web Services resource; for example, an Amazon Elastic Block Store (Amazon EBS) volume or an Amazon Relational Database Service (Amazon RDS) database. For Windows Volume Shadow Copy Service (VSS) backups, the only supported resource type is Amazon EC2. |
| `LastBackupTime` | timestamp | no |  | The date and time a resource was last backed up, in Unix format and Coordinated Universal Time (UTC). The value of `LastBackupTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `ResourceName` | string | no |  | The non-unique name of the resource that belongs to the specified backup. |
| `LastBackupVaultArn` | string | no |  | The ARN (Amazon Resource Name) of the backup vault that contains the most recent backup recovery point. |
| `LastRecoveryPointArn` | string | no |  | The ARN (Amazon Resource Name) of the most recent recovery point. |

### ProtectedResourceConditions

- Kind: structure
- The conditions that you define for resources in your restore testing plan using tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringEquals` | list<[KeyValue](shapes-1.md#keyvalue)> | no |  | Filters the values of your tagged resources for only those resources that you tagged with the same value. Also called "exact matching." |
| `StringNotEquals` | list<[KeyValue](shapes-1.md#keyvalue)> | no |  | Filters the values of your tagged resources for only those resources that you tagged that do not have the same value. Also called "negated matching." |

### RecoveryPointCreator

- Kind: structure
- Contains information about the backup plan and rule that Backup used to initiate the recovery point backup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanId` | string | no |  | Uniquely identifies a backup plan. |
| `BackupPlanArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a backup plan; for example, `arn:aws:backup:us-east-1:123456789012:plan:8F81F553-3A74-4A3F-B93D-B3360DC80C50`. |
| `BackupPlanName` | string | no |  | The name of the backup plan that created this recovery point. This provides human-readable context about which backup plan was responsible for the backup job. |
| `BackupPlanVersion` | string | no |  | Version IDs are unique, randomly generated, Unicode, UTF-8 encoded strings that are at most 1,024 bytes long. They cannot be edited. |
| `BackupRuleId` | string | no |  | Uniquely identifies a rule used to schedule the backup of a selection of resources. |
| `BackupRuleName` | string | no |  | The name of the backup rule within the backup plan that created this recovery point. This helps identify which specific rule triggered the backup job. |
| `BackupRuleCron` | string | no |  | The cron expression that defines the schedule for the backup rule. This shows the frequency and timing of when backups are automatically triggered. |
| `BackupRuleTimezone` | string | no |  | The timezone used for the backup rule schedule. This provides context for when backups are scheduled to run in the specified timezone. |

### RecoveryPointMember

- Kind: structure
- This is a recovery point which is a child (nested) recovery point of a parent (composite) recovery point. These recovery points can be disassociated from their parent (composite) recovery point, in which case they will no longer be a member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecoveryPointArn` | string | no |  | The Amazon Resource Name (ARN) of the parent (composite) recovery point. |
| `ResourceArn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies a saved resource. |
| `ResourceType` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The Amazon Web Services resource type that is saved as a recovery point. |
| `BackupVaultName` | string | no | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of the backup vault (the logical container in which backups are stored). |

### RecoveryPointSelection

- Kind: structure
- This specifies criteria to assign a set of resources, such as resource types or backup vaults.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VaultNames` | list<string> | no |  | These are the names of the vaults in which the selected recovery points are contained. |
| `ResourceIdentifiers` | list<string> | no |  | These are the resources included in the resource selection (including type of resources and vaults). |
| `DateRange` | [DateRange](shapes-1.md#daterange) | no |  |  |

### RecoveryPointStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `PARTIAL` |  |
| `DELETING` |  |
| `EXPIRED` |  |
| `AVAILABLE` |  |
| `STOPPED` |  |
| `CREATING` |  |

### ReportDeliveryChannel

- Kind: structure
- Contains information from your report plan about where to deliver your reports, specifically your Amazon S3 bucket name, S3 key prefix, and the formats of your reports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketName` | string | yes |  | The unique name of the S3 bucket that receives your reports. |
| `S3KeyPrefix` | string | no |  | The prefix for where Backup Audit Manager delivers your reports to Amazon S3. The prefix is this part of the following path: s3://your-bucket-name/`prefix`/Backup/us-west-2/year/month/day/report-name. If not specified, there is no prefix. |
| `Formats` | list<string> | no |  | The format of your reports: `CSV`, `JSON`, or both. If not specified, the default format is `CSV`. |

### ReportDestination

- Kind: structure
- Contains information from your report job about your report destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketName` | string | no |  | The unique name of the Amazon S3 bucket that receives your reports. |
| `S3Keys` | list<string> | no |  | The object key that uniquely identifies your reports in your S3 bucket. |

### ReportJob

- Kind: structure
- Contains detailed information about a report job. A report job compiles a report based on a report plan and publishes it to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportJobId` | string | no |  | The identifier for a report job. A unique, randomly generated, Unicode, UTF-8 encoded string that is at most 1,024 bytes long. Report job IDs cannot be edited. |
| `ReportPlanArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `ReportTemplate` | string | no |  | Identifies the report template for the report. Reports are built using a report template. The report templates are:<br>`RESOURCE_COMPLIANCE_REPORT \| CONTROL_COMPLIANCE_REPORT \| BACKUP_JOB_REPORT \| COPY_JOB_REPORT \| RESTORE_JOB_REPORT` |
| `CreationTime` | timestamp | no |  | The date and time that a report job is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CompletionTime` | timestamp | no |  | The date and time that a report job is completed, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `Status` | string | no |  | The status of a report job. The statuses are:<br>`CREATED \| RUNNING \| COMPLETED \| FAILED`<br>`COMPLETED` means that the report is available for your review at your designated destination. If the status is `FAILED`, review the `StatusMessage` for the reason. |
| `StatusMessage` | string | no |  | A message explaining the status of the report job. |
| `ReportDestination` | [ReportDestination](shapes-1.md#reportdestination) | no |  | The S3 bucket name and S3 keys for the destination where the report job publishes the report. |

### ReportPlan

- Kind: structure
- Contains detailed information about a report plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportPlanArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `ReportPlanName` | string | no | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of the report plan. This name is between 1 and 256 characters starting with a letter, and consisting of letters (a-z, A-Z), numbers (0-9), and underscores (\_). |
| `ReportPlanDescription` | string | no | length 0..1024; pattern `\S` | An optional description of the report plan with a maximum 1,024 characters. |
| `ReportSetting` | [ReportSetting](shapes-1.md#reportsetting) | no |  | Identifies the report template for the report. Reports are built using a report template. The report templates are:<br>`RESOURCE_COMPLIANCE_REPORT \| CONTROL_COMPLIANCE_REPORT \| BACKUP_JOB_REPORT \| COPY_JOB_REPORT \| RESTORE_JOB_REPORT`<br>If the report template is `RESOURCE_COMPLIANCE_REPORT` or `CONTROL_COMPLIANCE_REPORT`, this API resource also describes the report coverage by Amazon Web Services Regions and frameworks. |
| `ReportDeliveryChannel` | [ReportDeliveryChannel](shapes-1.md#reportdeliverychannel) | no |  | Contains information about where and how to deliver your reports, specifically your Amazon S3 bucket name, S3 key prefix, and the formats of your reports. |
| `DeploymentStatus` | string | no |  | The deployment status of a report plan. The statuses are:<br>`CREATE_IN_PROGRESS \| UPDATE_IN_PROGRESS \| DELETE_IN_PROGRESS \| COMPLETED` |
| `CreationTime` | timestamp | no |  | The date and time that a report plan is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `LastAttemptedExecutionTime` | timestamp | no |  | The date and time that a report job associated with this report plan last attempted to run, in Unix format and Coordinated Universal Time (UTC). The value of `LastAttemptedExecutionTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `LastSuccessfulExecutionTime` | timestamp | no |  | The date and time that a report job associated with this report plan last successfully ran, in Unix format and Coordinated Universal Time (UTC). The value of `LastSuccessfulExecutionTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |

### ReportSetting

- Kind: structure
- Contains detailed information about a report setting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportTemplate` | string | yes |  | Identifies the report template for the report. Reports are built using a report template. The report templates are:<br>`RESOURCE_COMPLIANCE_REPORT \| CONTROL_COMPLIANCE_REPORT \| BACKUP_JOB_REPORT \| COPY_JOB_REPORT \| RESTORE_JOB_REPORT \| SCAN_JOB_REPORT` |
| `FrameworkArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the frameworks a report covers. |
| `NumberOfFrameworks` | integer | no | model default `0` | The number of frameworks a report covers. |
| `Accounts` | list<string> | no |  | These are the accounts to be included in the report.<br>Use string value of `ROOT` to include all organizational units. |
| `OrganizationUnits` | list<string> | no |  | These are the Organizational Units to be included in the report. |
| `Regions` | list<string> | no |  | These are the Regions to be included in the report.<br>Use the wildcard as the string value to include all Regions. |

### ReportsInS3Configuration

- Kind: structure
- Contains information about where Backup delivers file-level error reports for jobs in a local backup vault, and which resource types the reports cover.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | yes | length 3..63; pattern `^[a-z0-9]+([.\-][a-z0-9]+)*$` | The name of the Amazon S3 bucket that receives the reports.<br>The name must be between 3 and 63 characters and can contain only lowercase letters, numbers, periods (.), and hyphens (-). |
| `KeyPrefix` | string | no | length 0..200 | The prefix that Backup adds to the object key of each report. If not specified, there is no prefix.<br>The prefix can be up to 200 characters and can contain letters, numbers, and the characters ! - \_ . \* ' ( ) /. |
| `ExpectedBucketOwner` | string | yes | pattern `^[0-9]{12}$` | The 12-digit account ID of the owner of the Amazon S3 bucket. The account must be your own account or an account in the same organization in Amazon Web Services Organizations. If the bucket is owned by a different account, Backup doesn't deliver the report. |
| `ResourceTypes` | list<string> | yes |  | The resource types to deliver file-level error reports for. Specify at least one resource type, and specify each resource type only once. Each resource type must support file-level error reports.<br>To get the resource types available in your account, use the `GetSupportedResourceTypes` API. |

### ResourceNotFoundException

- Kind: structure (error, client)
- A resource that is required for the action doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |
| `Type` | string | no |  |  |
| `Context` | string | no |  |  |

### ResourceSelection

- Kind: structure
- This contains metadata about resource selection for tiering configurations.<br>You can specify up to 5 different resource selections per tiering configuration. Data moved to lower-cost tier remains there until deletion (one-way transition).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resources` | list<string> | yes |  | An array of strings that either contains ARNs of the associated resources or contains a wildcard `*` to specify all resources. You can specify up to 100 specific resources per tiering configuration. |
| `TieringDownSettingsInDays` | integer | yes | range 60..36500 | The number of days after creation within a backup vault that an object can transition to the low cost warm storage tier. Must be a positive integer between 60 and 36500 days. |
| `ResourceType` | string | yes | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The type of Amazon Web Services resource; for example, `S3` for Amazon S3. For tiering configurations, this is currently limited to `S3`. |

### RestoreDeletionStatus

- Kind: enum

| Value | Description |
|---|---|
| `DELETING` |  |
| `FAILED` |  |
| `SUCCESSFUL` |  |

### RestoreJobCreator

- Kind: structure
- Contains information about the restore testing plan that Backup used to initiate the restore job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RestoreTestingPlanArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a restore testing plan. |

### RestoreJobState

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `PENDING` |  |
| `RUNNING` |  |
| `ABORTED` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `AGGREGATE_ALL` |  |
| `ANY` |  |

### RestoreJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `RUNNING` |  |
| `COMPLETED` |  |
| `ABORTED` |  |
| `FAILED` |  |

### RestoreJobSummary

- Kind: structure
- This is a summary of restore jobs created or running within the most recent 14 days.<br>The returned summary may contain the following: Region, Account, State, ResourceType, MessageCategory, StartTime, EndTime, and Count of included jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no |  | The Amazon Web Services Regions within the job summary. |
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The account ID that owns the jobs within the summary. |
| `State` | [RestoreJobState](shapes-1.md#restorejobstate) | no |  | This value is job count for jobs with the specified state. |
| `ResourceType` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | This value is the job count for the specified resource type. The request `GetSupportedResourceTypes` returns strings for supported resource types. |
| `Count` | integer | no | model default `0` | The value as a number of jobs in a job summary. |
| `StartTime` | timestamp | no |  | The value of time in number format of a job start time.<br>This value is the time in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `EndTime` | timestamp | no |  | The value of time in number format of a job end time.<br>This value is the time in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |

### RestoreJobsListMember

- Kind: structure
- Contains metadata about a restore job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The account ID that owns the restore job. |
| `RestoreJobId` | string | no |  | Uniquely identifies the job that restores a recovery point. |
| `RecoveryPointArn` | string | no |  | An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `SourceResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the original resource that was backed up. This provides context about what resource is being restored. |
| `BackupVaultArn` | string | no |  | The Amazon Resource Name (ARN) of the backup vault containing the recovery point being restored. This helps identify vault access policies and permissions. |
| `CreationDate` | timestamp | no |  | The date and time a restore job is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CompletionDate` | timestamp | no |  | The date and time a job to restore a recovery point is completed, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `Status` | [RestoreJobStatus](shapes-1.md#restorejobstatus) | no |  | A status code specifying the state of the job initiated by Backup to restore a recovery point. |
| `StatusMessage` | string | no |  | A detailed message explaining the status of the job to restore a recovery point. |
| `PercentDone` | string | no |  | Contains an estimated percentage complete of a job at the time the job status was queried. |
| `BackupSizeInBytes` | long | no |  | The size, in bytes, of the restored resource. |
| `IamRoleArn` | string | no |  | The IAM role ARN used to create the target recovery point; for example, `arn:aws:iam::123456789012:role/S3Access`. |
| `ExpectedCompletionTimeMinutes` | long | no |  | The amount of time in minutes that a job restoring a recovery point is expected to take. |
| `CreatedResourceArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `ResourceType` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The resource type of the listed restore jobs; for example, an Amazon Elastic Block Store (Amazon EBS) volume or an Amazon Relational Database Service (Amazon RDS) database. For Windows Volume Shadow Copy Service (VSS) backups, the only supported resource type is Amazon EC2. |
| `RecoveryPointCreationDate` | timestamp | no |  | The date on which a recovery point was created. |
| `IsParent` | boolean | no | model default `false` | This is a boolean value indicating whether the restore job is a parent (composite) restore job. |
| `ParentJobId` | string | no |  | This is the unique identifier of the parent restore job for the selected restore job. |
| `CreatedBy` | [RestoreJobCreator](shapes-1.md#restorejobcreator) | no |  | Contains identifying information about the creation of a restore job. |
| `ValidationStatus` | [RestoreValidationStatus](shapes-1.md#restorevalidationstatus) | no |  | The status of validation run on the indicated restore job. |
| `ValidationStatusMessage` | string | no |  | This describes the status of validation run on the indicated restore job. |
| `DeletionStatus` | [RestoreDeletionStatus](shapes-1.md#restoredeletionstatus) | no |  | This notes the status of the data generated by the restore test. The status may be `Deleting`, `Failed`, or `Successful`. |
| `DeletionStatusMessage` | string | no |  | This describes the restore job deletion status. |

### RestoreTestingPlanForCreate

- Kind: structure
- This contains metadata about a restore testing plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecoveryPointSelection` | [RestoreTestingRecoveryPointSelection](shapes-1.md#restoretestingrecoverypointselection) | yes |  | `RecoveryPointSelection` has five parameters (three required and two optional). The values you specify determine which recovery point is included in the restore test. You must indicate with `Algorithm` if you want the latest recovery point within your `SelectionWindowDays` or if you want a random recovery point, and you must indicate through `IncludeVaults` from which vaults the recovery points can be chosen.<br>`Algorithm` (required) Valid values: "`LATEST_WITHIN_WINDOW`" or "`RANDOM_WITHIN_WINDOW`".<br>`Recovery point types` (required) Valid values: "`SNAPSHOT`" and/or "`CONTINUOUS`". Include `SNAPSHOT` to restore only snapshot recovery points; include `CONTINUOUS` to restore continuous recovery points (point in time restore / PITR); use both to restore either a snapshot or a continuous recovery point. The recovery point will be determined by the value for `Algorithm`.<br>`IncludeVaults` (required). You must include one or more backup vaults. Use the wildcard ["\*"] or specific ARNs.<br>`SelectionWindowDays` (optional) Value must be an integer (in days) from 1 to 365. If not included, the value defaults to `30`.<br>`ExcludeVaults` (optional). You can choose to input one or more specific backup vault ARNs to exclude those vaults' contents from restore eligibility. Or, you can include a list of selectors. If this parameter and its value are not included, it defaults to empty list. |
| `RestoreTestingPlanName` | string | yes |  | The RestoreTestingPlanName is a unique string that is the name of the restore testing plan. This cannot be changed after creation, and it must consist of only alphanumeric characters and underscores. |
| `ScheduleExpression` | string | yes |  | A CRON expression in specified timezone when a restore testing plan is executed. When no CRON expression is provided, Backup will use the default expression `cron(0 5 ? * * *)`. |
| `ScheduleExpressionTimezone` | string | no |  | Optional. This is the timezone in which the schedule expression is set. By default, ScheduleExpressions are in UTC. You can modify this to a specified timezone. |
| `StartWindowHours` | integer | no | model default `0` | Defaults to 24 hours.<br>A value in hours after a restore test is scheduled before a job will be canceled if it doesn't start successfully. This value is optional. If this value is included, this parameter has a maximum value of 168 hours (one week). |

### RestoreTestingPlanForGet

- Kind: structure
- This contains metadata about a restore testing plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | yes |  | The date and time that a restore testing plan was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CreatorRequestId` | string | no |  | This identifies the request and allows failed requests to be retried without the risk of running the operation twice. If the request includes a `CreatorRequestId` that matches an existing backup plan, that plan is returned. This parameter is optional.<br>If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `LastExecutionTime` | timestamp | no |  | The last time a restore test was run with the specified restore testing plan. A date and time, in Unix format and Coordinated Universal Time (UTC). The value of `LastExecutionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `LastUpdateTime` | timestamp | no |  | The date and time that the restore testing plan was updated. This update is in Unix format and Coordinated Universal Time (UTC). The value of `LastUpdateTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `RecoveryPointSelection` | [RestoreTestingRecoveryPointSelection](shapes-1.md#restoretestingrecoverypointselection) | yes |  | The specified criteria to assign a set of resources, such as recovery point types or backup vaults. |
| `RestoreTestingPlanArn` | string | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a restore testing plan. |
| `RestoreTestingPlanName` | string | yes |  | The restore testing plan name. |
| `ScheduleExpression` | string | yes |  | A CRON expression in specified timezone when a restore testing plan is executed. When no CRON expression is provided, Backup will use the default expression `cron(0 5 ? * * *)`. |
| `ScheduleExpressionTimezone` | string | no |  | Optional. This is the timezone in which the schedule expression is set. By default, ScheduleExpressions are in UTC. You can modify this to a specified timezone. |
| `StartWindowHours` | integer | no | model default `0` | Defaults to 24 hours.<br>A value in hours after a restore test is scheduled before a job will be canceled if it doesn't start successfully. This value is optional. If this value is included, this parameter has a maximum value of 168 hours (one week). |

### RestoreTestingPlanForList

- Kind: structure
- This contains metadata about a restore testing plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | yes |  | The date and time that a restore testing plan was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `LastExecutionTime` | timestamp | no |  | The last time a restore test was run with the specified restore testing plan. A date and time, in Unix format and Coordinated Universal Time (UTC). The value of `LastExecutionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `LastUpdateTime` | timestamp | no |  | The date and time that the restore testing plan was updated. This update is in Unix format and Coordinated Universal Time (UTC). The value of `LastUpdateTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `RestoreTestingPlanArn` | string | yes |  | An Amazon Resource Name (ARN) that uniquely identifiesa restore testing plan. |
| `RestoreTestingPlanName` | string | yes |  | The restore testing plan name. |
| `ScheduleExpression` | string | yes |  | A CRON expression in specified timezone when a restore testing plan is executed. When no CRON expression is provided, Backup will use the default expression `cron(0 5 ? * * *)`. |
| `ScheduleExpressionTimezone` | string | no |  | Optional. This is the timezone in which the schedule expression is set. By default, ScheduleExpressions are in UTC. You can modify this to a specified timezone. |
| `StartWindowHours` | integer | no | model default `0` | Defaults to 24 hours.<br>A value in hours after a restore test is scheduled before a job will be canceled if it doesn't start successfully. This value is optional. If this value is included, this parameter has a maximum value of 168 hours (one week). |

### RestoreTestingPlanForUpdate

- Kind: structure
- This contains metadata about a restore testing plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecoveryPointSelection` | [RestoreTestingRecoveryPointSelection](shapes-1.md#restoretestingrecoverypointselection) | no |  | Required: `Algorithm`; `RecoveryPointTypes`; `IncludeVaults` (one or more).<br>Optional: SelectionWindowDays ('30' if not specified); `ExcludeVaults` (defaults to empty list if not listed). |
| `ScheduleExpression` | string | no |  | A CRON expression in specified timezone when a restore testing plan is executed. When no CRON expression is provided, Backup will use the default expression `cron(0 5 ? * * *)`. |
| `ScheduleExpressionTimezone` | string | no |  | Optional. This is the timezone in which the schedule expression is set. By default, ScheduleExpressions are in UTC. You can modify this to a specified timezone. |
| `StartWindowHours` | integer | no | model default `0` | Defaults to 24 hours.<br>A value in hours after a restore test is scheduled before a job will be canceled if it doesn't start successfully. This value is optional. If this value is included, this parameter has a maximum value of 168 hours (one week). |

### RestoreTestingRecoveryPointSelection

- Kind: structure
- `RecoveryPointSelection` has five parameters (three required and two optional). The values you specify determine which recovery point is included in the restore test. You must indicate with `Algorithm` if you want the latest recovery point within your `SelectionWindowDays` or if you want a random recovery point, and you must indicate through `IncludeVaults` from which vaults the recovery points can be chosen.<br>`Algorithm` (required) Valid values: "`LATEST_WITHIN_WINDOW`" or "`RANDOM_WITHIN_WINDOW`".<br>`Recovery point types` (required) Valid values: "`SNAPSHOT`" and/or "`CONTINUOUS`". Include `SNAPSHOT` to restore only snapshot recovery points; include `CONTINUOUS` to restore continuous recovery points (point in time restore / PITR); use both to restore either a snapshot or a continuous recovery point. The recovery point will be determined by the value for `Algorithm`.<br>`IncludeVaults` (required). You must include one or more backup vaults. Use the wildcard ["\*"] or specific ARNs.<br>`SelectionWindowDays` (optional) Value must be an integer (in days) from 1 to 365. If not included, the value defaults to `30`.<br>`ExcludeVaults` (optional). You can choose to input one or more specific backup vault ARNs to exclude those vaults' contents from restore eligibility. Or, you can include a list of selectors. If this parameter and its value are not included, it defaults to empty list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Algorithm` | [RestoreTestingRecoveryPointSelectionAlgorithm](shapes-1.md#restoretestingrecoverypointselectionalgorithm) | no |  | Acceptable values include "LATEST_WITHIN_WINDOW" or "RANDOM_WITHIN_WINDOW" |
| `ExcludeVaults` | list<string> | no |  | Accepted values include specific ARNs or list of selectors. Defaults to empty list if not listed. |
| `IncludeVaults` | list<string> | no |  | Accepted values include wildcard ["\*"] or by specific ARNs or ARN wilcard replacement ["arn:aws:backup:us-west-2:123456789012:backup-vault:asdf", ...] ["arn:aws:backup:\*:\*:backup-vault:asdf-\*", ...] |
| `RecoveryPointTypes` | list<[RestoreTestingRecoveryPointType](shapes-1.md#restoretestingrecoverypointtype)> | no |  | These are the types of recovery points.<br>Include `SNAPSHOT` to restore only snapshot recovery points; include `CONTINUOUS` to restore continuous recovery points (point in time restore / PITR); use both to restore either a snapshot or a continuous recovery point. The recovery point will be determined by the value for `Algorithm`. |
| `SelectionWindowDays` | integer | no | model default `0` | Accepted values are integers from 1 to 365. If not included, the value defaults to 30. The selection window is calculated from the actual job execution time, not the plan's scheduled start time. |

### RestoreTestingRecoveryPointSelectionAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `LATEST_WITHIN_WINDOW` |  |
| `RANDOM_WITHIN_WINDOW` |  |

### RestoreTestingRecoveryPointType

- Kind: enum

| Value | Description |
|---|---|
| `CONTINUOUS` |  |
| `SNAPSHOT` |  |

### RestoreTestingSelectionForCreate

- Kind: structure
- This contains metadata about a specific restore testing selection.<br>ProtectedResourceType is required, such as Amazon EBS or Amazon EC2.<br>This consists of `RestoreTestingSelectionName`, `ProtectedResourceType`, and one of the following:<br>- `ProtectedResourceArns`<br>- `ProtectedResourceConditions`<br>Each protected resource type can have one single value.<br>A restore testing selection can include a wildcard value ("\*") for `ProtectedResourceArns` along with `ProtectedResourceConditions`. Alternatively, you can include up to 30 specific protected resource ARNs in `ProtectedResourceArns`.<br>`ProtectedResourceConditions` examples include as `StringEquals` and `StringNotEquals`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamRoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM role that Backup uses to create the target resource; for example: `arn:aws:iam::123456789012:role/S3Access`. |
| `ProtectedResourceArns` | list<string> | no |  | Each protected resource can be filtered by its specific ARNs, such as `ProtectedResourceArns: ["arn:aws:...", "arn:aws:..."]` or by a wildcard: `ProtectedResourceArns: ["*"]`, but not both. |
| `ProtectedResourceConditions` | [ProtectedResourceConditions](shapes-1.md#protectedresourceconditions) | no |  | If you have included the wildcard in ProtectedResourceArns, you can include resource conditions, such as `ProtectedResourceConditions: { StringEquals: [{ key: "XXXX", value: "YYYY" }]`. |
| `ProtectedResourceType` | string | yes |  | The type of Amazon Web Services resource included in a restore testing selection; for example, an Amazon EBS volume or an Amazon RDS database.<br>Supported resource types accepted include:<br>- `Aurora` for Amazon Aurora<br>- `DocumentDB` for Amazon DocumentDB (with MongoDB compatibility)<br>- `DynamoDB` for Amazon DynamoDB<br>- `EBS` for Amazon Elastic Block Store<br>- `EC2` for Amazon Elastic Compute Cloud<br>- `EFS` for Amazon Elastic File System<br>- `FSx` for Amazon FSx<br>- `Neptune` for Amazon Neptune<br>- `RDS` for Amazon Relational Database Service<br>- `S3` for Amazon S3 |
| `RestoreMetadataOverrides` | map<string, string> | no | sensitive | You can override certain restore metadata keys by including the parameter `RestoreMetadataOverrides` in the body of `RestoreTestingSelection`. Key values are not case sensitive.<br>See the complete list of [restore testing inferred metadata](https://docs.aws.amazon.com/aws-backup/latest/devguide/restore-testing-inferred-metadata.html). |
| `RestoreTestingSelectionName` | string | yes |  | The unique name of the restore testing selection that belongs to the related restore testing plan.<br>The name consists of only alphanumeric characters and underscores. Maximum length is 50. |
| `ValidationWindowHours` | integer | no | model default `0` | This is amount of hours (0 to 168) available to run a validation script on the data. The data will be deleted upon the completion of the validation script or the end of the specified retention period, whichever comes first. |

### RestoreTestingSelectionForGet

- Kind: structure
- This contains metadata about a restore testing selection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | yes |  | The date and time that a restore testing selection was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 201812:11:30.087 AM. |
| `CreatorRequestId` | string | no |  | This identifies the request and allows failed requests to be retried without the risk of running the operation twice. If the request includes a `CreatorRequestId` that matches an existing backup plan, that plan is returned. This parameter is optional.<br>If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `IamRoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM role that Backup uses to create the target resource; for example:`arn:aws:iam::123456789012:role/S3Access`. |
| `ProtectedResourceArns` | list<string> | no |  | You can include specific ARNs, such as `ProtectedResourceArns: ["arn:aws:...", "arn:aws:..."]` or you can include a wildcard: `ProtectedResourceArns: ["*"]`, but not both. |
| `ProtectedResourceConditions` | [ProtectedResourceConditions](shapes-1.md#protectedresourceconditions) | no |  | In a resource testing selection, this parameter filters by specific conditions such as `StringEquals` or `StringNotEquals`. |
| `ProtectedResourceType` | string | yes |  | The type of Amazon Web Services resource included in a resource testing selection; for example, an Amazon EBS volume or an Amazon RDS database. |
| `RestoreMetadataOverrides` | map<string, string> | no | sensitive | You can override certain restore metadata keys by including the parameter `RestoreMetadataOverrides` in the body of `RestoreTestingSelection`. Key values are not case sensitive.<br>See the complete list of [restore testing inferred metadata](https://docs.aws.amazon.com/aws-backup/latest/devguide/restore-testing-inferred-metadata.html). |
| `RestoreTestingPlanName` | string | yes |  | The RestoreTestingPlanName is a unique string that is the name of the restore testing plan. |
| `RestoreTestingSelectionName` | string | yes |  | The unique name of the restore testing selection that belongs to the related restore testing plan.<br>The name consists of only alphanumeric characters and underscores. Maximum length is 50. |
| `ValidationWindowHours` | integer | no | model default `0` | This is amount of hours (1 to 168) available to run a validation script on the data. The data will be deleted upon the completion of the validation script or the end of the specified retention period, whichever comes first. |

### RestoreTestingSelectionForList

- Kind: structure
- This contains metadata about a restore testing selection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | yes |  | The date and time that a restore testing selection was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26,2018 12:11:30.087 AM. |
| `IamRoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM role that Backup uses to create the target resource; for example: `arn:aws:iam::123456789012:role/S3Access`. |
| `ProtectedResourceType` | string | yes |  | The type of Amazon Web Services resource included in a restore testing selection; for example, an Amazon EBS volume or an Amazon RDS database. |
| `RestoreTestingPlanName` | string | yes |  | Unique string that is the name of the restore testing plan.<br>The name cannot be changed after creation. The name must consist of only alphanumeric characters and underscores. Maximum length is 50. |
| `RestoreTestingSelectionName` | string | yes |  | Unique name of a restore testing selection.<br>The name consists of only alphanumeric characters and underscores. Maximum length is 50. |
| `ValidationWindowHours` | integer | no | model default `0` | This value represents the time, in hours, data is retained after a restore test so that optional validation can be completed.<br>Accepted value is an integer between 0 and 168 (the hourly equivalent of seven days). |

### RestoreTestingSelectionForUpdate

- Kind: structure
- This contains metadata about a restore testing selection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that Backup uses to create the target resource; for example: `arn:aws:iam::123456789012:role/S3Access`. |
| `ProtectedResourceArns` | list<string> | no |  | You can include a list of specific ARNs, such as `ProtectedResourceArns: ["arn:aws:...", "arn:aws:..."]` or you can include a wildcard: `ProtectedResourceArns: ["*"]`, but not both. |
| `ProtectedResourceConditions` | [ProtectedResourceConditions](shapes-1.md#protectedresourceconditions) | no |  | The conditions that you define for resources in your restore testing plan using tags. |
| `RestoreMetadataOverrides` | map<string, string> | no | sensitive | You can override certain restore metadata keys by including the parameter `RestoreMetadataOverrides` in the body of `RestoreTestingSelection`. Key values are not case sensitive.<br>See the complete list of [restore testing inferred metadata](https://docs.aws.amazon.com/aws-backup/latest/devguide/restore-testing-inferred-metadata.html). |
| `ValidationWindowHours` | integer | no | model default `0` | This value represents the time, in hours, data is retained after a restore test so that optional validation can be completed.<br>Accepted value is an integer between 0 and 168 (the hourly equivalent of seven days). |

### RestoreValidationStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `SUCCESSFUL` |  |
| `TIMED_OUT` |  |
| `VALIDATING` |  |

### RuleExecutionType

- Kind: enum

| Value | Description |
|---|---|
| `CONTINUOUS` |  |
| `SNAPSHOTS` |  |
| `CONTINUOUS_AND_SNAPSHOTS` |  |

### ScanAction

- Kind: structure
- Defines a scanning action that specifies the malware scanner and scan mode to use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MalwareScanner` | [MalwareScanner](shapes-1.md#malwarescanner) | no |  | The malware scanner to use for the scan action. Currently only `GUARDDUTY` is supported. |
| `ScanMode` | [ScanMode](shapes-1.md#scanmode) | no |  | The scanning mode to use for the scan action.<br>Valid values: `FULL_SCAN` \| `INCREMENTAL_SCAN`. |

### ScanFinding

- Kind: enum

| Value | Description |
|---|---|
| `MALWARE` |  |

### ScanJob

- Kind: structure
- Contains metadata about a scan job, including information about the scanning process, results, and associated resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes |  | The account ID that owns the scan job. |
| `BackupVaultArn` | string | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `BackupVaultName` | string | yes |  | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `CompletionDate` | timestamp | no |  | The date and time that a scan job is completed, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `ContinuousScanEndTime` | timestamp | no |  | The point in time the scan job scanned up to for a continuous backup. |
| `ContinuousScanStartTime` | timestamp | no |  | The point in time the scan job started scan from for a continuous backup. |
| `CreatedBy` | [ScanJobCreator](shapes-1.md#scanjobcreator) | yes |  | Contains identifying information about the creation of a scan job. |
| `CreationDate` | timestamp | yes |  | The date and time that a scan job is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `IamRoleArn` | string | yes |  | Specifies the IAM role ARN used to create the scan job; for example, `arn:aws:iam::123456789012:role/S3Access`. |
| `MalwareScanner` | [MalwareScanner](shapes-1.md#malwarescanner) | yes |  | The scanning engine used for the scan job. Currently only `GUARDDUTY` is supported. |
| `RecoveryPointArn` | string | yes |  | An ARN that uniquely identifies the recovery point being scanned; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `ResourceArn` | string | yes |  | An ARN that uniquely identifies the source resource of the recovery point being scanned. |
| `ResourceName` | string | yes |  | The non-unique name of the resource that belongs to the specified backup. |
| `ResourceType` | [ScanResourceType](shapes-1.md#scanresourcetype) | yes |  | The type of Amazon Web Services resource being scanned; for example, an Amazon Elastic Block Store (Amazon EBS) volume or an Amazon Relational Database Service (Amazon RDS) database. |
| `ScanBaseRecoveryPointArn` | string | no |  | An ARN that uniquely identifies the base recovery point for scanning. This field is populated when an incremental scan job has taken place. |
| `ScanId` | string | no |  | The scan ID generated by the malware scanner for the corresponding scan job. |
| `ScanJobId` | string | yes |  | The unique identifier that identifies the scan job request to Backup. |
| `ScanMode` | [ScanMode](shapes-1.md#scanmode) | yes |  | Specifies the scan type use for the scan job.<br>Includes:<br>`FULL_SCAN` will scan the entire data lineage within the backup.<br>`INCREMENTAL_SCAN` will scan the data difference between the target recovery point and base recovery point ARN. |
| `ScanResult` | [ScanResultInfo](shapes-1.md#scanresultinfo) | no |  | Contains the scan results information, including the status of threats found during scanning. |
| `ScannerRoleArn` | string | yes |  | Specifies the scanner IAM role ARN used for the scan job. |
| `State` | [ScanState](shapes-1.md#scanstate) | no |  | The current state of the scan job.<br>Valid values: `CREATED` \| `RUNNING` \| `COMPLETED` \| `COMPLETED_WITH_ISSUES` \| `FAILED` \| `CANCELED`. |
| `StatusMessage` | string | no |  | A detailed message explaining the status of the scan job. |

### ScanJobCreator

- Kind: structure
- Contains identifying information about the creation of a scan job, including the backup plan and rule that initiated the scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanArn` | string | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a backup plan; for example, `arn:aws:backup:us-east-1:123456789012:plan:8F81F553-3A74-4A3F-B93D-B3360DC80C50`. |
| `BackupPlanId` | string | yes |  | The ID of the backup plan. |
| `BackupPlanVersion` | string | yes |  | Unique, randomly generated, Unicode, UTF-8 encoded strings that are at most 1,024 bytes long. Version IDs cannot be edited. |
| `BackupRuleId` | string | yes |  | Uniquely identifies the backup rule that initiated the scan job. |

### ScanJobState

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `COMPLETED_WITH_ISSUES` |  |
| `FAILED` |  |
| `CANCELED` |  |

### ScanJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `COMPLETED` |  |
| `COMPLETED_WITH_ISSUES` |  |
| `RUNNING` |  |
| `FAILED` |  |
| `CANCELED` |  |
| `AGGREGATE_ALL` |  |
| `ANY` |  |

### ScanJobSummary

- Kind: structure
- Contains summary information about scan jobs, including counts and metadata for a specific time period and criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no |  | The Amazon Web Services Region where the scan jobs were executed. |
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The account ID that owns the scan jobs included in this summary. |
| `State` | [ScanJobStatus](shapes-1.md#scanjobstatus) | no |  | The state of the scan jobs included in this summary.<br>Valid values: `CREATED` \| `RUNNING` \| `COMPLETED` \| `COMPLETED_WITH_ISSUES` \| `FAILED` \| `CANCELED`. |
| `ResourceType` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The type of Amazon Web Services resource for the scan jobs included in this summary. |
| `Count` | integer | no | model default `0` | The number of scan jobs that match the specified criteria. |
| `StartTime` | timestamp | no |  | The value of time in number format of a job start time.<br>This value is the time in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `EndTime` | timestamp | no |  | The value of time in number format of a job end time.<br>This value is the time in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `MalwareScanner` | [MalwareScanner](shapes-1.md#malwarescanner) | no |  | Specifies the malware scanner used during the scan job. Currently only supports `GUARDDUTY`. |
| `ScanResultStatus` | [ScanResultStatus](shapes-1.md#scanresultstatus) | no |  | The scan result status for the scan jobs included in this summary.<br>Valid values: `THREATS_FOUND` \| `NO_THREATS_FOUND`. |

### ScanMode

- Kind: enum

| Value | Description |
|---|---|
| `FULL_SCAN` |  |
| `INCREMENTAL_SCAN` |  |

### ScanResourceType

- Kind: enum

| Value | Description |
|---|---|
| `EBS` |  |
| `EC2` |  |
| `S3` |  |

### ScanResult

- Kind: structure
- Contains the results of a security scan, including scanner information, scan state, and any findings discovered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MalwareScanner` | [MalwareScanner](shapes-1.md#malwarescanner) | no |  | The malware scanner used to perform the scan. Currently only `GUARDDUTY` is supported. |
| `ScanJobState` | [ScanJobState](shapes-1.md#scanjobstate) | no |  | The final state of the scan job.<br>Valid values: `COMPLETED` \| `FAILED` \| `CANCELED`. |
| `LastScanTimestamp` | timestamp | no |  | The timestamp of when the last scan was performed, in Unix format and Coordinated Universal Time (UTC). |
| `Findings` | list<[ScanFinding](shapes-1.md#scanfinding)> | no |  | An array of findings discovered during the scan. |

### ScanResultInfo

- Kind: structure
- Contains information about the results of a scan job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScanResultStatus` | [ScanResultStatus](shapes-1.md#scanresultstatus) | yes |  | The status of the scan results.<br>Valid values: `THREATS_FOUND` \| `NO_THREATS_FOUND` \| `UNKNOWN`. |

### ScanResultStatus

- Kind: enum

| Value | Description |
|---|---|
| `NO_THREATS_FOUND` |  |
| `THREATS_FOUND` |  |
| `UNKNOWN` |  |

### ScanSetting

- Kind: structure
- Contains configuration settings for malware scanning, including the scanner type, target resource types, and scanner role.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MalwareScanner` | [MalwareScanner](shapes-1.md#malwarescanner) | no |  | The malware scanner to use for scanning. Currently only `GUARDDUTY` is supported. |
| `ResourceTypes` | list<string> | no |  | An array of resource types to be scanned for malware. |
| `ScannerRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that the scanner uses to access resources; for example, `arn:aws:iam::123456789012:role/ScannerRole`. |

### ScanState

- Kind: enum

| Value | Description |
|---|---|
| `CANCELED` |  |
| `COMPLETED` |  |
| `COMPLETED_WITH_ISSUES` |  |
| `CREATED` |  |
| `FAILED` |  |
| `RUNNING` |  |

### ScheduledPlanExecutionMember

- Kind: structure
- Contains information about a scheduled backup plan execution, including the execution time, rule type, and associated rule identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionTime` | timestamp | no |  | The timestamp when the backup is scheduled to run, in Unix format and Coordinated Universal Time (UTC). The value is accurate to milliseconds. |
| `RuleId` | string | no |  | The unique identifier of the backup rule that will execute at the scheduled time. |
| `RuleExecutionType` | [RuleExecutionType](shapes-1.md#ruleexecutiontype) | no |  | The type of backup rule execution. Valid values are `CONTINUOUS` (point-in-time recovery), `SNAPSHOTS` (snapshot backups), or `CONTINUOUS_AND_SNAPSHOTS` (both types combined). |

### ServiceUnavailableException

- Kind: structure (error, server)
- The request failed due to a temporary failure of the server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |
| `Type` | string | no |  |  |
| `Context` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/backup/service/2018-11-15/backup-2018-11-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)

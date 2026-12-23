---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/backup/service/2018-11-15/backup-2018-11-15.json
---

# AWS Backup operations (backup) (part 1/3)

## Signature / Usage

Operations of `backup` (sdkId `Backup`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateBackupVaultMpaApprovalTeam`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /backup-vaults/{BackupVaultName}/mpaApprovalTeam HTTP/1.1
```

## Options / Props

### `AssociateBackupVaultMpaApprovalTeam`

- Associates an MPA approval team with a backup vault.
- HTTP: `PUT /backup-vaults/{BackupVaultName}/mpaApprovalTeam` (success 204)
- CLI: `aws backup associate-backup-vault-mpa-approval-team`
- boto3: `associate_backup_vault_mpa_approval_team` (client `backup`)
- IAM actions: `backup:AssociateBackupVaultMpaApprovalTeam`

Request (`AssociateBackupVaultMpaApprovalTeamInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of the backup vault to associate with the MPA approval team. |
| `MpaApprovalTeamArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the MPA approval team to associate with the backup vault. |
| `RequesterComment` | string | body | no | sensitive | A comment provided by the requester explaining the association request. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CancelLegalHold`

- Removes the specified legal hold on a recovery point. This action can only be performed by a user with sufficient permissions.
- HTTP: `DELETE /legal-holds/{LegalHoldId}` (success 201)
- CLI: `aws backup cancel-legal-hold`
- boto3: `cancel_legal_hold` (client `backup`)
- IAM actions: `backup:CancelLegalHold`
- Idempotent

Request (`CancelLegalHoldInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LegalHoldId` | string | uri | yes |  | The ID of the legal hold. |
| `CancelDescription` | string | query `cancelDescription` | yes |  | A string the describes the reason for removing the legal hold. |
| `RetainRecordInDays` | long | query `retainRecordInDays` | no |  | The integer amount, in days, after which to remove legal hold. |

Response (`CancelLegalHoldOutput`):

(no members)

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidResourceStateException`](shapes-1.md#invalidresourcestateexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateBackupAccessPoint`

- Creates a backup access point for an Amazon S3 recovery point. A backup access point provides on-demand, read-only access to the backup data in a recovery point through an Amazon S3 access point, without initiating a restore.<br>While a backup access point is active for a recovery point, Backup pauses lifecycle transitions and blocks deletion of that recovery point.
- HTTP: `PUT /backup-access-point/create` (success 201)
- CLI: `aws backup create-backup-access-point`
- boto3: `create_backup_access_point` (client `backup`)
- IAM actions: `backup:CreateBackupAccessPoint`, `backup:TagResource`
- Idempotent

Request (`CreateBackupAccessPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccessPointMetadata` | map<string, string> | body | no | sensitive | Metadata for the backup access point. For continuous (point-in-time) recovery points, you must include an `AccessPointInTime` timestamp (in format `2021-11-27T03:30:27Z`). The access point provides access to the content present in the backup at that specific time. You can specify any time within the continuous backup's retention period, up to the latest restorable time. For snapshot recovery points, do not include `AccessPointInTime`. |
| `AccessPointPolicy` | string | body | no | length 1..200000 | An optional resource-based policy, in JSON format, to apply to the underlying Amazon S3 access point. The policy controls how backup data can be accessed through the access point. If you do not specify a policy, access is governed by the caller's IAM permissions. For more information, see [Configuring IAM policies for using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-policies.html) in the Amazon S3 User Guide. |
| `Name` | string | body | yes | length 3..50; pattern `^[\da-z]{1}[\da-z-]{1,48}[\da-z]{1}(?<!-s3alias)(?<!-ext-s3alias)$` | The name of the backup access point. This name is shared with the Amazon S3 access point namespace. It must be unique within your account and Region and cannot conflict with an existing Amazon S3 access point. For more information about access point naming, see [Access points naming rules, restrictions, and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-restrictions-limitations-naming-rules.html) in the Amazon S3 User Guide. |
| `RecoveryPointArn` | string | body | yes | pattern `^(arn:aws[a-z-]*:[a-z-\d]+:[a-z-\d]+:).+$` | The Amazon Resource Name (ARN) of the recovery point for which to create the backup access point. The recovery point must be an Amazon S3 recovery point in the `AVAILABLE`, `STOPPED`, or `COMPLETED` state. |
| `Tags` | map<string, string> | body | no | length 0..200; sensitive | The tags to assign to the backup access point. |

Response (`CreateBackupAccessPointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessPointArn` | string | body | pattern `^(arn:aws[a-z-]*:backup:[a-z-\d]+:\d{12}:accesspoint/)[\da-z]{1}[\da-z-]{1,48}[\da-z]{1}(?<!-s3alias)(?<!-ext-s3alias)$` | The Amazon Resource Name (ARN) that uniquely identifies the created backup access point. |
| `Status` | [AccessPointStatus](shapes-1.md#accesspointstatus) | body |  | The current status of the backup access point. A newly created backup access point begins in the `CREATING` state and becomes usable when it reaches `AVAILABLE`. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateBackupPlan`

- Creates a backup plan using a backup plan name and backup rules. A backup plan is a document that contains information that Backup uses to schedule tasks that create recovery points for resources.<br>If you call `CreateBackupPlan` with a plan that already exists, you receive an `AlreadyExistsException` exception.
- HTTP: `PUT /backup/plans` (success 200)
- CLI: `aws backup create-backup-plan`
- boto3: `create_backup_plan` (client `backup`)
- IAM actions: `backup:CreateBackupPlan`, `backup:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateBackupPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupPlan` | [BackupPlanInput](shapes-1.md#backupplaninput) | body | yes |  | The body of a backup plan. Includes a `BackupPlanName` and one or more sets of `Rules`. |
| `BackupPlanTags` | map<string, string> | body | no | sensitive | The tags to assign to the backup plan. |
| `CreatorRequestId` | string | body | no |  | Identifies the request and allows failed requests to be retried without the risk of running the operation twice. If the request includes a `CreatorRequestId` that matches an existing backup plan, that plan is returned. This parameter is optional.<br>If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |

Response (`CreateBackupPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanId` | string | body |  | The ID of the backup plan. |
| `BackupPlanArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a backup plan; for example, `arn:aws:backup:us-east-1:123456789012:plan:8F81F553-3A74-4A3F-B93D-B3360DC80C50`. |
| `CreationDate` | timestamp | body |  | The date and time that a backup plan is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `VersionId` | string | body |  | Unique, randomly generated, Unicode, UTF-8 encoded strings that are at most 1,024 bytes long. They cannot be edited. |
| `AdvancedBackupSettings` | list<[AdvancedBackupSetting](shapes-1.md#advancedbackupsetting)> | body |  | The settings for a resource type. This option is only available for Windows Volume Shadow Copy Service (VSS) backup jobs. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateBackupSelection`

- Creates a JSON document that specifies a set of resources to assign to a backup plan. For examples, see [Assigning resources programmatically](https://docs.aws.amazon.com/aws-backup/latest/devguide/assigning-resources.html#assigning-resources-json).
- HTTP: `PUT /backup/plans/{BackupPlanId}/selections` (success 200)
- CLI: `aws backup create-backup-selection`
- boto3: `create_backup_selection` (client `backup`)
- IAM actions: `backup:CreateBackupSelection`, `iam:PassRole`
- Idempotent

Request (`CreateBackupSelectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupPlanId` | string | uri | yes |  | The ID of the backup plan. |
| `BackupSelection` | [BackupSelection](shapes-1.md#backupselection) | body | yes |  | The body of a request to assign a set of resources to a backup plan. |
| `CreatorRequestId` | string | body | no |  | A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. This parameter is optional.<br>If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |

Response (`CreateBackupSelectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SelectionId` | string | body |  | Uniquely identifies the body of a request to assign a set of resources to a backup plan. |
| `BackupPlanId` | string | body |  | The ID of the backup plan. |
| `CreationDate` | timestamp | body |  | The date and time a backup selection is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateBackupVault`

- Creates a logical container where backups are stored. A `CreateBackupVault` request includes a name, optionally one or more resource tags, an encryption key, and a request ID.<br>Note:<br>Do not include sensitive data, such as passport numbers, in the name of a backup vault.
- HTTP: `PUT /backup-vaults/{BackupVaultName}` (success 200)
- CLI: `aws backup create-backup-vault`
- boto3: `create_backup_vault` (client `backup`)
- IAM actions: `backup:CreateBackupVault`, `backup:TagResource`
- Idempotent

Request (`CreateBackupVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. They consist of letters, numbers, and hyphens. |
| `BackupVaultTags` | map<string, string> | body | no | sensitive | The tags to assign to the backup vault. |
| `EncryptionKeyArn` | string | body | no |  | The server-side encryption key that is used to protect your backups; for example, `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`. |
| `CreatorRequestId` | string | body | no |  | A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. This parameter is optional.<br>If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |

Response (`CreateBackupVaultOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultName` | string | body | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Region where they are created. They consist of lowercase letters, numbers, and hyphens. |
| `BackupVaultArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `CreationDate` | timestamp | body |  | The date and time a backup vault is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateFramework`

- Creates a framework with one or more controls. A framework is a collection of controls that you can use to evaluate your backup practices. By using pre-built customizable controls to define your policies, you can evaluate whether your backup practices comply with your policies and which resources are not yet in compliance.
- HTTP: `POST /audit/frameworks` (success 200)
- CLI: `aws backup create-framework`
- boto3: `create_framework` (client `backup`)
- IAM actions: `backup:CreateFramework`, `backup:TagResource`
- Idempotent

Request (`CreateFrameworkInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FrameworkName` | string | body | yes | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of the framework. The name must be between 1 and 256 characters, starting with a letter, and consisting of letters (a-z, A-Z), numbers (0-9), and underscores (\_). |
| `FrameworkDescription` | string | body | no | length 0..1024; pattern `\S` | An optional description of the framework with a maximum of 1,024 characters. |
| `FrameworkControls` | list<[FrameworkControl](shapes-1.md#frameworkcontrol)> | body | yes |  | The controls that make up the framework. Each control in the list has a name, input parameters, and scope. |
| `IdempotencyToken` | string | body | no |  | A customer-chosen string that you can use to distinguish between otherwise identical calls to `CreateFrameworkInput`. Retrying a successful request with the same idempotency token results in a success message with no action taken. |
| `FrameworkTags` | map<string, string> | body | no |  | The tags to assign to the framework. |

Response (`CreateFrameworkOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FrameworkName` | string | body | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of the framework. The name must be between 1 and 256 characters, starting with a letter, and consisting of letters (a-z, A-Z), numbers (0-9), and underscores (\_). |
| `FrameworkArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateLegalHold`

- Creates a legal hold on a recovery point (backup). A legal hold is a restraint on altering or deleting a backup until an authorized user cancels the legal hold. Any actions to delete or disassociate a recovery point will fail with an error if one or more active legal holds are on the recovery point.
- HTTP: `POST /legal-holds` (success 200)
- CLI: `aws backup create-legal-hold`
- boto3: `create_legal_hold` (client `backup`)
- IAM actions: `backup:CreateLegalHold`, `backup:TagResource`
- Idempotent

Request (`CreateLegalHoldInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Title` | string | body | yes |  | The title of the legal hold. |
| `Description` | string | body | yes |  | The description of the legal hold. |
| `IdempotencyToken` | string | body | no |  | This is a user-chosen string used to distinguish between otherwise identical calls. Retrying a successful request with the same idempotency token results in a success message with no action taken. |
| `RecoveryPointSelection` | [RecoveryPointSelection](shapes-1.md#recoverypointselection) | body | no |  | The criteria to assign a set of resources, such as resource types or backup vaults. |
| `Tags` | map<string, string> | body | no | sensitive | Optional tags to include. A tag is a key-value pair you can use to manage, filter, and search for your resources. Allowed characters include UTF-8 letters, numbers, spaces, and the following characters: + - = . \_ : /. |

Response (`CreateLegalHoldOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Title` | string | body |  | The title of the legal hold. |
| `Status` | [LegalHoldStatus](shapes-1.md#legalholdstatus) | body |  | The status of the legal hold. |
| `Description` | string | body |  | The description of the legal hold. |
| `LegalHoldId` | string | body |  | The ID of the legal hold. |
| `LegalHoldArn` | string | body |  | The Amazon Resource Name (ARN) of the legal hold. |
| `CreationDate` | timestamp | body |  | The time when the legal hold was created. |
| `RecoveryPointSelection` | [RecoveryPointSelection](shapes-1.md#recoverypointselection) | body |  | The criteria to assign to a set of resources, such as resource types or backup vaults. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateLocalBackupVault`

- Creates a local backup vault for a backup appliance. A local backup vault represents, in the Amazon Web Services Cloud, the backup storage on a backup appliance that runs in your own environment. Recovery points in a local backup vault are stored on the appliance.<br>Resources that you register with a backup appliance always back up to the appliance's local backup vault. To store those recovery points in the Amazon Web Services Cloud, copy them to a backup vault or a logically air-gapped backup vault.<br>Each backup appliance can have one local backup vault. A local backup vault must be encrypted with a customer managed KMS key, and you can't change the key after you create the vault.<br>Note:<br>Do not include sensitive data, such as passport numbers, in the name of a backup vault.
- HTTP: `PUT /local-backup-vaults/{BackupVaultName}` (success 200)
- CLI: `aws backup create-local-backup-vault`
- boto3: `create_local_backup_vault` (client `backup`)
- IAM actions: `backup:CreateLocalBackupVault`
- Idempotent

Request (`CreateLocalBackupVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the backup appliance to associate with the local backup vault. The appliance must be activated and exist in the same account and Region. You cannot create a local backup vault for an appliance that is pending activation or being deleted. |
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of the local backup vault. The local backup vault represents, in the Amazon Web Services Cloud, the backup storage on the backup appliance. Recovery points in a local backup vault are stored on the appliance, not in the Amazon Web Services Cloud. Backup vault names are unique to the account used to create them and the Amazon Web Services Region where they are created. They consist of letters, numbers, and hyphens. |
| `BackupVaultTags` | map<string, string> | body | no | sensitive | The tags to assign to the local backup vault. |
| `EncryptionKeyArn` | string | body | yes |  | The ARN of the customer managed KMS key that is used to encrypt backups in the local backup vault; for example, `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`.<br>A local backup vault can't use an Amazon Web Services owned key. You can't change the key after the vault is created. |
| `CreatorRequestId` | string | body | no |  | A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. This parameter is optional.<br>If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |

Response (`CreateLocalBackupVaultOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultName` | string | body | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of the local backup vault. Backup vault names are unique to the account used to create them and the Region where they are created. |
| `BackupVaultArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies the local backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `CreationDate` | timestamp | body |  | The date and time when the local backup vault was created.<br>This value is in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateLogicallyAirGappedBackupVault`

- Creates a logical container to where backups may be copied.<br>This request includes a name, the Region, the maximum number of retention days, the minimum number of retention days, and optionally can include tags and a creator request ID.<br>Note:<br>Do not include sensitive data, such as passport numbers, in the name of a backup vault.
- HTTP: `PUT /logically-air-gapped-backup-vaults/{BackupVaultName}` (success 200)
- CLI: `aws backup create-logically-air-gapped-backup-vault`
- boto3: `create_logically_air_gapped_backup_vault` (client `backup`)
- IAM actions: `backup:CreateLogicallyAirGappedBackupVault`, `backup:TagResource`
- Idempotent

Request (`CreateLogicallyAirGappedBackupVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Logically air-gapped backup vaults are identified by names that are unique to the account used to create them and the Region where they are created. |
| `BackupVaultTags` | map<string, string> | body | no | sensitive | The tags to assign to the vault. |
| `CreatorRequestId` | string | body | no |  | The ID of the creation request.<br>This parameter is optional. If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `MinRetentionDays` | long | body | yes |  | This setting specifies the minimum retention period that the vault retains its recovery points.<br>The minimum value accepted is 7 days. |
| `MaxRetentionDays` | long | body | yes |  | The maximum retention period that the vault retains its recovery points. |
| `EncryptionKeyArn` | string | body | no |  | The ARN of the customer-managed KMS key to use for encrypting the logically air-gapped backup vault. If not specified, the vault will be encrypted with an Amazon Web Services-owned key managed by Amazon Web Services Backup. |

Response (`CreateLogicallyAirGappedBackupVaultOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultName` | string | body | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Logically air-gapped backup vaults are identified by names that are unique to the account used to create them and the Region where they are created. |
| `BackupVaultArn` | string | body |  | The ARN (Amazon Resource Name) of the vault. |
| `CreationDate` | timestamp | body |  | The date and time when the vault was created.<br>This value is in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `VaultState` | [VaultState](shapes-2.md#vaultstate) | body |  | The current state of the vault. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateReportPlan`

- Creates a report plan. A report plan is a document that contains information about the contents of the report and where Backup will deliver it.<br>If you call `CreateReportPlan` with a plan that already exists, you receive an `AlreadyExistsException` exception.
- HTTP: `POST /audit/report-plans` (success 200)
- CLI: `aws backup create-report-plan`
- boto3: `create_report_plan` (client `backup`)
- IAM actions: `backup:CreateReportPlan`, `backup:TagResource`
- Idempotent

Request (`CreateReportPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReportPlanName` | string | body | yes | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of the report plan. The name must be between 1 and 256 characters, starting with a letter, and consisting of letters (a-z, A-Z), numbers (0-9), and underscores (\_). |
| `ReportPlanDescription` | string | body | no | length 0..1024; pattern `\S` | An optional description of the report plan with a maximum of 1,024 characters. |
| `ReportDeliveryChannel` | [ReportDeliveryChannel](shapes-1.md#reportdeliverychannel) | body | yes |  | A structure that contains information about where and how to deliver your reports, specifically your Amazon S3 bucket name, S3 key prefix, and the formats of your reports. |
| `ReportSetting` | [ReportSetting](shapes-1.md#reportsetting) | body | yes |  | Identifies the report template for the report. Reports are built using a report template. The report templates are:<br>`RESOURCE_COMPLIANCE_REPORT \| CONTROL_COMPLIANCE_REPORT \| BACKUP_JOB_REPORT \| COPY_JOB_REPORT \| RESTORE_JOB_REPORT \| SCAN_JOB_REPORT`<br>If the report template is `RESOURCE_COMPLIANCE_REPORT` or `CONTROL_COMPLIANCE_REPORT`, this API resource also describes the report coverage by Amazon Web Services Regions and frameworks. |
| `ReportPlanTags` | map<string, string> | body | no |  | The tags to assign to the report plan. |
| `IdempotencyToken` | string | body | no |  | A customer-chosen string that you can use to distinguish between otherwise identical calls to `CreateReportPlanInput`. Retrying a successful request with the same idempotency token results in a success message with no action taken. |

Response (`CreateReportPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReportPlanName` | string | body | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of the report plan. |
| `ReportPlanArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `CreationTime` | timestamp | body |  | The date and time a backup vault is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateRestoreAccessBackupVault`

- Creates a restore access backup vault that provides temporary access to recovery points in a logically air-gapped backup vault, subject to MPA approval.
- HTTP: `PUT /restore-access-backup-vaults` (success 200)
- CLI: `aws backup create-restore-access-backup-vault`
- boto3: `create_restore_access_backup_vault` (client `backup`)
- IAM actions: `backup:CreateRestoreAccessBackupVault`, `backup:TagResource`
- Idempotent

Request (`CreateRestoreAccessBackupVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SourceBackupVaultArn` | string | body | yes |  | The ARN of the source backup vault containing the recovery points to which temporary access is requested. |
| `BackupVaultName` | string | body | no | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of the backup vault to associate with an MPA approval team. |
| `BackupVaultTags` | map<string, string> | body | no | sensitive | Optional tags to assign to the restore access backup vault. |
| `CreatorRequestId` | string | body | no |  | A unique string that identifies the request and allows failed requests to be retried without the risk of executing the operation twice. |
| `RequesterComment` | string | body | no | sensitive | A comment explaining the reason for requesting restore access to the backup vault. |

Response (`CreateRestoreAccessBackupVaultOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RestoreAccessBackupVaultArn` | string | body |  | The ARN that uniquely identifies the created restore access backup vault. |
| `VaultState` | [VaultState](shapes-2.md#vaultstate) | body |  | The current state of the restore access backup vault. |
| `RestoreAccessBackupVaultName` | string | body | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of the created restore access backup vault. |
| `CreationDate` | timestamp | body |  | >The date and time when the restore access backup vault was created, in Unix format and Coordinated Universal Time |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateRestoreTestingPlan`

- Creates a restore testing plan.<br>The first of two steps to create a restore testing plan. After this request is successful, finish the procedure using CreateRestoreTestingSelection.
- HTTP: `PUT /restore-testing/plans` (success 201)
- CLI: `aws backup create-restore-testing-plan`
- boto3: `create_restore_testing_plan` (client `backup`)
- IAM actions: `backup:CreateRestoreTestingPlan`, `backup:TagResource`
- Idempotent

Request (`CreateRestoreTestingPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CreatorRequestId` | string | body | no |  | This is a unique string that identifies the request and allows failed requests to be retriedwithout the risk of running the operation twice. This parameter is optional. If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `RestoreTestingPlan` | [RestoreTestingPlanForCreate](shapes-1.md#restoretestingplanforcreate) | body | yes |  | A restore testing plan must contain a unique `RestoreTestingPlanName` string you create and must contain a `ScheduleExpression` cron. You may optionally include a `StartWindowHours` integer and a `CreatorRequestId` string.<br>The `RestoreTestingPlanName` is a unique string that is the name of the restore testing plan. This cannot be changed after creation, and it must consist of only alphanumeric characters and underscores. |
| `Tags` | map<string, string> | body | no | sensitive | The tags to assign to the restore testing plan. |

Response (`CreateRestoreTestingPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | body |  | The date and time a restore testing plan was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087AM. |
| `RestoreTestingPlanArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies the created restore testing plan. |
| `RestoreTestingPlanName` | string | body |  | This unique string is the name of the restore testing plan.<br>The name cannot be changed after creation. The name consists of only alphanumeric characters and underscores. Maximum length is 50. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateRestoreTestingSelection`

- This request can be sent after CreateRestoreTestingPlan request returns successfully. This is the second part of creating a resource testing plan, and it must be completed sequentially.<br>This consists of `RestoreTestingSelectionName`, `ProtectedResourceType`, and one of the following:<br>- `ProtectedResourceArns`<br>- `ProtectedResourceConditions`<br>Each protected resource type can have one single value.<br>A restore testing selection can include a wildcard value ("\*") for `ProtectedResourceArns` along with `ProtectedResourceConditions`. Alternatively, you can include up to 30 specific protected resource ARNs in `ProtectedResourceArns`.<br>Cannot select by both protected resource types AND specific ARNs. Request will fail if both are included.
- HTTP: `PUT /restore-testing/plans/{RestoreTestingPlanName}/selections` (success 201)
- CLI: `aws backup create-restore-testing-selection`
- boto3: `create_restore_testing_selection` (client `backup`)
- IAM actions: `backup:CreateRestoreTestingSelection`, `iam:PassRole`
- Idempotent

Request (`CreateRestoreTestingSelectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CreatorRequestId` | string | body | no |  | This is an optional unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `RestoreTestingPlanName` | string | uri | yes |  | Input the restore testing plan name that was returned from the related CreateRestoreTestingPlan request. |
| `RestoreTestingSelection` | [RestoreTestingSelectionForCreate](shapes-1.md#restoretestingselectionforcreate) | body | yes |  | This consists of `RestoreTestingSelectionName`, `ProtectedResourceType`, and one of the following:<br>- `ProtectedResourceArns`<br>- `ProtectedResourceConditions`<br>Each protected resource type can have one single value.<br>A restore testing selection can include a wildcard value ("\*") for `ProtectedResourceArns` along with `ProtectedResourceConditions`. Alternatively, you can include up to 30 specific protected resource ARNs in `ProtectedResourceArns`. |

Response (`CreateRestoreTestingSelectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | body |  | The time that the resource testing selection was created. |
| `RestoreTestingPlanArn` | string | body |  | The ARN of the restore testing plan with which the restore testing selection is associated. |
| `RestoreTestingPlanName` | string | body |  | The name of the restore testing plan.<br>The name cannot be changed after creation. The name consists of only alphanumeric characters and underscores. Maximum length is 50. |
| `RestoreTestingSelectionName` | string | body |  | The name of the restore testing selection for the related restore testing plan.<br>The name cannot be changed after creation. The name consists of only alphanumeric characters and underscores. Maximum length is 50. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateTieringConfiguration`

- Creates a tiering configuration.<br>A tiering configuration enables automatic movement of backup data to a lower-cost storage tier based on the age of backed-up objects in the backup vault.<br>Each vault can only have one vault-specific tiering configuration, in addition to any global configuration that applies to all vaults.
- HTTP: `PUT /tiering-configurations` (success 200)
- CLI: `aws backup create-tiering-configuration`
- boto3: `create_tiering_configuration` (client `backup`)
- IAM actions: `backup:CreateTieringConfiguration`, `backup:TagResource`
- Idempotent

Request (`CreateTieringConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TieringConfiguration` | [TieringConfigurationInputForCreate](shapes-2.md#tieringconfigurationinputforcreate) | body | yes |  | A tiering configuration must contain a unique `TieringConfigurationName` string you create and must contain a `BackupVaultName` and `ResourceSelection`. You may optionally include a `CreatorRequestId` string.<br>The `TieringConfigurationName` is a unique string that is the name of the tiering configuration. This cannot be changed after creation, and it must consist of only alphanumeric characters and underscores. |
| `TieringConfigurationTags` | map<string, string> | body | no | sensitive | The tags to assign to the tiering configuration. |
| `CreatorRequestId` | string | body | no |  | This is a unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. This parameter is optional. If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |

Response (`CreateTieringConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TieringConfigurationArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies the created tiering configuration. |
| `TieringConfigurationName` | string | body |  | This unique string is the name of the tiering configuration.<br>The name cannot be changed after creation. The name consists of only alphanumeric characters and underscores. Maximum length is 200. |
| `CreationTime` | timestamp | body |  | The date and time a tiering configuration was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087AM. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteBackupAccessPoint`

- Deletes a backup access point. This deletes the underlying Amazon S3 access point and, if no other backup access points remain for the recovery point, resumes lifecycle transitions for that recovery point.<br>Always delete backup access points using this operation rather than deleting the underlying Amazon S3 access point directly.
- HTTP: `DELETE /backup-access-point/delete/{AccessPointArn}` (success 204)
- CLI: `aws backup delete-backup-access-point`
- boto3: `delete_backup_access_point` (client `backup`)
- IAM actions: `backup:DeleteBackupAccessPoint`
- Idempotent

Request (`DeleteBackupAccessPointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccessPointArn` | string | uri | yes | pattern `^(arn:aws[a-z-]*:backup:[a-z-\d]+:\d{12}:accesspoint/)[\da-z]{1}[\da-z-]{1,48}[\da-z]{1}(?<!-s3alias)(?<!-ext-s3alias)$` | The Amazon Resource Name (ARN) of the backup access point to delete. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteBackupPlan`

- Deletes a backup plan. A backup plan can only be deleted after all associated selections of resources have been deleted. Deleting a backup plan deletes the current version of a backup plan. Previous versions, if any, will still exist.
- HTTP: `DELETE /backup/plans/{BackupPlanId}` (success 200)
- CLI: `aws backup delete-backup-plan`
- boto3: `delete_backup_plan` (client `backup`)
- IAM actions: `backup:DeleteBackupPlan`

Request (`DeleteBackupPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupPlanId` | string | uri | yes |  | Uniquely identifies a backup plan. |

Response (`DeleteBackupPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanId` | string | body |  | Uniquely identifies a backup plan. |
| `BackupPlanArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a backup plan; for example, `arn:aws:backup:us-east-1:123456789012:plan:8F81F553-3A74-4A3F-B93D-B3360DC80C50`. |
| `DeletionDate` | timestamp | body |  | The date and time a backup plan is deleted, in Unix format and Coordinated Universal Time (UTC). The value of `DeletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `VersionId` | string | body |  | Unique, randomly generated, Unicode, UTF-8 encoded strings that are at most 1,024 bytes long. Version IDs cannot be edited. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteBackupSelection`

- Deletes the resource selection associated with a backup plan that is specified by the `SelectionId`.
- HTTP: `DELETE /backup/plans/{BackupPlanId}/selections/{SelectionId}` (success 200)
- CLI: `aws backup delete-backup-selection`
- boto3: `delete_backup_selection` (client `backup`)
- IAM actions: `backup:DeleteBackupSelection`

Request (`DeleteBackupSelectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupPlanId` | string | uri | yes |  | Uniquely identifies a backup plan. |
| `SelectionId` | string | uri | yes |  | Uniquely identifies the body of a request to assign a set of resources to a backup plan. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteBackupVault`

- Deletes the backup vault identified by its name. A vault can be deleted only if it is empty.
- HTTP: `DELETE /backup-vaults/{BackupVaultName}` (success 200)
- CLI: `aws backup delete-backup-vault`
- boto3: `delete_backup_vault` (client `backup`)
- IAM actions: `backup:DeleteBackupVault`
- Idempotent

Request (`DeleteBackupVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes |  | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteBackupVaultAccessPolicy`

- Deletes the policy document that manages permissions on a backup vault.
- HTTP: `DELETE /backup-vaults/{BackupVaultName}/access-policy` (success 200)
- CLI: `aws backup delete-backup-vault-access-policy`
- boto3: `delete_backup_vault_access_policy` (client `backup`)
- IAM actions: `backup:DeleteBackupVaultAccessPolicy`
- Idempotent

Request (`DeleteBackupVaultAccessPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. They consist of lowercase letters, numbers, and hyphens. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteBackupVaultLockConfiguration`

- Deletes Backup Vault Lock from a backup vault specified by a backup vault name.<br>If the Vault Lock configuration is immutable, then you cannot delete Vault Lock using API operations, and you will receive an `InvalidRequestException` if you attempt to do so. For more information, see [Vault Lock](https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html) in the Backup Developer Guide.
- HTTP: `DELETE /backup-vaults/{BackupVaultName}/vault-lock` (success 200)
- CLI: `aws backup delete-backup-vault-lock-configuration`
- boto3: `delete_backup_vault_lock_configuration` (client `backup`)
- IAM actions: `backup:DeleteBackupVaultLockConfiguration`
- Idempotent

Request (`DeleteBackupVaultLockConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of the backup vault from which to delete Backup Vault Lock. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteBackupVaultNotifications`

- Deletes event notifications for the specified backup vault.
- HTTP: `DELETE /backup-vaults/{BackupVaultName}/notification-configuration` (success 200)
- CLI: `aws backup delete-backup-vault-notifications`
- boto3: `delete_backup_vault_notifications` (client `backup`)
- IAM actions: `backup:DeleteBackupVaultNotifications`
- Idempotent

Request (`DeleteBackupVaultNotificationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Region where they are created. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteFramework`

- Deletes the framework specified by a framework name.
- HTTP: `DELETE /audit/frameworks/{FrameworkName}` (success 200)
- CLI: `aws backup delete-framework`
- boto3: `delete_framework` (client `backup`)
- IAM actions: `backup:DeleteFramework`

Request (`DeleteFrameworkInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FrameworkName` | string | uri | yes | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of a framework. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteRecoveryPoint`

- Deletes the recovery point specified by a recovery point ID.<br>If the recovery point ID belongs to a continuous backup, calling this endpoint deletes the existing continuous backup and stops future continuous backup.<br>When an IAM role's permissions are insufficient to call this API, the service sends back an HTTP 200 response with an empty HTTP body, but the recovery point is not deleted. Instead, it enters an `EXPIRED` state.<br>`EXPIRED` recovery points can be deleted with this API once the IAM role has the `iam:CreateServiceLinkedRole` action. To learn more about adding this role, see [Troubleshooting manual deletions](https://docs.aws.amazon.com/aws-backup/latest/devguide/deleting-backups.html#deleting-backups-troubleshooting).<br>If the user or role is deleted or the permission within the role is removed, the deletion will not be successful and will enter an `EXPIRED` state.
- HTTP: `DELETE /backup-vaults/{BackupVaultName}/recovery-points/{RecoveryPointArn}` (success 200)
- CLI: `aws backup delete-recovery-point`
- boto3: `delete_recovery_point` (client `backup`)
- IAM actions: `backup:DeleteRecoveryPoint`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `iam:CreateServiceLinkedRole`
- Idempotent

Request (`DeleteRecoveryPointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `RecoveryPointArn` | string | uri | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidResourceStateException`](shapes-1.md#invalidresourcestateexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteReportPlan`

- Deletes the report plan specified by a report plan name.
- HTTP: `DELETE /audit/report-plans/{ReportPlanName}` (success 200)
- CLI: `aws backup delete-report-plan`
- boto3: `delete_report_plan` (client `backup`)
- IAM actions: `backup:DeleteReportPlan`
- Idempotent

Request (`DeleteReportPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReportPlanName` | string | uri | yes | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of a report plan. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteRestoreTestingPlan`

- This request deletes the specified restore testing plan.<br>Deletion can only successfully occur if all associated restore testing selections are deleted first.
- HTTP: `DELETE /restore-testing/plans/{RestoreTestingPlanName}` (success 204)
- CLI: `aws backup delete-restore-testing-plan`
- boto3: `delete_restore_testing_plan` (client `backup`)
- IAM actions: `backup:DeleteRestoreTestingPlan`
- Idempotent

Request (`DeleteRestoreTestingPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RestoreTestingPlanName` | string | uri | yes |  | Required unique name of the restore testing plan you wish to delete. |

Response: none

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteRestoreTestingSelection`

- Input the Restore Testing Plan name and Restore Testing Selection name.<br>All testing selections associated with a restore testing plan must be deleted before the restore testing plan can be deleted.
- HTTP: `DELETE /restore-testing/plans/{RestoreTestingPlanName}/selections/{RestoreTestingSelectionName}` (success 204)
- CLI: `aws backup delete-restore-testing-selection`
- boto3: `delete_restore_testing_selection` (client `backup`)
- IAM actions: `backup:DeleteRestoreTestingSelection`
- Idempotent

Request (`DeleteRestoreTestingSelectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RestoreTestingPlanName` | string | uri | yes |  | Required unique name of the restore testing plan that contains the restore testing selection you wish to delete. |
| `RestoreTestingSelectionName` | string | uri | yes |  | Required unique name of the restore testing selection you wish to delete. |

Response: none

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteTieringConfiguration`

- Deletes the tiering configuration specified by a tiering configuration name.
- HTTP: `DELETE /tiering-configurations/{TieringConfigurationName}` (success 200)
- CLI: `aws backup delete-tiering-configuration`
- boto3: `delete_tiering_configuration` (client `backup`)
- IAM actions: `backup:DeleteTieringConfiguration`
- Idempotent

Request (`DeleteTieringConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TieringConfigurationName` | string | uri | yes | pattern `^[a-zA-Z0-9_]{1,200}$` | The unique name of a tiering configuration. |

Response (`DeleteTieringConfigurationOutput`):

(no members)

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeBackupAccessPoint`

- Returns metadata about a backup access point, including its status and the details of the underlying Amazon S3 access point.<br>After a backup access point reaches the `AVAILABLE` status, use this operation to retrieve the Amazon S3 access point ARN and alias that you need to read the backup data.
- HTTP: `GET /backup-access-point/{AccessPointArn}` (success 200)
- CLI: `aws backup describe-backup-access-point`
- boto3: `describe_backup_access_point` (client `backup`)
- IAM actions: `backup:DescribeBackupAccessPoint`
- Read-only

Request (`DescribeBackupAccessPointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccessPointArn` | string | uri | yes | pattern `^(arn:aws[a-z-]*:backup:[a-z-\d]+:\d{12}:accesspoint/)[\da-z]{1}[\da-z-]{1,48}[\da-z]{1}(?<!-s3alias)(?<!-ext-s3alias)$` | The Amazon Resource Name (ARN) of the backup access point to describe. |

Response (`DescribeBackupAccessPointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessPointArn` | string | body | pattern `^(arn:aws[a-z-]*:backup:[a-z-\d]+:\d{12}:accesspoint/)[\da-z]{1}[\da-z-]{1,48}[\da-z]{1}(?<!-s3alias)(?<!-ext-s3alias)$` | The Amazon Resource Name (ARN) that uniquely identifies the backup access point. |
| `AccessPointMetadata` | map<string, string> | body | sensitive | Metadata for the backup access point. After the backup access point reaches the `AVAILABLE` status, this map contains `S3AccessPointArn` and `S3AccessPointAlias`, which you use with standard Amazon S3 read APIs to access the backup data. For continuous recovery points, this map also contains `AccessPointInTime` (in format `2021-11-27T03:30:27Z`). The access point provides access to the content present in the backup at that specific time. |
| `BackupVaultArn` | string | body |  | The Amazon Resource Name (ARN) of the backup vault that contains the recovery point. |
| `BackupVaultName` | string | body | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of the backup vault that contains the recovery point. |
| `CreationTime` | timestamp | body |  | The date and time that the backup access point was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `Name` | string | body | length 3..50; pattern `^[\da-z]{1}[\da-z-]{1,48}[\da-z]{1}(?<!-s3alias)(?<!-ext-s3alias)$` | The name of the backup access point. |
| `RecoveryPointArn` | string | body | pattern `^(arn:aws[a-z-]*:[a-z-\d]+:[a-z-\d]+:).+$` | The Amazon Resource Name (ARN) of the recovery point that the backup access point provides access to. |
| `ResourceArn` | string | body | pattern `^(arn:aws[a-z-]*:[a-z-\d]+:).+$` | The Amazon Resource Name (ARN) of the resource that was backed up, such as an Amazon S3 bucket. |
| `ResourceType` | string | body |  | The type of Amazon Web Services resource associated with the recovery point. For example, `S3` for Amazon Simple Storage Service. |
| `Status` | [AccessPointStatus](shapes-1.md#accesspointstatus) | body |  | The current status of the backup access point. |
| `StatusMessage` | string | body |  | A message that provides additional detail about the status of the backup access point, such as the reason a creation or deletion attempt failed. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeBackupJob`

- Returns backup job details for the specified `BackupJobId`.
- HTTP: `GET /backup-jobs/{BackupJobId}` (success 200)
- CLI: `aws backup describe-backup-job`
- boto3: `describe_backup_job` (client `backup`)
- IAM actions: `backup:DescribeBackupJob`
- Idempotent

Request (`DescribeBackupJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupJobId` | string | uri | yes |  | Uniquely identifies a request to Backup to back up a resource. |

Response (`DescribeBackupJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | body | pattern `^[0-9]{12}$` | Returns the account ID that owns the backup job. |
| `BackupJobId` | string | body |  | Uniquely identifies a request to Backup to back up a resource. |
| `BackupVaultName` | string | body | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `RecoveryPointLifecycle` | [Lifecycle](shapes-1.md#lifecycle) | body |  |  |
| `BackupVaultArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `VaultType` | string | body |  | The type of backup vault where the recovery point is stored. Valid values are `BACKUP_VAULT` for standard backup vaults, `LOGICALLY_AIR_GAPPED_BACKUP_VAULT` for logically air-gapped vaults, and `LOCAL_BACKUP_VAULT` for local backup vaults on a backup appliance. |
| `VaultLockState` | string | body |  | The lock state of the backup vault. For logically air-gapped vaults, this indicates whether the vault is locked in compliance mode. Valid values include `LOCKED` and `UNLOCKED`. |
| `RecoveryPointArn` | string | body |  | An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `EncryptionKeyArn` | string | body |  | The Amazon Resource Name (ARN) of the KMS key used to encrypt the backup. This can be a customer-managed key or an Amazon Web Services managed key, depending on the vault configuration. |
| `IsEncrypted` | boolean | body | model default `false` | A boolean value indicating whether the backup is encrypted. All backups in Backup are encrypted, but this field indicates the encryption status for transparency. |
| `ResourceArn` | string | body |  | An ARN that uniquely identifies a saved resource. The format of the ARN depends on the resource type. |
| `CreationDate` | timestamp | body |  | The date and time that a backup job is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CompletionDate` | timestamp | body |  | The date and time that a job to create a backup job is completed, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `State` | [BackupJobState](shapes-1.md#backupjobstate) | body |  | The current state of a backup job. |
| `StatusMessage` | string | body |  | A detailed message explaining the status of the job to back up a resource. |
| `PercentDone` | string | body |  | Contains an estimated percentage that is complete of a job at the time the job status was queried. |
| `BackupSizeInBytes` | long | body |  | The size, in bytes, of a backup (recovery point).<br>This value can render differently depending on the resource type as Backup pulls in data information from other Amazon Web Services services. For example, the value returned may show a value of `0`, which may differ from the anticipated value.<br>The expected behavior for values by resource type are described as follows:<br>- Amazon Aurora, Amazon DocumentDB, and Amazon Neptune do not have this value populate from the operation `GetBackupJobStatus`.<br>- For Amazon DynamoDB with advanced features, this value refers to the size of the recovery point (backup).<br>- Amazon EC2 and Amazon EBS show volume size (provisioned storage) returned as part of this value. Amazon EBS does not return backup size information; snapshot size will have the same value as the original resource that was backed up.<br>- For Amazon EFS, this value refers to the delta bytes transferred during a backup.<br>- For Amazon EKS, this value refers to the size of your nested EKS recovery point.<br>- Amazon FSx does not populate this value from the operation `GetBackupJobStatus` for FSx file systems.<br>- An Amazon RDS instance will show as `0`.<br>- For virtual machines running VMware, this value is passed to Backup through an asynchronous workflow, which can mean this displayed value can under-represent the actual backup size. |
| `IamRoleArn` | string | body |  | Specifies the IAM role ARN used to create the target recovery point; for example, `arn:aws:iam::123456789012:role/S3Access`. |
| `CreatedBy` | [RecoveryPointCreator](shapes-1.md#recoverypointcreator) | body |  | Contains identifying information about the creation of a backup job, including the `BackupPlanArn`, `BackupPlanId`, `BackupPlanVersion`, and `BackupRuleId` of the backup plan that is used to create it. |
| `ResourceType` | string | body | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The type of Amazon Web Services resource to be backed up; for example, an Amazon Elastic Block Store (Amazon EBS) volume or an Amazon Relational Database Service (Amazon RDS) database. |
| `BytesTransferred` | long | body |  | The size in bytes transferred to a backup vault at the time that the job status was queried. |
| `ExpectedCompletionDate` | timestamp | body |  | The date and time that a job to back up resources is expected to be completed, in Unix format and Coordinated Universal Time (UTC). The value of `ExpectedCompletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `StartBy` | timestamp | body |  | Specifies the time in Unix format and Coordinated Universal Time (UTC) when a backup job must be started before it is canceled. The value is calculated by adding the start window to the scheduled time. So if the scheduled time were 6:00 PM and the start window is 2 hours, the `StartBy` time would be 8:00 PM on the date specified. The value of `StartBy` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `BackupOptions` | map<string, string> | body |  | Represents the options specified as part of backup plan or on-demand backup job. |
| `BackupType` | string | body |  | Represents the actual backup type selected for a backup job. For example, if a successful Windows Volume Shadow Copy Service (VSS) backup was taken, `BackupType` returns `"WindowsVSS"`. If `BackupType` is empty, then the backup type was a regular backup. |
| `ParentJobId` | string | body |  | This returns the parent (composite) resource backup job ID. |
| `IsParent` | boolean | body | model default `false` | This returns the boolean value that a backup job is a parent (composite) job. |
| `NumberOfChildJobs` | long | body |  | This returns the number of child (nested) backup jobs. |
| `ChildJobsInState` | map<[BackupJobState](shapes-1.md#backupjobstate), long> | body |  | This returns the statistics of the included child (nested) backup jobs. |
| `ResourceName` | string | body |  | The non-unique name of the resource that belongs to the specified backup. |
| `InitiationDate` | timestamp | body |  | The date a backup job was initiated. |
| `MessageCategory` | string | body |  | The job count for the specified message category.<br>Example strings may include `AccessDenied`, `SUCCESS`, `AGGREGATE_ALL`, and `INVALIDPARAMETERS`. View [Monitoring](https://docs.aws.amazon.com/aws-backup/latest/devguide/monitoring.html) for a list of accepted MessageCategory strings. |
| `JobStatusCode` | string | body |  | A code that gives more detail about the progress of a running backup job. For example, for log backups of resources that you register with a backup appliance, this code shows the log capture status of the job. |

Errors: [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeBackupVault`

- Returns metadata about a backup vault specified by its name.
- HTTP: `GET /backup-vaults/{BackupVaultName}` (success 200)
- CLI: `aws backup describe-backup-vault`
- boto3: `describe_backup_vault` (client `backup`)
- IAM actions: `backup:DescribeBackupVault`
- Idempotent

Request (`DescribeBackupVaultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes |  | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `BackupVaultAccountId` | string | query `backupVaultAccountId` | no |  | The account ID of the specified backup vault. |

Response (`DescribeBackupVaultOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultName` | string | body |  | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Region where they are created. |
| `BackupVaultArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `VaultType` | [VaultType](shapes-2.md#vaulttype) | body |  | The type of vault described. |
| `VaultState` | [VaultState](shapes-2.md#vaultstate) | body |  | The current state of the vault.-> |
| `EncryptionKeyArn` | string | body |  | The server-side encryption key that is used to protect your backups; for example, `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`. |
| `CreationDate` | timestamp | body |  | The date and time that a backup vault is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CreatorRequestId` | string | body |  | A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. This parameter is optional. If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `NumberOfRecoveryPoints` | long | body | model default `0` | The number of recovery points that are stored in a backup vault.<br>Recovery point count value displayed in the console can be an approximation. Use [`ListRecoveryPointsByBackupVault`](https://docs.aws.amazon.com/aws-backup/latest/devguide/API_ListRecoveryPointsByBackupVault.html) API to obtain the exact count. |
| `Locked` | boolean | body |  | A Boolean that indicates whether Backup Vault Lock is currently protecting the backup vault. `True` means that Vault Lock causes delete or update operations on the recovery points stored in the vault to fail. |
| `MinRetentionDays` | long | body |  | The Backup Vault Lock setting that specifies the minimum retention period that the vault retains its recovery points. If this parameter is not specified, Vault Lock will not enforce a minimum retention period.<br>If specified, any backup or copy job to the vault must have a lifecycle policy with a retention period equal to or longer than the minimum retention period. If the job's retention period is shorter than that minimum retention period, then the vault fails the backup or copy job, and you should either modify your lifecycle settings or use a different vault. Recovery points already stored in the vault prior to Vault Lock are not affected. |
| `MaxRetentionDays` | long | body |  | The Backup Vault Lock setting that specifies the maximum retention period that the vault retains its recovery points. If this parameter is not specified, Vault Lock does not enforce a maximum retention period on the recovery points in the vault (allowing indefinite storage).<br>If specified, any backup or copy job to the vault must have a lifecycle policy with a retention period equal to or shorter than the maximum retention period. If the job's retention period is longer than that maximum retention period, then the vault fails the backup or copy job, and you should either modify your lifecycle settings or use a different vault. Recovery points already stored in the vault prior to Vault Lock are not affected. |
| `LockDate` | timestamp | body |  | The date and time when Backup Vault Lock configuration cannot be changed or deleted.<br>If you applied Vault Lock to your vault without specifying a lock date, you can change any of your Vault Lock settings, or delete Vault Lock from the vault entirely, at any time.<br>This value is in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `SourceBackupVaultArn` | string | body |  | The ARN of the source backup vault from which this restore access backup vault was created. |
| `MpaApprovalTeamArn` | string | body |  | The ARN of the MPA approval team associated with this backup vault. |
| `MpaSessionArn` | string | body |  | The ARN of the MPA session associated with this backup vault. |
| `LatestMpaApprovalTeamUpdate` | [LatestMpaApprovalTeamUpdate](shapes-1.md#latestmpaapprovalteamupdate) | body |  | Information about the latest update to the MPA approval team association for this backup vault. |
| `EncryptionKeyType` | [EncryptionKeyType](shapes-1.md#encryptionkeytype) | body |  | The type of encryption key used for the backup vault. Valid values are CUSTOMER_MANAGED_KMS_KEY for customer-managed keys or Amazon Web Services_OWNED_KMS_KEY for Amazon Web Services-owned keys. |
| `ApplianceArn` | string | body |  | The Amazon Resource Name (ARN) of the backup appliance that the local backup vault is associated with. This value is returned only for local backup vaults. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeCopyJob`

- Returns metadata associated with creating a copy of a resource.
- HTTP: `GET /copy-jobs/{CopyJobId}` (success 200)
- CLI: `aws backup describe-copy-job`
- boto3: `describe_copy_job` (client `backup`)
- IAM actions: `backup:DescribeCopyJob`
- Idempotent

Request (`DescribeCopyJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CopyJobId` | string | uri | yes |  | Uniquely identifies a copy job. |

Response (`DescribeCopyJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CopyJob` | [CopyJob](shapes-1.md#copyjob) | body |  | Contains detailed information about a copy job. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeFramework`

- Returns the framework details for the specified `FrameworkName`.
- HTTP: `GET /audit/frameworks/{FrameworkName}` (success 200)
- CLI: `aws backup describe-framework`
- boto3: `describe_framework` (client `backup`)
- IAM actions: `backup:DescribeFramework`

Request (`DescribeFrameworkInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FrameworkName` | string | uri | yes | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of a framework. |

Response (`DescribeFrameworkOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FrameworkName` | string | body | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of a framework. |
| `FrameworkArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `FrameworkDescription` | string | body | length 0..1024; pattern `\S` | An optional description of the framework. |
| `FrameworkControls` | list<[FrameworkControl](shapes-1.md#frameworkcontrol)> | body |  | The controls that make up the framework. Each control in the list has a name, input parameters, and scope. |
| `CreationTime` | timestamp | body |  | The date and time that a framework is created, in ISO 8601 representation. The value of `CreationTime` is accurate to milliseconds. For example, 2020-07-10T15:00:00.000-08:00 represents the 10th of July 2020 at 3:00 PM 8 hours behind UTC. |
| `DeploymentStatus` | string | body |  | The deployment status of a framework. The statuses are:<br>`CREATE_IN_PROGRESS \| UPDATE_IN_PROGRESS \| DELETE_IN_PROGRESS \| COMPLETED \| FAILED` |
| `FrameworkStatus` | string | body |  | A framework consists of one or more controls. Each control governs a resource, such as backup plans, backup selections, backup vaults, or recovery points. You can also turn Config recording on or off for each resource. The statuses are:<br>- `ACTIVE` when recording is turned on for all resources governed by the framework.<br>- `PARTIALLY_ACTIVE` when recording is turned off for at least one resource governed by the framework.<br>- `INACTIVE` when recording is turned off for all resources governed by the framework.<br>- `UNAVAILABLE` when Backup is unable to validate recording status at this time. |
| `IdempotencyToken` | string | body |  | A customer-chosen string that you can use to distinguish between otherwise identical calls to `DescribeFrameworkOutput`. Retrying a successful request with the same idempotency token results in a success message with no action taken. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeGlobalSettings`

- Describes whether the Amazon Web Services account has enabled different cross-account management options, including cross-account backup, multi-party approval, and delegated administrator. Returns an error if the account is not a member of an Organizations organization. Example: `describe-global-settings --region us-west-2`
- HTTP: `GET /global-settings` (success 200)
- CLI: `aws backup describe-global-settings`
- boto3: `describe_global_settings` (client `backup`)
- IAM actions: `backup:DescribeGlobalSettings`

Request (`DescribeGlobalSettingsInput`):

(no members)

Response (`DescribeGlobalSettingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GlobalSettings` | map<string, string> | body |  | The status of the flags `isCrossAccountBackupEnabled`, `isMpaEnabled` ('Mpa' refers to multi-party approval), and `isDelegatedAdministratorEnabled`.<br>- `isCrossAccountBackupEnabled`: Allow accounts in your organization to copy backups to other accounts.<br>- `isMpaEnabled`: Add cross-account access to your organization with the option to assign a Multi-party approval team to a logically air-gapped vault.<br>- `isDelegatedAdministratorEnabled`: Allow Backup to automatically synchronize delegated administrator permissions with Organizations. |
| `LastUpdateTime` | timestamp | body |  | The date and time that the supported flags were last updated. This update is in Unix format and Coordinated Universal Time (UTC). The value of `LastUpdateTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeProtectedResource`

- Returns information about a saved resource, including the last time it was backed up, its Amazon Resource Name (ARN), and the Amazon Web Services service type of the saved resource.
- HTTP: `GET /resources/{ResourceArn}` (success 200)
- CLI: `aws backup describe-protected-resource`
- boto3: `describe_protected_resource` (client `backup`)
- IAM actions: `backup:DescribeProtectedResource`
- Idempotent

Request (`DescribeProtectedResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type. |

Response (`DescribeProtectedResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | body |  | An ARN that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `ResourceType` | string | body | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The type of Amazon Web Services resource saved as a recovery point; for example, an Amazon EBS volume or an Amazon RDS database. |
| `LastBackupTime` | timestamp | body |  | The date and time that a resource was last backed up, in Unix format and Coordinated Universal Time (UTC). The value of `LastBackupTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `ResourceName` | string | body |  | The name of the resource that belongs to the specified backup. |
| `LastBackupVaultArn` | string | body |  | The ARN (Amazon Resource Name) of the backup vault that contains the most recent backup recovery point. |
| `LastRecoveryPointArn` | string | body |  | The ARN (Amazon Resource Name) of the most recent recovery point. |
| `LatestRestoreExecutionTimeMinutes` | long | body |  | The time, in minutes, that the most recent restore job took to complete. |
| `LatestRestoreJobCreationDate` | timestamp | body |  | The creation date of the most recent restore job. |
| `LatestRestoreRecoveryPointCreationDate` | timestamp | body |  | The date the most recent recovery point was created. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeRecoveryPoint`

- Returns metadata associated with a recovery point, including ID, status, encryption, and lifecycle.
- HTTP: `GET /backup-vaults/{BackupVaultName}/recovery-points/{RecoveryPointArn}` (success 200)
- CLI: `aws backup describe-recovery-point`
- boto3: `describe_recovery_point` (client `backup`)
- IAM actions: `backup:DescribeRecoveryPoint`
- Idempotent

Request (`DescribeRecoveryPointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `RecoveryPointArn` | string | uri | yes |  | An Amazon Resource Name (ARN) that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `BackupVaultAccountId` | string | query `backupVaultAccountId` | no | pattern `^[0-9]{12}$` | The account ID of the specified backup vault. |

Response (`DescribeRecoveryPointOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RecoveryPointArn` | string | body |  | An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `BackupVaultName` | string | body | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Region where they are created. |
| `BackupVaultArn` | string | body |  | An ARN that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `SourceBackupVaultArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies the source vault where the resource was originally backed up in; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. If the recovery is restored to the same Amazon Web Services account or Region, this value will be `null`. |
| `ResourceArn` | string | body |  | An ARN that uniquely identifies a saved resource. The format of the ARN depends on the resource type. |
| `ResourceType` | string | body | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The type of Amazon Web Services resource to save as a recovery point; for example, an Amazon Elastic Block Store (Amazon EBS) volume or an Amazon Relational Database Service (Amazon RDS) database. |
| `CreatedBy` | [RecoveryPointCreator](shapes-1.md#recoverypointcreator) | body |  | Contains identifying information about the creation of a recovery point, including the `BackupPlanArn`, `BackupPlanId`, `BackupPlanVersion`, and `BackupRuleId` of the backup plan used to create it. |
| `IamRoleArn` | string | body |  | Specifies the IAM role ARN used to create the target recovery point; for example, `arn:aws:iam::123456789012:role/S3Access`. |
| `Status` | [RecoveryPointStatus](shapes-1.md#recoverypointstatus) | body |  | A status code specifying the state of the recovery point. For more information, see [Recovery point status](https://docs.aws.amazon.com/aws-backup/latest/devguide/applicationstackbackups.html#cfnrecoverypointstatus) in the Backup Developer Guide.<br>- `CREATING` status indicates that an Backup job has been initiated for a resource. The backup process has started and is actively processing a backup job for the associated recovery point.<br>- `AVAILABLE` status indicates that the backup was successfully created for the recovery point. The backup process has completed without any issues, and the recovery point is now ready for use.<br>- `PARTIAL` status indicates a composite recovery point has one or more nested recovery points that were not in the backup.<br>- `EXPIRED` status indicates that the recovery point has exceeded its retention period, but Backup lacks permission or is otherwise unable to delete it. To manually delete these recovery points, see [Step 3: Delete the recovery points](https://docs.aws.amazon.com/aws-backup/latest/devguide/gs-cleanup-resources.html#cleanup-backups) in the Clean up resources section of Getting started.<br>- `STOPPED` status occurs on a continuous backup where a user has taken some action that causes the continuous backup to be disabled. This can be caused by the removal of permissions, turning off versioning, turning off events being sent to EventBridge, or disabling the EventBridge rules that are put in place by Backup. For recovery points of Amazon S3, Amazon RDS, and Amazon Aurora resources, this status occurs when the retention period of a continuous backup rule is changed.<br>To resolve `STOPPED` status, ensure that all requested permissions are in place and that versioning is enabled on the S3 bucket. Once these conditions are met, the next instance of a backup rule running will result in a new continuous recovery point being created. The recovery points with STOPPED status do not need to be deleted.<br>For SAP HANA on Amazon EC2 `STOPPED` status occurs due to user action, application misconfiguration, or backup failure. To ensure that future continuous backups succeed, refer to the recovery point status and check SAP HANA for details. |
| `StatusMessage` | string | body |  | A status message explaining the status of the recovery point. |
| `CreationDate` | timestamp | body |  | The date and time that a recovery point is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `InitiationDate` | timestamp | body |  | The date and time when the backup job that created this recovery point was initiated, in Unix format and Coordinated Universal Time (UTC). |
| `CompletionDate` | timestamp | body |  | The date and time that a job to create a recovery point is completed, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `BackupSizeInBytes` | long | body |  | The size, in bytes, of a backup. |
| `CalculatedLifecycle` | [CalculatedLifecycle](shapes-1.md#calculatedlifecycle) | body |  | A `CalculatedLifecycle` object containing `DeleteAt` and `MoveToColdStorageAt` timestamps. |
| `Lifecycle` | [Lifecycle](shapes-1.md#lifecycle) | body |  | The lifecycle defines when a protected resource is transitioned to cold storage and when it expires. Backup transitions and expires backups automatically according to the lifecycle that you define.<br>Backups that are transitioned to cold storage must be stored in cold storage for a minimum of 90 days. Therefore, the “retention” setting must be 90 days greater than the “transition to cold after days” setting. The “transition to cold after days” setting cannot be changed after a backup has been transitioned to cold.<br>Resource types that can transition to cold storage are listed in the [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource) table. Backup ignores this expression for other resource types. |
| `EncryptionKeyArn` | string | body |  | The server-side encryption key used to protect your backups; for example, `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`. |
| `IsEncrypted` | boolean | body | model default `false` | A Boolean value that is returned as `TRUE` if the specified recovery point is encrypted, or `FALSE` if the recovery point is not encrypted. |
| `StorageClass` | [StorageClass](shapes-2.md#storageclass) | body |  | Specifies the storage class of the recovery point. Valid values are `WARM` or `COLD`. |
| `LastRestoreTime` | timestamp | body |  | The date and time that a recovery point was last restored, in Unix format and Coordinated Universal Time (UTC). The value of `LastRestoreTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `ParentRecoveryPointArn` | string | body |  | This is an ARN that uniquely identifies a parent (composite) recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `CompositeMemberIdentifier` | string | body |  | The identifier of a resource within a composite group, such as nested (child) recovery point belonging to a composite (parent) stack. The ID is transferred from the [logical ID](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resources-section-structure.html#resources-section-structure-syntax) within a stack. |
| `IsParent` | boolean | body | model default `false` | This returns the boolean value that a recovery point is a parent (composite) job. |
| `ResourceName` | string | body |  | The name of the resource that belongs to the specified backup. |
| `VaultType` | [VaultType](shapes-2.md#vaulttype) | body |  | The type of vault in which the described recovery point is stored. |
| `IndexStatus` | [IndexStatus](shapes-1.md#indexstatus) | body |  | This is the current status for the backup index associated with the specified recovery point.<br>Statuses are: `PENDING` \| `ACTIVE` \| `FAILED` \| `DELETING`<br>A recovery point with an index that has the status of `ACTIVE` can be included in a search. |
| `IndexStatusMessage` | string | body |  | A string in the form of a detailed message explaining the status of a backup index associated with the recovery point. |
| `EncryptionKeyType` | [EncryptionKeyType](shapes-1.md#encryptionkeytype) | body |  | The type of encryption key used for the recovery point. Valid values are CUSTOMER_MANAGED_KMS_KEY for customer-managed keys or Amazon Web Services_OWNED_KMS_KEY for Amazon Web Services-owned keys. |
| `ScanResults` | list<[ScanResult](shapes-1.md#scanresult)> | body | length 0..5 | Contains the latest scanning results against the recovery point and currently include `MalwareScanner`, `ScanJobState`, `Findings`, and `LastScanTimestamp` |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeRegionSettings`

- Returns the current service opt-in settings for the Region. If service opt-in is enabled for a service, Backup tries to protect that service's resources in this Region, when the resource is included in an on-demand backup or scheduled backup plan. Otherwise, Backup does not try to protect that service's resources in this Region.
- HTTP: `GET /account-settings` (success 200)
- CLI: `aws backup describe-region-settings`
- boto3: `describe_region_settings` (client `backup`)
- IAM actions: `backup:DescribeRegionSettings`

Request (`DescribeRegionSettingsInput`):

(no members)

Response (`DescribeRegionSettingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceTypeOptInPreference` | map<string, boolean> | body |  | The services along with the opt-in preferences in the Region. |
| `ResourceTypeManagementPreference` | map<string, boolean> | body |  | Returns whether Backup fully manages the backups for a resource type.<br>For the benefits of full Backup management, see [Full Backup management](https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html#full-management).<br>For a list of resource types and whether each supports full Backup management, see the [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource) table.<br>If `"DynamoDB":false`, you can enable full Backup management for DynamoDB backup by enabling [Backup's advanced DynamoDB backup features](https://docs.aws.amazon.com/aws-backup/latest/devguide/advanced-ddb-backup.html#advanced-ddb-backup-enable-cli). |
| `ResourceTypeOptInIncremental` | map<string, boolean> | body |  | Specifies whether you have opted in to incremental backups for each resource type in the Region. When you opt in, each backup captures only the changes made since your previous backup. Incremental backup opt-in is currently available for Amazon DynamoDB.<br>Consider opting in if your resources are large and change infrequently, because incremental backups can reduce your backup storage and backup time. To opt in, use the `UpdateRegionSettings` API. For a list of the Backup features that each resource type supports, see [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource). |

Errors: [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeReportJob`

- Returns the details associated with creating a report as specified by its `ReportJobId`.
- HTTP: `GET /audit/report-jobs/{ReportJobId}` (success 200)
- CLI: `aws backup describe-report-job`
- boto3: `describe_report_job` (client `backup`)
- IAM actions: `backup:DescribeReportJob`

Request (`DescribeReportJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReportJobId` | string | uri | yes |  | The identifier of the report job. A unique, randomly generated, Unicode, UTF-8 encoded string that is at most 1,024 bytes long. The report job ID cannot be edited. |

Response (`DescribeReportJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReportJob` | [ReportJob](shapes-1.md#reportjob) | body |  | The information about a report job, including its completion and creation times, report destination, unique report job ID, Amazon Resource Name (ARN), report template, status, and status message. |

Errors: [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeReportPlan`

- Returns a list of all report plans for an Amazon Web Services account and Amazon Web Services Region.
- HTTP: `GET /audit/report-plans/{ReportPlanName}` (success 200)
- CLI: `aws backup describe-report-plan`
- boto3: `describe_report_plan` (client `backup`)
- IAM actions: `backup:DescribeReportPlan`

Request (`DescribeReportPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReportPlanName` | string | uri | yes | length 1..256; pattern `^[a-zA-Z][_a-zA-Z0-9]*$` | The unique name of a report plan. |

Response (`DescribeReportPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReportPlan` | [ReportPlan](shapes-1.md#reportplan) | body |  | Returns details about the report plan that is specified by its name. These details include the report plan's Amazon Resource Name (ARN), description, settings, delivery channel, deployment status, creation time, and last attempted and successful run times. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeRestoreJob`

- Returns metadata associated with a restore job that is specified by a job ID.
- HTTP: `GET /restore-jobs/{RestoreJobId}` (success 200)
- CLI: `aws backup describe-restore-job`
- boto3: `describe_restore_job` (client `backup`)
- IAM actions: `backup:DescribeRestoreJob`
- Idempotent

Request (`DescribeRestoreJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RestoreJobId` | string | uri | yes |  | Uniquely identifies the job that restores a recovery point. |

Response (`DescribeRestoreJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | body | pattern `^[0-9]{12}$` | Returns the account ID that owns the restore job. |
| `RestoreJobId` | string | body |  | Uniquely identifies the job that restores a recovery point. |
| `RecoveryPointArn` | string | body |  | An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `SourceResourceArn` | string | body |  | The Amazon Resource Name (ARN) of the original resource that was backed up. This provides context about what resource is being restored. |
| `BackupVaultArn` | string | body |  | The Amazon Resource Name (ARN) of the backup vault containing the recovery point being restored. This helps identify vault access policies and permissions. |
| `CreationDate` | timestamp | body |  | The date and time that a restore job is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CompletionDate` | timestamp | body |  | The date and time that a job to restore a recovery point is completed, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `Status` | [RestoreJobStatus](shapes-1.md#restorejobstatus) | body |  | Status code specifying the state of the job that is initiated by Backup to restore a recovery point. |
| `StatusMessage` | string | body |  | A message showing the status of a job to restore a recovery point. |
| `PercentDone` | string | body |  | Contains an estimated percentage that is complete of a job at the time the job status was queried. |
| `BackupSizeInBytes` | long | body |  | The size, in bytes, of the restored resource. |
| `IamRoleArn` | string | body |  | Specifies the IAM role ARN used to create the target recovery point; for example, `arn:aws:iam::123456789012:role/S3Access`. |
| `ExpectedCompletionTimeMinutes` | long | body |  | The amount of time in minutes that a job restoring a recovery point is expected to take. |
| `CreatedResourceArn` | string | body |  | The Amazon Resource Name (ARN) of the resource that was created by the restore job.<br>The format of the ARN depends on the resource type of the backed-up resource. |
| `ResourceType` | string | body | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | Returns metadata associated with a restore job listed by resource type. |
| `RecoveryPointCreationDate` | timestamp | body |  | The creation date of the recovery point made by the specifed restore job. |
| `CreatedBy` | [RestoreJobCreator](shapes-1.md#restorejobcreator) | body |  | Contains identifying information about the creation of a restore job. |
| `ValidationStatus` | [RestoreValidationStatus](shapes-1.md#restorevalidationstatus) | body |  | The status of validation run on the indicated restore job. |
| `ValidationStatusMessage` | string | body |  | The status message. |
| `DeletionStatus` | [RestoreDeletionStatus](shapes-1.md#restoredeletionstatus) | body |  | The status of the data generated by the restore test. |
| `DeletionStatusMessage` | string | body |  | This describes the restore job deletion status. |
| `IsParent` | boolean | body | model default `false` | This is a boolean value indicating whether the restore job is a parent (composite) restore job. |
| `ParentJobId` | string | body |  | This is the unique identifier of the parent restore job for the selected restore job. |

Errors: [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeScanJob`

- Returns scan job details for the specified ScanJobID.
- HTTP: `GET /scan/jobs/{ScanJobId}` (success 200)
- CLI: `aws backup describe-scan-job`
- boto3: `describe_scan_job` (client `backup`)
- IAM actions: `backup:DescribeScanJob`
- Idempotent

Request (`DescribeScanJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ScanJobId` | string | uri | yes |  | Uniquely identifies a request to Backup to scan a resource. |

Response (`DescribeScanJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | body |  | Returns the account ID that owns the scan job.<br>Pattern: `^[0-9]{12}$` |
| `BackupVaultArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault` |
| `BackupVaultName` | string | body |  | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created.<br>Pattern: `^[a-zA-Z0-9\-\_\.]{2,50}$` |
| `CompletionDate` | timestamp | body |  | The date and time that a backup index finished creation, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `ContinuousScanEndTime` | timestamp | body |  | The point in time the scan job scanned up to for a continuous backup. |
| `ContinuousScanStartTime` | timestamp | body |  | The point in time the scan job started scan from for a continuous backup. |
| `CreatedBy` | [ScanJobCreator](shapes-1.md#scanjobcreator) | body |  |  |
| `CreationDate` | timestamp | body |  | The date and time that a backup index finished creation, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `IamRoleArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a backup vault; for example, `arn:aws:iam::123456789012:role/S3Access`. |
| `MalwareScanner` | [MalwareScanner](shapes-1.md#malwarescanner) | body |  | The scanning engine used for the corresponding scan job. Currently only `GUARDUTY` is supported. |
| `RecoveryPointArn` | string | body |  | An ARN that uniquely identifies the target recovery point for scanning.; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `ResourceArn` | string | body |  | An ARN that uniquely identifies the source resource of the corresponding recovery point ARN. |
| `ResourceName` | string | body |  | The non-unique name of the resource that belongs to the specified backup. |
| `ResourceType` | [ScanResourceType](shapes-1.md#scanresourcetype) | body |  | The type of Amazon Web Services Resource to be backed up; for example, an Amazon Elastic Block Store (Amazon EBS) volume.<br>Pattern: `^[a-zA-Z0-9\-\_\.]{1,50}$` |
| `ScanBaseRecoveryPointArn` | string | body |  | An ARN that uniquely identifies the base recovery point for scanning. This field will only be populated when an incremental scan job has taken place. |
| `ScanId` | string | body |  | The scan ID generated by Amazon GuardDuty for the corresponding Scan Job ID request from Backup. |
| `ScanJobId` | string | body |  | The scan job ID that uniquely identified the request to Backup. |
| `ScanMode` | [ScanMode](shapes-1.md#scanmode) | body |  | Specifies the scan type used for the scan job. |
| `ScanResult` | [ScanResultInfo](shapes-1.md#scanresultinfo) | body |  | Contains the `ScanResultsStatus` for the scanning job and returns `THREATS_FOUND` or `NO_THREATS_FOUND` for completed jobs. |
| `ScannerRoleArn` | string | body |  | Specifies the scanner IAM role ARN used to for the scan job. |
| `State` | [ScanState](shapes-1.md#scanstate) | body |  | The current state of a scan job. |
| `StatusMessage` | string | body |  | A detailed message explaining the status of the job to back up a resource. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DisassociateBackupVaultMpaApprovalTeam`

- Removes the association between an MPA approval team and a backup vault, disabling the MPA approval workflow for restore operations.
- HTTP: `POST /backup-vaults/{BackupVaultName}/mpaApprovalTeam?delete` (success 204)
- CLI: `aws backup disassociate-backup-vault-mpa-approval-team`
- boto3: `disassociate_backup_vault_mpa_approval_team` (client `backup`)
- IAM actions: `backup:DisassociateBackupVaultMpaApprovalTeam`

Request (`DisassociateBackupVaultMpaApprovalTeamInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of the backup vault from which to disassociate the MPA approval team. |
| `RequesterComment` | string | body | no | sensitive | An optional comment explaining the reason for disassociating the MPA approval team from the backup vault. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DisassociateRecoveryPoint`

- Deletes the specified continuous backup recovery point from Backup and releases control of that continuous backup to the source service, such as Amazon RDS. The source service will continue to create and retain continuous backups using the lifecycle that you specified in your original backup plan.<br>Does not support snapshot backup recovery points.
- HTTP: `POST /backup-vaults/{BackupVaultName}/recovery-points/{RecoveryPointArn}/disassociate` (success 200)
- CLI: `aws backup disassociate-recovery-point`
- boto3: `disassociate_recovery_point` (client `backup`)
- IAM actions: `backup:DisassociateRecoveryPoint`

Request (`DisassociateRecoveryPointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The unique name of an Backup vault. |
| `RecoveryPointArn` | string | uri | yes |  | An Amazon Resource Name (ARN) that uniquely identifies an Backup recovery point. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidResourceStateException`](shapes-1.md#invalidresourcestateexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DisassociateRecoveryPointFromParent`

- This action to a specific child (nested) recovery point removes the relationship between the specified recovery point and its parent (composite) recovery point.
- HTTP: `DELETE /backup-vaults/{BackupVaultName}/recovery-points/{RecoveryPointArn}/parentAssociation` (success 204)
- CLI: `aws backup disassociate-recovery-point-from-parent`
- boto3: `disassociate_recovery_point_from_parent` (client `backup`)
- IAM actions: `backup:DisassociateRecoveryPointFromParent`

Request (`DisassociateRecoveryPointFromParentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where the child (nested) recovery point is stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `RecoveryPointArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the child (nested) recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45.` |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ExportBackupPlanTemplate`

- Returns the backup plan that is specified by the plan ID as a backup template.
- HTTP: `GET /backup/plans/{BackupPlanId}/toTemplate` (success 200)
- CLI: `aws backup export-backup-plan-template`
- boto3: `export_backup_plan_template` (client `backup`)
- IAM actions: `backup:ExportBackupPlanTemplate`

Request (`ExportBackupPlanTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupPlanId` | string | uri | yes |  | Uniquely identifies a backup plan. |

Response (`ExportBackupPlanTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanTemplateJson` | string | body |  | The body of a backup plan template in JSON format.<br>Note:<br>This is a signed JSON document that cannot be modified before being passed to `GetBackupPlanFromJSON.` |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetBackupPlan`

- Returns `BackupPlan` details for the specified `BackupPlanId`. The details are the body of a backup plan in JSON format, in addition to plan metadata.
- HTTP: `GET /backup/plans/{BackupPlanId}` (success 200)
- CLI: `aws backup get-backup-plan`
- boto3: `get_backup_plan` (client `backup`)
- IAM actions: `backup:GetBackupPlan`
- Idempotent

Request (`GetBackupPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupPlanId` | string | uri | yes |  | Uniquely identifies a backup plan. |
| `VersionId` | string | query `versionId` | no |  | Unique, randomly generated, Unicode, UTF-8 encoded strings that are at most 1,024 bytes long. Version IDs cannot be edited. |
| `MaxScheduledRunsPreview` | integer | query `MaxScheduledRunsPreview` | no | range 0..10; model default `0` | Number of future scheduled backup runs to preview. When set to 0 (default), no scheduled runs preview is included in the response. Valid range is 0-10. |

Response (`GetBackupPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupPlan` | [BackupPlan](shapes-1.md#backupplan) | body |  | Specifies the body of a backup plan. Includes a `BackupPlanName` and one or more sets of `Rules`. |
| `BackupPlanId` | string | body |  | Uniquely identifies a backup plan. |
| `BackupPlanArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a backup plan; for example, `arn:aws:backup:us-east-1:123456789012:plan:8F81F553-3A74-4A3F-B93D-B3360DC80C50`. |
| `VersionId` | string | body |  | Unique, randomly generated, Unicode, UTF-8 encoded strings that are at most 1,024 bytes long. Version IDs cannot be edited. |
| `CreatorRequestId` | string | body |  | A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. |
| `CreationDate` | timestamp | body |  | The date and time that a backup plan is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `DeletionDate` | timestamp | body |  | The date and time that a backup plan is deleted, in Unix format and Coordinated Universal Time (UTC). The value of `DeletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `LastExecutionDate` | timestamp | body |  | The last time this backup plan was run. A date and time, in Unix format and Coordinated Universal Time (UTC). The value of `LastExecutionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `AdvancedBackupSettings` | list<[AdvancedBackupSetting](shapes-1.md#advancedbackupsetting)> | body |  | Contains a list of `BackupOptions` for each resource type. The list is populated only if the advanced option is set for the backup plan. |
| `ScheduledRunsPreview` | list<[ScheduledPlanExecutionMember](shapes-1.md#scheduledplanexecutionmember)> | body |  | List of upcoming scheduled backup runs. Only included when `MaxScheduledRunsPreview` parameter is greater than 0. Contains up to 10 future backup executions with their scheduled times, execution types, and associated rule IDs. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetBackupPlanFromJSON`

- Returns a valid JSON document specifying a backup plan or an error.
- HTTP: `POST /backup/template/json/toPlan` (success 200)
- CLI: `aws backup get-backup-plan-from-json`
- boto3: `get_backup_plan_from_json` (client `backup`)
- IAM actions: `backup:GetBackupPlanFromJSON`

Request (`GetBackupPlanFromJSONInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupPlanTemplateJson` | string | body | yes |  | A customer-supplied backup plan document in JSON format. |

Response (`GetBackupPlanFromJSONOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupPlan` | [BackupPlan](shapes-1.md#backupplan) | body |  | Specifies the body of a backup plan. Includes a `BackupPlanName` and one or more sets of `Rules`. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetBackupPlanFromTemplate`

- Returns the template specified by its `templateId` as a backup plan.
- HTTP: `GET /backup/template/plans/{BackupPlanTemplateId}/toPlan` (success 200)
- CLI: `aws backup get-backup-plan-from-template`
- boto3: `get_backup_plan_from_template` (client `backup`)
- IAM actions: `backup:GetBackupPlanFromTemplate`

Request (`GetBackupPlanFromTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupPlanTemplateId` | string | uri | yes |  | Uniquely identifies a stored backup plan template. |

Response (`GetBackupPlanFromTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanDocument` | [BackupPlan](shapes-1.md#backupplan) | body |  | Returns the body of a backup plan based on the target template, including the name, rules, and backup vault of the plan. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetBackupSelection`

- Returns selection metadata and a document in JSON format that specifies a list of resources that are associated with a backup plan.
- HTTP: `GET /backup/plans/{BackupPlanId}/selections/{SelectionId}` (success 200)
- CLI: `aws backup get-backup-selection`
- boto3: `get_backup_selection` (client `backup`)
- IAM actions: `backup:GetBackupSelection`
- Idempotent

Request (`GetBackupSelectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupPlanId` | string | uri | yes |  | Uniquely identifies a backup plan. |
| `SelectionId` | string | uri | yes |  | Uniquely identifies the body of a request to assign a set of resources to a backup plan. |

Response (`GetBackupSelectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupSelection` | [BackupSelection](shapes-1.md#backupselection) | body |  | Specifies the body of a request to assign a set of resources to a backup plan. |
| `SelectionId` | string | body |  | Uniquely identifies the body of a request to assign a set of resources to a backup plan. |
| `BackupPlanId` | string | body |  | Uniquely identifies a backup plan. |
| `CreationDate` | timestamp | body |  | The date and time a backup selection is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CreatorRequestId` | string | body |  | A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetBackupVaultAccessPolicy`

- Returns the access policy document that is associated with the named backup vault.
- HTTP: `GET /backup-vaults/{BackupVaultName}/access-policy` (success 200)
- CLI: `aws backup get-backup-vault-access-policy`
- boto3: `get_backup_vault_access_policy` (client `backup`)
- IAM actions: `backup:GetBackupVaultAccessPolicy`
- Idempotent

Request (`GetBackupVaultAccessPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |

Response (`GetBackupVaultAccessPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultName` | string | body | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Region where they are created. |
| `BackupVaultArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `Policy` | string | body |  | The backup vault access policy document in JSON format. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetBackupVaultNotifications`

- Returns event notifications for the specified backup vault.
- HTTP: `GET /backup-vaults/{BackupVaultName}/notification-configuration` (success 200)
- CLI: `aws backup get-backup-vault-notifications`
- boto3: `get_backup_vault_notifications` (client `backup`)
- IAM actions: `backup:GetBackupVaultNotifications`
- Idempotent

Request (`GetBackupVaultNotificationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |

Response (`GetBackupVaultNotificationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultName` | string | body | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Region where they are created. |
| `BackupVaultArn` | string | body |  | An Amazon Resource Name (ARN) that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `SNSTopicArn` | string | body |  | An ARN that uniquely identifies an Amazon Simple Notification Service (Amazon SNS) topic; for example, `arn:aws:sns:us-west-2:111122223333:MyTopic`. |
| `BackupVaultEvents` | list<[BackupVaultEvent](shapes-1.md#backupvaultevent)> | body |  | An array of events that indicate the status of jobs to back up resources to the backup vault. |
| `ReportsInS3` | [ReportsInS3Configuration](shapes-1.md#reportsins3configuration) | body |  | The configuration that Backup uses to deliver file-level error reports for jobs in this local backup vault to an Amazon S3 bucket. This value is returned only for local backup vaults that have reports configured. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetLegalHold`

- This action returns details for a specified legal hold. The details are the body of a legal hold in JSON format, in addition to metadata.
- HTTP: `GET /legal-holds/{LegalHoldId}` (success 200)
- CLI: `aws backup get-legal-hold`
- boto3: `get_legal_hold` (client `backup`)
- IAM actions: `backup:GetLegalHold`
- Idempotent

Request (`GetLegalHoldInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LegalHoldId` | string | uri | yes |  | The ID of the legal hold. |

Response (`GetLegalHoldOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Title` | string | body |  | The title of the legal hold. |
| `Status` | [LegalHoldStatus](shapes-1.md#legalholdstatus) | body |  | The status of the legal hold. |
| `Description` | string | body |  | The description of the legal hold. |
| `CancelDescription` | string | body |  | The reason for removing the legal hold. |
| `LegalHoldId` | string | body |  | The ID of the legal hold. |
| `LegalHoldArn` | string | body |  | The framework ARN for the specified legal hold. The format of the ARN depends on the resource type. |
| `CreationDate` | timestamp | body |  | The time when the legal hold was created. |
| `CancellationDate` | timestamp | body |  | The time when the legal hold was cancelled. |
| `RetainRecordUntil` | timestamp | body |  | The date and time until which the legal hold record is retained. |
| `RecoveryPointSelection` | [RecoveryPointSelection](shapes-1.md#recoverypointselection) | body |  | The criteria to assign a set of resources, such as resource types or backup vaults. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetPITRMalwareScanResults`

- Returns the malware scan results for a specified point in time within a continuous (point-in-time recovery) backup.
- HTTP: `GET /scan/pitr-malware-scan-results` (success 200)
- CLI: `aws backup get-pitr-malware-scan-results`
- boto3: `get_pitr_malware_scan_results` (client `backup`)
- IAM actions: `backup:GetPITRMalwareScanResults`
- Idempotent

Request (`GetPITRMalwareScanResultsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RecoveryPointArn` | string | query `RecoveryPointArn` | yes |  | An ARN that uniquely identifies the target recovery point for scanning; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `BackupVaultName` | string | query `BackupVaultName` | yes |  | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `ScanEndTime` | timestamp | query `ScanEndTime` | yes |  | The point in time within the continuous backup to examine for malware scan results. |
| `MalwareScanner` | [MalwareScanner](shapes-1.md#malwarescanner) | query `MalwareScanner` | yes |  | The scanning engine used for the corresponding scan job. Currently only `GUARDDUTY` is supported. |

Response (`GetPITRMalwareScanResultsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScanEndTime` | timestamp | body |  | The point in time that was queried. This echoes back the time specified in the request. |
| `ScanResult` | [ScanResultInfo](shapes-1.md#scanresultinfo) | body |  | Contains the `ScanResultStatus` for the scan and returns `THREATS_FOUND`, `NO_THREATS_FOUND`, or `UNKNOWN`. |
| `LastScanJobTime` | timestamp | body |  | The completion time of the most recent scan job that covered the specified point in time. |
| `ScanId` | string | body |  | The scan ID generated by Amazon GuardDuty for the corresponding Scan Job ID request from Backup. |
| `ScanMode` | [ScanMode](shapes-1.md#scanmode) | body |  | Specifies the scan type used for the scan job. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetRecoveryPointIndexDetails`

- This operation returns the metadata and details specific to the backup index associated with the specified recovery point.
- HTTP: `GET /backup-vaults/{BackupVaultName}/recovery-points/{RecoveryPointArn}/index` (success 200)
- CLI: `aws backup get-recovery-point-index-details`
- boto3: `get_recovery_point_index_details` (client `backup`)
- IAM actions: `backup:GetRecoveryPointIndexDetails`
- Idempotent

Request (`GetRecoveryPointIndexDetailsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BackupVaultName` | string | uri | yes | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Region where they are created.<br>Accepted characters include lowercase letters, numbers, and hyphens. |
| `RecoveryPointArn` | string | uri | yes |  | An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |

Response (`GetRecoveryPointIndexDetailsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RecoveryPointArn` | string | body |  | An ARN that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `BackupVaultArn` | string | body |  | An ARN that uniquely identifies the backup vault where the recovery point index is stored.<br>For example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `SourceResourceArn` | string | body |  | A string of the Amazon Resource Name (ARN) that uniquely identifies the source resource. |
| `IndexCreationDate` | timestamp | body |  | The date and time that a backup index was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `IndexDeletionDate` | timestamp | body |  | The date and time that a backup index was deleted, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `IndexCompletionDate` | timestamp | body |  | The date and time that a backup index finished creation, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `IndexStatus` | [IndexStatus](shapes-1.md#indexstatus) | body |  | This is the current status for the backup index associated with the specified recovery point.<br>Statuses are: `PENDING` \| `ACTIVE` \| `FAILED` \| `DELETING`<br>A recovery point with an index that has the status of `ACTIVE` can be included in a search. |
| `IndexStatusMessage` | string | body |  | A detailed message explaining the status of a backup index associated with the recovery point. |
| `TotalItemsIndexed` | long | body |  | Count of items within the backup index associated with the recovery point. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingParameterValueException`](shapes-1.md#missingparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/backup/service/2018-11-15/backup-2018-11-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateLocalBackupVault`: `backup:CreateLocalBackupVault` (linked to https://docs.aws.amazon.com/aws-backup/latest/devguide/API_CreateLocalBackupVault.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/backup/2018-11-15/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/backup/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

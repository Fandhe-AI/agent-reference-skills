---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/backup/service/2018-11-15/backup-2018-11-15.json
---

# AWS Backup data types (backup) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `backup`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/backup/service/2018-11-15/backup-2018-11-15.json#L16877-L16898 (shape `TieringConfigurationInputForUpdate`, lines 16877-16898 of the model file, verbatim):

```json
    "com.amazonaws.backup#TieringConfigurationInputForUpdate": {
      "type": "structure",
      "members": {
        "ResourceSelection": {
          "target": "com.amazonaws.backup#ResourceSelections",
          "traits": {
            "smithy.api#documentation": "<p>An array of resource selection objects that specify which resources\n         are included in the tiering configuration and their tiering settings.</p>",
            "smithy.api#required": {}
          }
        },
        "BackupVaultName": {
          "target": "com.amazonaws.backup#BackupVaultNameOrWildcard",
          "traits": {
            "smithy.api#documentation": "<p>The name of the backup vault where the tiering configuration applies.\n         Use <code>*</code> to apply to all backup vaults.</p>",
            "smithy.api#required": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>This contains metadata about a tiering configuration for update operations.</p>"
      }
    },
```

## Options / Props

### BackupVaultListMember

- Kind: structure
- Contains metadata about a backup vault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultName` | string | no | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `BackupVaultArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `VaultType` | [VaultType](shapes-2.md#vaulttype) | no |  | The type of vault in which the described recovery point is stored. |
| `VaultState` | [VaultState](shapes-2.md#vaultstate) | no |  | The current state of the vault. |
| `CreationDate` | timestamp | no |  | The date and time a resource backup is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `EncryptionKeyArn` | string | no |  | A server-side encryption key you can specify to encrypt your backups from services that support full Backup management; for example, `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`. If you specify a key, you must specify its ARN, not its alias. If you do not specify a key, Backup creates a KMS key for you by default.<br>To learn which Backup services support full Backup management and how Backup handles encryption for backups from services that do not yet support full Backup, see [Encryption for backups in Backup](https://docs.aws.amazon.com/aws-backup/latest/devguide/encryption.html) |
| `CreatorRequestId` | string | no |  | A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. This parameter is optional.<br>If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `NumberOfRecoveryPoints` | long | no | model default `0` | The number of recovery points that are stored in a backup vault. Recovery point count value displayed in the console can be an approximation. |
| `Locked` | boolean | no |  | A Boolean value that indicates whether Backup Vault Lock applies to the selected backup vault. If `true`, Vault Lock prevents delete and update operations on the recovery points in the selected vault. |
| `MinRetentionDays` | long | no |  | The Backup Vault Lock setting that specifies the minimum retention period that the vault retains its recovery points. If this parameter is not specified, Vault Lock does not enforce a minimum retention period.<br>If specified, any backup or copy job to the vault must have a lifecycle policy with a retention period equal to or longer than the minimum retention period. If the job's retention period is shorter than that minimum retention period, then the vault fails the backup or copy job, and you should either modify your lifecycle settings or use a different vault. Recovery points already stored in the vault prior to Vault Lock are not affected. |
| `MaxRetentionDays` | long | no |  | The Backup Vault Lock setting that specifies the maximum retention period that the vault retains its recovery points. If this parameter is not specified, Vault Lock does not enforce a maximum retention period on the recovery points in the vault (allowing indefinite storage).<br>If specified, any backup or copy job to the vault must have a lifecycle policy with a retention period equal to or shorter than the maximum retention period. If the job's retention period is longer than that maximum retention period, then the vault fails the backup or copy job, and you should either modify your lifecycle settings or use a different vault. Recovery points already stored in the vault prior to Vault Lock are not affected. |
| `LockDate` | timestamp | no |  | The date and time when Backup Vault Lock configuration becomes immutable, meaning it cannot be changed or deleted.<br>If you applied Vault Lock to your vault without specifying a lock date, you can change your Vault Lock settings, or delete Vault Lock from the vault entirely, at any time.<br>This value is in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `EncryptionKeyType` | [EncryptionKeyType](shapes-1.md#encryptionkeytype) | no |  | The type of encryption key used for the backup vault. Valid values are CUSTOMER_MANAGED_KMS_KEY for customer-managed keys or Amazon Web Services_OWNED_KMS_KEY for Amazon Web Services-owned keys. |
| `ApplianceArn` | string | no |  | The Amazon Resource Name (ARN) of the backup appliance that the local backup vault is associated with. This value is returned only for local backup vaults. |

### RecoveryPointByBackupVault

- Kind: structure
- Contains detailed information about the recovery points stored in a backup vault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecoveryPointArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `BackupVaultName` | string | no | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `BackupVaultArn` | string | no |  | An ARN that uniquely identifies a backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`. |
| `SourceBackupVaultArn` | string | no |  | The backup vault where the recovery point was originally copied from. If the recovery point is restored to the same account this value will be `null`. |
| `ResourceArn` | string | no |  | An ARN that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `ResourceType` | string | no | pattern `^[a-zA-Z0-9\-\_\.]{1,50}$` | The type of Amazon Web Services resource saved as a recovery point; for example, an Amazon Elastic Block Store (Amazon EBS) volume or an Amazon Relational Database Service (Amazon RDS) database. For Windows Volume Shadow Copy Service (VSS) backups, the only supported resource type is Amazon EC2. |
| `CreatedBy` | [RecoveryPointCreator](shapes-1.md#recoverypointcreator) | no |  | Contains identifying information about the creation of a recovery point, including the `BackupPlanArn`, `BackupPlanId`, `BackupPlanVersion`, and `BackupRuleId` of the backup plan that is used to create it. |
| `IamRoleArn` | string | no |  | Specifies the IAM role ARN used to create the target recovery point; for example, `arn:aws:iam::123456789012:role/S3Access`. |
| `Status` | [RecoveryPointStatus](shapes-1.md#recoverypointstatus) | no |  | A status code specifying the state of the recovery point. |
| `StatusMessage` | string | no |  | A message explaining the current status of the recovery point. |
| `CreationDate` | timestamp | no |  | The date and time a recovery point is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `InitiationDate` | timestamp | no |  | The date and time when the backup job that created this recovery point was initiated, in Unix format and Coordinated Universal Time (UTC). |
| `CompletionDate` | timestamp | no |  | The date and time a job to restore a recovery point is completed, in Unix format and Coordinated Universal Time (UTC). The value of `CompletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `BackupSizeInBytes` | long | no |  | The size, in bytes, of a backup. |
| `CalculatedLifecycle` | [CalculatedLifecycle](shapes-1.md#calculatedlifecycle) | no |  | A `CalculatedLifecycle` object containing `DeleteAt` and `MoveToColdStorageAt` timestamps. |
| `Lifecycle` | [Lifecycle](shapes-1.md#lifecycle) | no |  | The lifecycle defines when a protected resource is transitioned to cold storage and when it expires. Backup transitions and expires backups automatically according to the lifecycle that you define.<br>Backups transitioned to cold storage must be stored in cold storage for a minimum of 90 days. Therefore, the “retention” setting must be 90 days greater than the “transition to cold after days” setting. The “transition to cold after days” setting cannot be changed after a backup has been transitioned to cold.<br>Resource types that can transition to cold storage are listed in the [Feature availability by resource](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html#features-by-resource) table. Backup ignores this expression for other resource types. |
| `EncryptionKeyArn` | string | no |  | The server-side encryption key that is used to protect your backups; for example, `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`. |
| `IsEncrypted` | boolean | no | model default `false` | A Boolean value that is returned as `TRUE` if the specified recovery point is encrypted, or `FALSE` if the recovery point is not encrypted. |
| `LastRestoreTime` | timestamp | no |  | The date and time a recovery point was last restored, in Unix format and Coordinated Universal Time (UTC). The value of `LastRestoreTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `ParentRecoveryPointArn` | string | no |  | The Amazon Resource Name (ARN) of the parent (composite) recovery point. |
| `CompositeMemberIdentifier` | string | no |  | The identifier of a resource within a composite group, such as nested (child) recovery point belonging to a composite (parent) stack. The ID is transferred from the [logical ID](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resources-section-structure.html#resources-section-structure-syntax) within a stack. |
| `IsParent` | boolean | no | model default `false` | This is a boolean value indicating this is a parent (composite) recovery point. |
| `ResourceName` | string | no |  | The non-unique name of the resource that belongs to the specified backup. |
| `VaultType` | [VaultType](shapes-2.md#vaulttype) | no |  | The type of vault in which the described recovery point is stored. |
| `IndexStatus` | [IndexStatus](shapes-1.md#indexstatus) | no |  | This is the current status for the backup index associated with the specified recovery point.<br>Statuses are: `PENDING` \| `ACTIVE` \| `FAILED` \| `DELETING`<br>A recovery point with an index that has the status of `ACTIVE` can be included in a search. |
| `IndexStatusMessage` | string | no |  | A string in the form of a detailed message explaining the status of a backup index associated with the recovery point. |
| `EncryptionKeyType` | [EncryptionKeyType](shapes-1.md#encryptionkeytype) | no |  | The type of encryption key used for the recovery point. Valid values are CUSTOMER_MANAGED_KMS_KEY for customer-managed keys or Amazon Web Services_OWNED_KMS_KEY for Amazon Web Services-owned keys. |
| `AggregatedScanResult` | [AggregatedScanResult](shapes-1.md#aggregatedscanresult) | no |  | Contains the latest scanning results against the recovery point and currently include `FailedScan`, `Findings`, `LastComputed`. |

### RecoveryPointByResource

- Kind: structure
- Contains detailed information about a saved recovery point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecoveryPointArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies a recovery point; for example, `arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45`. |
| `CreationDate` | timestamp | no |  | The date and time a recovery point is created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `Status` | [RecoveryPointStatus](shapes-1.md#recoverypointstatus) | no |  | A status code specifying the state of the recovery point. |
| `StatusMessage` | string | no |  | A message explaining the current status of the recovery point. |
| `EncryptionKeyArn` | string | no |  | The server-side encryption key that is used to protect your backups; for example, `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`. |
| `BackupSizeBytes` | long | no |  | The size, in bytes, of a backup. |
| `BackupVaultName` | string | no | pattern `^[a-zA-Z0-9\-\_]{2,50}$` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created. |
| `IsParent` | boolean | no | model default `false` | This is a boolean value indicating this is a parent (composite) recovery point. |
| `ParentRecoveryPointArn` | string | no |  | The Amazon Resource Name (ARN) of the parent (composite) recovery point. |
| `ResourceName` | string | no |  | The non-unique name of the resource that belongs to the specified backup. |
| `VaultType` | [VaultType](shapes-2.md#vaulttype) | no |  | The type of vault in which the described recovery point is stored. |
| `IndexStatus` | [IndexStatus](shapes-1.md#indexstatus) | no |  | This is the current status for the backup index associated with the specified recovery point.<br>Statuses are: `PENDING` \| `ACTIVE` \| `FAILED` \| `DELETING`<br>A recovery point with an index that has the status of `ACTIVE` can be included in a search. |
| `IndexStatusMessage` | string | no |  | A string in the form of a detailed message explaining the status of a backup index associated with the recovery point. |
| `EncryptionKeyType` | [EncryptionKeyType](shapes-1.md#encryptionkeytype) | no |  | The type of encryption key used for the recovery point. Valid values are CUSTOMER_MANAGED_KMS_KEY for customer-managed keys or Amazon Web Services_OWNED_KMS_KEY for Amazon Web Services-owned keys. |
| `AggregatedScanResult` | [AggregatedScanResult](shapes-1.md#aggregatedscanresult) | no |  | Contains the latest scanning results against the recovery point and currently include `FailedScan`, `Findings`, `LastComputed`. |

### RestoreAccessBackupVaultListMember

- Kind: structure
- Contains information about a restore access backup vault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RestoreAccessBackupVaultArn` | string | no |  | The ARN of the restore access backup vault. |
| `CreationDate` | timestamp | no |  | The date and time when the restore access backup vault was created. |
| `ApprovalDate` | timestamp | no |  | The date and time when the restore access backup vault was approved. |
| `VaultState` | [VaultState](shapes-2.md#vaultstate) | no |  | The current state of the restore access backup vault. |
| `LatestRevokeRequest` | [LatestRevokeRequest](shapes-1.md#latestrevokerequest) | no |  | Information about the latest request to revoke access to this backup vault. |

### StorageClass

- Kind: enum

| Value | Description |
|---|---|
| `WARM` |  |
| `COLD` |  |
| `DELETED` |  |

### TieringConfiguration

- Kind: structure
- This contains metadata about a tiering configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TieringConfigurationName` | string | yes | pattern `^[a-zA-Z0-9_]{1,200}$` | The unique name of the tiering configuration. This cannot be changed after creation, and it must consist of only alphanumeric characters and underscores. |
| `TieringConfigurationArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies the tiering configuration. |
| `BackupVaultName` | string | yes | pattern `^(\*\|[a-zA-Z0-9\-\_]{2,50})$` | The name of the backup vault where the tiering configuration applies. Use `*` to apply to all backup vaults. |
| `ResourceSelection` | list<[ResourceSelection](shapes-1.md#resourceselection)> | yes |  | An array of resource selection objects that specify which resources are included in the tiering configuration and their tiering settings. |
| `CreatorRequestId` | string | no |  | This is a unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. |
| `CreationTime` | timestamp | no |  | The date and time a tiering configuration was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087AM. |
| `LastUpdatedTime` | timestamp | no |  | The date and time a tiering configuration was updated, in Unix format and Coordinated Universal Time (UTC). The value of `LastUpdatedTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087AM. |

### TieringConfigurationInputForCreate

- Kind: structure
- This contains metadata about a tiering configuration for create operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TieringConfigurationName` | string | yes | pattern `^[a-zA-Z0-9_]{1,200}$` | The unique name of the tiering configuration. This cannot be changed after creation, and it must consist of only alphanumeric characters and underscores. |
| `BackupVaultName` | string | yes | pattern `^(\*\|[a-zA-Z0-9\-\_]{2,50})$` | The name of the backup vault where the tiering configuration applies. Use `*` to apply to all backup vaults. |
| `ResourceSelection` | list<[ResourceSelection](shapes-1.md#resourceselection)> | yes |  | An array of resource selection objects that specify which resources are included in the tiering configuration and their tiering settings. |

### TieringConfigurationInputForUpdate

- Kind: structure
- This contains metadata about a tiering configuration for update operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceSelection` | list<[ResourceSelection](shapes-1.md#resourceselection)> | yes |  | An array of resource selection objects that specify which resources are included in the tiering configuration and their tiering settings. |
| `BackupVaultName` | string | yes | pattern `^(\*\|[a-zA-Z0-9\-\_]{2,50})$` | The name of the backup vault where the tiering configuration applies. Use `*` to apply to all backup vaults. |

### TieringConfigurationsListMember

- Kind: structure
- This contains metadata about a tiering configuration returned in a list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TieringConfigurationArn` | string | no |  | An Amazon Resource Name (ARN) that uniquely identifies the tiering configuration. |
| `TieringConfigurationName` | string | no | pattern `^[a-zA-Z0-9_]{1,200}$` | The unique name of the tiering configuration. |
| `BackupVaultName` | string | no | pattern `^(\*\|[a-zA-Z0-9\-\_]{2,50})$` | The name of the backup vault where the tiering configuration applies. Use `*` to apply to all backup vaults. |
| `CreationTime` | timestamp | no |  | The date and time a tiering configuration was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreationTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087AM. |
| `LastUpdatedTime` | timestamp | no |  | The date and time a tiering configuration was updated, in Unix format and Coordinated Universal Time (UTC). The value of `LastUpdatedTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087AM. |

### VaultState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `AVAILABLE` |  |
| `FAILED` |  |

### VaultType

- Kind: enum

| Value | Description |
|---|---|
| `BACKUP_VAULT` |  |
| `LOGICALLY_AIR_GAPPED_BACKUP_VAULT` |  |
| `RESTORE_ACCESS_BACKUP_VAULT` |  |
| `LOCAL_BACKUP_VAULT` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/backup/service/2018-11-15/backup-2018-11-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)

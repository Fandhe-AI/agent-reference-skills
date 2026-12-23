---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/odb/service/2024-08-20/odb-2024-08-20.json
---

# odb data types (odb) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `odb`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/odb/service/2024-08-20/odb-2024-08-20.json#L7733-L7743 (shape `DbNodeMaintenanceType`, lines 7733-7743 of the model file, verbatim):

```json
    "com.amazonaws.odb#DbNodeMaintenanceType": {
      "type": "enum",
      "members": {
        "VMDB_REBOOT_MIGRATION": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "VMDB_REBOOT_MIGRATION"
          }
        }
      }
    },
```

## Options / Props

### Access

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access to perform this action. Make sure you have the required permissions and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AdminPasswordSource

- Kind: enum
- The source of the admin password for an Autonomous Database.

| Value | Description |
|---|---|
| `CUSTOMER_MANAGED_AWS_SECRET` |  |
| `API_REQUEST_PARAMETER` |  |

### AdminPasswordSourceConfiguration

- Kind: union
- The configuration of the admin password source. This is a union, so only one of the following members can be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customerManagedAwsSecret` | [CustomerManagedAwsSecretConfiguration](shapes-1.md#customermanagedawssecretconfiguration) | no |  | The configuration for a customer-managed Amazon Web Services Secrets Manager secret used as the admin password source. |

### AdminPasswordSourceConfigurationInput

- Kind: union
- The input configuration for the admin password source. This is a union, so only one of the following members can be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customerManagedAwsSecret` | [CustomerManagedAwsSecretConfigurationInput](shapes-1.md#customermanagedawssecretconfigurationinput) | no |  | The configuration for using a customer-managed Amazon Web Services Secrets Manager secret as the admin password source. |

### AdminPasswordSourceSummary

- Kind: structure
- A summary of the admin password source configuration for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `adminPasswordSource` | [AdminPasswordSource](shapes-1.md#adminpasswordsource) | no |  | The source of the admin password for the Autonomous Database. |
| `adminPasswordSourceConfiguration` | [AdminPasswordSourceConfiguration](shapes-1.md#adminpasswordsourceconfiguration) | no |  | The configuration of the admin password source for the Autonomous Database. |

### AutonomousDatabaseApex

- Kind: structure
- The Oracle Application Express (APEX) details for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apexVersion` | string | no |  | The Oracle Application Express (APEX) version of the Autonomous Database. |
| `ordsVersion` | string | no |  | The Oracle REST Data Services (ORDS) version of the Autonomous Database. |

### AutonomousDatabaseBackup

- Kind: structure
- Information about an Autonomous Database backup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseBackupId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Autonomous Database backup. |
| `autonomousDatabaseBackupArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Autonomous Database backup. |
| `autonomousDatabaseId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Autonomous Database that the backup was created from. |
| `ocid` | string | no |  | The Oracle Cloud Identifier (OCID) of the Autonomous Database backup. |
| `displayName` | string | no |  | The user-friendly name of the Autonomous Database backup. |
| `dbVersion` | string | no |  | The Oracle Database software version of the Autonomous Database backup. |
| `status` | [AutonomousDatabaseBackupStatus](shapes-1.md#autonomousdatabasebackupstatus) | no |  | The current status of the Autonomous Database backup. |
| `statusReason` | string | no |  | Additional information about the current status of the Autonomous Database backup, if applicable. |
| `isAutomatic` | boolean | no |  | Indicates whether the backup was created automatically. |
| `retentionPeriodInDays` | integer | no |  | The retention period, in days, for the Autonomous Database backup. |
| `sizeInTBs` | double | no |  | The size of the Autonomous Database backup, in terabytes (TB). |
| `timeAvailableTill` | timestamp | no |  | The date and time until which the Autonomous Database backup is available for restore. |
| `timeStarted` | timestamp | no |  | The date and time when the Autonomous Database backup started. |
| `timeEnded` | timestamp | no |  | The date and time when the Autonomous Database backup ended. |
| `type` | [AutonomousDatabaseBackupType](shapes-1.md#autonomousdatabasebackuptype) | no |  | The type of the Autonomous Database backup. |

### AutonomousDatabaseBackupStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `FAILED` |  |

### AutonomousDatabaseBackupSummary

- Kind: structure
- A summary of an Autonomous Database backup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseBackupId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Autonomous Database backup. |
| `autonomousDatabaseBackupArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Autonomous Database backup. |
| `autonomousDatabaseId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Autonomous Database that the backup was created from. |
| `ocid` | string | no |  | The Oracle Cloud Identifier (OCID) of the Autonomous Database backup. |
| `displayName` | string | no |  | The user-friendly name of the Autonomous Database backup. |
| `dbVersion` | string | no |  | The Oracle Database software version of the Autonomous Database backup. |
| `status` | [AutonomousDatabaseBackupStatus](shapes-1.md#autonomousdatabasebackupstatus) | no |  | The current status of the Autonomous Database backup. |
| `statusReason` | string | no |  | Additional information about the current status of the Autonomous Database backup, if applicable. |
| `isAutomatic` | boolean | no |  | Indicates whether the backup was created automatically. |
| `retentionPeriodInDays` | integer | no |  | The retention period, in days, for the Autonomous Database backup. |
| `sizeInTBs` | double | no |  | The size of the Autonomous Database backup, in terabytes (TB). |
| `timeAvailableTill` | timestamp | no |  | The date and time until which the Autonomous Database backup is available for restore. |
| `timeStarted` | timestamp | no |  | The date and time when the Autonomous Database backup started. |
| `timeEnded` | timestamp | no |  | The date and time when the Autonomous Database backup ended. |
| `type` | [AutonomousDatabaseBackupType](shapes-1.md#autonomousdatabasebackuptype) | no |  | The type of the Autonomous Database backup. |

### AutonomousDatabaseBackupType

- Kind: enum

| Value | Description |
|---|---|
| `INCREMENTAL` |  |
| `FULL` |  |
| `LONGTERM` |  |
| `VIRTUAL_FULL` |  |
| `CUMULATIVE_INCREMENTAL` |  |
| `ROLL_FORWARD_IMAGE_COPY` |  |

### AutonomousDatabaseCharacterSetSummary

- Kind: structure
- A summary of an available character set for Autonomous Databases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `characterSet` | string | no |  | The name of the character set. |

### AutonomousDatabaseConnectionStrings

- Kind: structure
- The connection strings used to connect to an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allConnectionStrings` | map<string, string> | no |  | The list of all connection strings that you can use to connect to the Autonomous Database. |
| `dedicated` | string | no |  | The connection string for connecting to the Autonomous Database with a dedicated service. |
| `high` | string | no |  | The connection string for the high-priority database service. |
| `medium` | string | no |  | The connection string for the medium-priority database service. |
| `low` | string | no |  | The connection string for the low-priority database service. |
| `profiles` | list<[DatabaseConnectionStringProfile](shapes-1.md#databaseconnectionstringprofile)> | no |  | The list of connection string profiles for the Autonomous Database. |

### AutonomousDatabaseConnectionUrls

- Kind: structure
- The connection URLs for accessing tools and services for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apexUrl` | string | no |  | The URL for accessing Oracle Application Express (APEX) for the Autonomous Database. |
| `databaseTransformsUrl` | string | no |  | The URL for accessing Oracle Database Transforms for the Autonomous Database. |
| `graphStudioUrl` | string | no |  | The URL for accessing Oracle Graph Studio for the Autonomous Database. |
| `machineLearningNotebookUrl` | string | no |  | The URL for accessing the Oracle Machine Learning notebook for the Autonomous Database. |
| `machineLearningUserManagementUrl` | string | no |  | The URL for accessing Oracle Machine Learning user management for the Autonomous Database. |
| `mongoDbUrl` | string | no |  | The URL for accessing the MongoDB API for the Autonomous Database. |
| `ordsUrl` | string | no |  | The URL for accessing Oracle REST Data Services (ORDS) for the Autonomous Database. |
| `spatialStudioUrl` | string | no |  | The URL for accessing Oracle Spatial Studio for the Autonomous Database. |
| `sqlDevWebUrl` | string | no |  | The URL for accessing Oracle SQL Developer Web for the Autonomous Database. |

### AutonomousDatabasePeerSummary

- Kind: structure
- A summary of a peer database of an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the peer Autonomous Database. |
| `autonomousDatabaseArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the peer Autonomous Database. |
| `ocid` | string | no |  | The Oracle Cloud Identifier (OCID) of the peer Autonomous Database. |
| `region` | string | no |  | The Amazon Web Services Region where the peer Autonomous Database is located. |

### AutonomousDatabaseRefreshableCloneSummary

- Kind: structure
- A summary of a refreshable clone of an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the refreshable clone Autonomous Database. |
| `autonomousDatabaseArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the refreshable clone Autonomous Database. |
| `ocid` | string | no |  | The Oracle Cloud Identifier (OCID) of the refreshable clone Autonomous Database. |
| `region` | string | no |  | The Amazon Web Services Region where the refreshable clone Autonomous Database is located. |

### AutonomousDatabaseResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `FAILED` |  |
| `PROVISIONING` |  |
| `TERMINATED` |  |
| `TERMINATING` |  |
| `UPDATING` |  |
| `MAINTENANCE_IN_PROGRESS` |  |
| `STOPPING` |  |
| `STOPPED` |  |
| `STARTING` |  |
| `UNAVAILABLE` |  |
| `RESTORE_IN_PROGRESS` |  |
| `RESTORE_FAILED` |  |
| `BACKUP_IN_PROGRESS` |  |
| `SCALE_IN_PROGRESS` |  |
| `AVAILABLE_NEEDS_ATTENTION` |  |
| `RESTARTING` |  |
| `RECREATING` |  |
| `ROLE_CHANGE_IN_PROGRESS` |  |
| `UPGRADING` |  |
| `INACCESSIBLE` |  |
| `STANDBY` |  |

### AutonomousDatabaseVersionSummary

- Kind: structure
- A summary of an available Oracle Database software version for Autonomous Databases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbWorkload` | [DbWorkload](shapes-1.md#dbworkload) | no |  | The intended use of the Autonomous Database that the version supports, such as transaction processing, data warehouse, JSON database, or APEX. |
| `details` | string | no |  | Additional details about the Autonomous Database software version. |
| `version` | string | no |  | The Oracle Database software version. |

### AutonomousDatabaseWalletStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `UPDATING` |  |

### AutonomousMaintenanceScheduleType

- Kind: enum

| Value | Description |
|---|---|
| `EARLY` |  |
| `REGULAR` |  |

### AutonomousVirtualMachineSummary

- Kind: structure
- A summary of an Autonomous Virtual Machine (VM) within an Autonomous VM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousVirtualMachineId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Autonomous VM. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the Autonomous VM. |
| `statusReason` | string | no |  | Additional information about the current status of the Autonomous VM, if applicable. |
| `vmName` | string | no |  | The name of the Autonomous VM. |
| `dbServerId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the database server hosting this Autonomous VM. |
| `dbServerDisplayName` | string | no |  | The display name of the database server hosting this Autonomous VM. |
| `cpuCoreCount` | integer | no |  | The number of CPU cores allocated to this Autonomous VM. |
| `memorySizeInGBs` | integer | no |  | The amount of memory allocated to this Autonomous VM, in gigabytes (GB). |
| `dbNodeStorageSizeInGBs` | integer | no |  | The amount of storage allocated to this Autonomous Virtual Machine, in gigabytes (GB). |
| `clientIpAddress` | string | no |  | The IP address used by clients to connect to this Autonomous VM. |
| `cloudAutonomousVmClusterId` | string | no |  | The unique identifier of the Autonomous VM cluster containing this Autonomous VM. |
| `ocid` | string | no |  | The Oracle Cloud Identifier (OCID) of the Autonomous VM. |
| `ociResourceAnchorName` | string | no |  | The name of the Oracle Cloud Infrastructure (OCI) resource anchor associated with this Autonomous VM. |

### AwsEncryptionKeyConfiguration

- Kind: structure
- The configuration of the Amazon Web Services Key Management Service (KMS) encryption key used for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iamRoleArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) role that grants access to the KMS key. |
| `externalIdType` | [ExternalIdType](shapes-1.md#externalidtype) | no |  | The type of external identifier associated with the encryption key. |
| `kmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9_:./-]+$` | The identifier or ARN of the Amazon Web Services KMS key used for encryption. |

### AwsEncryptionKeyConfigurationInput

- Kind: structure
- The configuration of the Amazon Web Services Key Management Service (KMS) encryption key to use for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iamRoleArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) role that grants access to the KMS key. |
| `externalIdType` | [ExternalIdType](shapes-1.md#externalidtype) | no |  | The type of external identifier associated with the encryption key. |
| `kmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9_:./-]+$` | The identifier or ARN of the Amazon Web Services KMS key to use for encryption. |

### CloneToRefreshableConfiguration

- Kind: structure
- The configuration for creating an Autonomous Database as a refreshable clone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceAutonomousDatabaseId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the source Autonomous Database to create the refreshable clone from. |
| `refreshableMode` | [RefreshableMode](shapes-1.md#refreshablemode) | no |  | The refresh mode of the refreshable clone, either automatic or manual. |
| `autoRefreshFrequencyInSeconds` | integer | no | range 3600..604800 | The frequency, in seconds, at which the refreshable clone is automatically refreshed. |
| `autoRefreshPointLagInSeconds` | integer | no | range 0..604800 | The time lag, in seconds, between the refreshable clone and its source database. |
| `timeOfAutoRefreshStart` | timestamp | no |  | The date and time at which the automatic refresh of the refreshable clone starts. |
| `openMode` | [OpenMode](shapes-1.md#openmode) | no |  | The mode in which to open the refreshable clone, either read-only or read/write. |
| `cloneType` | [CloneType](shapes-1.md#clonetype) | no |  | The type of clone to create. |

### CloneType

- Kind: enum

| Value | Description |
|---|---|
| `FULL` |  |
| `METADATA` |  |
| `PARTIAL` |  |

### CloudAutonomousVmClusterResourceDetails

- Kind: structure
- Resource details of an Autonomous VM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudAutonomousVmClusterId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Autonomous VM cluster. |
| `unallocatedAdbStorageInTBs` | double | no |  | The amount of unallocated Autonomous Database storage in the Autonomous VM cluster, in terabytes. |

### CloudExadataInfrastructure

- Kind: structure
- Information about an Exadata infrastructure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudExadataInfrastructureId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier for the Exadata infrastructure. |
| `displayName` | string | no |  | The user-friendly name for the Exadata infrastructure. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the Exadata infrastructure. |
| `statusReason` | string | no |  | Additional information about the status of the Exadata infrastructure. |
| `cloudExadataInfrastructureArn` | string | no |  | The Amazon Resource Name (ARN) for the Exadata infrastructure. |
| `activatedStorageCount` | integer | no |  | The number of storage servers requested for the Exadata infrastructure. |
| `additionalStorageCount` | integer | no |  | The number of storage servers requested for the Exadata infrastructure. |
| `availableStorageSizeInGBs` | integer | no |  | The amount of available storage, in gigabytes (GB), for the Exadata infrastructure. |
| `availabilityZone` | string | no |  | The name of the Availability Zone (AZ) where the Exadata infrastructure is located. |
| `availabilityZoneId` | string | no |  | The AZ ID of the AZ where the Exadata infrastructure is located. |
| `computeCount` | integer | no |  | The number of database servers for the Exadata infrastructure. |
| `cpuCount` | integer | no |  | The total number of CPU cores that are allocated to the Exadata infrastructure. |
| `customerContactsToSendToOCI` | list<[CustomerContact](shapes-1.md#customercontact)> | no |  | The email addresses of contacts to receive notification from Oracle about maintenance updates for the Exadata infrastructure. |
| `dataStorageSizeInTBs` | double | no |  | The size of the Exadata infrastructure's data disk group, in terabytes (TB). |
| `dbNodeStorageSizeInGBs` | integer | no |  | The size of the Exadata infrastructure's local node storage, in gigabytes (GB). |
| `dbServerVersion` | string | no |  | The software version of the database servers (dom0) in the Exadata infrastructure. |
| `lastMaintenanceRunId` | string | no |  | The Oracle Cloud Identifier (OCID) of the last maintenance run for the Exadata infrastructure. |
| `maintenanceWindow` | [MaintenanceWindow](shapes-1.md#maintenancewindow) | no |  | The scheduling details for the maintenance window. Patching and system updates take place during the maintenance window. |
| `maxCpuCount` | integer | no |  | The total number of CPU cores available on the Exadata infrastructure. |
| `maxDataStorageInTBs` | double | no |  | The total amount of data disk group storage, in terabytes (TB), that's available on the Exadata infrastructure. |
| `maxDbNodeStorageSizeInGBs` | integer | no |  | The total amount of local node storage, in gigabytes (GB), that's available on the Exadata infrastructure. |
| `maxMemoryInGBs` | integer | no |  | The total amount of memory, in gigabytes (GB), that's available on the Exadata infrastructure. |
| `memorySizeInGBs` | integer | no |  | The amount of memory, in gigabytes (GB), that's allocated on the Exadata infrastructure. |
| `monthlyDbServerVersion` | string | no |  | The monthly software version of the database servers installed on the Exadata infrastructure. |
| `monthlyStorageServerVersion` | string | no |  | The monthly software version of the storage servers installed on the Exadata infrastructure. |
| `nextMaintenanceRunId` | string | no |  | The OCID of the next maintenance run for the Exadata infrastructure. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor for the Exadata infrastructure. |
| `ociUrl` | string | no |  | The HTTPS link to the Exadata infrastructure in OCI. |
| `ocid` | string | no |  | The OCID of the Exadata infrastructure. |
| `shape` | string | no |  | The model name of the Exadata infrastructure. |
| `storageCount` | integer | no |  | The number of storage servers that are activated for the Exadata infrastructure. |
| `storageServerVersion` | string | no |  | The software version of the storage servers on the Exadata infrastructure. |
| `createdAt` | timestamp | no |  | The date and time when the Exadata infrastructure was created. |
| `totalStorageSizeInGBs` | integer | no |  | The total amount of storage, in gigabytes (GB), on the Exadata infrastructure. |
| `percentProgress` | float | no |  | The amount of progress made on the current operation on the Exadata infrastructure, expressed as a percentage. |
| `databaseServerType` | string | no |  | The database server model type of the Exadata infrastructure. For the list of valid model names, use the `ListDbSystemShapes` operation. |
| `storageServerType` | string | no |  | The storage server model type of the Exadata infrastructure. For the list of valid model names, use the `ListDbSystemShapes` operation. |
| `computeModel` | [ComputeModel](shapes-1.md#computemodel) | no |  | The OCI model compute model used when you create or clone an instance: ECPU or OCPU. An ECPU is an abstracted measure of compute resources. ECPUs are based on the number of cores elastically allocated from a pool of compute and storage servers. An OCPU is a legacy physical measure of compute resources. OCPUs are based on the physical core of a processor with hyper-threading enabled. |
| `exascaleConfiguration` | [ExascaleConfiguration](shapes-1.md#exascaleconfiguration) | no |  | The Exascale storage configuration of the Exadata infrastructure. This value is present only when Exascale storage is configured on the infrastructure. |

### CloudExadataInfrastructureSummary

- Kind: structure
- Information about an Exadata infrastructure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudExadataInfrastructureId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier for the Exadata infrastructure. |
| `displayName` | string | no |  | The user-friendly name for the Exadata infrastructure. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the Exadata infrastructure. |
| `statusReason` | string | no |  | Additional information about the status of the Exadata infrastructure. |
| `cloudExadataInfrastructureArn` | string | no |  | The Amazon Resource Name (ARN) for the Exadata infrastructure. |
| `activatedStorageCount` | integer | no |  | The number of storage servers requested for the Exadata infrastructure. |
| `additionalStorageCount` | integer | no |  | The number of storage servers requested for the Exadata infrastructure. |
| `availableStorageSizeInGBs` | integer | no |  | The amount of available storage, in gigabytes (GB), for the Exadata infrastructure. |
| `availabilityZone` | string | no |  | The name of the Availability Zone (AZ) where the Exadata infrastructure is located. |
| `availabilityZoneId` | string | no |  | The AZ ID of the AZ where the Exadata infrastructure is located. |
| `computeCount` | integer | no |  | The number of database servers for the Exadata infrastructure. |
| `cpuCount` | integer | no |  | The total number of CPU cores that are allocated to the Exadata infrastructure. |
| `customerContactsToSendToOCI` | list<[CustomerContact](shapes-1.md#customercontact)> | no |  | The email addresses of contacts to receive notification from Oracle about maintenance updates for the Exadata infrastructure. |
| `dataStorageSizeInTBs` | double | no |  | The size of the Exadata infrastructure's data disk group, in terabytes (TB). |
| `dbNodeStorageSizeInGBs` | integer | no |  | The size of the Exadata infrastructure's local node storage, in gigabytes (GB). |
| `dbServerVersion` | string | no |  | The software version of the database servers on the Exadata infrastructure. |
| `lastMaintenanceRunId` | string | no |  | The Oracle Cloud Identifier (OCID) of the last maintenance run for the Exadata infrastructure. |
| `maintenanceWindow` | [MaintenanceWindow](shapes-1.md#maintenancewindow) | no |  | The scheduling details for the maintenance window. Patching and system updates take place during the maintenance window. |
| `maxCpuCount` | integer | no |  | The total number of CPU cores available on the Exadata infrastructure. |
| `maxDataStorageInTBs` | double | no |  | The total amount of data disk group storage, in terabytes (TB), that's available on the Exadata infrastructure. |
| `maxDbNodeStorageSizeInGBs` | integer | no |  | The total amount of local node storage, in gigabytes (GB), that's available on the Exadata infrastructure. |
| `maxMemoryInGBs` | integer | no |  | The total amount of memory, in gigabytes (GB), that's available on the Exadata infrastructure. |
| `memorySizeInGBs` | integer | no |  | The amount of memory, in gigabytes (GB), that's allocated on the Exadata infrastructure. |
| `monthlyDbServerVersion` | string | no |  | The monthly software version of the database servers (dom0) installed on the Exadata infrastructure. |
| `monthlyStorageServerVersion` | string | no |  | The monthly software version of the storage servers installed on the Exadata infrastructure. |
| `nextMaintenanceRunId` | string | no |  | The OCID of the next maintenance run for the Exadata infrastructure. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor for the Exadata infrastructure. |
| `ociUrl` | string | no |  | The HTTPS link to the Exadata infrastructure in OCI. |
| `ocid` | string | no |  | The OCID of the Exadata infrastructure. |
| `shape` | string | no |  | The model name of the Exadata infrastructure. |
| `storageCount` | integer | no |  | The number of storage servers that are activated for the Exadata infrastructure. |
| `storageServerVersion` | string | no |  | The software version of the storage servers on the Exadata infrastructure. |
| `createdAt` | timestamp | no |  | The date and time when the Exadata infrastructure was created. |
| `totalStorageSizeInGBs` | integer | no |  | The total amount of storage, in gigabytes (GB), on the Exadata infrastructure. |
| `percentProgress` | float | no |  | The amount of progress made on the current operation on the Exadata infrastructure, expressed as a percentage. |
| `databaseServerType` | string | no |  | The database server model type of the Exadata infrastructure. For the list of valid model names, use the `ListDbSystemShapes` operation. |
| `storageServerType` | string | no |  | The storage server model type of the Exadata infrastructure. For the list of valid model names, use the `ListDbSystemShapes` operation. |
| `computeModel` | [ComputeModel](shapes-1.md#computemodel) | no |  | The OCI model compute model used when you create or clone an instance: ECPU or OCPU. An ECPU is an abstracted measure of compute resources. ECPUs are based on the number of cores elastically allocated from a pool of compute and storage servers. An OCPU is a legacy physical measure of compute resources. OCPUs are based on the physical core of a processor with hyper-threading enabled. |
| `exascaleConfiguration` | [ExascaleConfiguration](shapes-1.md#exascaleconfiguration) | no |  | The Exascale storage configuration of the Exadata infrastructure. This value is present only when Exascale storage is configured on the infrastructure. |

### CloudExadataInfrastructureUnallocatedResources

- Kind: structure
- Information about unallocated resources in the Cloud Exadata infrastructure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudAutonomousVmClusters` | list<[CloudAutonomousVmClusterResourceDetails](shapes-1.md#cloudautonomousvmclusterresourcedetails)> | no |  | A list of Autonomous VM clusters associated with this Cloud Exadata Infrastructure. |
| `cloudExadataInfrastructureDisplayName` | string | no |  | The display name of the Cloud Exadata infrastructure. |
| `exadataStorageInTBs` | double | no |  | The amount of unallocated Exadata storage available, in terabytes (TB). |
| `cloudExadataInfrastructureId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Cloud Exadata infrastructure. |
| `localStorageInGBs` | integer | no |  | The amount of unallocated local storage available, in gigabytes (GB). |
| `memoryInGBs` | integer | no |  | The amount of unallocated memory available, in gigabytes (GB). |
| `ocpus` | integer | no |  | The number of unallocated Oracle CPU Units (OCPUs) available. |

### ComputeModel

- Kind: enum

| Value | Description |
|---|---|
| `ECPU` |  |
| `OCPU` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Occurs when a conflict with the current status of your resource. Fix any inconsistencies with your resource and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier of the resource that caused the conflict. |
| `resourceType` | string | yes |  | The type of resource that caused the conflict. |

### CrossRegionDataGuardConfiguration

- Kind: structure
- The configuration for creating an Autonomous Database as a cross-Region Oracle Data Guard peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceAutonomousDatabaseArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the source Autonomous Database for the cross-Region Oracle Data Guard configuration. |

### CrossRegionDisasterRecoveryConfiguration

- Kind: structure
- The configuration for creating an Autonomous Database as a cross-Region disaster recovery peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceAutonomousDatabaseArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the source Autonomous Database for the cross-Region disaster recovery configuration. |
| `remoteDisasterRecoveryType` | [DisasterRecoveryType](shapes-1.md#disasterrecoverytype) | yes |  | The type of remote disaster recovery to configure, either Autonomous Data Guard or backup-based. |
| `isReplicateAutomaticBackups` | boolean | no |  | Indicates whether automatic backups are replicated to the disaster recovery database. |

### CrossRegionS3RestoreSourcesAccess

- Kind: structure
- The configuration access for the cross-Region Amazon S3 database restore source for the ODB network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | no |  | The Amazon Web Services Region for cross-Region Amazon S3 restore access. |
| `ipv4Addresses` | list<string> | no | length 1..1024 | The IPv4 addresses allowed for cross-Region Amazon S3 restore access. |
| `status` | [ManagedResourceStatus](shapes-1.md#managedresourcestatus) | no |  | The current status of the cross-Region Amazon S3 restore access configuration. |

### CustomerContact

- Kind: structure
- A contact to receive notification from Oracle about maintenance updates for a specific Exadata infrastructure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `email` | string | no | length 1..320; sensitive | The email address of the contact. |

### CustomerManagedAwsSecretConfiguration

- Kind: structure
- The configuration of a customer-managed Amazon Web Services Secrets Manager secret used to supply a password.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iamRoleArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) role that OCI assumes to retrieve the secret value. |
| `secretId` | string | no | length 1..2048 | The identifier or ARN of the Amazon Web Services Secrets Manager secret that contains the password. |
| `externalIdType` | [ExternalIdType](shapes-1.md#externalidtype) | no |  | The type of Oracle Cloud Identifier (OCID) used as the external ID when assuming the IAM role. |

### CustomerManagedAwsSecretConfigurationInput

- Kind: structure
- The input configuration for a customer-managed Amazon Web Services Secrets Manager secret used to supply a password.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretId` | string | no | length 1..2048 | The identifier or ARN of the Amazon Web Services Secrets Manager secret that contains the password. |
| `iamRoleArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) role that OCI assumes to retrieve the secret value. |
| `externalIdType` | [ExternalIdType](shapes-1.md#externalidtype) | no |  | The type of Oracle Cloud Identifier (OCID) used as the external ID when assuming the IAM role.<br>The valid values depend on the operation. For the `CreateAutonomousDatabase` operation, only `compartment_ocid` and `tenant_ocid` are allowed. For the `UpdateAutonomousDatabase` and `CreateAutonomousDatabaseWallet` operations, `database_ocid`, `compartment_ocid`, and `tenant_ocid` are all allowed. |

### DataCollectionOptions

- Kind: structure
- Information about the data collection options enabled for a VM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isDiagnosticsEventsEnabled` | boolean | no |  | Indicates whether diagnostic collection is enabled for the VM cluster. |
| `isHealthMonitoringEnabled` | boolean | no |  | Indicates whether health monitoring is enabled for the VM cluster. |
| `isIncidentLogsEnabled` | boolean | no |  | Indicates whether incident logs are enabled for the cloud VM cluster. |

### DataGuardRole

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `STANDBY` |  |
| `DISABLED_STANDBY` |  |
| `BACKUP_COPY` |  |
| `SNAPSHOT_STANDBY` |  |

### DataSafeStatus

- Kind: enum

| Value | Description |
|---|---|
| `REGISTERING` |  |
| `REGISTERED` |  |
| `DEREGISTERING` |  |
| `NOT_REGISTERED` |  |
| `FAILED` |  |

### DatabaseCloneConfiguration

- Kind: structure
- The configuration for creating an Autonomous Database as a clone of an existing database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceAutonomousDatabaseId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the source Autonomous Database to clone. |
| `cloneType` | [CloneType](shapes-1.md#clonetype) | yes |  | The type of clone to create, either a full clone, a metadata clone, or a partial clone. |

### DatabaseConnectionStringProfile

- Kind: structure
- A connection string profile for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `consumerGroup` | string | no |  | The consumer group associated with the connection string profile. |
| `displayName` | string | no |  | The user-friendly name of the connection string profile. |
| `hostFormat` | string | no |  | The host name format used in the connection string. |
| `isRegional` | boolean | no |  | Indicates whether the connection string profile is regional. |
| `protocol` | string | no |  | The protocol used by the connection string profile. |
| `sessionMode` | string | no |  | The session mode of the connection string profile. |
| `syntaxFormat` | string | no |  | The syntax format of the connection string profile. |
| `tlsAuthentication` | string | no |  | The TLS authentication method used by the connection string profile. |
| `value` | string | no |  | The connection string value of the profile. |

### DatabaseEdition

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD_EDITION` |  |
| `ENTERPRISE_EDITION` |  |

### DatabaseManagementStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ENABLED` |  |
| `DISABLING` |  |
| `NOT_ENABLED` |  |
| `FAILED_ENABLING` |  |
| `FAILED_DISABLING` |  |

### DatabaseStandbySummary

- Kind: structure
- A summary of a standby Autonomous Database in an Oracle Data Guard configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `availabilityDomain` | string | no |  | The availability domain of the standby Autonomous Database. |
| `lagTimeInSeconds` | integer | no |  | The time lag, in seconds, between the standby database and the primary database. |
| `status` | [AutonomousDatabaseResourceStatus](shapes-1.md#autonomousdatabaseresourcestatus) | no |  | The current status of the standby Autonomous Database. |
| `statusReason` | string | no |  | Additional information about the current status of the standby Autonomous Database, if applicable. |
| `maintenanceTargetComponent` | string | no |  | The component on the standby Autonomous Database that the current maintenance is being applied to. |
| `timeDataGuardRoleChanged` | timestamp | no |  | The date and time when the Oracle Data Guard role of the standby database last changed. |
| `timeDisasterRecoveryRoleChanged` | timestamp | no |  | The date and time when the disaster recovery role of the standby database last changed. |
| `timeMaintenanceBegin` | timestamp | no |  | The date and time when the next maintenance of the standby database begins. |
| `timeMaintenanceEnd` | timestamp | no |  | The date and time when the next maintenance of the standby database ends. |

### DatabaseTool

- Kind: structure
- Information about a database management tool for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isEnabled` | boolean | no |  | Indicates whether the database management tool is enabled. |
| `name` | string | no |  | The name of the database management tool. |
| `computeCount` | double | no |  | The compute capacity allocated to the database management tool. |
| `maxIdleTimeInMinutes` | integer | no |  | The maximum amount of time, in minutes, that the database management tool can be idle before it is shut down. |

### DatabaseType

- Kind: enum

| Value | Description |
|---|---|
| `REGULAR` |  |
| `CLONE` |  |

### DayOfWeek

- Kind: structure
- An enumeration of days of the week used for scheduling maintenance windows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [DayOfWeekName](shapes-1.md#dayofweekname) | no |  | The name of the day of the week. |

### DayOfWeekName

- Kind: enum

| Value | Description |
|---|---|
| `MONDAY` |  |
| `TUESDAY` |  |
| `WEDNESDAY` |  |
| `THURSDAY` |  |
| `FRIDAY` |  |
| `SATURDAY` |  |
| `SUNDAY` |  |

### DbIormConfig

- Kind: structure
- The IORM configuration settings for the database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbName` | string | no |  | The database name. For the default DbPlan, the dbName is `default`. |
| `flashCacheLimit` | string | no |  | The flash cache limit for this database. This value is internally configured based on the share value assigned to the database. |
| `share` | integer | no |  | The relative priority of this database. |

### DbNode

- Kind: structure
- Information about a DB node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbNodeId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the DB node. |
| `dbNodeArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the DB node. |
| `status` | [DbNodeResourceStatus](shapes-1.md#dbnoderesourcestatus) | no |  | The current status of the DB node. |
| `statusReason` | string | no |  | Additional information about the status of the DB node. |
| `additionalDetails` | string | no |  | Additional information about the planned maintenance. |
| `backupIpId` | string | no |  | The Oracle Cloud ID (OCID) of the backup IP address that's associated with the DB node. |
| `backupVnic2Id` | string | no |  | The OCID of the second backup VNIC. |
| `backupVnicId` | string | no |  | The OCID of the backup VNIC. |
| `cpuCoreCount` | integer | no |  | Number of CPU cores enabled on the DB node. |
| `dbNodeStorageSizeInGBs` | integer | no |  | The amount of local node storage, in gigabytes (GB), that's allocated on the DB node. |
| `dbServerId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Db server that is associated with the DB node. |
| `dbSystemId` | string | no |  | The OCID of the DB system. |
| `faultDomain` | string | no |  | The name of the fault domain the instance is contained in. |
| `hostIpId` | string | no |  | The OCID of the host IP address that's associated with the DB node. |
| `hostname` | string | no |  | The host name for the DB node. |
| `ocid` | string | no |  | The OCID of the DB node. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor for the DB node. |
| `maintenanceType` | [DbNodeMaintenanceType](shapes-1.md#dbnodemaintenancetype) | no |  | The type of database node maintenance. Either `VMDB_REBOOT_MIGRATION` or `EXADBXS_REBOOT_MIGRATION`. |
| `memorySizeInGBs` | integer | no |  | The allocated memory in GBs on the DB node. |
| `softwareStorageSizeInGB` | integer | no |  | The size (in GB) of the block storage volume allocation for the DB system. |
| `createdAt` | timestamp | no |  | The date and time when the DB node was created. |
| `timeMaintenanceWindowEnd` | string | no |  | End date and time of maintenance window. |
| `timeMaintenanceWindowStart` | string | no |  | Start date and time of maintenance window. |
| `totalCpuCoreCount` | integer | no |  | The total number of CPU cores reserved on the DB node. |
| `vnic2Id` | string | no |  | The OCID of the second VNIC. |
| `vnicId` | string | no |  | The OCID of the VNIC. |
| `privateIpAddress` | string | no |  | The private IP address assigned to the DB node. |
| `floatingIpAddress` | string | no |  | The floating IP address assigned to the DB node. |

### DbNodeMaintenanceType

- Kind: enum

| Value | Description |
|---|---|
| `VMDB_REBOOT_MIGRATION` |  |

### DbNodeResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `FAILED` |  |
| `PROVISIONING` |  |
| `TERMINATED` |  |
| `TERMINATING` |  |
| `UPDATING` |  |
| `STOPPING` |  |
| `STOPPED` |  |
| `STARTING` |  |

### DbNodeSummary

- Kind: structure
- Information about a DB node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbNodeId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the DB node. |
| `dbNodeArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the DB node. |
| `status` | [DbNodeResourceStatus](shapes-1.md#dbnoderesourcestatus) | no |  | The current status of the DB node. |
| `statusReason` | string | no |  | Additional information about the status of the DB node. |
| `additionalDetails` | string | no |  | Additional information about the planned maintenance. |
| `backupIpId` | string | no |  | The Oracle Cloud ID (OCID) of the backup IP address that's associated with the DB node. |
| `backupVnic2Id` | string | no |  | The OCID of the second backup virtual network interface card (VNIC) for the DB node. |
| `backupVnicId` | string | no |  | The OCID of the backup VNIC for the DB node. |
| `cpuCoreCount` | integer | no |  | The number of CPU cores enabled on the DB node. |
| `dbNodeStorageSizeInGBs` | integer | no |  | The amount of local node storage, in gigabytes (GB), that's allocated on the DB node. |
| `dbServerId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the database server that's associated with the DB node. |
| `dbSystemId` | string | no |  | The OCID of the DB system. |
| `faultDomain` | string | no |  | The name of the fault domain where the DB node is located. |
| `hostIpId` | string | no |  | The OCID of the host IP address that's associated with the DB node. |
| `hostname` | string | no |  | The host name for the DB node. |
| `ocid` | string | no |  | The OCID of the DB node. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor for the DB node. |
| `maintenanceType` | [DbNodeMaintenanceType](shapes-1.md#dbnodemaintenancetype) | no |  | The type of maintenance the DB node. |
| `memorySizeInGBs` | integer | no |  | The amount of memory, in gigabytes (GB), that allocated on the DB node. |
| `softwareStorageSizeInGB` | integer | no |  | The size of the block storage volume, in gigabytes (GB), that's allocated for the DB system. This attribute applies only for virtual machine DB systems. |
| `createdAt` | timestamp | no |  | The date and time when the DB node was created. |
| `timeMaintenanceWindowEnd` | string | no |  | The end date and time of the maintenance window. |
| `timeMaintenanceWindowStart` | string | no |  | The start date and time of the maintenance window. |
| `totalCpuCoreCount` | integer | no |  | The total number of CPU cores reserved on the DB node. |
| `vnic2Id` | string | no |  | The OCID of the second VNIC. |
| `vnicId` | string | no |  | The OCID of the VNIC. |

### DbServer

- Kind: structure
- Information about a database server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbServerId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier for the database server. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the database server. |
| `statusReason` | string | no |  | Additional information about the current status of the database server. |
| `cpuCoreCount` | integer | no |  | The number of CPU cores enabled on the database server. |
| `dbNodeStorageSizeInGBs` | integer | no |  | The allocated local node storage in GBs on the database server. |
| `dbServerPatchingDetails` | [DbServerPatchingDetails](shapes-1.md#dbserverpatchingdetails) | no |  | The scheduling details for the quarterly maintenance window. Patching and system updates take place during the maintenance window. |
| `displayName` | string | no |  | The user-friendly name of the database server. |
| `exadataInfrastructureId` | string | no |  | The ID of the Exadata infrastructure the database server belongs to. |
| `ocid` | string | no |  | The OCID of the database server. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor for the database server. |
| `maxCpuCount` | integer | no |  | The total number of CPU cores available. |
| `maxDbNodeStorageInGBs` | integer | no |  | The total local node storage available in GBs. |
| `maxMemoryInGBs` | integer | no |  | The total memory available in GBs. |
| `memorySizeInGBs` | integer | no |  | The allocated memory in GBs on the database server. |
| `shape` | string | no |  | The shape of the database server. The shape determines the amount of CPU, storage, and memory resources available. |
| `createdAt` | timestamp | no |  | The date and time when the database server was created. |
| `vmClusterIds` | list<string> | no | length 1..1024 | The OCID of the VM clusters that are associated with the database server. |
| `computeModel` | [ComputeModel](shapes-1.md#computemodel) | no |  | The compute model of the database server (ECPU or OCPU). |
| `autonomousVmClusterIds` | list<string> | no | length 1..1024 | The list of identifiers for the Autonomous VM clusters associated with this database server. |
| `autonomousVirtualMachineIds` | list<string> | no | length 1..1024 | The list of unique identifiers for the Autonomous VMs associated with this database server. |

### DbServerPatchingDetails

- Kind: structure
- The scheduling details for the quarterly maintenance window. Patching and system updates take place during the maintenance window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `estimatedPatchDuration` | integer | no |  | Estimated time, in minutes, to patch one database server. |
| `patchingStatus` | [DbServerPatchingStatus](shapes-1.md#dbserverpatchingstatus) | no |  | The status of the patching operation. Possible values are `SCHEDULED`, `MAINTENANCE_IN_PROGRESS`, `FAILED`, and `COMPLETE`. |
| `timePatchingEnded` | string | no |  | The time when the patching operation ended. |
| `timePatchingStarted` | string | no |  | The time when the patching operation started. |

### DbServerPatchingStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `FAILED` |  |
| `MAINTENANCE_IN_PROGRESS` |  |
| `SCHEDULED` |  |

### DbWorkload

- Kind: enum

| Value | Description |
|---|---|
| `OLTP` |  |
| `AJD` |  |
| `APEX` |  |
| `LH` |  |

### DisasterRecoveryConfiguration

- Kind: structure
- The disaster recovery configuration for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `disasterRecoveryType` | [DisasterRecoveryType](shapes-1.md#disasterrecoverytype) | no |  | The type of disaster recovery configured for the Autonomous Database. |
| `isReplicateAutomaticBackups` | boolean | no |  | Indicates whether automatic backups are replicated to the disaster recovery database. |
| `isSnapshotStandby` | boolean | no |  | Indicates whether the standby database is a snapshot standby. |
| `timeSnapshotStandbyEnabledTill` | timestamp | no |  | The date and time until which the snapshot standby database remains enabled. |

### DisasterRecoveryType

- Kind: enum

| Value | Description |
|---|---|
| `ADG` |  |
| `BACKUP_BASED` |  |

### DiskRedundancy

- Kind: enum

| Value | Description |
|---|---|
| `HIGH` |  |
| `NORMAL` |  |

### EncryptionKeyConfiguration

- Kind: union
- The configuration of the encryption key used for an Autonomous Database. This is a union, so only one of the following members can be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsEncryptionKey` | [AwsEncryptionKeyConfiguration](shapes-1.md#awsencryptionkeyconfiguration) | no |  | The configuration of the Amazon Web Services Key Management Service (KMS) encryption key. |
| `ociEncryptionKey` | [OciEncryptionKeyConfiguration](shapes-1.md#ociencryptionkeyconfiguration) | no |  | The configuration of the Oracle Cloud Infrastructure (OCI) Vault encryption key. |
| `okvEncryptionKey` | [OkvEncryptionKeyConfiguration](shapes-1.md#okvencryptionkeyconfiguration) | no |  | The configuration of the Oracle Key Vault (OKV) encryption key. |

### EncryptionKeyConfigurationInput

- Kind: union
- The configuration of the encryption key to use for an Autonomous Database. This is a union, so only one of the following members can be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsEncryptionKey` | [AwsEncryptionKeyConfigurationInput](shapes-1.md#awsencryptionkeyconfigurationinput) | no |  | The configuration of the Amazon Web Services Key Management Service (KMS) encryption key to use. |

### EncryptionKeyProvider

- Kind: enum

| Value | Description |
|---|---|
| `ORACLE_MANAGED` |  |
| `AWS_KMS` |  |
| `OKV` |  |
| `OCI` |  |

### EncryptionKeyProviderInput

- Kind: enum

| Value | Description |
|---|---|
| `ORACLE_MANAGED` |  |
| `AWS_KMS` |  |

### EncryptionSummary

- Kind: structure
- The encryption configuration for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encryptionKeyProvider` | [EncryptionKeyProvider](shapes-1.md#encryptionkeyprovider) | no |  | The provider of the encryption key used for the Autonomous Database. |
| `encryptionKeyConfiguration` | [EncryptionKeyConfiguration](shapes-1.md#encryptionkeyconfiguration) | no |  | The configuration of the encryption key used for the Autonomous Database. |

### ExadataIormConfig

- Kind: structure
- The IORM settings of the Exadata DB system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbPlans` | list<[DbIormConfig](shapes-1.md#dbiormconfig)> | no |  | An array of IORM settings for all the database in the Exadata DB system. |
| `lifecycleDetails` | string | no |  | Additional information about the current lifecycleState. |
| `lifecycleState` | [IormLifecycleState](shapes-1.md#iormlifecyclestate) | no |  | The current state of IORM configuration for the Exadata DB system. |
| `objective` | [Objective](shapes-1.md#objective) | no |  | The current value for the IORM objective. The default is AUTO. |

### ExadbVmClusterStorageDetails

- Kind: structure
- Storage details for an Exascale VM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalSizeInGBs` | integer | no |  | The total storage size, in gigabytes (GB). |

### ExascaleConfiguration

- Kind: structure
- The Exascale storage configuration of an Exadata infrastructure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalStorageSizeInGBs` | integer | no |  | The total amount of Exascale storage, in gigabytes (GB), configured on the Exadata infrastructure. |
| `availableStorageSizeInGBs` | integer | no |  | The amount of Exascale storage, in gigabytes (GB), that's available on the Exadata infrastructure. |
| `totalVmStorageSizeInGBs` | integer | no |  | The total amount of Exascale VM storage, in gigabytes (GB), on the Exadata infrastructure. VM clusters use Exascale VM storage for their VM file systems and VM backups. |
| `availableVmStorageSizeInGBs` | integer | no |  | The amount of Exascale VM storage, in gigabytes (GB), that's available on the Exadata infrastructure. |

### ExascaleDbStorageDetails

- Kind: structure
- The storage details for an Exascale storage vault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `availableSizeInGBs` | integer | no |  | The available storage size, in gigabytes (GB). |
| `totalSizeInGBs` | integer | no |  | The total storage size, in gigabytes (GB). |

### ExascaleDbStorageVaultType

- Kind: enum

| Value | Description |
|---|---|
| `EXASCALE_INFRASTRUCTURE` | An Exascale storage vault for Exascale VM clusters. |
| `DEDICATED_INFRASTRUCTURE` | An Exascale storage vault on dedicated Exadata infrastructure for VM clusters. |

### ExternalIdType

- Kind: enum

| Value | Description |
|---|---|
| `database_ocid` |  |
| `compartment_ocid` |  |
| `tenant_ocid` |  |

### FileSystemConfigurationDetails

- Kind: structure
- The configuration of a file system on a VM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mountPoint` | string | no |  | The mount point of the file system. |
| `fileSystemSizeInGBs` | integer | no |  | The size of the file system, in gigabytes (GB). |

### FlexComponentSummary

- Kind: structure
- Information about a flex component that's available for an Exadata infrastructure. A flex component defines the hardware resources, such as CPU cores, memory, and storage, that can be allocated to a shape.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `availableCoreCount` | integer | no |  | The maximum number of CPU cores that can be enabled for the flex component. |
| `availableDbStorageInGBs` | integer | no |  | The maximum amount of database storage, in gigabytes (GB), that can be enabled for the flex component. |
| `availableLocalStorageInGBs` | integer | no |  | The maximum amount of local storage, in gigabytes (GB), that can be enabled for the flex component. |
| `availableMemoryInGBs` | integer | no |  | The maximum amount of memory, in gigabytes (GB), that can be enabled for the flex component. |
| `computeModel` | [ComputeModel](shapes-1.md#computemodel) | no |  | The OCI model compute model used when you create or clone an instance: ECPU or OCPU. An ECPU is an abstracted measure of compute resources. ECPUs are based on the number of cores elastically allocated from a pool of compute and storage servers. An OCPU is a legacy physical measure of compute resources. OCPUs are based on the physical core of a processor with hyper-threading enabled. |
| `descriptionSummary` | string | no |  | A summary description of the flex component. |
| `hardwareType` | [HardwareType](shapes-1.md#hardwaretype) | no |  | The type of hardware for the flex component. Valid values are `COMPUTE` for compute servers and `CELL` for storage servers. |
| `minimumCoreCount` | integer | no |  | The minimum number of CPU cores that can be enabled for the flex component. |
| `name` | string | no |  | The name of the flex component. |
| `runtimeMinimumCoreCount` | integer | no |  | The runtime minimum number of CPU cores that can be enabled for the flex component. |
| `shape` | string | no |  | The shape that uses the flex component. |

### GiMinorVersionSummary

- Kind: structure
- Summary information about an Oracle Grid Infrastructure (GI) minor version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes |  | The GI minor version. |
| `gridImageId` | string | no |  | The Grid Infrastructure software image ID for this minor version. |

### GiVersionSummary

- Kind: structure
- Information about a specific version of Oracle Grid Infrastructure (GI) software that can be installed on a VM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | no |  | The GI software version. |

### GridImageType

- Kind: enum

| Value | Description |
|---|---|
| `RELEASE_UPDATE` | A release update grid image. |
| `CUSTOM_IMAGE` | A custom grid image. |

### HardwareType

- Kind: enum

| Value | Description |
|---|---|
| `COMPUTE` |  |
| `CELL` |  |

### IamRoleStatus

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATING` |  |
| `DISASSOCIATING` |  |
| `FAILED` |  |
| `CONNECTED` |  |
| `DISCONNECTED` |  |
| `PARTIALLY_CONNECTED` |  |
| `UNKNOWN` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Occurs when there is an internal failure in the Oracle Database@Amazon Web Services service. Wait and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request after an internal server error. |

### IormLifecycleState

- Kind: enum

| Value | Description |
|---|---|
| `BOOTSTRAPPING` |  |
| `DISABLED` |  |
| `ENABLED` |  |
| `FAILED` |  |
| `UPDATING` |  |

### KmsAccess

- Kind: structure
- Configuration for Amazon Web Services Key Management Service (KMS) access from the ODB network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ManagedResourceStatus](shapes-1.md#managedresourcestatus) | no |  | The current status of the Amazon Web Services Key Management Service (KMS) access configuration. |
| `ipv4Addresses` | list<string> | no | length 1..1024 | The IPv4 addresses allowed for Amazon Web Services Key Management Service (KMS) access. |
| `domainName` | string | no |  | The domain name for Amazon Web Services Key Management Service (KMS) access configuration. |
| `kmsPolicyDocument` | string | no |  | The Amazon Web Services Key Management Service (KMS) policy document that defines permissions for key usage. |

### LicenseModel

- Kind: enum

| Value | Description |
|---|---|
| `BRING_YOUR_OWN_LICENSE` |  |
| `LICENSE_INCLUDED` |  |

### LongTermBackupSchedule

- Kind: structure
- The long-term backup schedule for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isDisabled` | boolean | no |  | Indicates whether the long-term backup schedule is disabled. |
| `repeatCadence` | [RepeatCadence](shapes-1.md#repeatcadence) | no |  | The cadence at which long-term backups are taken. |
| `retentionPeriodInDays` | integer | no | range 90..3650 | The retention period, in days, for long-term backups. |
| `timeOfBackup` | timestamp | no |  | The date and time at which the long-term backup is taken. |

### MaintenanceWindow

- Kind: structure
- The scheduling details for the maintenance window. Patching and system updates take place during the maintenance window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customActionTimeoutInMins` | integer | no | range 15..120 | The custom action timeout in minutes for the maintenance window. |
| `daysOfWeek` | list<[DayOfWeek](shapes-1.md#dayofweek)> | no |  | The days of the week when maintenance can be performed. |
| `hoursOfDay` | list<integer> | no |  | The hours of the day when maintenance can be performed. |
| `isCustomActionTimeoutEnabled` | boolean | no |  | Indicates whether custom action timeout is enabled for the maintenance window. |
| `leadTimeInWeeks` | integer | no | range 1..4 | The lead time in weeks before the maintenance window. |
| `months` | list<[Month](shapes-1.md#month)> | no |  | The months when maintenance can be performed. |
| `patchingMode` | [PatchingModeType](shapes-1.md#patchingmodetype) | no |  | The patching mode for the maintenance window. |
| `preference` | [PreferenceType](shapes-1.md#preferencetype) | no |  | The preference for the maintenance window scheduling. |
| `skipRu` | boolean | no |  | Indicates whether to skip release updates during maintenance. |
| `weeksOfMonth` | list<integer> | no |  | The weeks of the month when maintenance can be performed. |

### ManagedResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `ENABLING` |  |
| `DISABLED` |  |
| `DISABLING` |  |

### ManagedS3BackupAccess

- Kind: structure
- The configuration for managed Amazon S3 backup access from the ODB network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ManagedResourceStatus](shapes-1.md#managedresourcestatus) | no |  | The status of the managed Amazon S3 backup access. |
| `ipv4Addresses` | list<string> | no | length 1..1024 | The IPv4 addresses for the managed Amazon S3 backup access. |

### Month

- Kind: structure
- An enumeration of months used for scheduling maintenance windows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [MonthName](shapes-1.md#monthname) | no |  | The name of the month. |

### MonthName

- Kind: enum

| Value | Description |
|---|---|
| `JANUARY` |  |
| `FEBRUARY` |  |
| `MARCH` |  |
| `APRIL` |  |
| `MAY` |  |
| `JUNE` |  |
| `JULY` |  |
| `AUGUST` |  |
| `SEPTEMBER` |  |
| `OCTOBER` |  |
| `NOVEMBER` |  |
| `DECEMBER` |  |

### NetServicesArchitecture

- Kind: enum

| Value | Description |
|---|---|
| `DEDICATED` |  |
| `SHARED` |  |

### Objective

- Kind: enum

| Value | Description |
|---|---|
| `AUTO` |  |
| `BALANCED` |  |
| `BASIC` |  |
| `HIGH_THROUGHPUT` |  |
| `LOW_LATENCY` |  |

### OciAwsIntegration

- Kind: enum

| Value | Description |
|---|---|
| `KmsTde` |  |
| `SecretsManager` |  |

### OciDnsForwardingConfig

- Kind: structure
- DNS configuration to forward DNS resolver endpoints to your OCI Private Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no | length 1..255 | Domain name to which DNS resolver forwards to. |
| `ociDnsListenerIp` | string | no |  | OCI DNS listener IP for custom DNS setup. |

### OciEncryptionKeyConfiguration

- Kind: structure
- The configuration of the Oracle Cloud Infrastructure (OCI) Vault encryption key used for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyId` | string | yes | length 1..255 | The Oracle Cloud Identifier (OCID) of the OCI Vault key to use for encryption. |
| `vaultId` | string | yes | length 1..255 | The Oracle Cloud Identifier (OCID) of the OCI Vault that contains the encryption key. |

### OciIamRole

- Kind: structure
- Information about an Amazon Web Services Identity and Access Management (IAM) service role used for Autonomous Database integration with Oracle Cloud Infrastructure (OCI).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iamRoleArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) service role. |
| `awsIntegration` | [OciAwsIntegration](shapes-1.md#ociawsintegration) | no |  | The Amazon Web Services integration configuration settings for the Amazon Web Services Identity and Access Management (IAM) service role. |
| `status` | [OciIamRoleStatus](shapes-1.md#ociiamrolestatus) | no |  | The current lifecycle status of the IAM service role. |
| `statusReason` | string | no |  | Additional information about the current status of the IAM service role, if applicable. |

### OciIamRoleStatus

- Kind: enum
- The lifecycle status of an Amazon Web Services Identity and Access Management (IAM) service role used for Autonomous Database integration with Oracle Cloud Infrastructure (OCI).

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `AVAILABLE` |  |
| `PROVISION_FAILED` |  |
| `TERMINATING` |  |
| `TERMINATE_FAILED` |  |

### OciOnboardingStatus

- Kind: enum
- 

| Value | Description |
|---|---|
| `NOT_STARTED` |  |
| `PENDING_LINK_GENERATION` |  |
| `PENDING_CUSTOMER_ACTION` |  |
| `PENDING_INITIALIZATION` |  |
| `ACTIVATING` |  |
| `ACTIVE_IN_HOME_REGION` |  |
| `ACTIVE` |  |
| `ACTIVE_LIMITED` |  |
| `FAILED` |  |
| `PUBLIC_OFFER_UNSUPPORTED` |  |
| `SUSPENDED` |  |
| `CANCELED` |  |

### OkvEncryptionKeyConfiguration

- Kind: structure
- The configuration of the Oracle Key Vault (OKV) encryption key used for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateDirectoryName` | string | yes |  | The name of the directory that contains the Oracle Key Vault (OKV) certificate. |
| `certificateId` | string | no |  | The identifier of the Oracle Key Vault (OKV) certificate. |
| `directoryName` | string | yes |  | The name of the directory where the Oracle Key Vault (OKV) configuration is stored. |
| `okvKmsKey` | string | yes |  | The identifier of the Oracle Key Vault (OKV) key to use for encryption. |
| `okvUri` | string | yes |  | The URI of the Oracle Key Vault (OKV) server. |

### OpenMode

- Kind: enum

| Value | Description |
|---|---|
| `READ_ONLY` |  |
| `READ_WRITE` |  |

### OperationsInsightsStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ENABLED` |  |
| `DISABLING` |  |
| `NOT_ENABLED` |  |
| `FAILED_ENABLING` |  |
| `FAILED_DISABLING` |  |

### PatchingModeType

- Kind: enum

| Value | Description |
|---|---|
| `ROLLING` |  |
| `NONROLLING` |  |

### PermissionLevel

- Kind: enum

| Value | Description |
|---|---|
| `RESTRICTED` |  |
| `UNRESTRICTED` |  |

### PointInTimeRestoreConfiguration

- Kind: structure
- The configuration for creating an Autonomous Database by restoring to a point in time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceAutonomousDatabaseId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the source Autonomous Database to restore from. |
| `cloneType` | [CloneType](shapes-1.md#clonetype) | yes |  | The type of clone to create from the point-in-time restore. |
| `timestamp` | timestamp | no |  | The date and time to which to restore the Autonomous Database. |
| `useLatestAvailableBackupTimestamp` | boolean | no |  | Indicates whether to use the latest available backup timestamp for the restore. |
| `cloneTableSpaceList` | list<integer> | no |  | The list of tablespace identifiers to clone from the point-in-time restore. |

### PreferenceType

- Kind: enum

| Value | Description |
|---|---|
| `NO_PREFERENCE` |  |
| `CUSTOM_PREFERENCE` |  |

### RefreshableMode

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `MANUAL` |  |

### RefreshableStatus

- Kind: enum

| Value | Description |
|---|---|
| `REFRESHING` |  |
| `NOT_REFRESHING` |  |

### RepeatCadence

- Kind: enum

| Value | Description |
|---|---|
| `ONE_TIME` |  |
| `WEEKLY` |  |
| `MONTHLY` |  |
| `YEARLY` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The operation tried to access a resource that doesn't exist. Make sure you provided the correct resource and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier of the resource that was not found. |
| `resourceType` | string | yes |  | The type of resource that was not found. |

### ResourcePoolSummary

- Kind: structure
- The configuration of a resource pool for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isDisabled` | boolean | no |  | Indicates whether the resource pool is disabled. |
| `poolSize` | integer | no |  | The number of Autonomous Databases that the resource pool can contain. |
| `poolStorageSizeInTBs` | integer | no |  | The total storage size of the resource pool, in terabytes (TB). |
| `availableStorageCapacityInTBs` | double | no |  | The available storage capacity in the resource pool, in TB. |
| `totalComputeCapacity` | integer | no |  | The total compute capacity of the resource pool. |
| `availableComputeCapacity` | integer | no |  | The available compute capacity in the resource pool. |

### ResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `FAILED` |  |
| `PROVISIONING` |  |
| `TERMINATED` |  |
| `TERMINATING` |  |
| `UPDATING` |  |
| `MAINTENANCE_IN_PROGRESS` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/odb/service/2024-08-20/odb-2024-08-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)

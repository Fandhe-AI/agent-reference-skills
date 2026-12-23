---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/backup-external/service/2026-01-01/backup-external-2026-01-01.json
---

# AWS Backup External data types (backup-external)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `backup-external`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/backup-external/service/2026-01-01/backup-external-2026-01-01.json#L4096-L4102 (shape `ResourceProviderMetadataForNasShare`, lines 4096-4102 of the model file, verbatim):

```json
    "com.amazonaws.backupexternal#ResourceProviderMetadataForNasShare": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "Contains metadata about a network-attached storage (NAS) share."
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The request was denied because you do not have permission to perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### AgentPlatform

- Kind: enum

| Value | Description |
|---|---|
| `WINDOWS` |  |
| `LINUX_RPM` |  |
| `LINUX_SUSE_RPM` |  |
| `LINUX_DEB` |  |
| `LINUX_SCRIPT` |  |

### ApplianceEnvironmentType

- Kind: enum

| Value | Description |
|---|---|
| `EC2` |  |
| `VMWARE` |  |

### ApplianceHealthStatus

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN` |  |
| `HEALTHY` |  |
| `WARNING` |  |
| `CRITICAL` |  |

### ApplianceListMember

- Kind: structure
- Contains summary information about an appliance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplianceArn` | string | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `ApplianceName` | string | yes |  | The name of the appliance. |
| `EnvironmentType` | [ApplianceEnvironmentType](shapes-1.md#applianceenvironmenttype) | yes |  | The environment in which the appliance runs. |
| `ApplianceManagementStatus` | [ApplianceManagementStatus](shapes-1.md#appliancemanagementstatus) | yes |  | The management status of the appliance. |
| `ApplianceOperationMode` | [ApplianceOperationMode](shapes-1.md#applianceoperationmode) | yes |  | The operation mode of the appliance. |
| `HealthStatus` | [ApplianceHealthStatus](shapes-1.md#appliancehealthstatus) | no |  | The health status of the appliance. |
| `Notifications` | list<[Notification](shapes-1.md#notification)> | no | length ..50 | The notifications for the appliance. |
| `CreatedAt` | timestamp | yes |  | The date and time that the appliance was created. |
| `DeletedAt` | timestamp | no |  | The date and time that the appliance was deleted. |
| `PatchedAt` | timestamp | no |  | The date and time that the appliance was last patched. |

### ApplianceManagementStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `DELETED` |  |
| `UPDATING` |  |
| `DELETE_FAILED` |  |
| `DISCONNECTED` |  |
| `SUSPENDED` |  |

### ApplianceNetworkConfigurationForCreate

- Kind: structure
- The network configuration for creating an appliance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetGateway` | string | yes |  | The subnet gateway for the appliance. |
| `SubnetMask` | string | yes |  | The subnet mask for the appliance. |
| `DnsServers` | list<string> | yes |  | The Domain Name System (DNS) servers for the appliance. |
| `NtpServers` | list<string> | yes |  | The Network Time Protocol (NTP) servers for the appliance. |
| `DomainName` | string | no |  | The domain name for the appliance. |
| `SearchDomains` | list<string> | no |  | The domain search list for the appliance. |

### ApplianceNetworkConfigurationForGetAppliance

- Kind: structure
- The network configuration of an appliance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no |  | The domain name for the appliance. |
| `SearchDomains` | list<string> | no |  | The domain search list for the appliance. |
| `DnsServers` | list<string> | no |  | The Domain Name System (DNS) servers for the appliance. |
| `NtpServers` | list<string> | no |  | The Network Time Protocol (NTP) servers for the appliance. |
| `SubnetGateway` | string | yes |  | The subnet gateway for the appliance. |
| `SubnetMask` | string | yes |  | The subnet mask for the appliance. |

### ApplianceNetworkConfigurationForUpdate

- Kind: structure
- The network configuration to update for an appliance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no |  | The domain name for the appliance. |
| `SearchDomains` | list<string> | no |  | The domain search list for the appliance. |
| `DnsServers` | list<string> | no |  | The Domain Name System (DNS) servers for the appliance. |
| `NtpServers` | list<string> | no |  | The Network Time Protocol (NTP) servers for the appliance. |

### ApplianceNodeListMember

- Kind: structure
- Contains summary information about an appliance node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplianceArn` | string | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `NodeArn` | string | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance node. |
| `IpAddress` | string | yes |  | The IP address of the appliance node. |
| `EnvironmentType` | [ApplianceEnvironmentType](shapes-1.md#applianceenvironmenttype) | yes |  | The environment in which the appliance runs. |
| `NodeManagementStatus` | [NodeManagementStatus](shapes-1.md#nodemanagementstatus) | yes |  | The management status of the appliance node. |
| `HealthStatus` | [NodeHealthStatus](shapes-1.md#nodehealthstatus) | no |  | The health status of the appliance node. |
| `Notifications` | list<[Notification](shapes-1.md#notification)> | no | length ..50 | The notifications for the appliance node. |
| `CreatedAt` | timestamp | yes |  | The date and time that the appliance node was created. |
| `DeletedAt` | timestamp | no |  | The date and time that the appliance node was deleted. |
| `SoftwareVersion` | string | no |  | The software version of the appliance node. |

### ApplianceOperationMode

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `RUNNING` |  |
| `PAUSED` |  |

### ApplianceOperationModeForUpdate

- Kind: enum
- The operation mode an appliance can be set to. `PENDING` is absent because it is reached only while an appliance is being brought up, and cannot be requested.

| Value | Description |
|---|---|
| `RUNNING` |  |
| `PAUSED` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### DiskStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `ASSOCIATED` |  |

### DiskType

- Kind: enum

| Value | Description |
|---|---|
| `DATA` |  |
| `METADATA` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request failed because of an internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ListDisksDiskSummary

- Kind: structure
- Contains information about a disk attached to an appliance node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DiskIdentifier` | string | yes |  | The identifier of the disk attached to the appliance node. |
| `DevicePath` | string | yes |  | The device path of the disk on the appliance node. |
| `SizeInBytes` | long | yes |  | The size of the disk, in bytes. |
| `Status` | [DiskStatus](shapes-1.md#diskstatus) | yes |  | The association status of the disk. |
| `AssociatedAt` | timestamp | no |  | The date and time that the disk was associated with the appliance node. |
| `DiskType` | [DiskType](shapes-1.md#disktype) | no |  | The type of storage provided by the disk. |

### MssqlDatabaseRecoveryModel

- Kind: enum

| Value | Description |
|---|---|
| `SIMPLE` |  |
| `FULL` |  |
| `BULK_LOGGED` |  |

### NasProtocol

- Kind: enum

| Value | Description |
|---|---|
| `NFS_3` |  |
| `NFS_4_1` |  |
| `SMB` |  |

### NodeHealthStatus

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN` |  |
| `HEALTHY` |  |
| `WARNING` |  |
| `CRITICAL` |  |

### NodeManagementStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VERIFICATION` |  |
| `PENDING_NODE_ADDITION` |  |
| `AVAILABLE` |  |
| `FAILED` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `DELETED` |  |

### Notification

- Kind: structure
- Contains a notification about an appliance or node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..1024 | The notification message. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ResourceProviderAgentComplianceStatus

- Kind: enum

| Value | Description |
|---|---|
| `NON_COMPLIANT` |  |
| `UP_TO_DATE` |  |
| `UPGRADE_AVAILABLE` |  |

### ResourceProviderAgentUpgradeStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `RUNNING` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### ResourceProviderConfiguration

- Kind: union
- The configuration for a resource provider, according to its type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MssqlServer` | [ResourceProviderConfigurationForMssqlServer](shapes-1.md#resourceproviderconfigurationformssqlserver) | no |  | The configuration for a Microsoft SQL Server. |
| `NasShare` | [ResourceProviderConfigurationForNasShare](shapes-1.md#resourceproviderconfigurationfornasshare) | no |  | The configuration for a network-attached storage (NAS) share. |
| `OracledbServer` | [ResourceProviderConfigurationForOracledbServer](shapes-1.md#resourceproviderconfigurationfororacledbserver) | no |  | The configuration for an Oracle database server. |
| `OracledbCluster` | [ResourceProviderConfigurationForOracledbCluster](shapes-1.md#resourceproviderconfigurationfororacledbcluster) | no |  | The configuration for an Oracle database cluster. |
| `ServerHost` | [ResourceProviderConfigurationForServerHost](shapes-1.md#resourceproviderconfigurationforserverhost) | no |  | The configuration for a server host. |
| `VmwareEsxi` | [ResourceProviderConfigurationForVmwareEsxi](shapes-1.md#resourceproviderconfigurationforvmwareesxi) | no |  | The configuration for a VMware ESXi host. |
| `VmwareVcenter` | [ResourceProviderConfigurationForVmwareVcenter](shapes-1.md#resourceproviderconfigurationforvmwarevcenter) | no |  | The configuration for a VMware vCenter Server. |

### ResourceProviderConfigurationForMssqlServer

- Kind: structure
- The configuration for a Microsoft SQL Server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | string | yes | length 1..253; pattern `^[a-zA-Z0-9._:-]+$` |  |

### ResourceProviderConfigurationForNasShare

- Kind: structure
- The configuration for a network-attached storage (NAS) share.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharePath` | string | yes | length 1..512 | NAS share path (e.g., "10.0.0.1:/nfs_share" or "//10.0.0.1/smb_share"). |
| `Protocol` | [NasProtocol](shapes-1.md#nasprotocol) | yes |  | The network protocol used to access the network-attached storage (NAS) share. |

### ResourceProviderConfigurationForOracledbCluster

- Kind: structure
- The configuration for an Oracle database cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlternativeEndpoint` | string | no | length 1..253; pattern `^[a-zA-Z0-9._:-]+$` | Alternative endpoint used if the SCAN endpoint is not directly reachable. |
| `Endpoint` | string | yes | length 1..253; pattern `^[a-zA-Z0-9._:-]+$` | SCAN endpoint used to connect to the cluster. |

### ResourceProviderConfigurationForOracledbServer

- Kind: structure
- The configuration for an Oracle database server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | string | yes | length 1..253; pattern `^[a-zA-Z0-9._:-]+$` |  |

### ResourceProviderConfigurationForServerHost

- Kind: structure
- The configuration for a server host.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | string | yes | length 1..253; pattern `^[a-zA-Z0-9._:-]+$` |  |

### ResourceProviderConfigurationForVmwareEsxi

- Kind: structure
- The configuration for a VMware ESXi host.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | string | yes | length 1..253; pattern `^[a-zA-Z0-9._:-]+$` |  |
| `MaxConcurrentStreamsPerDatastore` | integer | no | range 1.. | Maximum number of concurrent backup streams per datastore. |
| `MinFreeDatastoreSpaceForBackupPercentage` | double | no | range 0..100 | Minimum percentage of free datastore space required for a backup to proceed. Only one of percentage or GB may be passed. |
| `MinFreeDatastoreSpaceForBackupGB` | double | no | range 0.. | Minimum GB of free datastore space required for a backup to proceed. Only one of percentage or GB may be passed. |

### ResourceProviderConfigurationForVmwareVcenter

- Kind: structure
- The configuration for a VMware vCenter Server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | string | yes | length 1..253; pattern `^[a-zA-Z0-9._:-]+$` |  |
| `MaxConcurrentStreamsPerDatastore` | integer | no | range 1.. | Maximum number of concurrent backup streams per datastore. |
| `MinFreeDatastoreSpaceForBackupPercentage` | double | no | range 0..100 | Minimum percentage of free datastore space required for a backup to proceed. Only one of percentage or GB may be passed. |
| `MinFreeDatastoreSpaceForBackupGB` | double | no | range 0.. | Minimum GB of free datastore space required for a backup to proceed. Only one of percentage or GB may be passed. |
| `MaxConcurrentVmBackups` | integer | no | range 1.. | Maximum number of VMs that can be backed up concurrently from a vCenter. |

### ResourceProviderListItem

- Kind: structure
- Contains summary information about a resource provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AgentComplianceStatus` | [ResourceProviderAgentComplianceStatus](shapes-1.md#resourceprovideragentcompliancestatus) | no |  | The compliance status of the resource provider's agent version. |
| `AgentUpgradeStatus` | [ResourceProviderAgentUpgradeStatus](shapes-1.md#resourceprovideragentupgradestatus) | no |  | The status of the resource provider's agent upgrade. |
| `AgentUpgradeStatusMessage` | string | no |  | The message describing the status of the resource provider's agent upgrade. |
| `AgentVersionCurrent` | string | no |  | The current version of the resource provider's agent. |
| `AgentVersionLatest` | string | no |  | The latest version of the agent available for the resource provider. |
| `ApplianceArn` | string | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `Arn` | string | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource provider. |
| `CreatedAt` | timestamp | yes |  | The date and time that the resource provider was created. |
| `LastSyncStartedAt` | timestamp | no |  | The date and time that the resource provider's most recent synchronization started. |
| `LastSyncCompletedAt` | timestamp | no |  | The date and time that the resource provider's most recent synchronization completed. |
| `Name` | string | no | length 0..64; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | The name of the resource provider. |
| `ProviderType` | [ResourceProviderType](shapes-1.md#resourceprovidertype) | yes |  | The type of resource provider. |
| `SecretConfigurationArn` | string | no | length 1..1024; pattern `^arn:aws[a-z0-9-]{0,30}:secretsmanager:[a-z0-9-]{1,30}:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]{1,512}$` | The Amazon Resource Name (ARN) of the AWS Secrets Manager secret used to access the resource provider. |
| `Status` | [ResourceProviderStatus](shapes-1.md#resourceproviderstatus) | yes |  | The status of the resource provider. |
| `StatusMessage` | string | no |  | The message describing the status of the resource provider. |
| `UpdatedAt` | timestamp | no |  | The date and time that the resource provider was last updated. |

### ResourceProviderMetadata

- Kind: union
- Contains metadata about a resource provider, according to its type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MssqlServer` | [ResourceProviderMetadataForMssqlServer](shapes-1.md#resourceprovidermetadataformssqlserver) | no |  | The metadata for a Microsoft SQL Server. |
| `NasShare` | [ResourceProviderMetadataForNasShare](shapes-1.md#resourceprovidermetadatafornasshare) | no |  | The metadata for a network-attached storage (NAS) share. |
| `OracledbServer` | [ResourceProviderMetadataForOracledbServer](shapes-1.md#resourceprovidermetadatafororacledbserver) | no |  | The metadata for an Oracle database server. |
| `OracledbCluster` | [ResourceProviderMetadataForOracledbCluster](shapes-1.md#resourceprovidermetadatafororacledbcluster) | no |  | The metadata for an Oracle database cluster. |
| `ServerHost` | [ResourceProviderMetadataForServerHost](shapes-1.md#resourceprovidermetadataforserverhost) | no |  | The metadata for a server host. |
| `VmwareEsxi` | [ResourceProviderMetadataForVmwareEsxi](shapes-1.md#resourceprovidermetadataforvmwareesxi) | no |  | The metadata for a VMware ESXi host. |
| `VmwareVcenter` | [ResourceProviderMetadataForVmwareVcenter](shapes-1.md#resourceprovidermetadataforvmwarevcenter) | no |  | The metadata for a VMware vCenter Server. |

### ResourceProviderMetadataForMssqlServer

- Kind: structure
- Contains metadata about a Microsoft SQL Server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseCount` | integer | no |  | The number of databases on the resource provider. |
| `InstanceCount` | integer | no | range 0.. | The number of Microsoft SQL Server instances on the resource provider. |
| `OsName` | string | no |  | The name of the operating system on the resource provider. |
| `OsType` | string | no |  | The type of operating system on the resource provider. |

### ResourceProviderMetadataForNasShare

- Kind: structure
- Contains metadata about a network-attached storage (NAS) share.

(no members)

### ResourceProviderMetadataForOracledbCluster

- Kind: structure
- Contains metadata about an Oracle database cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterNodeCount` | integer | no |  | The number of nodes in the Oracle database cluster. |
| `DatabaseCount` | integer | no |  | The number of databases on the resource provider. |

### ResourceProviderMetadataForOracledbServer

- Kind: structure
- Contains metadata about an Oracle database server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseCount` | integer | no |  | The number of databases on the resource provider. |
| `OsName` | string | no |  | The name of the operating system on the resource provider. |
| `SoftwareVersion` | string | no |  | The software version of the Oracle database. |

### ResourceProviderMetadataForServerHost

- Kind: structure
- Contains metadata about a server host.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogicalSizeInBytes` | long | no |  | The logical size of the server host, in bytes. |
| `OsName` | string | no |  | The name of the operating system on the resource provider. |
| `OsType` | string | no |  | The type of operating system on the resource provider. |

### ResourceProviderMetadataForVmwareEsxi

- Kind: structure
- Contains metadata about a VMware ESXi host.

(no members)

### ResourceProviderMetadataForVmwareVcenter

- Kind: structure
- Contains metadata about a VMware vCenter Server.

(no members)

### ResourceProviderStatus

- Kind: enum

| Value | Description |
|---|---|
| `DELETING` |  |
| `DELETION_FAILED` |  |
| `MIGRATING` |  |
| `MIGRATION_FAILED` |  |
| `SYNCING` |  |
| `SYNC_COMPLETED` |  |
| `SYNC_FAILED` |  |

### ResourceProviderType

- Kind: enum

| Value | Description |
|---|---|
| `MSSQL_SERVER` |  |
| `NAS_SHARE` |  |
| `ORACLEDB_SERVER` |  |
| `ORACLEDB_CLUSTER` |  |
| `SERVER_HOST` |  |
| `VMWARE_ESXI` |  |
| `VMWARE_VCENTER` |  |

### ResourceTargetConfiguration

- Kind: union
- The backup configuration for a resource target, according to its type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MssqlDatabase` | [ResourceTargetConfigurationForMssqlDatabase](shapes-1.md#resourcetargetconfigurationformssqldatabase) | no |  | The backup configuration for a Microsoft SQL Server database. |
| `NasFilesystem` | [ResourceTargetConfigurationForNasFilesystem](shapes-1.md#resourcetargetconfigurationfornasfilesystem) | no |  | The backup configuration for a network-attached storage (NAS) filesystem. |
| `OracledbDatabase` | [ResourceTargetConfigurationForOracledbDatabase](shapes-1.md#resourcetargetconfigurationfororacledbdatabase) | no |  | The backup configuration for an Oracle database. |
| `ServerFilesystem` | [ResourceTargetConfigurationForServerFilesystem](shapes-1.md#resourcetargetconfigurationforserverfilesystem) | no |  | The backup configuration for a server filesystem. |
| `VmwareVm` | [ResourceTargetConfigurationForVmwareVm](shapes-1.md#resourcetargetconfigurationforvmwarevm) | no |  | The backup configuration for a VMware virtual machine. |

### ResourceTargetConfigurationForMssqlDatabase

- Kind: structure
- The backup configuration for a Microsoft SQL Server database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FullBackupAfterDays` | integer | yes | range 1..31 | A required threshold, in days, that decides whether a backup job takes a full or an incremental backup. When an on-demand or scheduled backup job runs, the job takes a full backup if the target's most recent full backup is older than this many days; otherwise it takes an incremental backup, falling back to a full backup if an incremental is not possible. |
| `FullBackupAfterScheduleExpression` | string | no | length 1..50; pattern `^cron\([^()]+\)$` | An optional schedule expression that decides whether a backup job takes a full or an incremental backup. When a backup job runs, the job takes a full backup if none has been taken since the most recent point this expression matched. It is evaluated alongside `FullBackupAfterDays`; if either matches, a full backup is taken. This is not a backup schedule and does not start backup jobs. Only cron expressions are supported. Example: `cron(0 3 ? * SUN *)` for every Sunday at 03:00 UTC. |
| `BackupStreamCount` | integer | no | range 1..8 | Number of parallel streams to use for the backup. |
| `IsCopyOnlyFull` | boolean | yes |  | Whether to take a copy-only backup, which does not disturb the normal backup sequence (it does not reset the differential base or truncate the transaction log). Used during migration from another backup solution. |
| `LogBackupFrequencyInMinutes` | integer | no | range 15..1440 | If log backup is enabled, the frequency for log backup in minutes |

### ResourceTargetConfigurationForNasFilesystem

- Kind: structure
- The backup configuration for a network-attached storage (NAS) filesystem.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowUnencryptedDataTransfer` | boolean | yes |  | Specifies whether unencrypted data transfer is allowed for the network-attached storage (NAS) filesystem. |

### ResourceTargetConfigurationForOracledbDatabase

- Kind: structure
- The backup configuration for an Oracle database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FullBackupAfterDays` | integer | yes | range 1..31 | A required threshold, in days, that decides whether a backup job takes a full or an incremental backup. When an on-demand or scheduled backup job runs, the job takes a full backup if the target's most recent full backup is older than this many days; otherwise it takes an incremental backup, falling back to a full backup if an incremental is not possible. |
| `FullBackupAfterScheduleExpression` | string | no | length 1..50; pattern `^cron\([^()]+\)$` | An optional schedule expression that decides whether a backup job takes a full or an incremental backup. When a backup job runs, the job takes a full backup if none has been taken since the most recent point this expression matched. It is evaluated alongside `FullBackupAfterDays`; if either matches, a full backup is taken. This is not a backup schedule and does not start backup jobs. Only cron expressions are supported. Example: `cron(0 3 ? * SUN *)` for every Sunday at 03:00 UTC. |
| `BackupChannelCount` | integer | no | range 1..255 | The number of backup channels to use for the Oracle database. |
| `BackupNodeHostName` | string | no | length 1..253; pattern `^[a-zA-Z0-9._-]+$` | Hostname of the node to use as the backup leader. |
| `LogBackupFrequencyInMinutes` | integer | no | range 15..1440 | If log backup is enabled, the frequency for log backup in minutes |
| `LogRetentionOnHostInHours` | integer | no | range 0.. | The log retention period for the host in hours. |

### ResourceTargetConfigurationForServerFilesystem

- Kind: structure
- The backup configuration for a server filesystem.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupConsistency` | [ServerFilesystemBackupConsistency](shapes-1.md#serverfilesystembackupconsistency) | no |  |  |
| `PostBackupScript` | [ServerFilesystemPostBackupScript](shapes-1.md#serverfilesystempostbackupscript) | no | sensitive |  |
| `PreBackupScript` | [ServerFilesystemPreBackupScript](shapes-1.md#serverfilesystemprebackupscript) | no | sensitive |  |

### ResourceTargetConfigurationForVmwareVm

- Kind: structure
- The backup configuration for a VMware virtual machine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupConsistency` | [VmwareVmBackupConsistency](shapes-1.md#vmwarevmbackupconsistency) | no |  | The consistency behavior for the VMware virtual machine backup. |

### ResourceTargetConfigurationSource

- Kind: enum

| Value | Description |
|---|---|
| `PROVIDER` |  |
| `TARGET` |  |

### ResourceTargetConfigurations

- Kind: structure
- The default backup configurations for resource targets associated with a resource provider, by target type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MssqlDatabase` | [ResourceTargetConfigurationForMssqlDatabase](shapes-1.md#resourcetargetconfigurationformssqldatabase) | no |  | The default backup configuration for a Microsoft SQL Server database. |
| `NasFilesystem` | [ResourceTargetConfigurationForNasFilesystem](shapes-1.md#resourcetargetconfigurationfornasfilesystem) | no |  | The default backup configuration for a network-attached storage (NAS) filesystem. |
| `OracledbDatabase` | [ResourceTargetConfigurationForOracledbDatabase](shapes-1.md#resourcetargetconfigurationfororacledbdatabase) | no |  | The default backup configuration for an Oracle database. |
| `ServerFilesystem` | [ResourceTargetConfigurationForServerFilesystem](shapes-1.md#resourcetargetconfigurationforserverfilesystem) | no |  | The default backup configuration for a server filesystem. |
| `VmwareVm` | [ResourceTargetConfigurationForVmwareVm](shapes-1.md#resourcetargetconfigurationforvmwarevm) | no |  | The default backup configuration for a VMware virtual machine. |

### ResourceTargetListItem

- Kind: structure
- Contains summary information about a resource target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-target:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource target. |
| `CreatedAt` | timestamp | yes |  | The date and time that the resource target was created. |
| `ExternalIdentifier` | string | no |  | The identifier of the resource target in the external system. |
| `ExternalName` | string | no |  | The name of the resource target in the external system. |
| `LastSyncedAt` | timestamp | no |  | The date and time that the resource target was last synchronized with its resource provider. |
| `Name` | string | no |  | The name of the resource target. |
| `ProviderArn` | string | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource target's provider. |
| `ProviderType` | [ResourceProviderType](shapes-1.md#resourceprovidertype) | yes |  | The type of resource provider. |
| `Status` | [ResourceTargetStatus](shapes-1.md#resourcetargetstatus) | yes |  | The status of the resource target. |
| `StatusMessage` | string | no |  | The message describing the status of the resource target. |
| `TargetType` | [ResourceTargetType](shapes-1.md#resourcetargettype) | yes |  | The type of resource target. |
| `UpdatedAt` | timestamp | no |  | The date and time that the resource target was last updated. |

### ResourceTargetMetadata

- Kind: union
- Contains metadata about a resource target, according to its type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MssqlDatabase` | [ResourceTargetMetadataForMssqlDatabase](shapes-1.md#resourcetargetmetadataformssqldatabase) | no |  | The metadata for a Microsoft SQL Server database. |
| `NasFilesystem` | [ResourceTargetMetadataForNasFilesystem](shapes-1.md#resourcetargetmetadatafornasfilesystem) | no |  | The metadata for a network-attached storage (NAS) filesystem. |
| `OracledbDatabase` | [ResourceTargetMetadataForOracledbDatabase](shapes-1.md#resourcetargetmetadatafororacledbdatabase) | no |  | The metadata for an Oracle database. |
| `ServerFilesystem` | [ResourceTargetMetadataForServerFilesystem](shapes-1.md#resourcetargetmetadataforserverfilesystem) | no |  | The metadata for a server filesystem. |
| `VmwareVm` | [ResourceTargetMetadataForVmwareVm](shapes-1.md#resourcetargetmetadataforvmwarevm) | no |  | The metadata for a VMware virtual machine. |

### ResourceTargetMetadataForMssqlDatabase

- Kind: structure
- Contains metadata about a Microsoft SQL Server database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompatibilityLevel` | string | no |  | The compatibility level of the Microsoft SQL Server database. |
| `DatabaseName` | string | no |  | The name of the database. |
| `DatabaseIdentifier` | string | no |  | The identifier of the database. |
| `FilestreamStatus` | string | no |  | The FILESTREAM status of the Microsoft SQL Server database. |
| `InstanceName` | string | no |  | The name of the Microsoft SQL Server instance that contains the database. |
| `IsSystemDb` | boolean | no |  | Specifies whether the database is a system database. |
| `LogicalSizeInBytes` | long | no |  | The logical size of the database, in bytes. |
| `RecoveryModel` | [MssqlDatabaseRecoveryModel](shapes-1.md#mssqldatabaserecoverymodel) | no |  | The recovery model of the Microsoft SQL Server database. |
| `SoftwareVersion` | string | no |  | The software version of Microsoft SQL Server. |
| `TransparentDataEncryptionEnabled` | boolean | no |  | Specifies whether transparent data encryption is enabled for the database. |

### ResourceTargetMetadataForNasFilesystem

- Kind: structure
- Contains metadata about a network-attached storage (NAS) filesystem.

(no members)

### ResourceTargetMetadataForOracledbDatabase

- Kind: structure
- Contains metadata about an Oracle database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseName` | string | no |  | The name of the database. |
| `DatabaseIdentifier` | string | no |  | The identifier of the database. |
| `LogicalSizeInBytes` | long | no |  | The logical size of the database, in bytes. |
| `SoftwareVersion` | string | no |  | The software version of the Oracle database. |
| `TransparentDataEncryptionEnabled` | boolean | no |  | Specifies whether transparent data encryption is enabled for the database. |

### ResourceTargetMetadataForServerFilesystem

- Kind: structure
- Contains metadata about a server filesystem.

(no members)

### ResourceTargetMetadataForVmwareVm

- Kind: structure
- Contains metadata about a VMware virtual machine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GuestOsType` | string | no |  | The type of guest operating system on the virtual machine. |
| `IpAddress` | string | no |  | The IP address of the virtual machine. |
| `LogicalSizeInBytes` | long | no |  | The logical size of the virtual machine, in bytes. |
| `ResourcePoolPath` | string | no |  | The path of the resource pool that contains the virtual machine. |
| `VirtualHardwareVersion` | string | no |  | The virtual hardware version of the virtual machine. |
| `VmFolderPath` | string | no |  | The path of the folder that contains the virtual machine. |
| `VmName` | string | no |  | The name of the virtual machine. |
| `VmMoId` | string | no | length 1..32; pattern `^[a-zA-Z0-9-]+$` |  |
| `VmwareToolsStatus` | string | no |  | The status of VMware Tools on the virtual machine. |

### ResourceTargetStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `UNAVAILABLE` |  |
| `NOT_FOUND` |  |
| `DELETING` |  |
| `MIGRATING` |  |

### ResourceTargetType

- Kind: enum

| Value | Description |
|---|---|
| `MSSQL_DATABASE` |  |
| `NAS_FILESYSTEM` |  |
| `ORACLEDB_DATABASE` |  |
| `SERVER_FILESYSTEM` |  |
| `VMWARE_VM` |  |

### ServerFilesystemBackupConsistency

- Kind: enum
- Backup consistency behavior for a server filesystem backup. CRASH_CONSISTENT\_\* is only applicable to Windows servers.

| Value | Description |
|---|---|
| `NON_CONSISTENT` |  |
| `CRASH_CONSISTENT` |  |
| `CRASH_CONSISTENT_FALLBACK_TO_NON_CONSISTENT` |  |

### ServerFilesystemPostBackupScript

- Kind: structure
- Script to run after a backup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScriptParams` | string | no | length 0..256 | The parameters to pass to the backup script. |
| `ScriptPath` | string | yes | length 1..256; sensitive |  |
| `TimeoutInMinutes` | integer | no | range 1.. | The timeout for the backup script, in minutes. |

### ServerFilesystemPreBackupScript

- Kind: structure
- Script to run before a backup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContinueBackupOnScriptFailure` | boolean | yes |  | Specifies whether to continue the backup if the pre-backup script fails. |
| `ScriptParams` | string | no | length 0..256 | The parameters to pass to the backup script. |
| `ScriptPath` | string | yes | length 1..256; sensitive |  |
| `TimeoutInMinutes` | integer | no | range 1.. | The timeout for the backup script, in minutes. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceType` | [ServiceQuotaResourceType](shapes-1.md#servicequotaresourcetype) | no |  | Type of the resource that ResourceId identifies. |
| `ResourceId` | string | no |  | Identifier of the resource the quota is counted within. For a per-account quota, the account ID. |
| `ServiceCode` | string | no |  | Service code of the originating service. |

### ServiceQuotaResourceType

- Kind: enum
- Types of resource a ServiceQuotaExceededException's ResourceId can identify.

| Value | Description |
|---|---|
| `ACCOUNT` |  |

### SizingBackupConfiguration

- Kind: union
- The backup configuration for a workload used to calculate appliance sizing recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VmwareVm` | [SizingStandardBackupConfiguration](shapes-1.md#sizingstandardbackupconfiguration) | no |  | The backup configuration for a VMware virtual machine workload. |
| `MssqlDatabase` | [SizingDatabaseBackupConfiguration](shapes-1.md#sizingdatabasebackupconfiguration) | no |  | The backup configuration for a Microsoft SQL Server database workload. |
| `OracleDatabase` | [SizingDatabaseBackupConfiguration](shapes-1.md#sizingdatabasebackupconfiguration) | no |  | The backup configuration for an Oracle database workload. |
| `Nas` | [SizingNasBackupConfiguration](shapes-1.md#sizingnasbackupconfiguration) | no |  | The backup configuration for a network-attached storage (NAS) workload. |
| `PhysicalServer` | [SizingStandardBackupConfiguration](shapes-1.md#sizingstandardbackupconfiguration) | no |  | The backup configuration for a physical server workload. |

### SizingBackupRule

- Kind: structure
- Describes a backup rule used to calculate appliance sizing recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Frequency` | integer | no | range 1.. | The interval between backups, in the units specified by `FrequencyUnit`. Specify `Frequency` and `FrequencyUnit` together. |
| `FrequencyUnit` | [SizingIntervalUnit](shapes-1.md#sizingintervalunit) | no |  | The unit of the backup frequency specified by `Frequency`. |
| `DeleteAfterDays` | long | no | range 1..36500 | The backup retention period used in the sizing calculation, in days. |
| `EnableContinuousBackup` | boolean | no |  | Specifies whether continuous backup is included in the sizing calculation. |
| `LogBackupFrequencyInMinutes` | integer | no | range 15..1440 | The interval between log backups used in the sizing calculation, in minutes. |

### SizingDatabaseBackupConfiguration

- Kind: structure
- The database backup configuration used to calculate appliance sizing recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupRules` | list<[SizingBackupRule](shapes-1.md#sizingbackuprule)> | yes | length 1..5 | The backup rules used in the sizing calculation. |
| `FullBackupAfterDays` | integer | yes | range 1..31 | The full backup threshold used in the sizing calculation, in days. |
| `LogChangeRatePercent` | double | no | range 0..1000 | The amount of transaction log data that the database generates each day, as a percentage of the database size. Required when a backup rule has `EnableContinuousBackup` set to `true`, and not allowed otherwise. |

### SizingIntervalUnit

- Kind: enum

| Value | Description |
|---|---|
| `HOURS` |  |
| `DAYS` |  |
| `WEEKS` |  |
| `MONTHS` |  |
| `YEARS` |  |

### SizingNasBackupConfiguration

- Kind: structure
- The network-attached storage (NAS) backup configuration used to calculate appliance sizing recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataProfile` | [SizingNasDataProfile](shapes-1.md#sizingnasdataprofile) | yes |  | The data profile of the network-attached storage (NAS) workload used in the sizing calculation. |
| `InitialFileCountInMillions` | double | yes | range 0..100000 | The initial number of files in the network-attached storage (NAS) workload, in millions. |
| `BackupRules` | list<[SizingBackupRule](shapes-1.md#sizingbackuprule)> | yes | length 1..5 | The backup rules used in the sizing calculation. |

### SizingNasDataProfile

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `STRUCTURED` |  |
| `NON_DEDUPABLE` |  |

### SizingNodeType

- Kind: enum

| Value | Description |
|---|---|
| `EC2` |  |
| `VMWARE` |  |

### SizingProjection

- Kind: structure
- Contains the recommended node count and storage capacity for one year of a sizing projection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Year` | integer | yes |  | The year of the projection period that this projection describes, numbered from 1 to the value of `ProjectionYears`. |
| `RequiredNodeCount` | long | yes |  | The recommended number of appliance nodes for the projection year. |
| `DataStorageSizeTiBPerNode` | double | yes |  | The recommended data storage capacity per node, in tebibytes (TiB). |
| `MetadataStorageSizeTiBPerNode` | double | yes |  | The recommended metadata storage capacity per node, in tebibytes (TiB). |

### SizingStandardBackupConfiguration

- Kind: structure
- The backup configuration for a virtual machine or physical server workload used for appliance sizing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupRules` | list<[SizingBackupRule](shapes-1.md#sizingbackuprule)> | yes | length 1..5 | The backup rules used in the sizing calculation. |

### SizingWorkload

- Kind: structure
- Describes a workload used to calculate appliance sizing recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitialSizeTiB` | double | yes | range 0..100000 | The initial size of the workload, in tebibytes (TiB). |
| `ChangeRatePercent` | double | yes | range 0..100 | The percentage of the workload's data that changes each day. |
| `AnnualGrowthRatePercent` | double | yes | range 0..500 | The annual growth rate of the workload, as a percentage. |
| `CompletionWindowMinutes` | integer | no | range 120..52560000 | The backup completion window for the workload, in minutes. |
| `EnableCopyToCloud` | boolean | no |  | Specifies whether copying backups to the cloud is included in the sizing calculation. |
| `BackupConfiguration` | [SizingBackupConfiguration](shapes-1.md#sizingbackupconfiguration) | yes |  | The backup configuration for the workload used in the sizing calculation. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied because the request rate is too high.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request contains invalid parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### VerifiedApplianceNodeListMember

- Kind: structure
- Contains the management status of a verified appliance node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeArn` | string | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance node. |
| `NodeManagementStatus` | [NodeManagementStatus](shapes-1.md#nodemanagementstatus) | yes |  | The management status of the appliance node. |

### VmwareVmBackupConsistency

- Kind: enum

| Value | Description |
|---|---|
| `APP_CONSISTENT_FALLBACK_TO_CRASH_CONSISTENT` | Attempt application-consistent snapshot; fall back to crash-consistent on failure. |
| `APP_CONSISTENT` | Take an application-consistent snapshot; fail if not possible. |
| `CRASH_CONSISTENT` | Take a crash-consistent snapshot only. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/backup-external/service/2026-01-01/backup-external-2026-01-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)

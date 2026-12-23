---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/odb/service/2024-08-20/odb-2024-08-20.json
---

# odb data types (odb) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `odb`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/odb/service/2024-08-20/odb-2024-08-20.json#L18200-L18210 (shape `SupportedAwsIntegration`, lines 18200-18210 of the model file, verbatim):

```json
    "com.amazonaws.odb#SupportedAwsIntegration": {
      "type": "enum",
      "members": {
        "KmsTde": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "KmsTde"
          }
        }
      }
    },
```

## Options / Props

### AutonomousDatabase

- Kind: structure
- Information about an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Autonomous Database. |
| `autonomousDatabaseArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Autonomous Database. |
| `ociResourceAnchorName` | string | no |  | The name of the Oracle Cloud Infrastructure (OCI) resource anchor associated with the Autonomous Database. |
| `percentProgress` | float | no |  | The progress of the current operation on the Autonomous Database, as a percentage. |
| `ocid` | string | no |  | The Oracle Cloud Identifier (OCID) of the Autonomous Database. |
| `ociUrl` | string | no |  | The URL for accessing the OCI console page for the Autonomous Database. |
| `displayName` | string | no |  | The user-friendly name of the Autonomous Database. |
| `dbName` | string | no |  | The name of the Autonomous Database. |
| `sourceId` | string | no |  | The unique identifier of the source from which the Autonomous Database was created. |
| `status` | [AutonomousDatabaseResourceStatus](shapes-1.md#autonomousdatabaseresourcestatus) | no |  | The current status of the Autonomous Database. |
| `statusReason` | string | no |  | Additional information about the current status of the Autonomous Database, if applicable. |
| `databaseType` | [DatabaseType](shapes-1.md#databasetype) | no |  | The type of the Autonomous Database, either a regular database or a clone. |
| `dbVersion` | string | no |  | The Oracle Database software version of the Autonomous Database. |
| `dbWorkload` | [DbWorkload](shapes-1.md#dbworkload) | no |  | The intended use of the Autonomous Database, such as transaction processing, data warehouse, JSON database, or APEX. |
| `characterSet` | string | no |  | The character set of the Autonomous Database. |
| `ncharacterSet` | string | no |  | The national character set of the Autonomous Database. |
| `databaseEdition` | [DatabaseEdition](shapes-1.md#databaseedition) | no |  | The Oracle Database edition of the Autonomous Database. |
| `licenseModel` | [LicenseModel](shapes-1.md#licensemodel) | no |  | The Oracle license model that applies to the Autonomous Database. |
| `openMode` | [OpenMode](shapes-1.md#openmode) | no |  | The mode in which the Autonomous Database is open, either read-only or read/write. |
| `permissionLevel` | [PermissionLevel](shapes-1.md#permissionlevel) | no |  | The permission level of the Autonomous Database. |
| `isMtlsConnectionRequired` | boolean | no |  | Indicates whether mutual TLS (mTLS) authentication is required to connect to the Autonomous Database. |
| `autonomousMaintenanceScheduleType` | [AutonomousMaintenanceScheduleType](shapes-1.md#autonomousmaintenancescheduletype) | no |  | The maintenance schedule type for the Autonomous Database. |
| `netServicesArchitecture` | [NetServicesArchitecture](shapes-1.md#netservicesarchitecture) | no |  | The Oracle Net Services architecture of the Autonomous Database, either dedicated or shared. |
| `availableUpgradeVersions` | list<string> | no | length 1..1024 | The list of Oracle Database software versions to which the Autonomous Database can be upgraded. |
| `byolComputeCountLimit` | integer | no |  | The maximum number of compute resources that you can allocate to the Autonomous Database under the bring-your-own-license (BYOL) model. |
| `connectionStringDetails` | [AutonomousDatabaseConnectionStrings](shapes-1.md#autonomousdatabaseconnectionstrings) | no |  | The connection string details for the Autonomous Database. |
| `serviceConsoleUrl` | string | no |  | The URL for accessing the Oracle service console for the Autonomous Database. |
| `sqlWebDeveloperUrl` | string | no |  | The URL for accessing Oracle SQL Developer Web for the Autonomous Database. |
| `customerContacts` | list<[CustomerContact](shapes-1.md#customercontact)> | no |  | The list of customer contacts that receive operational notifications from Oracle for the Autonomous Database. |
| `apexDetails` | [AutonomousDatabaseApex](shapes-1.md#autonomousdatabaseapex) | no |  | The Oracle Application Express (APEX) details for the Autonomous Database. |
| `standbyDb` | [DatabaseStandbySummary](shapes-1.md#databasestandbysummary) | no |  | The details of the standby Autonomous Database in a cross-Region Oracle Data Guard configuration. |
| `localStandbyDb` | [DatabaseStandbySummary](shapes-1.md#databasestandbysummary) | no |  | The details of the local standby Autonomous Database in an Oracle Data Guard configuration. |
| `dataSafeStatus` | [DataSafeStatus](shapes-1.md#datasafestatus) | no |  | The status of the Oracle Data Safe registration for the Autonomous Database. |
| `databaseManagementStatus` | [DatabaseManagementStatus](shapes-1.md#databasemanagementstatus) | no |  | The status of Oracle Database Management for the Autonomous Database. |
| `operationsInsightsStatus` | [OperationsInsightsStatus](shapes-1.md#operationsinsightsstatus) | no |  | The status of Oracle Operations Insights for the Autonomous Database. |
| `availabilityZone` | string | no |  | The Availability Zone where the Autonomous Database is located. |
| `availabilityZoneId` | string | no |  | The unique identifier of the Availability Zone where the Autonomous Database is located. |
| `maintenanceTargetComponent` | string | no |  | The component on the Autonomous Database that the current maintenance is being applied to. |
| `connectionUrls` | [AutonomousDatabaseConnectionUrls](shapes-1.md#autonomousdatabaseconnectionurls) | no |  | The connection URLs for accessing tools and services for the Autonomous Database. |
| `dbToolsDetails` | list<[DatabaseTool](shapes-1.md#databasetool)> | no |  | The list of database management tools enabled for the Autonomous Database. |
| `scheduledOperations` | list<[ScheduledOperationDetails](shapes-2.md#scheduledoperationdetails)> | no |  | The list of scheduled start and stop times for the Autonomous Database. |
| `resourcePoolLeaderId` | string | no |  | The unique identifier of the resource pool leader Autonomous Database. |
| `computeCount` | float | no |  | The compute capacity, in number of Elastic CPUs (ECPUs) or Oracle CPUs (OCPUs), assigned to the Autonomous Database. |
| `computeModel` | [ComputeModel](shapes-1.md#computemodel) | no |  | The compute model of the Autonomous Database, either ECPU or OCPU. |
| `cpuCoreCount` | integer | no |  | The number of CPU cores allocated to the Autonomous Database. |
| `memoryPerOracleComputeUnitInGBs` | integer | no |  | The amount of memory allocated per Oracle Compute Unit, in GB. |
| `provisionableCpus` | list<integer> | no |  | The list of CPU core counts that you can provision for the Autonomous Database. |
| `isAutoScalingEnabled` | boolean | no |  | Indicates whether automatic scaling of the compute resources is enabled for the Autonomous Database. |
| `dataStorageSizeInTBs` | double | no |  | The size, in terabytes (TB), of the data volume allocated for the Autonomous Database. |
| `dataStorageSizeInGBs` | integer | no |  | The size, in gigabytes (GB), of the data volume allocated for the Autonomous Database. |
| `usedDataStorageSizeInTBs` | double | no |  | The amount of data storage currently in use by the Autonomous Database, in TB. |
| `usedDataStorageSizeInGBs` | integer | no |  | The amount of data storage currently in use by the Autonomous Database, in GB. |
| `actualUsedDataStorageSizeInTBs` | double | no |  | The actual amount of data storage currently in use by the Autonomous Database, in TB. |
| `allocatedStorageSizeInTBs` | double | no |  | The amount of storage currently allocated to the Autonomous Database, in TB. |
| `inMemoryAreaInGBs` | integer | no |  | The size of the in-memory area of the Autonomous Database, in GB. |
| `isAutoScalingForStorageEnabled` | boolean | no |  | Indicates whether automatic scaling of the storage is enabled for the Autonomous Database. |
| `odbNetworkId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the ODB network associated with the Autonomous Database. |
| `odbNetworkArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the ODB network associated with the Autonomous Database. |
| `privateEndpoint` | string | no |  | The private endpoint for the Autonomous Database. |
| `privateEndpointIp` | string | no |  | The private endpoint IP address for the Autonomous Database. |
| `privateEndpointLabel` | string | no |  | The private endpoint label for the Autonomous Database. |
| `allowlistedIps` | list<string> | no | length 1..1024 | The list of IP addresses that are allowed to access the Autonomous Database. |
| `standbyAllowlistedIps` | list<string> | no | length 1..1024 | The list of IP addresses that are allowed to access the standby Autonomous Database. |
| `standbyAllowlistedIpsSource` | [StandbyAllowlistedIpsSource](shapes-2.md#standbyallowlistedipssource) | no |  | The source of the allowlisted IP addresses for the standby Autonomous Database. |
| `isLocalDataGuardEnabled` | boolean | no |  | Indicates whether local Oracle Data Guard is enabled for the Autonomous Database. |
| `isRemoteDataGuardEnabled` | boolean | no |  | Indicates whether remote Oracle Data Guard is enabled for the Autonomous Database. |
| `localDisasterRecoveryType` | [DisasterRecoveryType](shapes-1.md#disasterrecoverytype) | no |  | The type of local disaster recovery configured for the Autonomous Database. |
| `role` | [DataGuardRole](shapes-1.md#dataguardrole) | no |  | The Oracle Data Guard role of the Autonomous Database. |
| `peerDbIds` | list<string> | no | length 1..1024 | The list of unique identifiers of the peer Autonomous Databases. |
| `failedDataRecoveryInSeconds` | integer | no |  | The amount of time, in seconds, that the data in the Autonomous Database is behind the data in the primary database. |
| `localAdgAutoFailoverMaxDataLossLimit` | integer | no |  | The maximum data loss limit, in seconds, for automatic failover to the local Oracle Data Guard standby database. |
| `remoteDisasterRecoveryConfiguration` | [DisasterRecoveryConfiguration](shapes-1.md#disasterrecoveryconfiguration) | no |  | The configuration of the remote disaster recovery for the Autonomous Database. |
| `isRefreshableClone` | boolean | no |  | Indicates whether the Autonomous Database is a refreshable clone. |
| `refreshableMode` | [RefreshableMode](shapes-1.md#refreshablemode) | no |  | The refresh mode of the refreshable clone Autonomous Database. |
| `refreshableStatus` | [RefreshableStatus](shapes-1.md#refreshablestatus) | no |  | The refresh status of the refreshable clone Autonomous Database. |
| `autoRefreshFrequencyInSeconds` | integer | no |  | The frequency, in seconds, at which the refreshable clone Autonomous Database is automatically refreshed. |
| `autoRefreshPointLagInSeconds` | integer | no |  | The time lag, in seconds, between the refreshable clone and its source Autonomous Database. |
| `isReconnectCloneEnabled` | boolean | no |  | Indicates whether reconnecting the refreshable clone to its source Autonomous Database is enabled. |
| `cloneTableSpaceList` | list<integer> | no |  | The list of tablespace identifiers to clone for the Autonomous Database. |
| `backupRetentionPeriodInDays` | integer | no |  | The retention period, in days, for automatic backups of the Autonomous Database. |
| `longTermBackupSchedule` | [LongTermBackupSchedule](shapes-1.md#longtermbackupschedule) | no |  | The long-term backup schedule for the Autonomous Database. |
| `isBackupRetentionLocked` | boolean | no |  | Indicates whether the backup retention period of the Autonomous Database is locked. |
| `totalBackupStorageSizeInGBs` | double | no |  | The total amount of backup storage used by the Autonomous Database, in GB. |
| `resourcePoolSummary` | [ResourcePoolSummary](shapes-1.md#resourcepoolsummary) | no |  | The configuration of the resource pool for the Autonomous Database. |
| `encryptionSummary` | [EncryptionSummary](shapes-1.md#encryptionsummary) | no |  | The encryption configuration for the Autonomous Database. |
| `createdAt` | timestamp | no |  | The date and time when the Autonomous Database was created. |
| `timeOfLastBackup` | timestamp | no |  | The date and time of the last backup of the Autonomous Database. |
| `timeMaintenanceBegin` | timestamp | no |  | The date and time when the next maintenance of the Autonomous Database begins. |
| `timeMaintenanceEnd` | timestamp | no |  | The date and time when the next maintenance of the Autonomous Database ends. |
| `timeLocalDataGuardEnabled` | timestamp | no |  | The date and time when local Oracle Data Guard was enabled for the Autonomous Database. |
| `timeDataGuardRoleChanged` | timestamp | no |  | The date and time when the Oracle Data Guard role of the Autonomous Database last changed. |
| `timeOfLastSwitchover` | timestamp | no |  | The date and time of the last switchover operation for the Autonomous Database. |
| `timeOfLastFailover` | timestamp | no |  | The date and time of the last failover operation for the Autonomous Database. |
| `timeOfLastRefresh` | timestamp | no |  | The date and time of the last refresh of the refreshable clone Autonomous Database. |
| `timeOfLastRefreshPoint` | timestamp | no |  | The date and time as of which the data in the refreshable clone Autonomous Database is current. |
| `timeOfNextRefresh` | timestamp | no |  | The date and time of the next scheduled refresh of the refreshable clone Autonomous Database. |
| `timeOfAutoRefreshStart` | timestamp | no |  | The date and time at which the automatic refresh of the refreshable clone Autonomous Database starts. |
| `timeDeletionOfFreeAutonomousDatabase` | timestamp | no |  | The date and time when the inactive Always Free Autonomous Database is scheduled to be automatically deleted. |
| `timeReclamationOfFreeAutonomousDatabase` | timestamp | no |  | The date and time when the Always Free Autonomous Database is scheduled to be stopped because of inactivity. |
| `timeDisasterRecoveryRoleChanged` | timestamp | no |  | The date and time when the disaster recovery role of the Autonomous Database last changed. |
| `timeUntilReconnectCloneEnabled` | timestamp | no |  | The date and time until which reconnecting the refreshable clone to its source Autonomous Database is allowed. |
| `nextLongTermBackupTimeStamp` | timestamp | no |  | The date and time of the next scheduled long-term backup of the Autonomous Database. |
| `timeUndeleted` | timestamp | no |  | The date and time when the Autonomous Database was restored after deletion. |
| `adminPasswordSourceSummary` | [AdminPasswordSourceSummary](shapes-1.md#adminpasswordsourcesummary) | no |  | The summary of the admin password source configuration for the Autonomous Database. |

### AutonomousDatabaseSummary

- Kind: structure
- A summary of an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Autonomous Database. |
| `autonomousDatabaseArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Autonomous Database. |
| `ociResourceAnchorName` | string | no |  | The name of the Oracle Cloud Infrastructure (OCI) resource anchor associated with the Autonomous Database. |
| `percentProgress` | float | no |  | The progress of the current operation on the Autonomous Database, as a percentage. |
| `ocid` | string | no |  | The Oracle Cloud Identifier (OCID) of the Autonomous Database. |
| `ociUrl` | string | no |  | The URL for accessing the OCI console page for the Autonomous Database. |
| `displayName` | string | no |  | The user-friendly name of the Autonomous Database. |
| `dbName` | string | no |  | The name of the Autonomous Database. |
| `sourceId` | string | no |  | The unique identifier of the source from which the Autonomous Database was created. |
| `status` | [AutonomousDatabaseResourceStatus](shapes-1.md#autonomousdatabaseresourcestatus) | no |  | The current status of the Autonomous Database. |
| `statusReason` | string | no |  | Additional information about the current status of the Autonomous Database, if applicable. |
| `databaseType` | [DatabaseType](shapes-1.md#databasetype) | no |  | The type of the Autonomous Database, either a regular database or a clone. |
| `dbVersion` | string | no |  | The Oracle Database software version of the Autonomous Database. |
| `dbWorkload` | [DbWorkload](shapes-1.md#dbworkload) | no |  | The intended use of the Autonomous Database, such as transaction processing, data warehouse, JSON database, or APEX. |
| `characterSet` | string | no |  | The character set of the Autonomous Database. |
| `ncharacterSet` | string | no |  | The national character set of the Autonomous Database. |
| `databaseEdition` | [DatabaseEdition](shapes-1.md#databaseedition) | no |  | The Oracle Database edition of the Autonomous Database. |
| `licenseModel` | [LicenseModel](shapes-1.md#licensemodel) | no |  | The Oracle license model that applies to the Autonomous Database. |
| `openMode` | [OpenMode](shapes-1.md#openmode) | no |  | The mode in which the Autonomous Database is open, either read-only or read/write. |
| `permissionLevel` | [PermissionLevel](shapes-1.md#permissionlevel) | no |  | The permission level of the Autonomous Database. |
| `isMtlsConnectionRequired` | boolean | no |  | Indicates whether mutual TLS (mTLS) authentication is required to connect to the Autonomous Database. |
| `autonomousMaintenanceScheduleType` | [AutonomousMaintenanceScheduleType](shapes-1.md#autonomousmaintenancescheduletype) | no |  | The maintenance schedule type for the Autonomous Database. |
| `netServicesArchitecture` | [NetServicesArchitecture](shapes-1.md#netservicesarchitecture) | no |  | The Oracle Net Services architecture of the Autonomous Database, either dedicated or shared. |
| `availableUpgradeVersions` | list<string> | no | length 1..1024 | The list of Oracle Database software versions to which the Autonomous Database can be upgraded. |
| `byolComputeCountLimit` | integer | no |  | The maximum number of compute resources that you can allocate to the Autonomous Database under the bring-your-own-license (BYOL) model. |
| `connectionStringDetails` | [AutonomousDatabaseConnectionStrings](shapes-1.md#autonomousdatabaseconnectionstrings) | no |  | The connection string details for the Autonomous Database. |
| `serviceConsoleUrl` | string | no |  | The URL for accessing the Oracle service console for the Autonomous Database. |
| `sqlWebDeveloperUrl` | string | no |  | The URL for accessing Oracle SQL Developer Web for the Autonomous Database. |
| `customerContacts` | list<[CustomerContact](shapes-1.md#customercontact)> | no |  | The list of customer contacts that receive operational notifications from Oracle for the Autonomous Database. |
| `apexDetails` | [AutonomousDatabaseApex](shapes-1.md#autonomousdatabaseapex) | no |  | The Oracle Application Express (APEX) details for the Autonomous Database. |
| `standbyDb` | [DatabaseStandbySummary](shapes-1.md#databasestandbysummary) | no |  | The details of the standby Autonomous Database in a cross-Region Oracle Data Guard configuration. |
| `localStandbyDb` | [DatabaseStandbySummary](shapes-1.md#databasestandbysummary) | no |  | The details of the local standby Autonomous Database in an Oracle Data Guard configuration. |
| `dataSafeStatus` | [DataSafeStatus](shapes-1.md#datasafestatus) | no |  | The status of the Oracle Data Safe registration for the Autonomous Database. |
| `databaseManagementStatus` | [DatabaseManagementStatus](shapes-1.md#databasemanagementstatus) | no |  | The status of Oracle Database Management for the Autonomous Database. |
| `operationsInsightsStatus` | [OperationsInsightsStatus](shapes-1.md#operationsinsightsstatus) | no |  | The status of Oracle Operations Insights for the Autonomous Database. |
| `availabilityZone` | string | no |  | The Availability Zone where the Autonomous Database is located. |
| `availabilityZoneId` | string | no |  | The unique identifier of the Availability Zone where the Autonomous Database is located. |
| `maintenanceTargetComponent` | string | no |  | The component on the Autonomous Database that the current maintenance is being applied to. |
| `connectionUrls` | [AutonomousDatabaseConnectionUrls](shapes-1.md#autonomousdatabaseconnectionurls) | no |  | The connection URLs for accessing tools and services for the Autonomous Database. |
| `dbToolsDetails` | list<[DatabaseTool](shapes-1.md#databasetool)> | no |  | The list of database management tools enabled for the Autonomous Database. |
| `scheduledOperations` | list<[ScheduledOperationDetails](shapes-2.md#scheduledoperationdetails)> | no |  | The list of scheduled start and stop times for the Autonomous Database. |
| `resourcePoolLeaderId` | string | no |  | The unique identifier of the resource pool leader Autonomous Database. |
| `computeCount` | float | no |  | The compute capacity, in number of Elastic CPUs (ECPUs) or Oracle CPUs (OCPUs), assigned to the Autonomous Database. |
| `computeModel` | [ComputeModel](shapes-1.md#computemodel) | no |  | The compute model of the Autonomous Database, either ECPU or OCPU. |
| `cpuCoreCount` | integer | no |  | The number of CPU cores allocated to the Autonomous Database. |
| `memoryPerOracleComputeUnitInGBs` | integer | no |  | The amount of memory allocated per Oracle Compute Unit, in GB. |
| `provisionableCpus` | list<integer> | no |  | The list of CPU core counts that you can provision for the Autonomous Database. |
| `isAutoScalingEnabled` | boolean | no |  | Indicates whether automatic scaling of the compute resources is enabled for the Autonomous Database. |
| `dataStorageSizeInTBs` | double | no |  | The size, in terabytes (TB), of the data volume allocated for the Autonomous Database. |
| `dataStorageSizeInGBs` | integer | no |  | The size, in gigabytes (GB), of the data volume allocated for the Autonomous Database. |
| `usedDataStorageSizeInTBs` | double | no |  | The amount of data storage currently in use by the Autonomous Database, in TB. |
| `usedDataStorageSizeInGBs` | integer | no |  | The amount of data storage currently in use by the Autonomous Database, in GB. |
| `actualUsedDataStorageSizeInTBs` | double | no |  | The actual amount of data storage currently in use by the Autonomous Database, in TB. |
| `allocatedStorageSizeInTBs` | double | no |  | The amount of storage currently allocated to the Autonomous Database, in TB. |
| `inMemoryAreaInGBs` | integer | no |  | The size of the in-memory area of the Autonomous Database, in GB. |
| `isAutoScalingForStorageEnabled` | boolean | no |  | Indicates whether automatic scaling of the storage is enabled for the Autonomous Database. |
| `odbNetworkId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the ODB network associated with the Autonomous Database. |
| `odbNetworkArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the ODB network associated with the Autonomous Database. |
| `privateEndpoint` | string | no |  | The private endpoint for the Autonomous Database. |
| `privateEndpointIp` | string | no |  | The private endpoint IP address for the Autonomous Database. |
| `privateEndpointLabel` | string | no |  | The private endpoint label for the Autonomous Database. |
| `allowlistedIps` | list<string> | no | length 1..1024 | The list of IP addresses that are allowed to access the Autonomous Database. |
| `standbyAllowlistedIps` | list<string> | no | length 1..1024 | The list of IP addresses that are allowed to access the standby Autonomous Database. |
| `standbyAllowlistedIpsSource` | [StandbyAllowlistedIpsSource](shapes-2.md#standbyallowlistedipssource) | no |  | The source of the allowlisted IP addresses for the standby Autonomous Database. |
| `isLocalDataGuardEnabled` | boolean | no |  | Indicates whether local Oracle Data Guard is enabled for the Autonomous Database. |
| `isRemoteDataGuardEnabled` | boolean | no |  | Indicates whether remote Oracle Data Guard is enabled for the Autonomous Database. |
| `localDisasterRecoveryType` | [DisasterRecoveryType](shapes-1.md#disasterrecoverytype) | no |  | The type of local disaster recovery configured for the Autonomous Database. |
| `role` | [DataGuardRole](shapes-1.md#dataguardrole) | no |  | The Oracle Data Guard role of the Autonomous Database. |
| `peerDbIds` | list<string> | no | length 1..1024 | The list of unique identifiers of the peer Autonomous Databases. |
| `failedDataRecoveryInSeconds` | integer | no |  | The amount of time, in seconds, that the data in the Autonomous Database is behind the data in the primary database. |
| `localAdgAutoFailoverMaxDataLossLimit` | integer | no |  | The maximum data loss limit, in seconds, for automatic failover to the local Oracle Data Guard standby database. |
| `remoteDisasterRecoveryConfiguration` | [DisasterRecoveryConfiguration](shapes-1.md#disasterrecoveryconfiguration) | no |  | The configuration of the remote disaster recovery for the Autonomous Database. |
| `isRefreshableClone` | boolean | no |  | Indicates whether the Autonomous Database is a refreshable clone. |
| `refreshableMode` | [RefreshableMode](shapes-1.md#refreshablemode) | no |  | The refresh mode of the refreshable clone Autonomous Database. |
| `refreshableStatus` | [RefreshableStatus](shapes-1.md#refreshablestatus) | no |  | The refresh status of the refreshable clone Autonomous Database. |
| `autoRefreshFrequencyInSeconds` | integer | no |  | The frequency, in seconds, at which the refreshable clone Autonomous Database is automatically refreshed. |
| `autoRefreshPointLagInSeconds` | integer | no |  | The time lag, in seconds, between the refreshable clone and its source Autonomous Database. |
| `isReconnectCloneEnabled` | boolean | no |  | Indicates whether reconnecting the refreshable clone to its source Autonomous Database is enabled. |
| `cloneTableSpaceList` | list<integer> | no |  | The list of tablespace identifiers to clone for the Autonomous Database. |
| `backupRetentionPeriodInDays` | integer | no |  | The retention period, in days, for automatic backups of the Autonomous Database. |
| `longTermBackupSchedule` | [LongTermBackupSchedule](shapes-1.md#longtermbackupschedule) | no |  | The long-term backup schedule for the Autonomous Database. |
| `isBackupRetentionLocked` | boolean | no |  | Indicates whether the backup retention period of the Autonomous Database is locked. |
| `totalBackupStorageSizeInGBs` | double | no |  | The total amount of backup storage used by the Autonomous Database, in GB. |
| `resourcePoolSummary` | [ResourcePoolSummary](shapes-1.md#resourcepoolsummary) | no |  | The configuration of the resource pool for the Autonomous Database. |
| `encryptionSummary` | [EncryptionSummary](shapes-1.md#encryptionsummary) | no |  | The encryption configuration for the Autonomous Database. |
| `createdAt` | timestamp | no |  | The date and time when the Autonomous Database was created. |
| `timeOfLastBackup` | timestamp | no |  | The date and time of the last backup of the Autonomous Database. |
| `timeMaintenanceBegin` | timestamp | no |  | The date and time when the next maintenance of the Autonomous Database begins. |
| `timeMaintenanceEnd` | timestamp | no |  | The date and time when the next maintenance of the Autonomous Database ends. |
| `timeLocalDataGuardEnabled` | timestamp | no |  | The date and time when local Oracle Data Guard was enabled for the Autonomous Database. |
| `timeDataGuardRoleChanged` | timestamp | no |  | The date and time when the Oracle Data Guard role of the Autonomous Database last changed. |
| `timeOfLastSwitchover` | timestamp | no |  | The date and time of the last switchover operation for the Autonomous Database. |
| `timeOfLastFailover` | timestamp | no |  | The date and time of the last failover operation for the Autonomous Database. |
| `timeOfLastRefresh` | timestamp | no |  | The date and time of the last refresh of the refreshable clone Autonomous Database. |
| `timeOfLastRefreshPoint` | timestamp | no |  | The date and time as of which the data in the refreshable clone Autonomous Database is current. |
| `timeOfNextRefresh` | timestamp | no |  | The date and time of the next scheduled refresh of the refreshable clone Autonomous Database. |
| `timeOfAutoRefreshStart` | timestamp | no |  | The date and time at which the automatic refresh of the refreshable clone Autonomous Database starts. |
| `timeDeletionOfFreeAutonomousDatabase` | timestamp | no |  | The date and time when the inactive Always Free Autonomous Database is scheduled to be automatically deleted. |
| `timeReclamationOfFreeAutonomousDatabase` | timestamp | no |  | The date and time when the Always Free Autonomous Database is scheduled to be stopped because of inactivity. |
| `timeDisasterRecoveryRoleChanged` | timestamp | no |  | The date and time when the disaster recovery role of the Autonomous Database last changed. |
| `timeUntilReconnectCloneEnabled` | timestamp | no |  | The date and time until which reconnecting the refreshable clone to its source Autonomous Database is allowed. |
| `nextLongTermBackupTimeStamp` | timestamp | no |  | The date and time of the next scheduled long-term backup of the Autonomous Database. |
| `timeUndeleted` | timestamp | no |  | The date and time when the Autonomous Database was restored after deletion. |
| `adminPasswordSourceSummary` | [AdminPasswordSourceSummary](shapes-1.md#adminpasswordsourcesummary) | no |  | The summary of the admin password source configuration for the Autonomous Database. |

### AutonomousDatabaseWalletDetails

- Kind: structure
- The wallet details for an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [AutonomousDatabaseWalletStatus](shapes-1.md#autonomousdatabasewalletstatus) | no |  | The current status of the Autonomous Database wallet. |
| `timeRotated` | timestamp | no |  | The date and time when the Autonomous Database wallet was last rotated. |
| `passwordSourceSummary` | [WalletPasswordSourceSummary](shapes-2.md#walletpasswordsourcesummary) | no |  | The summary of the password source configuration for the Autonomous Database wallet. |

### CloudAutonomousVmCluster

- Kind: structure
- Information about an Autonomous VM cluster resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudAutonomousVmClusterId` | string | yes | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Autonomous VM cluster. |
| `cloudAutonomousVmClusterArn` | string | no |  | The Amazon Resource Name (ARN) for the Autonomous VM cluster. |
| `odbNetworkId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the ODB network associated with this Autonomous VM cluster. |
| `odbNetworkArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the ODB network associated with this Autonomous VM cluster. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor associated with this Autonomous VM cluster. |
| `percentProgress` | float | no |  | The progress of the current operation on the Autonomous VM cluster, as a percentage. |
| `displayName` | string | no | length 1..255; pattern `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$` | The display name of the Autonomous VM cluster. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current state of the Autonomous VM cluster. Possible values include `CREATING`, `AVAILABLE`, `UPDATING`, `DELETING`, `DELETED`, `FAILED`. |
| `statusReason` | string | no |  | Additional information about the current status of the Autonomous VM cluster. |
| `cloudExadataInfrastructureId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Cloud Exadata Infrastructure containing this Autonomous VM cluster. |
| `cloudExadataInfrastructureArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Cloud Exadata Infrastructure containing this Autonomous VM cluster. |
| `autonomousDataStoragePercentage` | float | no |  | The percentage of data storage currently in use for Autonomous Databases in the Autonomous VM cluster. |
| `autonomousDataStorageSizeInTBs` | double | no |  | The data storage size allocated for Autonomous Databases in the Autonomous VM cluster, in TB. |
| `availableAutonomousDataStorageSizeInTBs` | double | no |  | The available data storage space for Autonomous Databases in the Autonomous VM cluster, in TB. |
| `availableContainerDatabases` | integer | no |  | The number of Autonomous CDBs that you can create with the currently available storage. |
| `availableCpus` | float | no |  | The number of CPU cores available for allocation to Autonomous Databases. |
| `computeModel` | [ComputeModel](shapes-1.md#computemodel) | no |  | The compute model of the Autonomous VM cluster: ECPU or OCPU. |
| `cpuCoreCount` | integer | no |  | The total number of CPU cores in the Autonomous VM cluster. |
| `cpuCoreCountPerNode` | integer | no |  | The number of CPU cores enabled per node in the Autonomous VM cluster. |
| `cpuPercentage` | float | no |  | The percentage of total CPU cores currently in use in the Autonomous VM cluster. |
| `dataStorageSizeInGBs` | double | no |  | The total data storage allocated to the Autonomous VM cluster, in GB. |
| `dataStorageSizeInTBs` | double | no |  | The total data storage allocated to the Autonomous VM cluster, in TB. |
| `dbNodeStorageSizeInGBs` | integer | no |  | The local node storage allocated to the Autonomous VM cluster, in gigabytes (GB). |
| `dbServers` | list<string> | no | length 1..1024 | The list of database servers associated with the Autonomous VM cluster. |
| `description` | string | no |  | The user-provided description of the Autonomous VM cluster. |
| `domain` | string | no |  | The domain name for the Autonomous VM cluster. |
| `exadataStorageInTBsLowestScaledValue` | double | no |  | The minimum value to which you can scale down the Exadata storage, in TB. |
| `hostname` | string | no |  | The hostname for the Autonomous VM cluster. |
| `ocid` | string | no |  | The Oracle Cloud Identifier (OCID) of the Autonomous VM cluster. |
| `ociUrl` | string | no |  | The URL for accessing the OCI console page for this Autonomous VM cluster. |
| `isMtlsEnabledVmCluster` | boolean | no |  | Indicates whether mutual TLS (mTLS) authentication is enabled for the Autonomous VM cluster. |
| `licenseModel` | [LicenseModel](shapes-1.md#licensemodel) | no |  | The Oracle license model that applies to the Autonomous VM cluster. |
| `maintenanceWindow` | [MaintenanceWindow](shapes-1.md#maintenancewindow) | no |  | The scheduling details for the maintenance window. Patching and system updates take place during the maintenance window. |
| `maxAcdsLowestScaledValue` | integer | no |  | The minimum value to which you can scale down the maximum number of Autonomous CDBs. |
| `memoryPerOracleComputeUnitInGBs` | integer | no |  | The amount of memory allocated per Oracle Compute Unit, in GB. |
| `memorySizeInGBs` | integer | no |  | The total amount of memory allocated to the Autonomous VM cluster, in gigabytes (GB). |
| `nodeCount` | integer | no |  | The number of database server nodes in the Autonomous VM cluster. |
| `nonProvisionableAutonomousContainerDatabases` | integer | no |  | The number of Autonomous CDBs that can't be provisioned because of resource constraints. |
| `ocpusLowestScaledValue` | integer | no |  | The minimum value to which you can scale down the number of CPU cores. |
| `provisionableAutonomousContainerDatabases` | integer | no |  | The number of Autonomous CDBs that can be provisioned in the Autonomous VM cluster. |
| `provisionedAutonomousContainerDatabases` | integer | no |  | The number of Autonomous CDBs currently provisioned in the Autonomous VM cluster. |
| `provisionedCpus` | float | no |  | The number of CPU cores currently provisioned in the Autonomous VM cluster. |
| `reclaimableCpus` | float | no |  | The number of CPU cores that can be reclaimed from terminated or scaled-down Autonomous Databases. |
| `reservedCpus` | float | no |  | The number of CPU cores reserved for system operations and redundancy. |
| `scanListenerPortNonTls` | integer | no |  | The SCAN listener port for non-TLS (TCP) protocol. The default is 1521. |
| `scanListenerPortTls` | integer | no |  | The SCAN listener port for TLS (TCP) protocol. The default is 2484. |
| `shape` | string | no |  | The shape of the Exadata infrastructure for the Autonomous VM cluster. |
| `createdAt` | timestamp | no |  | The date and time when the Autonomous VM cluster was created. |
| `timeDatabaseSslCertificateExpires` | timestamp | no |  | The expiration date and time of the database SSL certificate. |
| `timeOrdsCertificateExpires` | timestamp | no |  | The expiration date and time of the Oracle REST Data Services (ORDS) certificate. |
| `timeZone` | string | no |  | The time zone of the Autonomous VM cluster. |
| `totalContainerDatabases` | integer | no |  | The total number of Autonomous Container Databases that can be created with the allocated local storage. |
| `iamRoles` | list<[IamRole](shapes-2.md#iamrole)> | no |  | The Amazon Web Services Identity and Access Management (IAM) service roles associated with the Autonomous VM cluster. |

### CloudAutonomousVmClusterSummary

- Kind: structure
- A summary of an Autonomous VM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudAutonomousVmClusterId` | string | yes | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Autonomous VM cluster. |
| `cloudAutonomousVmClusterArn` | string | no |  | The Amazon Resource Name (ARN) for the Autonomous VM cluster. |
| `odbNetworkId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the ODB network associated with this Autonomous VM cluster. |
| `odbNetworkArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the ODB network associated with this Autonomous VM cluster. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor associated with this Autonomous VM cluster. |
| `percentProgress` | float | no |  | The progress of the current operation on the Autonomous VM cluster, as a percentage. |
| `displayName` | string | no | length 1..255; pattern `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$` | The user-friendly name for the Autonomous VM cluster. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the Autonomous VM cluster. |
| `statusReason` | string | no |  | Additional information about the current status of the Autonomous VM cluster, if applicable. |
| `cloudExadataInfrastructureId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Exadata infrastructure containing this Autonomous VM cluster. |
| `cloudExadataInfrastructureArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exadata infrastructure containing this Autonomous VM cluster. |
| `autonomousDataStoragePercentage` | float | no |  | The percentage of data storage currently in use for Autonomous Databases in the Autonomous VM cluster. |
| `autonomousDataStorageSizeInTBs` | double | no |  | The total data storage allocated for Autonomous Databases in the Autonomous VM cluster, in TB. |
| `availableAutonomousDataStorageSizeInTBs` | double | no |  | The available data storage for Autonomous Databases in the Autonomous VM cluster, in TB. |
| `availableContainerDatabases` | integer | no |  | The number of Autonomous Container Databases that you can create with the currently available storage. |
| `availableCpus` | float | no |  | The number of CPU cores available for allocation to Autonomous Databases. |
| `computeModel` | [ComputeModel](shapes-1.md#computemodel) | no |  | The compute model of the Autonomous VM cluster: ECPU or OCPU. |
| `cpuCoreCount` | integer | no |  | The total number of CPU cores in the Autonomous VM cluster. |
| `cpuCoreCountPerNode` | integer | no |  | The number of CPU cores per node in the Autonomous VM cluster. |
| `cpuPercentage` | float | no |  | The percentage of total CPU cores currently in use in the Autonomous VM cluster. |
| `dataStorageSizeInGBs` | double | no |  | The total data storage allocated to the Autonomous VM cluster, in GB. |
| `dataStorageSizeInTBs` | double | no |  | The total data storage allocated to the Autonomous VM cluster, in TB. |
| `dbNodeStorageSizeInGBs` | integer | no |  | The local node storage allocated to the Autonomous VM cluster, in GB. |
| `dbServers` | list<string> | no | length 1..1024 | The list of database servers associated with the Autonomous VM cluster. |
| `description` | string | no |  | The user-provided description of the Autonomous VM cluster. |
| `domain` | string | no |  | The domain name for the Autonomous VM cluster. |
| `exadataStorageInTBsLowestScaledValue` | double | no |  | The lowest value to which Exadata storage can be scaled down, in TB. |
| `hostname` | string | no |  | The host name for the Autonomous VM cluster. |
| `ocid` | string | no |  | The Oracle Cloud Identifier (OCID) of the Autonomous VM cluster. |
| `ociUrl` | string | no |  | The URL for accessing the OCI console page for this Autonomous VM cluster. |
| `isMtlsEnabledVmCluster` | boolean | no |  | Indicates if mutual TLS (mTLS) authentication is enabled for the Autonomous VM cluster. |
| `licenseModel` | [LicenseModel](shapes-1.md#licensemodel) | no |  | The Oracle license model that applies to the Autonomous VM cluster. |
| `maintenanceWindow` | [MaintenanceWindow](shapes-1.md#maintenancewindow) | no |  | The scheduling details for the maintenance window. Patching and system updates take place during the maintenance window. |
| `maxAcdsLowestScaledValue` | integer | no |  | The lowest value to which you can scale down the maximum number of Autonomous CDBs. |
| `memoryPerOracleComputeUnitInGBs` | integer | no |  | The amount of memory allocated per Oracle Compute Unit (OCU), in GB. |
| `memorySizeInGBs` | integer | no |  | The total amount of memory allocated to the Autonomous VM cluster, in GB. |
| `nodeCount` | integer | no |  | The number of database server nodes in the Autonomous VM cluster. |
| `nonProvisionableAutonomousContainerDatabases` | integer | no |  | The number of Autonomous CDBs that can't be provisioned because of resource constraints. |
| `ocpusLowestScaledValue` | integer | no |  | The minimum value to which you can scale down the number of CPU cores. |
| `provisionableAutonomousContainerDatabases` | integer | no |  | The number of Autonomous CDBs that you can provision in the Autonomous VM cluster. |
| `provisionedAutonomousContainerDatabases` | integer | no |  | The number of Autonomous Container Databases currently provisioned in the Autonomous VM cluster. |
| `provisionedCpus` | float | no |  | The number of CPUs currently provisioned in the Autonomous VM cluster. |
| `reclaimableCpus` | float | no |  | The number of CPUs that can be reclaimed from terminated or scaled-down Autonomous Databases. |
| `reservedCpus` | float | no |  | The number of CPUs reserved for system operations and redundancy. |
| `scanListenerPortNonTls` | integer | no |  | The SCAN listener port for non-TLS (TCP) protocol. |
| `scanListenerPortTls` | integer | no |  | The SCAN listener port for TLS (TCP) protocol. |
| `shape` | string | no |  | The shape of the Exadata infrastructure for the Autonomous VM cluster. |
| `createdAt` | timestamp | no |  | The date and time when the Autonomous VM cluster was created. |
| `timeDatabaseSslCertificateExpires` | timestamp | no |  | The expiration date and time of the database SSL certificate. |
| `timeOrdsCertificateExpires` | timestamp | no |  | The expiration date and time of the Oracle REST Data Services (ORDS) certificate. |
| `timeZone` | string | no |  | The time zone of the Autonomous VM cluster. |
| `totalContainerDatabases` | integer | no |  | The total number of Autonomous Container Databases that can be created in the Autonomous VM cluster. |
| `iamRoles` | list<[IamRole](shapes-2.md#iamrole)> | no |  | The Amazon Web Services Identity and Access Management (IAM) service roles associated with the Autonomous VM cluster in the summary information. |

### CloudVmCluster

- Kind: structure
- Information about a VM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudVmClusterId` | string | yes | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the VM cluster. |
| `displayName` | string | no |  | The user-friendly name for the VM cluster. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the VM cluster. |
| `statusReason` | string | no |  | Additional information about the status of the VM cluster. |
| `cloudVmClusterArn` | string | no |  | The Amazon Resource Name (ARN) of the VM cluster. |
| `cloudExadataInfrastructureId` | string | no |  | The unique identifier of the Exadata infrastructure that this VM cluster belongs to. |
| `cloudExadataInfrastructureArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exadata infrastructure that this VM cluster belongs to. |
| `exascaleDbStorageVaultId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Exascale storage vault that the VM cluster uses. This value is present only for VM clusters that use an Exascale storage vault. |
| `exascaleDbStorageVaultArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exascale storage vault that the VM cluster uses. This value is present only for VM clusters that use an Exascale storage vault. |
| `storageManagementType` | [StorageManagementType](shapes-2.md#storagemanagementtype) | no |  | The type of storage management for the VM cluster. A value of `ASM` indicates Oracle Automatic Storage Management, and `EXASCALE` indicates Exascale storage. |
| `vmFileSystemStorageType` | [VmStorageType](shapes-2.md#vmstoragetype) | no |  | The type of storage that the VM cluster uses for its VM file systems. |
| `vmBackupStorageType` | [VmStorageType](shapes-2.md#vmstoragetype) | no |  | The type of storage that the VM cluster uses for VM backups. |
| `fileSystemConfigurationDetails` | list<[FileSystemConfigurationDetails](shapes-1.md#filesystemconfigurationdetails)> | no |  | The list of file system configurations for the VM cluster. |
| `clusterName` | string | no |  | The name of the Grid Infrastructure (GI) cluster. |
| `cpuCoreCount` | integer | no |  | The number of CPU cores enabled on the VM cluster. |
| `dataCollectionOptions` | [DataCollectionOptions](shapes-1.md#datacollectionoptions) | no |  | The set of diagnostic collection options enabled for the VM cluster. |
| `dataStorageSizeInTBs` | double | no |  | The size of the data disk group, in terabytes (TB), that's allocated for the VM cluster. |
| `dbNodeStorageSizeInGBs` | integer | no |  | The amount of local node storage, in gigabytes (GB), that's allocated for the VM cluster. |
| `dbServers` | list<string> | no | length 1..1024 | The list of database servers for the VM cluster. |
| `diskRedundancy` | [DiskRedundancy](shapes-1.md#diskredundancy) | no |  | The type of redundancy configured for the VM cluster. `NORMAL` is 2-way redundancy. `HIGH` is 3-way redundancy. |
| `giVersion` | string | no |  | The software version of the Oracle Grid Infrastructure (GI) for the VM cluster. |
| `hostname` | string | no |  | The host name for the VM cluster. |
| `iormConfigCache` | [ExadataIormConfig](shapes-1.md#exadataiormconfig) | no |  | The ExadataIormConfig cache details for the VM cluster. |
| `isLocalBackupEnabled` | boolean | no |  | Indicates whether database backups to local Exadata storage is enabled for the VM cluster. |
| `isSparseDiskgroupEnabled` | boolean | no |  | Indicates whether the VM cluster is configured with a sparse disk group. |
| `lastUpdateHistoryEntryId` | string | no |  | The Oracle Cloud ID (OCID) of the last maintenance update history entry. |
| `licenseModel` | [LicenseModel](shapes-1.md#licensemodel) | no |  | The Oracle license model applied to the VM cluster. |
| `listenerPort` | integer | no |  | The port number configured for the listener on the VM cluster. |
| `memorySizeInGBs` | integer | no |  | The amount of memory, in gigabytes (GB), that's allocated for the VM cluster. |
| `nodeCount` | integer | no |  | The number of nodes in the VM cluster. |
| `ocid` | string | no |  | The OCID of the VM cluster. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor for the VM cluster. |
| `ociUrl` | string | no |  | The HTTPS link to the VM cluster in OCI. |
| `domain` | string | no |  | The domain of the VM cluster. |
| `scanDnsName` | string | no |  | The fully qualified domain name (FQDN) of the DNS record for the Single Client Access Name (SCAN) IP addresses that are associated with the VM cluster. |
| `scanDnsRecordId` | string | no |  | The OCID of the DNS record for the SCAN IP addresses that are associated with the VM cluster. |
| `scanIpIds` | list<string> | no | length 1..1024 | The OCID of the SCAN IP addresses that are associated with the VM cluster. |
| `shape` | string | no |  | The hardware model name of the Exadata infrastructure that's running the VM cluster. |
| `sshPublicKeys` | list<string> | no |  | The public key portion of one or more key pairs used for SSH access to the VM cluster. |
| `storageSizeInGBs` | integer | no |  | The amount of local node storage, in gigabytes (GB), that's allocated to the VM cluster. |
| `systemVersion` | string | no |  | The operating system version of the image chosen for the VM cluster. |
| `createdAt` | timestamp | no |  | The date and time when the VM cluster was created. |
| `timeZone` | string | no |  | The time zone of the VM cluster. |
| `vipIds` | list<string> | no | length 1..1024 | The virtual IP (VIP) addresses that are associated with the VM cluster. Oracle's Cluster Ready Services (CRS) creates and maintains one VIP address for each node in the VM cluster to enable failover. If one node fails, the VIP is reassigned to another active node in the cluster. |
| `odbNetworkId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the ODB network for the VM cluster. |
| `odbNetworkArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the ODB network associated with this VM cluster. |
| `percentProgress` | float | no |  | The amount of progress made on the current operation on the VM cluster, expressed as a percentage. |
| `computeModel` | [ComputeModel](shapes-1.md#computemodel) | no |  | The OCI model compute model used when you create or clone an instance: ECPU or OCPU. An ECPU is an abstracted measure of compute resources. ECPUs are based on the number of cores elastically allocated from a pool of compute and storage servers. An OCPU is a legacy physical measure of compute resources. OCPUs are based on the physical core of a processor with hyper-threading enabled. |
| `iamRoles` | list<[IamRole](shapes-2.md#iamrole)> | no |  | The Amazon Web Services Identity and Access Management (IAM) service roles associated with the VM cluster. |

### CloudVmClusterSummary

- Kind: structure
- Information about a VM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudVmClusterId` | string | yes | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the VM cluster. |
| `displayName` | string | no |  | The user-friendly name for the VM cluster. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the VM cluster. |
| `statusReason` | string | no |  | Additional information about the status of the VM cluster. |
| `cloudVmClusterArn` | string | no |  | The Amazon Resource Name (ARN) of the VM cluster. |
| `cloudExadataInfrastructureId` | string | no |  | The unique identifier of the Exadata infrastructure that this VM cluster belongs to. |
| `cloudExadataInfrastructureArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exadata infrastructure that this VM cluster belongs to. |
| `exascaleDbStorageVaultId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Exascale storage vault that the VM cluster uses. This value is present only for VM clusters that use an Exascale storage vault. |
| `exascaleDbStorageVaultArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exascale storage vault that the VM cluster uses. This value is present only for VM clusters that use an Exascale storage vault. |
| `storageManagementType` | [StorageManagementType](shapes-2.md#storagemanagementtype) | no |  | The type of storage management for the VM cluster. A value of `ASM` indicates Oracle Automatic Storage Management, and `EXASCALE` indicates Exascale storage. |
| `vmFileSystemStorageType` | [VmStorageType](shapes-2.md#vmstoragetype) | no |  | The type of storage that the VM cluster uses for its VM file systems. |
| `vmBackupStorageType` | [VmStorageType](shapes-2.md#vmstoragetype) | no |  | The type of storage that the VM cluster uses for VM backups. |
| `fileSystemConfigurationDetails` | list<[FileSystemConfigurationDetails](shapes-1.md#filesystemconfigurationdetails)> | no |  | The list of file system configurations for the VM cluster. |
| `clusterName` | string | no |  | The name of the Grid Infrastructure (GI) cluster. |
| `cpuCoreCount` | integer | no |  | The number of CPU cores enabled on the VM cluster. |
| `dataCollectionOptions` | [DataCollectionOptions](shapes-1.md#datacollectionoptions) | no |  |  |
| `dataStorageSizeInTBs` | double | no |  | The size of the data disk group, in terabytes (TB), that's allocated for the VM cluster. |
| `dbNodeStorageSizeInGBs` | integer | no |  | The amount of local node storage, in gigabytes (GB), that's allocated for the VM cluster. |
| `dbServers` | list<string> | no | length 1..1024 | The list of database servers for the VM cluster. |
| `diskRedundancy` | [DiskRedundancy](shapes-1.md#diskredundancy) | no |  | The type of redundancy configured for the VM cluster. `NORMAL` is 2-way redundancy. `HIGH` is 3-way redundancy. |
| `giVersion` | string | no |  | The software version of the Oracle Grid Infrastructure (GI) for the VM cluster. |
| `hostname` | string | no |  | The host name for the VM cluster. |
| `iormConfigCache` | [ExadataIormConfig](shapes-1.md#exadataiormconfig) | no |  |  |
| `isLocalBackupEnabled` | boolean | no |  | Indicates whether database backups to local Exadata storage is enabled for the VM cluster. |
| `isSparseDiskgroupEnabled` | boolean | no |  | Indicates whether the VM cluster is configured with a sparse disk group. |
| `lastUpdateHistoryEntryId` | string | no |  | The Oracle Cloud ID (OCID) of the last maintenance update history entry. |
| `licenseModel` | [LicenseModel](shapes-1.md#licensemodel) | no |  | The Oracle license model applied to the VM cluster. |
| `listenerPort` | integer | no |  | The port number configured for the listener on the VM cluster. |
| `memorySizeInGBs` | integer | no |  | The amount of memory, in gigabytes (GB), that's allocated for the VM cluster. |
| `nodeCount` | integer | no |  | The number of nodes in the VM cluster. |
| `ocid` | string | no |  | The OCID of the VM cluster. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor for the VM cluster. |
| `ociUrl` | string | no |  | The HTTPS link to the VM cluster in OCI. |
| `domain` | string | no |  | The domain of the VM cluster. |
| `scanDnsName` | string | no |  | The fully qualified domain name (FQDN) of the DNS record for the Single Client Access Name (SCAN) IP addresses that are associated with the VM cluster. |
| `scanDnsRecordId` | string | no |  | The OCID of the DNS record for the SCAN IP addresses that are associated with the VM cluster. |
| `scanIpIds` | list<string> | no | length 1..1024 | The OCID of the SCAN IP addresses that are associated with the VM cluster. |
| `shape` | string | no |  | The hardware model name of the Exadata infrastructure that's running the VM cluster. |
| `sshPublicKeys` | list<string> | no |  | The public key portion of one or more key pairs used for SSH access to the VM cluster. |
| `storageSizeInGBs` | integer | no |  | The amount of local node storage, in gigabytes (GB), that's allocated to the VM cluster. |
| `systemVersion` | string | no |  | The operating system version of the image chosen for the VM cluster. |
| `createdAt` | timestamp | no |  | The date and time when the VM cluster was created. |
| `timeZone` | string | no |  | The time zone of the VM cluster. |
| `vipIds` | list<string> | no | length 1..1024 | The virtual IP (VIP) addresses that are associated with the VM cluster. Oracle's Cluster Ready Services (CRS) creates and maintains one VIP address for each node in the VM cluster to enable failover. If one node fails, the VIP is reassigned to another active node in the cluster. |
| `odbNetworkId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the ODB network for the VM cluster. |
| `odbNetworkArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the ODB network associated with this VM cluster. |
| `percentProgress` | float | no |  | The amount of progress made on the current operation on the VM cluster, expressed as a percentage. |
| `computeModel` | [ComputeModel](shapes-1.md#computemodel) | no |  | The OCI model compute model used when you create or clone an instance: ECPU or OCPU. An ECPU is an abstracted measure of compute resources. ECPUs are based on the number of cores elastically allocated from a pool of compute and storage servers. An OCPU is a legacy physical measure of compute resources. OCPUs are based on the physical core of a processor with hyper-threading enabled. |
| `iamRoles` | list<[IamRole](shapes-2.md#iamrole)> | no |  | The Amazon Web Services Identity and Access Management (IAM) service roles associated with the VM cluster in the summary information. |

### DbServerSummary

- Kind: structure
- Information about a database server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbServerId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the database server. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the database server. |
| `statusReason` | string | no |  | Additional information about the status of the database server. |
| `cpuCoreCount` | integer | no |  | The number of CPU cores enabled on the database server. |
| `dbNodeStorageSizeInGBs` | integer | no |  | The amount of local node storage, in gigabytes (GB), that's allocated on the database server. |
| `dbServerPatchingDetails` | [DbServerPatchingDetails](shapes-1.md#dbserverpatchingdetails) | no |  |  |
| `displayName` | string | no |  | The user-friendly name of the database server. The name doesn't need to be unique. |
| `exadataInfrastructureId` | string | no |  | The ID of the Exadata infrastructure that hosts the database server. |
| `ocid` | string | no |  | The OCID of the database server. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor for the database server. |
| `maxCpuCount` | integer | no |  | The total number of CPU cores available on the database server. |
| `maxDbNodeStorageInGBs` | integer | no |  | The total amount of local node storage, in gigabytes (GB), that's available on the database server. |
| `maxMemoryInGBs` | integer | no |  | The total amount of memory, in gigabytes (GB), that's available on the database server. |
| `memorySizeInGBs` | integer | no |  | The amount of memory, in gigabytes (GB), that's allocated on the database server. |
| `shape` | string | no |  | The hardware system model of the Exadata infrastructure that the database server is hosted on. The shape determines the amount of CPU, storage, and memory resources available. |
| `createdAt` | timestamp | no |  | The date and time when the database server was created. |
| `vmClusterIds` | list<string> | no | length 1..1024 | The IDs of the VM clusters that are associated with the database server. |
| `computeModel` | [ComputeModel](shapes-1.md#computemodel) | no |  | The OCI model compute model used when you create or clone an instance: ECPU or OCPU. An ECPU is an abstracted measure of compute resources. ECPUs are based on the number of cores elastically allocated from a pool of compute and storage servers. An OCPU is a legacy physical measure of compute resources. OCPUs are based on the physical core of a processor with hyper-threading enabled. |
| `autonomousVmClusterIds` | list<string> | no | length 1..1024 | A list of identifiers for the Autonomous VM clusters. |
| `autonomousVirtualMachineIds` | list<string> | no | length 1..1024 | A list of unique identifiers for the Autonomous VMs. |

### DbSystemShapeSummary

- Kind: structure
- Information about a hardware system model (shape) that's available for an Exadata infrastructure. The shape determines resources, such as CPU cores, memory, and storage, to allocate to the Exadata infrastructure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `availableCoreCount` | integer | no |  | The maximum number of CPU cores that can be enabled for the shape. |
| `availableCoreCountPerNode` | integer | no |  | The maximum number of CPU cores per DB node that can be enabled for the shape. |
| `availableDataStorageInTBs` | integer | no |  | The maximum amount of data storage, in terabytes (TB), that can be enabled for the shape. |
| `availableDataStoragePerServerInTBs` | integer | no |  | The maximum amount of data storage, in terabytes (TB), that's available per storage server for the shape. |
| `availableDbNodePerNodeInGBs` | integer | no |  | The maximum amount of DB node storage, in gigabytes (GB), that's available per DB node for the shape. |
| `availableDbNodeStorageInGBs` | integer | no |  | The maximum amount of DB node storage, in gigabytes (GB), that can be enabled for the shape. |
| `availableMemoryInGBs` | integer | no |  | The maximum amount of memory, in gigabytes (GB), that can be enabled for the shape. |
| `availableMemoryPerNodeInGBs` | integer | no |  | The maximum amount of memory, in gigabytes (GB), that's available per DB node for the shape. |
| `coreCountIncrement` | integer | no |  | The discrete number by which the CPU core count for the shape can be increased or decreased. |
| `maxStorageCount` | integer | no |  | The maximum number of Exadata storage servers that's available for the shape. |
| `maximumNodeCount` | integer | no |  | The maximum number of compute servers that is available for the shape. |
| `minCoreCountPerNode` | integer | no |  | The minimum number of CPU cores that can be enabled per node for the shape. |
| `minDataStorageInTBs` | integer | no |  | The minimum amount of data storage, in terabytes (TB), that must be allocated for the shape. |
| `minDbNodeStoragePerNodeInGBs` | integer | no |  | The minimum amount of DB node storage, in gigabytes (GB), that must be allocated per DB node for the shape. |
| `minMemoryPerNodeInGBs` | integer | no |  | The minimum amount of memory, in gigabytes (GB), that must be allocated per DB node for the shape. |
| `minStorageCount` | integer | no |  | The minimum number of Exadata storage servers that are available for the shape. |
| `minimumCoreCount` | integer | no |  | The minimum number of CPU cores that can be enabled for the shape. |
| `minimumNodeCount` | integer | no |  | The minimum number of compute servers that are available for the shape. |
| `runtimeMinimumCoreCount` | integer | no |  | The runtime minimum number of CPU cores that can be enabled for the shape. |
| `shapeFamily` | string | no |  | The family of the shape. |
| `shapeType` | [ShapeType](shapes-2.md#shapetype) | no |  | The shape type. This property is determined by the CPU hardware. |
| `shapeAttributes` | list<[ShapeAttribute](shapes-2.md#shapeattribute)> | no |  | If provided and applicable, return DB System shape parameters based on the shape attribute provided. |
| `name` | string | no |  | The name of the shape. |
| `computeModel` | [ComputeModel](shapes-1.md#computemodel) | no |  | The OCI model compute model used when you create or clone an instance: ECPU or OCPU. An ECPU is an abstracted measure of compute resources. ECPUs are based on the number of cores elastically allocated from a pool of compute and storage servers. An OCPU is a legacy physical measure of compute resources. OCPUs are based on the physical core of a processor with hyper-threading enabled. |
| `areServerTypesSupported` | boolean | no |  | Indicates whether the hardware system model supports configurable database and server storage types. |

### ExadbVmCluster

- Kind: structure
- Information about an Exascale VM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exadbVmClusterId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Exascale VM cluster. |
| `clusterName` | string | no | length 1..11; pattern `^[a-zA-Z][a-zA-Z0-9-]*$` | The name of the Grid Infrastructure (GI) cluster. |
| `createdAt` | timestamp | no |  | The date and time when the Exascale VM cluster was created. |
| `dataCollectionOptions` | [DataCollectionOptions](shapes-1.md#datacollectionoptions) | no |  | The set of diagnostic collection options enabled for the Exascale VM cluster. |
| `displayName` | string | no | length 1..255; pattern `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$` | The user-friendly name for the Exascale VM cluster. |
| `domain` | string | no |  | The domain of the Exascale VM cluster. |
| `enabledEcpuCount` | integer | no |  | The number of elastic compute processing units (ECPUs) enabled on the Exascale VM cluster. |
| `exadbVmClusterArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exascale VM cluster. |
| `exascaleDbStorageVaultArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exascale storage vault associated with this Exascale VM cluster. |
| `exascaleDbStorageVaultId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Exascale storage vault associated with this Exascale VM cluster. |
| `giVersion` | string | no |  | The software version of the Oracle Grid Infrastructure (GI) for the Exascale VM cluster. |
| `gridImageId` | string | no |  | The Grid Infrastructure software image ID for the Exascale VM cluster. |
| `gridImageType` | [GridImageType](shapes-1.md#gridimagetype) | no |  | The type of Grid Infrastructure image for the Exascale VM cluster. |
| `hostname` | string | no | length 1..12; pattern `^[a-zA-Z][a-zA-Z0-9-]*[a-zA-Z0-9]$` | The host name for the Exascale VM cluster. |
| `iamRoles` | list<[IamRole](shapes-2.md#iamrole)> | no |  | The Amazon Web Services Identity and Access Management (IAM) service roles associated with the Exascale VM cluster. |
| `iormConfigCache` | [ExadataIormConfig](shapes-1.md#exadataiormconfig) | no |  | The I/O Resource Management (IORM) configuration cache details for the Exascale VM cluster. |
| `lastUpdateHistoryEntryId` | string | no |  | The Oracle Cloud ID (OCID) of the last maintenance update history entry. |
| `licenseModel` | [LicenseModel](shapes-1.md#licensemodel) | no |  | The Oracle license model applied to the Exascale VM cluster. |
| `listenerPort` | integer | no |  | The port number configured for the listener on the Exascale VM cluster. |
| `memorySizeInGBs` | integer | no |  | The amount of memory, in gigabytes (GB), that's allocated for the Exascale VM cluster. |
| `nodeCount` | integer | no |  | The number of nodes in the Exascale VM cluster. |
| `ocid` | string | no |  | The OCID of the Exascale VM cluster. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor for the Exascale VM cluster. |
| `ociUrl` | string | no |  | The HTTPS link to the Exascale VM cluster in Oracle Cloud Infrastructure (OCI). |
| `odbNetworkArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the ODB network associated with this Exascale VM cluster. |
| `odbNetworkId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the ODB network for the Exascale VM cluster. |
| `percentProgress` | float | no |  | The amount of progress made on the current operation on the Exascale VM cluster, expressed as a percentage. |
| `scanDnsName` | string | no |  | The fully qualified domain name (FQDN) of the DNS record for the Single Client Access Name (SCAN) IP addresses that are associated with the Exascale VM cluster. |
| `scanDnsRecordId` | string | no |  | The OCID of the DNS record for the SCAN IP addresses that are associated with the Exascale VM cluster. |
| `scanIpIds` | list<string> | no | length 1..1024 | The OCID of the SCAN IP addresses that are associated with the Exascale VM cluster. |
| `scanListenerPortTcp` | integer | no |  | The port number for TCP connections to the Single Client Access Name (SCAN) listener for the Exascale VM cluster. |
| `scanListenerPortTcpSsl` | integer | no |  | Reserved for future use. |
| `shape` | string | no |  | The hardware model name of the Exadata infrastructure that's running the Exascale VM cluster. |
| `shapeAttribute` | [ShapeAttribute](shapes-2.md#shapeattribute) | no |  | The shape attribute for the Exascale VM cluster. |
| `snapshotFileSystemStorage` | [ExadbVmClusterStorageDetails](shapes-1.md#exadbvmclusterstoragedetails) | no |  | The snapshot file system storage details for the Exascale VM cluster. |
| `sshPublicKeys` | list<string> | no | length 1..1024 | The public key portion of one or more key pairs used for SSH access to the Exascale VM cluster. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the Exascale VM cluster. |
| `statusReason` | string | no |  | Additional information about the status of the Exascale VM cluster. |
| `systemVersion` | string | no |  | The operating system version of the image chosen for the Exascale VM cluster. |
| `timeZone` | string | no |  | The time zone of the Exascale VM cluster. |
| `totalEcpuCount` | integer | no |  | The total number of ECPUs for the Exascale VM cluster. |
| `totalFileSystemStorage` | [ExadbVmClusterStorageDetails](shapes-1.md#exadbvmclusterstoragedetails) | no |  | The total file system storage details for the Exascale VM cluster. |
| `vipIds` | list<string> | no | length 1..1024 | The virtual IP (VIP) addresses associated with the Exascale VM cluster. One VIP address is assigned per node to support failover. If a node fails, its VIP is reassigned to another active node in the cluster. |
| `vmFileSystemStorage` | [ExadbVmClusterStorageDetails](shapes-1.md#exadbvmclusterstoragedetails) | no |  | The VM file system storage details for the Exascale VM cluster. |

### ExadbVmClusterSummary

- Kind: structure
- Summary information about an Exascale VM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exadbVmClusterId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Exascale VM cluster. |
| `clusterName` | string | no | length 1..11; pattern `^[a-zA-Z][a-zA-Z0-9-]*$` | The name of the Grid Infrastructure (GI) cluster. |
| `createdAt` | timestamp | no |  | The date and time when the Exascale VM cluster was created. |
| `dataCollectionOptions` | [DataCollectionOptions](shapes-1.md#datacollectionoptions) | no |  | The set of diagnostic collection options enabled for the Exascale VM cluster. |
| `displayName` | string | no | length 1..255; pattern `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$` | The user-friendly name for the Exascale VM cluster. |
| `domain` | string | no |  | The domain of the Exascale VM cluster. |
| `enabledEcpuCount` | integer | no |  | The number of elastic compute processing units (ECPUs) enabled on the Exascale VM cluster. |
| `exadbVmClusterArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exascale VM cluster. |
| `exascaleDbStorageVaultArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exascale storage vault associated with this Exascale VM cluster. |
| `exascaleDbStorageVaultId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Exascale storage vault associated with this Exascale VM cluster. |
| `giVersion` | string | no |  | The software version of the Oracle Grid Infrastructure (GI) for the Exascale VM cluster. |
| `gridImageId` | string | no |  | The Grid Infrastructure software image ID for the Exascale VM cluster. |
| `gridImageType` | [GridImageType](shapes-1.md#gridimagetype) | no |  | The type of Grid Infrastructure image for the Exascale VM cluster. |
| `hostname` | string | no | length 1..12; pattern `^[a-zA-Z][a-zA-Z0-9-]*[a-zA-Z0-9]$` | The host name for the Exascale VM cluster. |
| `iamRoles` | list<[IamRole](shapes-2.md#iamrole)> | no |  | The Amazon Web Services Identity and Access Management (IAM) service roles associated with the Exascale VM cluster. |
| `iormConfigCache` | [ExadataIormConfig](shapes-1.md#exadataiormconfig) | no |  | The I/O Resource Management (IORM) configuration cache details for the Exascale VM cluster. |
| `lastUpdateHistoryEntryId` | string | no |  | The Oracle Cloud ID (OCID) of the last maintenance update history entry. |
| `licenseModel` | [LicenseModel](shapes-1.md#licensemodel) | no |  | The Oracle license model applied to the Exascale VM cluster. |
| `listenerPort` | integer | no |  | The port number configured for the listener on the Exascale VM cluster. |
| `memorySizeInGBs` | integer | no |  | The amount of memory, in gigabytes (GB), that's allocated for the Exascale VM cluster. |
| `nodeCount` | integer | no |  | The number of nodes in the Exascale VM cluster. |
| `ocid` | string | no |  | The OCID of the Exascale VM cluster. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor for the Exascale VM cluster. |
| `ociUrl` | string | no |  | The HTTPS link to the Exascale VM cluster in Oracle Cloud Infrastructure (OCI). |
| `odbNetworkArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the ODB network associated with this Exascale VM cluster. |
| `odbNetworkId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the ODB network for the Exascale VM cluster. |
| `percentProgress` | float | no |  | The amount of progress made on the current operation on the Exascale VM cluster, expressed as a percentage. |
| `scanDnsName` | string | no |  | The fully qualified domain name (FQDN) of the DNS record for the Single Client Access Name (SCAN) IP addresses that are associated with the Exascale VM cluster. |
| `scanDnsRecordId` | string | no |  | The OCID of the DNS record for the SCAN IP addresses that are associated with the Exascale VM cluster. |
| `scanIpIds` | list<string> | no | length 1..1024 | The OCID of the SCAN IP addresses that are associated with the Exascale VM cluster. |
| `scanListenerPortTcp` | integer | no |  | The port number for TCP connections to the Single Client Access Name (SCAN) listener for the Exascale VM cluster. |
| `scanListenerPortTcpSsl` | integer | no |  | Reserved for future use. |
| `shape` | string | no |  | The hardware model name of the Exadata infrastructure that's running the Exascale VM cluster. |
| `shapeAttribute` | [ShapeAttribute](shapes-2.md#shapeattribute) | no |  | The shape attribute for the Exascale VM cluster. |
| `snapshotFileSystemStorage` | [ExadbVmClusterStorageDetails](shapes-1.md#exadbvmclusterstoragedetails) | no |  | The snapshot file system storage details for the Exascale VM cluster. |
| `sshPublicKeys` | list<string> | no | length 1..1024 | The public key portion of one or more key pairs used for SSH access to the Exascale VM cluster. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the Exascale VM cluster. |
| `statusReason` | string | no |  | Additional information about the status of the Exascale VM cluster. |
| `systemVersion` | string | no |  | The operating system version of the image chosen for the Exascale VM cluster. |
| `timeZone` | string | no |  | The time zone of the Exascale VM cluster. |
| `totalEcpuCount` | integer | no |  | The total number of ECPUs for the Exascale VM cluster. |
| `totalFileSystemStorage` | [ExadbVmClusterStorageDetails](shapes-1.md#exadbvmclusterstoragedetails) | no |  | The total file system storage details for the Exascale VM cluster. |
| `vipIds` | list<string> | no | length 1..1024 | The virtual IP (VIP) addresses associated with the Exascale VM cluster. One VIP address is assigned per node to support failover. If a node fails, its VIP is reassigned to another active node in the cluster. |
| `vmFileSystemStorage` | [ExadbVmClusterStorageDetails](shapes-1.md#exadbvmclusterstoragedetails) | no |  | The VM file system storage details for the Exascale VM cluster. |

### ExascaleDbStorageVault

- Kind: structure
- Information about an Exascale storage vault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exascaleDbStorageVaultId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Exascale storage vault. |
| `additionalFlashCacheInPercent` | integer | no |  | The additional flash cache percentage for the Exascale storage vault. |
| `attachedShapeAttributes` | list<[ShapeAttribute](shapes-2.md#shapeattribute)> | no |  | The list of shape attributes attached to the Exascale storage vault. |
| `autoscaleLimitInGBs` | integer | no |  | The autoscale limit in gigabytes (GB) for the Exascale storage vault. |
| `availabilityZone` | string | no |  | The Availability Zone for the Exascale storage vault. |
| `availabilityZoneId` | string | no |  | The Availability Zone ID for the Exascale storage vault. |
| `cloudExadataInfrastructureArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exadata infrastructure that hosts the Exascale storage vault. This value is present only for vaults on dedicated Exadata infrastructure. |
| `cloudExadataInfrastructureId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Exadata infrastructure that hosts the Exascale storage vault. This value is present only for vaults on dedicated Exadata infrastructure. |
| `createdAt` | timestamp | no |  | The date and time when the Exascale storage vault was created. |
| `description` | string | no |  | The description of the Exascale storage vault. |
| `displayName` | string | no |  | The user-friendly name for the Exascale storage vault. |
| `vmClusterArns` | list<string> | no |  | The list of Amazon Resource Names (ARNs) of the VM clusters associated with this Exascale storage vault. |
| `vmClusterCount` | integer | no |  | The number of VM clusters associated with this Exascale storage vault. |
| `vmClusterIds` | list<string> | no |  | The list of unique identifiers of the VM clusters associated with this Exascale storage vault. |
| `exascaleDbStorageVaultArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exascale storage vault. |
| `highCapacityDatabaseStorage` | [ExascaleDbStorageDetails](shapes-1.md#exascaledbstoragedetails) | no |  | The high-capacity database storage details for the Exascale storage vault. |
| `isAutoscaleEnabled` | boolean | no |  | Specifies whether autoscaling is enabled for the Exascale storage vault. |
| `ocid` | string | no |  | The OCID of the Exascale storage vault. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor for the Exascale storage vault. |
| `ociUrl` | string | no |  | The HTTPS link to the Exascale storage vault in Oracle Cloud Infrastructure (OCI). |
| `percentProgress` | float | no |  | The amount of progress made on the current operation on the Exascale storage vault, expressed as a percentage. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the Exascale storage vault. |
| `statusReason` | string | no |  | Additional information about the status of the Exascale storage vault. |
| `timeZone` | string | no |  | The time zone of the Exascale storage vault. |
| `vaultType` | [ExascaleDbStorageVaultType](shapes-1.md#exascaledbstoragevaulttype) | no |  | The type of infrastructure that hosts the Exascale storage vault. |

### ExascaleDbStorageVaultSummary

- Kind: structure
- Summary information about an Exascale storage vault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exascaleDbStorageVaultId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Exascale storage vault. |
| `additionalFlashCacheInPercent` | integer | no |  | The additional flash cache percentage for the Exascale storage vault. |
| `attachedShapeAttributes` | list<[ShapeAttribute](shapes-2.md#shapeattribute)> | no |  | The list of shape attributes attached to the Exascale storage vault. |
| `autoscaleLimitInGBs` | integer | no |  | The autoscale limit in gigabytes (GB) for the Exascale storage vault. |
| `availabilityZone` | string | no |  | The Availability Zone for the Exascale storage vault. |
| `availabilityZoneId` | string | no |  | The Availability Zone ID for the Exascale storage vault. |
| `cloudExadataInfrastructureArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exadata infrastructure that hosts the Exascale storage vault. This value is present only for vaults on dedicated Exadata infrastructure. |
| `cloudExadataInfrastructureId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Exadata infrastructure that hosts the Exascale storage vault. This value is present only for vaults on dedicated Exadata infrastructure. |
| `createdAt` | timestamp | no |  | The date and time when the Exascale storage vault was created. |
| `description` | string | no |  | The description of the Exascale storage vault. |
| `displayName` | string | no |  | The user-friendly name for the Exascale storage vault. |
| `vmClusterArns` | list<string> | no |  | The list of Amazon Resource Names (ARNs) of the VM clusters associated with this Exascale storage vault. |
| `vmClusterCount` | integer | no |  | The number of VM clusters associated with this Exascale storage vault. |
| `vmClusterIds` | list<string> | no |  | The list of unique identifiers of the VM clusters associated with this Exascale storage vault. |
| `exascaleDbStorageVaultArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the Exascale storage vault. |
| `highCapacityDatabaseStorage` | [ExascaleDbStorageDetails](shapes-1.md#exascaledbstoragedetails) | no |  | The high-capacity database storage details for the Exascale storage vault. |
| `isAutoscaleEnabled` | boolean | no |  | Specifies whether autoscaling is enabled for the Exascale storage vault. |
| `ocid` | string | no |  | The OCID of the Exascale storage vault. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor for the Exascale storage vault. |
| `ociUrl` | string | no |  | The HTTPS link to the Exascale storage vault in Oracle Cloud Infrastructure (OCI). |
| `percentProgress` | float | no |  | The amount of progress made on the current operation on the Exascale storage vault, expressed as a percentage. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the Exascale storage vault. |
| `statusReason` | string | no |  | Additional information about the status of the Exascale storage vault. |
| `timeZone` | string | no |  | The time zone of the Exascale storage vault. |
| `vaultType` | [ExascaleDbStorageVaultType](shapes-1.md#exascaledbstoragevaulttype) | no |  | The type of infrastructure that hosts the Exascale storage vault. |

### IamRole

- Kind: structure
- Information about an Amazon Web Services Identity and Access Management (IAM) service role associated with a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iamRoleArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) service role. |
| `status` | [IamRoleStatus](shapes-1.md#iamrolestatus) | no |  | The current status of the Amazon Web Services Identity and Access Management (IAM) service role. |
| `statusReason` | string | no |  | Additional information about the current status of the Amazon Web Services Identity and Access Management (IAM) service role, if applicable. |
| `awsIntegration` | [SupportedAwsIntegration](shapes-2.md#supportedawsintegration) | no |  | The Amazon Web Services integration configuration settings for the Amazon Web Services Identity and Access Management (IAM) service role. |

### ManagedServices

- Kind: structure
- The managed services configuration for the ODB network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceNetworkArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the service network. |
| `resourceGatewayArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the resource gateway. |
| `managedServicesIpv4Cidrs` | list<string> | no | length 1..1024 | The IPv4 CIDR blocks for the managed services. |
| `serviceNetworkEndpoint` | [ServiceNetworkEndpoint](shapes-2.md#servicenetworkendpoint) | no |  | The service network endpoint configuration. |
| `managedS3BackupAccess` | [ManagedS3BackupAccess](shapes-1.md#manageds3backupaccess) | no |  | The managed Amazon S3 backup access configuration. |
| `zeroEtlAccess` | [ZeroEtlAccess](shapes-2.md#zeroetlaccess) | no |  | The Zero-ETL access configuration. |
| `s3Access` | [S3Access](shapes-2.md#s3access) | no |  | The Amazon S3 access configuration. |
| `stsAccess` | [StsAccess](shapes-2.md#stsaccess) | no |  | The Amazon Web Services Security Token Service (STS) access configuration. |
| `kmsAccess` | [KmsAccess](shapes-1.md#kmsaccess) | no |  | The Amazon Web Services Key Management Service (KMS) access configuration. |
| `crossRegionS3RestoreSourcesAccess` | list<[CrossRegionS3RestoreSourcesAccess](shapes-1.md#crossregions3restoresourcesaccess)> | no |  | The access configuration for the cross-Region Amazon S3 database restore source. |

### OciIdentityDomain

- Kind: structure
- Information about an Oracle Cloud Infrastructure (OCI) identity domain configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ociIdentityDomainId` | string | no |  | The unique identifier of the OCI identity domain. |
| `ociIdentityDomainResourceUrl` | string | no |  | The resource URL for accessing the OCI identity domain. |
| `ociIdentityDomainUrl` | string | no |  | The URL of the OCI identity domain. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the OCI identity domain. |
| `statusReason` | string | no |  | Additional information about the current status of the OCI identity domain, if applicable. |
| `accountSetupCloudFormationUrl` | string | no |  | The Amazon Web Services CloudFormation URL for setting up the account integration with the OCI identity domain. |

### OdbNetwork

- Kind: structure
- Information about an ODB network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `odbNetworkId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the ODB network. |
| `displayName` | string | no |  | The user-friendly name of the ODB network. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the ODB network. |
| `statusReason` | string | no |  | Additional information about the current status of the ODB network. |
| `odbNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the ODB network. |
| `availabilityZone` | string | no | length 1..255 | The Amazon Web Services Availability Zone (AZ) where the ODB network is located. |
| `availabilityZoneId` | string | no | length 1..255 | The AZ ID of the AZ where the ODB network is located. |
| `clientSubnetCidr` | string | no | length 1..255 | The CIDR range of the client subnet in the ODB network. |
| `backupSubnetCidr` | string | no | length 1..255 | The CIDR range of the backup subnet in the ODB network. |
| `customDomainName` | string | no | length 1..255 | The domain name for the resources in the ODB network. |
| `defaultDnsPrefix` | string | no | length 1..255 | The DNS prefix to the default DNS domain name. The default DNS domain name is oraclevcn.com. |
| `peeredCidrs` | list<string> | no | length 1..1024 | The list of CIDR ranges from the peered VPC that are allowed access to the ODB network. |
| `ociNetworkAnchorId` | string | no | length 1..255 | The unique identifier of the OCI network anchor for the ODB network. |
| `ociNetworkAnchorUrl` | string | no |  | The URL of the OCI network anchor for the ODB network. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor that's associated with the ODB network. |
| `ociVcnId` | string | no | length 1..255 | The Oracle Cloud ID (OCID) for the Virtual Cloud Network (VCN) that's associated with the ODB network. |
| `ociVcnUrl` | string | no |  | The URL for the VCN that's associated with the ODB network. |
| `ociDnsForwardingConfigs` | list<[OciDnsForwardingConfig](shapes-1.md#ocidnsforwardingconfig)> | no |  | The DNS resolver endpoint in OCI for forwarding DNS queries for the ociPrivateZone domain. |
| `createdAt` | timestamp | no |  | The date and time when the ODB network was created. |
| `percentProgress` | float | no |  | The amount of progress made on the current operation on the ODB network, expressed as a percentage. |
| `managedServices` | [ManagedServices](shapes-2.md#managedservices) | no |  | The managed services configuration for the ODB network. |
| `ec2PlacementGroupIds` | list<string> | no |  | The list of EC2 Placement Group IDs associated with your ODB network. |

### OdbNetworkSummary

- Kind: structure
- Information about an ODB network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `odbNetworkId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the ODB network. |
| `displayName` | string | no |  | The user-friendly name of the ODB network. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the ODB network. |
| `statusReason` | string | no |  | Additional information about the current status of the ODB network. |
| `odbNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the ODB network. |
| `availabilityZone` | string | no | length 1..255 | The Amazon Web Services Availability Zone (AZ) where the ODB network is located. |
| `availabilityZoneId` | string | no | length 1..255 | The AZ ID of the AZ where the ODB network is located. |
| `clientSubnetCidr` | string | no | length 1..255 | The CIDR range of the client subnet in the ODB network. |
| `backupSubnetCidr` | string | no | length 1..255 | The CIDR range of the backup subnet in the ODB network. |
| `customDomainName` | string | no | length 1..255 | The domain name for the resources in the ODB network. |
| `defaultDnsPrefix` | string | no | length 1..255 | The DNS prefix to the default DNS domain name. The default DNS domain name is oraclevcn.com. |
| `peeredCidrs` | list<string> | no | length 1..1024 | The list of CIDR ranges from the peered VPC that are allowed access to the ODB network. |
| `ociNetworkAnchorId` | string | no | length 1..255 | The unique identifier of the OCI network anchor for the ODB network. |
| `ociNetworkAnchorUrl` | string | no |  | The URL of the OCI network anchor for the ODB network. |
| `ociResourceAnchorName` | string | no |  | The name of the OCI resource anchor associated with the ODB network. |
| `ociVcnId` | string | no | length 1..255 | The Oracle Cloud ID (OCID) for the Virtual Cloud Network (VCN) associated with the ODB network. |
| `ociVcnUrl` | string | no |  | The URL for the VCN that's associated with the ODB network. |
| `ociDnsForwardingConfigs` | list<[OciDnsForwardingConfig](shapes-1.md#ocidnsforwardingconfig)> | no |  | The DNS resolver endpoint in OCI for forwarding DNS queries for the ociPrivateZone domain. |
| `createdAt` | timestamp | no |  | The date and time when the ODB network was created. |
| `percentProgress` | float | no |  | The amount of progress made on the current operation on the ODB network, expressed as a percentage. |
| `managedServices` | [ManagedServices](shapes-2.md#managedservices) | no |  | The managed services configuration for the ODB network. |
| `ec2PlacementGroupIds` | list<string> | no |  | The list of EC2 Placement Group IDs associated with your ODB network. |

### OdbPeeringConnection

- Kind: structure
- A peering connection between an ODB network and either another ODB network or a customer-owned VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `odbPeeringConnectionId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the ODB peering connection. A sample ID is `odbpcx-abcdefgh12345678`. |
| `displayName` | string | no |  | The display name of the ODB peering connection. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The status of the ODB peering connection. |
| `statusReason` | string | no |  | The reason for the current status of the ODB peering connection. |
| `odbPeeringConnectionArn` | string | no |  | The Amazon Resource Name (ARN) of the ODB peering connection.<br>Example: `arn:aws:odb:us-east-1:123456789012:odb-peering-connection/odbpcx-abcdefgh12345678` |
| `odbNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the ODB network that initiated the peering connection. |
| `peerNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the peer network. |
| `odbPeeringConnectionType` | string | no |  | The type of the ODB peering connection.<br>Valid Values: `ODB-VPC \| ODB-ODB` |
| `peerNetworkCidrs` | list<string> | no |  | The CIDR blocks associated with the peering connection. These CIDR blocks define the IP address ranges that can communicate through the peering connection. |
| `createdAt` | timestamp | no |  | The timestamp when the ODB peering connection was created. |
| `percentProgress` | float | no |  | The percentage progress of the ODB peering connection creation or deletion. |

### OdbPeeringConnectionSummary

- Kind: structure
- A summary of an ODB peering connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `odbPeeringConnectionId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the ODB peering connection. A sample ID is `odbpcx-abcdefgh12345678`. |
| `displayName` | string | no |  | The display name of the ODB peering connection. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The status of the ODB peering connection. |
| `statusReason` | string | no |  | The reason for the current status of the ODB peering connection. |
| `odbPeeringConnectionArn` | string | no |  | The Amazon Resource Name (ARN) of the ODB peering connection. |
| `odbNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the ODB network that initiated the peering connection. |
| `peerNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the peer network. |
| `odbPeeringConnectionType` | string | no |  | The type of the ODB peering connection.<br>Valid Values: `ODB-VPC \| ODB-ODB` |
| `peerNetworkCidrs` | list<string> | no |  | The CIDR blocks associated with the peering connection. These CIDR blocks define the IP address ranges that can communicate through the peering connection. |
| `createdAt` | timestamp | no |  | The timestamp when the ODB peering connection was created. |
| `percentProgress` | float | no |  | The percentage progress of the ODB peering connection creation or deletion. |

### RestoreFromBackupConfiguration

- Kind: structure
- The configuration for creating an Autonomous Database by restoring from a backup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseBackupId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Autonomous Database backup to restore from. |
| `cloneType` | [CloneType](shapes-1.md#clonetype) | yes |  | The type of clone to create from the backup. |
| `cloneTableSpaceList` | list<integer> | no |  | The list of tablespace identifiers to clone from the backup. |

### S3Access

- Kind: structure
- The configuration for Amazon S3 access from the ODB network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ManagedResourceStatus](shapes-1.md#managedresourcestatus) | no |  | The status of the Amazon S3 access. |
| `ipv4Addresses` | list<string> | no | length 1..1024 | The IPv4 addresses for the Amazon S3 access. |
| `domainName` | string | no |  | The domain name for the Amazon S3 access. |
| `s3PolicyDocument` | string | no |  | The endpoint policy for the Amazon S3 access. |

### ScheduledOperationDetails

- Kind: structure
- The scheduled start and stop times for an Autonomous Database on a specific day of the week.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dayOfWeek` | [DayOfWeek](shapes-1.md#dayofweek) | yes |  | The day of the week on which the scheduled operation occurs. |
| `scheduledStartTime` | string | no |  | The scheduled start time for the Autonomous Database, in UTC. |
| `scheduledStopTime` | string | no |  | The scheduled stop time for the Autonomous Database, in UTC. |

### ServiceNetworkEndpoint

- Kind: structure
- The configuration for a service network endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcEndpointId` | string | no |  | The identifier of the VPC endpoint. |
| `vpcEndpointType` | [VpcEndpointType](shapes-2.md#vpcendpointtype) | no |  | The type of the VPC endpoint. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded the service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier of the resource that exceeded the service quota. |
| `resourceType` | string | yes |  | The type of resource that exceeded the service quota. |
| `quotaCode` | string | yes |  | The unqiue identifier of the service quota that was exceeded. |

### ShapeAttribute

- Kind: enum

| Value | Description |
|---|---|
| `SMART_STORAGE` | Smart storage shape attribute. |
| `BLOCK_STORAGE` | Block storage shape attribute. |

### ShapeType

- Kind: enum

| Value | Description |
|---|---|
| `AMD` |  |
| `INTEL` |  |
| `INTEL_FLEX_X9` |  |
| `AMPERE_FLEX_A1` |  |

### SourceConfiguration

- Kind: union
- The configuration details for the source used to create an Autonomous Database. This is a union, so only one of the following members can be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `databaseClone` | [DatabaseCloneConfiguration](shapes-1.md#databasecloneconfiguration) | no |  | The configuration for creating the Autonomous Database as a clone of an existing database. |
| `restoreFromBackup` | [RestoreFromBackupConfiguration](shapes-2.md#restorefrombackupconfiguration) | no |  | The configuration for creating the Autonomous Database by restoring from a backup. |
| `pointInTimeRestore` | [PointInTimeRestoreConfiguration](shapes-1.md#pointintimerestoreconfiguration) | no |  | The configuration for creating the Autonomous Database by restoring to a point in time. |
| `crossRegionDataGuard` | [CrossRegionDataGuardConfiguration](shapes-1.md#crossregiondataguardconfiguration) | no |  | The configuration for creating the Autonomous Database as a cross-Region Oracle Data Guard peer. |
| `crossRegionDisasterRecovery` | [CrossRegionDisasterRecoveryConfiguration](shapes-1.md#crossregiondisasterrecoveryconfiguration) | no |  | The configuration for creating the Autonomous Database as a cross-Region disaster recovery peer. |
| `cloneToRefreshable` | [CloneToRefreshableConfiguration](shapes-1.md#clonetorefreshableconfiguration) | no |  | The configuration for creating the Autonomous Database as a refreshable clone. |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `DATABASE` |  |
| `BACKUP_FROM_ID` |  |
| `BACKUP_FROM_TIMESTAMP` |  |
| `CROSS_REGION_DATAGUARD` |  |
| `CROSS_REGION_DISASTER_RECOVERY` |  |
| `CLONE_TO_REFRESHABLE` |  |

### StandbyAllowlistedIpsSource

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `SEPARATE` |  |
| `NOT_APPLICABLE` |  |

### StorageManagementType

- Kind: enum

| Value | Description |
|---|---|
| `ASM` | Oracle Automatic Storage Management (ASM). |
| `EXASCALE` | Exascale storage. |

### StsAccess

- Kind: structure
- Configuration for Amazon Web Services Security Token Service (STS) access from the ODB network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ManagedResourceStatus](shapes-1.md#managedresourcestatus) | no |  | The current status of the Amazon Web Services Security Token Service (STS) access configuration. |
| `ipv4Addresses` | list<string> | no | length 1..1024 | The IPv4 addresses allowed for Amazon Web Services Security Token Service (STS) access. |
| `domainName` | string | no |  | The domain name for Amazon Web Services Security Token Service (STS) access configuration. |
| `stsPolicyDocument` | string | no |  | The Amazon Web Services Security Token Service (STS) policy document that defines permissions for token service usage. |

### SubscriptionError

- Kind: structure
- Information about an error that occurred during the subscription process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorMessage` | string | no |  | A human-readable message that describes the subscription error. |

### SupportedAwsIntegration

- Kind: enum

| Value | Description |
|---|---|
| `KmsTde` |  |

### SystemVersionSummary

- Kind: structure
- Information about the compatible system versions that can be used with a specific Exadata shape and Grid Infrastructure (GI) version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `giVersion` | string | no |  | The version of GI software. |
| `shape` | string | no |  | The Exadata hardware model. |
| `systemVersions` | list<string> | no | length 1..1024 | The Exadata system versions that are compatible with the specified Exadata shape and GI version. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request after being throttled. |

### TransportableTablespace

- Kind: structure
- The transportable tablespace configuration used when creating an Autonomous Database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ttsBundleUrl` | string | no |  | The URL of the transportable tablespace bundle to use when creating the Autonomous Database. |

### UpdateAction

- Kind: enum

| Value | Description |
|---|---|
| `ROLLING_APPLY` |  |
| `NON_ROLLING_APPLY` |  |
| `PRECHECK` |  |
| `ROLLBACK` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request has failed validation because it is missing required fields or has invalid inputs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-2.md#validationexceptionreason) | yes |  | The reason why the validation failed. |
| `fieldList` | list<[ValidationExceptionField](shapes-2.md#validationexceptionfield)> | no |  | A list of fields that failed validation. |

### ValidationExceptionField

- Kind: structure
- The input failed to meet the constraints specified by the service in a specified field. Make sure you provided the correct input and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The field name for which validation failed. |
| `message` | string | yes |  | The description of the error. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `unknownOperation` |  |
| `cannotParse` |  |
| `fieldValidationFailed` |  |
| `other` |  |

### VmStorageType

- Kind: enum

| Value | Description |
|---|---|
| `LOCAL` | Local storage on the database servers. |
| `EXASCALE` | Exascale storage on the storage servers. |

### VpcEndpointType

- Kind: enum

| Value | Description |
|---|---|
| `SERVICENETWORK` |  |

### WalletPasswordSource

- Kind: enum
- The source of the password for an Autonomous Database wallet.

| Value | Description |
|---|---|
| `CUSTOMER_MANAGED_AWS_SECRET` |  |
| `API_REQUEST_PARAMETER` |  |

### WalletPasswordSourceConfiguration

- Kind: union
- The configuration of the wallet password source. This is a union, so only one of the following members can be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customerManagedAwsSecret` | [CustomerManagedAwsSecretConfiguration](shapes-1.md#customermanagedawssecretconfiguration) | no |  | The configuration for a customer-managed Amazon Web Services Secrets Manager secret used as the wallet password source. |

### WalletPasswordSourceConfigurationInput

- Kind: union
- The input configuration for the wallet password source. This is a union, so only one of the following members can be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customerManagedAwsSecret` | [CustomerManagedAwsSecretConfigurationInput](shapes-1.md#customermanagedawssecretconfigurationinput) | no |  | The configuration for using a customer-managed Amazon Web Services Secrets Manager secret as the wallet password source. |

### WalletPasswordSourceSummary

- Kind: structure
- A summary of the password source configuration for an Autonomous Database wallet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `passwordSource` | [WalletPasswordSource](shapes-2.md#walletpasswordsource) | no |  | The source of the password for the Autonomous Database wallet. |
| `passwordSourceConfiguration` | [WalletPasswordSourceConfiguration](shapes-2.md#walletpasswordsourceconfiguration) | no |  | The configuration of the password source for the Autonomous Database wallet. |

### WalletType

- Kind: enum

| Value | Description |
|---|---|
| `REGIONAL` |  |
| `INSTANCE` |  |

### ZeroEtlAccess

- Kind: structure
- The configuration for Zero-ETL access from the ODB network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ManagedResourceStatus](shapes-1.md#managedresourcestatus) | no |  | The status of the Zero-ETL access. |
| `cidr` | string | no |  | The CIDR block for the Zero-ETL access. |

### characterSetType

- Kind: enum

| Value | Description |
|---|---|
| `DATABASE` |  |
| `NATIONAL` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/odb/service/2024-08-20/odb-2024-08-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)

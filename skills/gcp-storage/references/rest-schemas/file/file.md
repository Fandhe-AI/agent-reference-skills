---
source:
  - https://file.googleapis.com/$discovery/rest?version=v1
  - https://file.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Filestore API message schemas (file)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/file/`.

### `AcquireShareRequest`

- Request message for AcquireShare.
- Version: v1beta1

### `AcquireShareResponse`

- Output message for AcquireShare.
- Version: v1beta1

### `Backup`

- A Filestore backup.
- Version: v1

### `Backup` (v1beta1)

- A Filestore backup.
- Version: v1beta1

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CreateFromSourceRequest`

- Request for creating a volume from an existing data source (such as a backup).
- Version: v1 (same fields in v1beta1)

### `DailyCycle`

- Time window specified for daily operations.
- Version: v1 (same fields in v1beta1)

### `Date`

- Represents a whole or partial calendar date, such as a birthday. The time of day and time zone are either specified elsewhere or are insignificant. The date is relative to the Gregorian Calendar. This can represent one of the following: \* A full date, with non-zero year, month, and day values. \* A month and day, with a zero year (for example, an anniversary). \* A year on its own, with a zero month and a zero day. \* A year and month, with a zero day (for example, a credit card expiration date). Related types: \* google.type.TimeOfDay \* google.type.DateTime \* google.protobuf.Timestamp
- Version: v1 (same fields in v1beta1)

### `DenyMaintenancePeriod`

- DenyMaintenancePeriod definition. Maintenance is forbidden within the deny period. The start_date must be less than the end_date.
- Version: v1 (same fields in v1beta1)

### `DirectoryServicesConfig`

- Directory Services configuration for Kerberos-based authentication.
- Version: v1

### `DirectoryServicesConfig` (v1beta1)

- Directory Services configuration.
- Version: v1beta1

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `FileShareConfig`

- File share configuration for the instance.
- Version: v1

### `FileShareConfig` (v1beta1)

- File share configuration for the instance.
- Version: v1beta1

### `FixedIOPS`

- Fixed IOPS (input/output operations per second) parameters.
- Version: v1 (same fields in v1beta1)

### `GoogleCloudSaasacceleratorManagementProvidersV1Instance`

- Instance represents the interface for SLM services to actuate the state of control plane resources. Example Instance in JSON, where consumer-project-number=123456, producer-project-id=cloud-sql: Instance: { "name": "projects/123456/locations/us-east1/instances/prod-instance", "create_time": { "seconds": 1526406431, }, "labels": { "env": "prod", "foo": "bar" }, "state": READY, "software_versions": { "software_update": "cloud-sql-09-28-2018", }, "maintenance_policy_names": { "UpdatePolicy": "projects/123456/locations/us-east1/maintenancePolicies/prod-update-policy", } "tenant_project_id": "cloud-sql-test-tenant", "producer_metadata": { "cloud-sql-tier": "basic", "cloud-sql-instance-size": "1G", }, "provisioned_resources": \[ { "resource-type": "compute-instance", "resource-url": "https://www.googleapis.com/compute/v1/projects/cloud-sql/zones/us-east1-b/instances/vm-1", } \], "maintenance_schedules": { "csa_rollout": { "start_time": { "seconds": 1526406431, }, "end_time": { "seconds": 1535406431, }, }, "ncsa_rollout": { "start_time": { "seconds": 1526406431, }, "end_time": { "seconds": 1535406431, }, } }, "consumer_defined_name": "my-sql-instance1", } LINT.IfChange
- Version: v1 (same fields in v1beta1)

### `GoogleCloudSaasacceleratorManagementProvidersV1MaintenanceSchedule`

- Maintenance schedule which is exposed to customer and potentially end user, indicating published upcoming future maintenance schedule
- Version: v1 (same fields in v1beta1)

### `GoogleCloudSaasacceleratorManagementProvidersV1MaintenanceSettings`

- Maintenance settings associated with instance. Allows service producers and end users to assign settings that controls maintenance on this instance.
- Version: v1 (same fields in v1beta1)

### `GoogleCloudSaasacceleratorManagementProvidersV1NodeSloMetadata`

- Node information for custom per-node SLO implementations. SSA does not support per-node SLO, but producers can populate per-node information in SloMetadata for custom precomputations. SSA Eligibility Exporter will emit per-node metric based on this information.
- Version: v1 (same fields in v1beta1)

### `GoogleCloudSaasacceleratorManagementProvidersV1NotificationParameter`

- Contains notification related data.
- Version: v1 (same fields in v1beta1)

### `GoogleCloudSaasacceleratorManagementProvidersV1PerSliSloEligibility`

- PerSliSloEligibility is a mapping from an SLI name to eligibility.
- Version: v1 (same fields in v1beta1)

### `GoogleCloudSaasacceleratorManagementProvidersV1ProvisionedResource`

- Describes provisioned dataplane resources.
- Version: v1 (same fields in v1beta1)

### `GoogleCloudSaasacceleratorManagementProvidersV1SloEligibility`

- SloEligibility is a tuple containing eligibility value: true if an instance is eligible for SLO calculation or false if it should be excluded from all SLO-related calculations along with a user-defined reason.
- Version: v1 (same fields in v1beta1)

### `GoogleCloudSaasacceleratorManagementProvidersV1SloMetadata`

- SloMetadata contains resources required for proper SLO classification of the instance.
- Version: v1 (same fields in v1beta1)

### `IOPSPerTB`

- IOPS per TB. Filestore defines TB as 1024^4 bytes (TiB).
- Version: v1 (same fields in v1beta1)

### `Instance`

- A Filestore instance.
- Version: v1

### `Instance` (v1beta1)

- A Filestore instance.
- Version: v1beta1

### `LdapConfig`

- LdapConfig contains all the parameters for connecting to LDAP servers.
- Version: v1 (same fields in v1beta1)

### `ListBackupsResponse`

- ListBackupsResponse is the result of ListBackupsRequest.
- Version: v1 (same fields in v1beta1)

### `ListInstancesResponse`

- ListInstancesResponse is the result of ListInstancesRequest.
- Version: v1 (same fields in v1beta1)

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1 (same fields in v1beta1)

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1beta1)

### `ListSharesResponse`

- ListSharesResponse is the result of ListSharesRequest.
- Version: v1beta1

### `ListSnapshotsResponse`

- ListSnapshotsResponse is the result of ListSnapshotsRequest.
- Version: v1 (same fields in v1beta1)

### `ListVolumePoolsResponse`

- ListVolumePoolsResponse is the result of ListVolumePoolsRequest.
- Version: v1 (same fields in v1beta1)

### `ListVolumesResponse`

- ListVolumesResponse is the result of ListVolumesRequest.
- Version: v1 (same fields in v1beta1)

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1beta1)

### `MaintenancePolicy`

- Defines policies to service maintenance events.
- Version: v1 (same fields in v1beta1)

### `MaintenanceWindow`

- MaintenanceWindow definition.
- Version: v1 (same fields in v1beta1)

### `ManagedActiveDirectoryConfig`

- ManagedActiveDirectoryConfig contains all the parameters for connecting to Managed Service for Microsoft Active Directory (Managed Microsoft AD).
- Version: v1beta1

### `MountPoint`

- Mount details for a volume.
- Version: v1 (same fields in v1beta1)

### `NetworkConfig`

- Network configuration for the instance.
- Version: v1 (same fields in v1beta1)

### `NfsExportOptions`

- NFS export options specifications.
- Version: v1

### `NfsExportOptions` (v1beta1)

- NFS export options specifications.
- Version: v1beta1

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1beta1)

### `OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1beta1)

### `PauseReplicaRequest`

- PauseReplicaRequest pauses a Filestore standby instance (replica).
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `PerformanceConfig`

- Used for setting the performance configuration. If the user doesn't specify PerformanceConfig, automatically provision the default performance settings as described in https://cloud.google.com/filestore/docs/performance. Larger instances will be linearly set to more IOPS. If the instance's capacity is increased or decreased, its performance will be automatically adjusted upwards or downwards accordingly (respectively).
- Version: v1 (same fields in v1beta1)

### `PerformanceLimits`

- The enforced performance limits, calculated from the instance's performance configuration.
- Version: v1 (same fields in v1beta1)

### `PromoteReplicaRequest`

- PromoteReplicaRequest promotes a Filestore standby instance (replica).
- Version: v1 (same fields in v1beta1)

### `PscConfig`

- Private Service Connect configuration.
- Version: v1 (same fields in v1beta1)

### `ReleaseShareRequest`

- Request message for ReleaseShare.
- Version: v1beta1

### `ReleaseShareResponse`

- Response message for ReleaseShare.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ReplicaConfig`

- Replica configuration for the instance.
- Version: v1 (same fields in v1beta1)

### `Replication`

- Optional. The configuration used to replicate an instance.
- Version: v1 (same fields in v1beta1)

### `RestoreConfig`

- Optional configuration for restore backup operations.
- Version: v1beta1

### `RestoreInstanceRequest`

- RestoreInstanceRequest restores an existing instance's file share from a backup.
- Version: v1

### `RestoreInstanceRequest` (v1beta1)

- RestoreInstanceRequest restores an existing instance's file share from a backup.
- Version: v1beta1

### `ResumeReplicaRequest`

- ResumeReplicaRequest resumes a Filestore standby instance (replica).
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `RevertInstanceRequest`

- RevertInstanceRequest reverts the given instance's file share to the specified snapshot.
- Version: v1 (same fields in v1beta1)

### `Schedule`

- Configure the schedule.
- Version: v1 (same fields in v1beta1)

### `Share`

- A Filestore share.
- Version: v1beta1

### `Snapshot`

- A Filestore snapshot.
- Version: v1 (same fields in v1beta1)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta1)

### `TimeOfDay`

- Represents a time of day. The date and time zone are either not significant or are specified elsewhere. An API may choose to allow leap seconds. Related types are google.type.Date and `google.protobuf.Timestamp`.
- Version: v1 (same fields in v1beta1)

### `UnfreezeVolumeRequest`

- Request for unfreezing a volume.
- Version: v1 (same fields in v1beta1)

### `UpdatePolicy`

- Maintenance policy applicable to instance updates.
- Version: v1 (same fields in v1beta1)

### `Volume`

- Volume representation of a Cloud Filestore volume.
- Version: v1 (same fields in v1beta1)

### `VolumePool`

- VolumePool representation of a Cloud Filestore volume pool.
- Version: v1 (same fields in v1beta1)

### `WeeklyCycle`

- Time window specified for weekly operations.
- Version: v1 (same fields in v1beta1)

### Shape of `AcquireShareRequest`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "capacityGb": "integer (int32)",
  "requestId": "string"
}
```

### Example `AcquireShareRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `REQUEST_ID`; replace it with your value.

```json
{
  "capacityGb": 0,
  "requestId": "REQUEST_ID"
}
```

## Options / Props

### `AcquireShareRequest` fields

| Field | Type | Description |
|---|---|---|
| `capacityGb` | integer (int32) | Required. Requested size of the share in GiB. |
| `requestId` | string | Required. Unique string generated by the CSI driver for exact retry idempotency. |

### `AcquireShareResponse` fields

| Field | Type | Description |
|---|---|---|
| `ipAddress` | string | The IP address of the physical Filestore instance hosting the share. |
| `shareId` | string | The specific share identifier on the instance. |

### `Backup` fields

| Field | Type | Description |
|---|---|---|
| `capacityGb` | string (int64) | Output only. Capacity of the source file share when the backup was created. |
| `createTime` | string (google-datetime) | Output only. The time when the backup was created. |
| `description` | string | A description of the backup with 2048 characters or less. Requests with longer descriptions will be rejected. |
| `downloadBytes` | string (int64) | Output only. Amount of bytes that will be downloaded if the backup is restored. This may be different than storage bytes, since sequential backups of the same disk will share storage. |
| `fileSystemProtocol` | string enum | Output only. The file system protocol of the source Filestore instance that this backup is created from. Values: `FILE_PROTOCOL_UNSPECIFIED`, `NFS_V3`, `NFS_V4_1`. |
| `kmsKey` | string | Immutable. KMS key name used for data encryption. |
| `labels` | `map<string, string>` | Resource labels to represent user provided metadata. |
| `name` | string | Output only. The resource name of the backup, in the format `projects/{project_number}/locations/{location_id}/backups/{backup_id}`. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `sourceFileShare` | string | Name of the file share in the source Filestore instance that the backup is created from. |
| `sourceInstance` | string | The resource name of the source Filestore instance, in the format `projects/{project_number}/locations/{location_id}/instances/{instance_id}`, used to create this backup. |
| `sourceInstanceTier` | string enum | Output only. The service tier of the source Filestore instance that this backup is created from. Values: `TIER_UNSPECIFIED`, `STANDARD`, `PREMIUM`, `BASIC_HDD`, `BASIC_SSD`, `HIGH_SCALE_SSD`, `ENTERPRISE`, `ZONAL`, `REGIONAL`. |
| `state` | string enum | Output only. The backup state. Values: `STATE_UNSPECIFIED`, `CREATING`, `FINALIZING`, `READY`, `DELETING`, `INVALID`. |
| `storageBytes` | string (int64) | Output only. The size of the storage used by the backup. As backups share storage, this number is expected to change with backup creation/deletion. |
| `tags` | `map<string, string>` | Optional. Input only. Immutable. Tag key-value pairs bound to this resource. Each key must be a namespaced name and each value a short name. Example: "123456789012/environment" : "production", "123456789013/costCenter" : "marketing" See the documentation for more information: - Namespaced name: https://cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing#retrieving_tag_key - Short name: https://cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing#retrieving_tag_value |

### `Backup` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `capacityGb` | string (int64) | Output only. Capacity of the source file share when the backup was created. |
| `createTime` | string (google-datetime) | Output only. The time when the backup was created. |
| `description` | string | A description of the backup with 2048 characters or less. Requests with longer descriptions will be rejected. |
| `downloadBytes` | string (int64) | Output only. Amount of bytes that will be downloaded if the backup is restored |
| `fileSystemProtocol` | string enum | Output only. The file system protocol of the source Filestore instance that this backup is created from. Values: `FILE_PROTOCOL_UNSPECIFIED`, `NFS_V3`, `NFS_V4_1`. |
| `kmsKeyName` | string | Immutable. KMS key name used for data encryption. |
| `labels` | `map<string, string>` | Resource labels to represent user provided metadata. |
| `name` | string | Output only. The resource name of the backup, in the format `projects/{project_id}/locations/{location_id}/backups/{backup_id}`. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `sourceFileShare` | string | Name of the file share in the source Filestore instance that the backup is created from. |
| `sourceInstance` | string | The resource name of the source Filestore instance, in the format `projects/{project_id}/locations/{location_id}/instances/{instance_id}`, used to create this backup. |
| `sourceInstanceTier` | string enum | Output only. The service tier of the source Filestore instance that this backup is created from. Values: `TIER_UNSPECIFIED`, `STANDARD`, `PREMIUM`, `BASIC_HDD`, `BASIC_SSD`, `HIGH_SCALE_SSD`, `ENTERPRISE`, `ZONAL`, `REGIONAL`. |
| `sourceVolume` | string | Optional. The resource name of the Filestore volume that the backup is created from. Should be in the format: projects/{project_id}/locations/{location_id}/volumePools/{volume_pool_id}/volumes/{volume_id} |
| `state` | string enum | Output only. The backup state. Values: `STATE_UNSPECIFIED`, `CREATING`, `FINALIZING`, `READY`, `DELETING`, `INVALID`. |
| `storageBytes` | string (int64) | Output only. The size of the storage used by the backup. As backups share storage, this number is expected to change with backup creation/deletion. |
| `tags` | `map<string, string>` | Optional. Input only. Immutable. Tag key-value pairs bound to this resource. Each key must be a namespaced name and each value a short name. Example: "123456789012/environment" : "production", "123456789013/costCenter" : "marketing" See the documentation for more information: - Namespaced name: https://cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing#retrieving_tag_key - Short name: https://cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing#retrieving_tag_value |

### `CreateFromSourceRequest` fields

| Field | Type | Description |
|---|---|---|
| `backup` | string | The resource name of the backup to create from. Format: projects/{project}/locations/{location}/backups/{backup} |
| `ipAcls` | `array<NfsExportOptions>` (definitions by version: [`NfsExportOptions` (v1)](#nfsexportoptions), [`NfsExportOptions` (v1beta1)](#nfsexportoptions-v1beta1)) | Optional. IP ACLs defining permissions/ACLs to apply to the newly created volume. |
| `quota` | string (int64) | Optional. The limit for how much data can be written to this volume, in MiB. |
| `requestId` | string | Optional. A unique ID used to identify the request, so retries are idempotent. Must be a valid UUID4; the zero UUID (`00000000-0000-0000-0000-000000000000`) is not supported. |
| `volumeId` | string | Required. Unique identifier for the volume which also appears in the volumes resource name. |

### `DailyCycle` fields

| Field | Type | Description |
|---|---|---|
| `duration` | string (google-duration) | Output only. Duration of the time window, set by service producer. |
| `startTime` | TimeOfDay | Time within the day to start the operations. |

### `Date` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `month` | integer (int32) | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `year` | integer (int32) | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |

### `DenyMaintenancePeriod` fields

| Field | Type | Description |
|---|---|---|
| `endDate` | Date | Deny period end date. This can be: \* A full date, with non-zero year, month and day values. \* A month and day value, with a zero year. Allows recurring deny periods each year. Date matching this period will have to be before the end. |
| `startDate` | Date | Deny period start date. This can be: \* A full date, with non-zero year, month and day values. \* A month and day value, with a zero year. Allows recurring deny periods each year. Date matching this period will have to be the same or after the start. |
| `time` | TimeOfDay | Time in UTC when the Blackout period starts on start_date and ends on end_date. This can be: \* Full time. \* All zeros for 00:00:00 UTC |

### `DirectoryServicesConfig` fields

| Field | Type | Description |
|---|---|---|
| `ldap` | LdapConfig | Configuration for LDAP servers. |

### `DirectoryServicesConfig` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `ldap` | LdapConfig | Configuration for LDAP servers. |
| `managedActiveDirectory` | ManagedActiveDirectoryConfig | Configuration for Managed Service for Microsoft Active Directory. |

### `FileShareConfig` fields

| Field | Type | Description |
|---|---|---|
| `capacityGb` | string (int64) | File share capacity in gigabytes (GB). Filestore defines 1 GB as 1024^3 bytes. |
| `name` | string | Required. The name of the file share. Must use 1-16 characters for the basic service tier and 1-63 characters for all other service tiers. Must use lowercase letters, numbers, or underscores `[a-z0-9_]`. Must start with a letter. Immutable. |
| `nfsExportOptions` | `array<NfsExportOptions>` (definition for this version: [`NfsExportOptions` (v1)](#nfsexportoptions)) | Nfs Export Options. There is a limit of 10 export options per file share. |
| `sourceBackup` | string | The resource name of the backup, in the format `projects/{project_number}/locations/{location_id}/backups/{backup_id}`, that this file share has been restored from. |
| `sourceBackupdrBackup` | string | The resource name of the BackupDR backup, in the format `projects/{project_id}/locations/{location_id}/backupVaults/{backupvault_id}/dataSources/{datasource_id}/backups/{backup_id}`, |

### `FileShareConfig` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `capacityGb` | string (int64) | File share capacity in gigabytes (GB). Filestore defines 1 GB as 1024^3 bytes. |
| `name` | string | Required. The name of the file share. Must use 1-16 characters for the basic service tier and 1-63 characters for all other service tiers. Must use lowercase letters, numbers, or underscores `[a-z0-9_]`. Must start with a letter. Immutable. |
| `nfsExportOptions` | `array<NfsExportOptions>` (definition for this version: [`NfsExportOptions` (v1beta1)](#nfsexportoptions-v1beta1)) | Nfs Export Options. There is a limit of 10 export options per file share. |
| `restoreConfig` | RestoreConfig | Optional. Input only. Specifies options for restoring from a backup source. Use this field to configure a partial restore, allowing recovery of specific files or directories instead of the entire backup. This field is only valid if the source oneof is set to `source_backup` or `source_backupdr_backup`. If this field is not provided, restoring from a backup will perform a full restore. |
| `sourceBackup` | string | The resource name of the backup, in the format `projects/{project_id}/locations/{location_id}/backups/{backup_id}`, that this file share has been restored from. |
| `sourceBackupdrBackup` | string | The resource name of the BackupDR backup, in the format `projects/{project_id}/locations/{location_id}/backupVaults/{backupvault_id}/dataSources/{datasource_id}/backups/{backup_id}`, |

### `FixedIOPS` fields

| Field | Type | Description |
|---|---|---|
| `maxIops` | string (int64) | Required. Maximum IOPS. |

### `GoogleCloudSaasacceleratorManagementProvidersV1Instance` fields

| Field | Type | Description |
|---|---|---|
| `consumerDefinedName` | string | consumer_defined_name is the name of the instance set by the service consumers. Generally this is different from the `name` field which reperesents the system-assigned id of the instance which the service consumers do not recognize. This is a required field for tenants onboarding to Maintenance Window notifications ((internal link)). |
| `consumerProjectNumber` | string | Optional. The consumer_project_number associated with this Apigee instance. This field is added specifically to support Apigee integration with SLM Rollout and UMM. It represents the numerical project ID of the GCP project that consumes this Apigee instance. It is used for SLM rollout notifications and UMM integration, enabling proper mapping to customer projects and log delivery for Apigee instances. This field complements consumer_project_id and may be used for specific Apigee scenarios where the numerical ID is required. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the resource was created. |
| `instanceType` | string | Optional. The instance_type of this instance of format: projects/{project_number}/locations/{location_id}/instanceTypes/{instance_type_id}. Instance Type represents a high-level tier or SKU of the service that this instance belong to. When enabled(eg: Maintenance Rollout), Rollout uses 'instance_type' along with 'software_versions' to determine whether instance needs an update or not. |
| `labels` | `map<string, string>` | Optional. Resource labels to represent user provided metadata. Each label is a key-value pair, where both the key and the value are arbitrary strings provided by the user. |
| `maintenancePolicyNames` | `map<string, string>` | Optional. The MaintenancePolicies that have been attached to the instance. The key must be of the type name of the oneof policy name defined in MaintenancePolicy, and the referenced policy must define the same policy type. For details, please refer to (internal link). Should not be set if maintenance_settings.maintenance_policies is set. |
| `maintenanceSchedules` | `map<string, GoogleCloudSaasacceleratorManagementProvidersV1MaintenanceSchedule>` | The MaintenanceSchedule contains the scheduling information of published maintenance schedule with same key as software_versions. |
| `maintenanceSettings` | GoogleCloudSaasacceleratorManagementProvidersV1MaintenanceSettings | Optional. The MaintenanceSettings associated with instance. |
| `name` | string | Unique name of the resource. It uses the form: `projects/{project_number}/locations/{location_id}/instances/{instance_id}` Note: This name is passed, stored and logged across the rollout system. So use of consumer project_id or any other consumer PII in the name is strongly discouraged for wipeout ((internal link)) compliance. See (internal link) for more details. |
| `notificationParameters` | `map<string, GoogleCloudSaasacceleratorManagementProvidersV1NotificationParameter>` | Optional. notification_parameter are information that service producers may like to include that is not relevant to Rollout. This parameter will only be passed to Gamma and Cloud Logging for notification/logging purpose. |
| `producerMetadata` | `map<string, string>` | Output only. Custom string attributes used primarily to expose producer-specific information in monitoring dashboards. See (internal link). |
| `provisionedResources` | `array<GoogleCloudSaasacceleratorManagementProvidersV1ProvisionedResource>` | Output only. The list of data plane resources provisioned for this instance, e.g. compute VMs. See (internal link). |
| `slmInstanceTemplate` | string | Link to the SLM instance template. Only populated when updating SLM instances via SSA's Actuation service adaptor. Service producers with custom control plane (e.g. Cloud SQL) doesn't need to populate this field. Instead they should use software_versions. |
| `sloMetadata` | GoogleCloudSaasacceleratorManagementProvidersV1SloMetadata | Output only. SLO metadata for instance classification in the Standardized dataplane SLO platform. See (internal link) for feature description. |
| `softwareVersions` | `map<string, string>` | Software versions that are used to deploy this instance. This can be mutated by rollout services. |
| `state` | string enum | Output only. Current lifecycle state of the resource (e.g. if it's being created or ready to use). Values: `STATE_UNSPECIFIED`, `CREATING`, `READY`, `UPDATING`, `REPAIRING`, `DELETING`, `ERROR`. |
| `tenantProjectId` | string | Output only. ID of the associated GCP tenant project. See (internal link). |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the resource was last modified. |

### `GoogleCloudSaasacceleratorManagementProvidersV1MaintenanceSchedule` fields

| Field | Type | Description |
|---|---|---|
| `canReschedule` | boolean | This field is deprecated, and will be always set to true since reschedule can happen multiple times now. This field should not be removed until all service producers remove this for their customers. |
| `endTime` | string (google-datetime) | The scheduled end time for the maintenance. |
| `rolloutManagementPolicy` | string | The rollout management policy this maintenance schedule is associated with. When doing reschedule update request, the reschedule should be against this given policy. |
| `scheduleDeadlineTime` | string (google-datetime) | schedule_deadline_time is the time deadline any schedule start time cannot go beyond, including reschedule. It's normally the initial schedule start time plus maintenance window length (1 day or 1 week). Maintenance cannot be scheduled to start beyond this deadline. |
| `startTime` | string (google-datetime) | The scheduled start time for the maintenance. |

### `GoogleCloudSaasacceleratorManagementProvidersV1MaintenanceSettings` fields

| Field | Type | Description |
|---|---|---|
| `exclude` | boolean | Optional. Exclude instance from maintenance. When true, rollout service will not attempt maintenance on the instance. Rollout service will include the instance in reported rollout progress as not attempted. |
| `isRollback` | boolean | Optional. If the update call is triggered from rollback, set the value as true. |
| `maintenancePolicies` | `map<string, MaintenancePolicy>` | Optional. The MaintenancePolicies that have been attached to the instance. The key must be of the type name of the oneof policy name defined in MaintenancePolicy, and the embedded policy must define the same policy type. For details, please refer to (internal link). Should not be set if maintenance_policy_names is set. If only the name is needed, then only populate MaintenancePolicy.name. |

### `GoogleCloudSaasacceleratorManagementProvidersV1NodeSloMetadata` fields

| Field | Type | Description |
|---|---|---|
| `location` | string | The location of the node, if different from instance location. |
| `nodeId` | string | The id of the node. This should be equal to SaasInstanceNode.node_id. |
| `perSliEligibility` | GoogleCloudSaasacceleratorManagementProvidersV1PerSliSloEligibility | If present, this will override eligibility for the node coming from instance or exclusions for specified SLIs. |

### `GoogleCloudSaasacceleratorManagementProvidersV1NotificationParameter` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | Optional. Array of string values. e.g. instance's replica information. |

### `GoogleCloudSaasacceleratorManagementProvidersV1PerSliSloEligibility` fields

| Field | Type | Description |
|---|---|---|
| `eligibilities` | `map<string, GoogleCloudSaasacceleratorManagementProvidersV1SloEligibility>` | An entry in the eligibilities map specifies an eligibility for a particular SLI for the given instance. The SLI key in the name must be a valid SLI name specified in the Eligibility Exporter binary flags otherwise an error will be emitted by Eligibility Exporter and the oncaller will be alerted. If an SLI has been defined in the binary flags but the eligibilities map does not contain it, the corresponding SLI time series will not be emitted by the Eligibility Exporter. This ensures a smooth rollout and compatibility between the data produced by different versions of the Eligibility Exporters. If eligibilities map contains a key for an SLI which has not been declared in the binary flags, there will be an error message emitted in the Eligibility Exporter log and the metric for the SLI in question will not be emitted. |

### `GoogleCloudSaasacceleratorManagementProvidersV1ProvisionedResource` fields

| Field | Type | Description |
|---|---|---|
| `resourceType` | string | Type of the resource. This can be either a GCP resource or a custom one (e.g. another cloud provider's VM). For GCP compute resources use singular form of the names listed in GCP compute API documentation (https://cloud.google.com/compute/docs/reference/rest/v1/), prefixed with 'compute-', for example: 'compute-instance', 'compute-disk', 'compute-autoscaler'. |
| `resourceUrl` | string | URL identifying the resource, e.g. "https://www.googleapis.com/compute/v1/projects/...)". |

### `GoogleCloudSaasacceleratorManagementProvidersV1SloEligibility` fields

| Field | Type | Description |
|---|---|---|
| `eligible` | boolean | Whether an instance is eligible or ineligible. |
| `reason` | string | User-defined reason for the current value of instance eligibility. Usually, this can be directly mapped to the internal state. An empty reason is allowed. |

### `GoogleCloudSaasacceleratorManagementProvidersV1SloMetadata` fields

| Field | Type | Description |
|---|---|---|
| `nodes` | `array<GoogleCloudSaasacceleratorManagementProvidersV1NodeSloMetadata>` | Optional. List of nodes. Some producers need to use per-node metadata to calculate SLO. This field allows such producers to publish per-node SLO meta data, which will be consumed by SSA Eligibility Exporter and published in the form of per node metric to Monarch. |
| `perSliEligibility` | GoogleCloudSaasacceleratorManagementProvidersV1PerSliSloEligibility | Optional. Multiple per-instance SLI eligibilities which apply for individual SLIs. |
| `tier` | string | Name of the SLO tier the Instance belongs to. This name will be expected to match the tiers specified in the service SLO configuration. Field is mandatory and must not be empty. |

### `IOPSPerTB` fields

| Field | Type | Description |
|---|---|---|
| `maxIopsPerTb` | string (int64) | Required. Maximum IOPS per TiB. |

### `Instance` fields

| Field | Type | Description |
|---|---|---|
| `capacityStepSizeGb` | string (int64) | Output only. The incremental increase or decrease in capacity, designated in some number of GB. |
| `createTime` | string (google-datetime) | Output only. The time when the instance was created. |
| `customPerformanceSupported` | boolean | Output only. Indicates whether this instance supports configuring its performance. If true, the user can configure the instance's performance by using the 'performance_config' field. |
| `deletionProtectionEnabled` | boolean | Optional. Indicates whether the instance is protected against deletion. |
| `deletionProtectionReason` | string | Optional. The reason for enabling deletion protection. |
| `description` | string | The description of the instance (2048 characters or less). |
| `directoryServices` | DirectoryServicesConfig (definition for this version: [`DirectoryServicesConfig` (v1)](#directoryservicesconfig)) | Optional. Directory Services configuration for Kerberos-based authentication. Should only be set if protocol is "NFS_V4_1". |
| `etag` | string | Server-specified ETag for the instance resource to prevent simultaneous updates from overwriting each other. |
| `fileShares` | `array<FileShareConfig>` (definition for this version: [`FileShareConfig` (v1)](#fileshareconfig)) | File system shares on the instance. For this version, only a single file share is supported. |
| `kmsKeyName` | string | KMS key name used for data encryption. |
| `labels` | `map<string, string>` | Resource labels to represent user provided metadata. |
| `maxCapacityGb` | string (int64) | Output only. The maximum capacity of the instance in GB. |
| `minCapacityGb` | string (int64) | Output only. The minimum capacity of the instance in GB. |
| `name` | string | Output only. The resource name of the instance, in the format `projects/{project}/locations/{location}/instances/{instance}`. |
| `networks` | `array<NetworkConfig>` | VPC networks to which the instance is connected. For this version, only a single network is supported. |
| `performanceConfig` | PerformanceConfig | Optional. Used to configure performance. |
| `performanceLimits` | PerformanceLimits | Output only. Used for getting performance limits. |
| `protocol` | string enum | Immutable. The protocol indicates the access protocol for all shares in the instance. This field is immutable and it cannot be changed after the instance has been created. Default value: `NFS_V3`. Values: `FILE_PROTOCOL_UNSPECIFIED`, `NFS_V3`, `NFS_V4_1`. |
| `replication` | Replication | Optional. Replication configuration. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. The instance state. Values: `STATE_UNSPECIFIED`, `CREATING`, `READY`, `REPAIRING`, `DELETING`, `ERROR`, `RESTORING`, `SUSPENDED`, `SUSPENDING`, `RESUMING`, `REVERTING`, `PROMOTING`. |
| `statusMessage` | string | Output only. Additional information about the instance state, if available. |
| `suspensionReasons` | `array<string enum>` | Output only. Field indicates all the reasons the instance is in "SUSPENDED" state. Values: `SUSPENSION_REASON_UNSPECIFIED`, `KMS_KEY_ISSUE`. |
| `tags` | `map<string, string>` | Optional. Input only. Immutable. Tag key-value pairs bound to this resource. Each key must be a namespaced name and each value a short name. Example: "123456789012/environment" : "production", "123456789013/costCenter" : "marketing" See the documentation for more information: - Namespaced name: https://cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing#retrieving_tag_key - Short name: https://cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing#retrieving_tag_value |
| `tier` | string enum | The service tier of the instance. Values: `TIER_UNSPECIFIED`, `STANDARD`, `PREMIUM`, `BASIC_HDD`, `BASIC_SSD`, `HIGH_SCALE_SSD`, `ENTERPRISE`, `ZONAL`, `REGIONAL`. |

### `Instance` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `backendType` | string enum | Optional. Immutable. Designates the backend type of this instance. Intended to be used by internal tests and allowed customers. Values: `BACKEND_TYPE_UNSPECIFIED`, `COMPUTE_BASED_BACKEND`, `FILESTORE_BACKEND`. |
| `capacityGb` | string (int64) | The storage capacity of the instance in gigabytes (GB = 1024^3 bytes). This capacity can be increased up to `max_capacity_gb` GB in multipliers of `capacity_step_size_gb` GB. |
| `capacityStepSizeGb` | string (int64) | Output only. The incremental increase or decrease in capacity, designated in some number of GB. |
| `createTime` | string (google-datetime) | Output only. The time when the instance was created. |
| `customPerformanceSupported` | boolean | Output only. Indicates whether this instance supports configuring its performance. If true, the user can configure the instance's performance by using the 'performance_config' field. |
| `deletionProtectionEnabled` | boolean | Optional. Indicates whether the instance is protected against deletion. |
| `deletionProtectionReason` | string | Optional. The reason for enabling deletion protection. |
| `description` | string | The description of the instance (2048 characters or less). |
| `directoryServices` | DirectoryServicesConfig (definition for this version: [`DirectoryServicesConfig` (v1beta1)](#directoryservicesconfig-v1beta1)) | Optional. Directory Services configuration. Should only be set if protocol is "NFS_V4_1". |
| `etag` | string | Server-specified ETag for the instance resource to prevent simultaneous updates from overwriting each other. |
| `fileShares` | `array<FileShareConfig>` (definition for this version: [`FileShareConfig` (v1beta1)](#fileshareconfig-v1beta1)) | File system shares on the instance. For this version, only a single file share is supported. |
| `kmsKeyName` | string | KMS key name used for data encryption. |
| `labels` | `map<string, string>` | Resource labels to represent user provided metadata. |
| `maxCapacityGb` | string (int64) | Output only. The maximum capacity of the instance. |
| `maxShareCount` | string (int64) | The maximum number of shares allowed. |
| `minCapacityGb` | string (int64) | Output only. The minimum capacity of the instance. |
| `multiShareEnabled` | boolean | Indicates whether this instance uses a multi-share configuration with which it can have more than one file-share or none at all. File-shares are added, updated and removed through the separate file-share APIs. |
| `name` | string | Output only. The resource name of the instance, in the format `projects/{project_id}/locations/{location_id}/instances/{instance_id}`. |
| `networks` | `array<NetworkConfig>` | VPC networks to which the instance is connected. For this version, only a single network is supported. |
| `performanceConfig` | PerformanceConfig | Optional. Used to configure performance. |
| `performanceLimits` | PerformanceLimits | Output only. Used for getting performance limits. |
| `protocol` | string enum | Immutable. The protocol indicates the access protocol for all shares in the instance. This field is immutable and it cannot be changed after the instance has been created. Default value: `NFS_V3`. Values: `FILE_PROTOCOL_UNSPECIFIED`, `NFS_V3`, `NFS_V4_1`. |
| `replication` | Replication | Optional. Replication configuration. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. The instance state. Values: `STATE_UNSPECIFIED`, `CREATING`, `READY`, `REPAIRING`, `DELETING`, `ERROR`, `RESTORING`, `SUSPENDED`, `REVERTING`, `SUSPENDING`, `RESUMING`, `PROMOTING`. |
| `statusMessage` | string | Output only. Additional information about the instance state, if available. |
| `suspensionReasons` | `array<string enum>` | Output only. Field indicates all the reasons the instance is in "SUSPENDED" state. Values: `SUSPENSION_REASON_UNSPECIFIED`, `KMS_KEY_ISSUE`. |
| `tags` | `map<string, string>` | Optional. Input only. Immutable. Tag key-value pairs bound to this resource. Each key must be a namespaced name and each value a short name. Example: "123456789012/environment" : "production", "123456789013/costCenter" : "marketing" See the documentation for more information: - Namespaced name: https://cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing#retrieving_tag_key - Short name: https://cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing#retrieving_tag_value |
| `tier` | string enum | The service tier of the instance. Values: `TIER_UNSPECIFIED`, `STANDARD`, `PREMIUM`, `BASIC_HDD`, `BASIC_SSD`, `HIGH_SCALE_SSD`, `ENTERPRISE`, `ZONAL`, `REGIONAL`. |

### `LdapConfig` fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | Required. The LDAP domain name in the format of `my-domain.com`. |
| `groupsOu` | string | Optional. The groups Organizational Unit (OU) is optional. This parameter is a hint to allow faster lookup in the LDAP namespace. In case that this parameter is not provided, Filestore instance will query the whole LDAP namespace. |
| `servers` | `array<string>` | Required. The servers names are used for specifying the LDAP servers names. The LDAP servers names can come with two formats: 1. DNS name, for example: `ldap.example1.com`, `ldap.example2.com`. 2. IP address, for example: `10.0.0.1`, `10.0.0.2`, `10.0.0.3`. All servers names must be in the same format: either all DNS names or all IP addresses. |
| `usersOu` | string | Optional. The users Organizational Unit (OU) is optional. This parameter is a hint to allow faster lookup in the LDAP namespace. In case that this parameter is not provided, Filestore instance will query the whole LDAP namespace. |

### `ListBackupsResponse` fields

| Field | Type | Description |
|---|---|---|
| `backups` | `array<Backup>` (definitions by version: [`Backup` (v1)](#backup), [`Backup` (v1beta1)](#backup-v1beta1)) | A list of backups in the project for the specified location. If the `{location}` value in the request is "-", the response contains a list of backups from all locations. If any location is unreachable, the response will only return backups in reachable locations and the "unreachable" field will be populated with a list of unreachable locations. |
| `nextPageToken` | string | The token you can use to retrieve the next page of results. Not returned if there are no more results in the list. |
| `unreachable` | `array<string>` | Unordered list. Locations that could not be reached. |

### `ListInstancesResponse` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<Instance>` (definitions by version: [`Instance` (v1)](#instance), [`Instance` (v1beta1)](#instance-v1beta1)) | A list of instances in the project for the specified location. If the `{location}` value in the request is "-", the response contains a list of instances from all locations. If any location is unreachable, the response will only return instances in reachable locations and the "unreachable" field will be populated with a list of unreachable locations. |
| `nextPageToken` | string | The token you can use to retrieve the next page of results. Not returned if there are no more results in the list. |
| `unreachable` | `array<string>` | Unordered list. Locations that could not be reached. |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `ListSharesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The token you can use to retrieve the next page of results. Not returned if there are no more results in the list. |
| `shares` | `array<Share>` | A list of shares in the project for the specified instance. |
| `unreachable` | `array<string>` | Unordered list. Locations that could not be reached. |

### `ListSnapshotsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The token you can use to retrieve the next page of results. Not returned if there are no more results in the list. |
| `snapshots` | `array<Snapshot>` | A list of snapshots in the project for the specified instance. |
| `unreachable` | `array<string>` | Unordered list. Locations that could not be reached. |

### `ListVolumePoolsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Optional. The token you can use to retrieve the next page of results. Not returned if there are no more results in the list. |
| `unreachable` | `array<string>` | Unordered list. Locations that could not be reached. |
| `volumePools` | `array<VolumePool>` | Unordered list. A list of volume pools in the project for the specified location. |

### `ListVolumesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Optional. The token you can use to retrieve the next page of results. Not returned if there are no more results in the list. |
| `unreachable` | `array<string>` | Unordered list. Locations that could not be reached. |
| `volumes` | `array<Volume>` | Unordered list. A list of volumes in the project for the specified volume pool. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `MaintenancePolicy` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the resource was created. |
| `description` | string | Optional. Description of what this policy is for. Create/Update methods return INVALID_ARGUMENT if the length is greater than 512. |
| `labels` | `map<string, string>` | Optional. Resource labels to represent user provided metadata. Each label is a key-value pair, where both the key and the value are arbitrary strings provided by the user. |
| `name` | string | Required. MaintenancePolicy name using the form: `projects/{project_id}/locations/{location_id}/maintenancePolicies/{maintenance_policy_id}` where {project_id} refers to a GCP consumer project ID, {location_id} refers to a GCP region/zone, {maintenance_policy_id} must be 1-63 characters long and match the regular expression `[a-z0-9]([-a-z0-9]*[a-z0-9])?`. |
| `state` | string enum | Optional. The state of the policy. Values: `STATE_UNSPECIFIED`, `READY`, `DELETING`. |
| `updatePolicy` | UpdatePolicy | Maintenance policy applicable to instance update. |
| `updateTime` | string (google-datetime) | Output only. The time when the resource was updated. |

### `MaintenanceWindow` fields

| Field | Type | Description |
|---|---|---|
| `dailyCycle` | DailyCycle | Daily cycle. |
| `weeklyCycle` | WeeklyCycle | Weekly cycle. |

### `ManagedActiveDirectoryConfig` fields

| Field | Type | Description |
|---|---|---|
| `computer` | string | Required. The computer name is used as a prefix in the command to mount the remote target. For example: if the computer is `my-computer`, the mount command will look like: `$mount -o vers=4.1,sec=krb5 my-computer.filestore.: `. |
| `domain` | string | Required. The domain resource name, in the format `projects/{project_id}/locations/global/domains/{domain}`. |

### `MountPoint` fields

| Field | Type | Description |
|---|---|---|
| `ipAddress` | string | Output only. The IP address of the physical Filestore instance hosting the volume. |
| `mountName` | string | Output only. The mount name of the volume. Must be 63 characters or less and consist of uppercase or lowercase letters, numbers, and underscores. |

### `NetworkConfig` fields

| Field | Type | Description |
|---|---|---|
| `connectMode` | string enum | The network connect mode of the Filestore instance. If not provided, the connect mode defaults to DIRECT_PEERING. Values: `CONNECT_MODE_UNSPECIFIED`, `DIRECT_PEERING`, `PRIVATE_SERVICE_ACCESS`, `PRIVATE_SERVICE_CONNECT`. |
| `ipAddresses` | `array<string>` | Output only. IPv4 addresses in the format `{octet1}.{octet2}.{octet3}.{octet4}` or IPv6 addresses in the format `{block1}:{block2}:{block3}:{block4}:{block5}:{block6}:{block7}:{block8}`. |
| `modes` | `array<string enum>` | Internet protocol versions for which the instance has IP addresses assigned. Values: `ADDRESS_MODE_UNSPECIFIED`, `MODE_IPV4`, `MODE_IPV6`. |
| `network` | string | The name of the Google Compute Engine VPC network (https://cloud.google.com/vpc/docs/vpc) to which the instance is connected. |
| `pscConfig` | PscConfig | Optional. Private Service Connect configuration. Should only be set when connect_mode is PRIVATE_SERVICE_CONNECT. |
| `reservedIpRange` | string | Optional, reserved_ip_range can have one of the following two types of values. \* CIDR range value when using DIRECT_PEERING connect mode. \* Allocated IP address range (https://cloud.google.com/compute/docs/ip-addresses/reserve-static-internal-ip-address) when using PRIVATE_SERVICE_ACCESS connect mode. When the name of an allocated IP address range is specified, it must be one of the ranges associated with the private service access connection. When specified as a direct CIDR value, it must be a /29 CIDR block for Basic tier, a /24 CIDR block for High Scale tier, or a /26 CIDR block for Enterprise tier in one of the internal IP address ranges (https://www.arin.net/reference/research/statistics/address_filters/) that identifies the range of IP addresses reserved for this instance. For example, 10.0.0.0/29, 192.168.0.0/24 or 192.168.0.0/26, respectively. The range you specify can't overlap with either existing subnets or assigned IP address ranges for other Filestore instances in the selected VPC network. |

### `NfsExportOptions` fields

| Field | Type | Description |
|---|---|---|
| `accessMode` | string enum | Either READ_ONLY, for allowing only read requests on the exported directory, or READ_WRITE, for allowing both read and write requests. The default is READ_WRITE. Values: `ACCESS_MODE_UNSPECIFIED`, `READ_ONLY`, `READ_WRITE`. |
| `anonGid` | string (int64) | An integer representing the anonymous group id with a default value of 65534. Anon_gid may only be set with squash_mode of ROOT_SQUASH. An error will be returned if this field is specified for other squash_mode settings. |
| `anonUid` | string (int64) | An integer representing the anonymous user id with a default value of 65534. Anon_uid may only be set with squash_mode of ROOT_SQUASH. An error will be returned if this field is specified for other squash_mode settings. |
| `ipRanges` | `array<string>` | List of either an IPv4 addresses in the format `{octet1}.{octet2}.{octet3}.{octet4}` or CIDR ranges in the format `{octet1}.{octet2}.{octet3}.{octet4}/{mask size}` which may mount the file share. Overlapping IP ranges are not allowed, both within and across NfsExportOptions. An error will be returned. The limit is 64 IP ranges/addresses for each FileShareConfig among all NfsExportOptions. |
| `network` | string | Optional. The source VPC network for ip_ranges. Required for instances using Private Service Connect, optional otherwise. If provided, must be the same network specified in the `NetworkConfig.network` field. |
| `squashMode` | string enum | Either NO_ROOT_SQUASH, for allowing root access on the exported directory, or ROOT_SQUASH, for not allowing root access. The default is NO_ROOT_SQUASH. Values: `SQUASH_MODE_UNSPECIFIED`, `NO_ROOT_SQUASH`, `ROOT_SQUASH`. |

### `NfsExportOptions` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `accessMode` | string enum | Either READ_ONLY, for allowing only read requests on the exported directory, or READ_WRITE, for allowing both read and write requests. The default is READ_WRITE. Values: `ACCESS_MODE_UNSPECIFIED`, `READ_ONLY`, `READ_WRITE`. |
| `anonGid` | string (int64) | An integer representing the anonymous group id with a default value of 65534. Anon_gid may only be set with squash_mode of ROOT_SQUASH. An error will be returned if this field is specified for other squash_mode settings. |
| `anonUid` | string (int64) | An integer representing the anonymous user id with a default value of 65534. Anon_uid may only be set with squash_mode of ROOT_SQUASH. An error will be returned if this field is specified for other squash_mode settings. |
| `ipRanges` | `array<string>` | List of either an IPv4 addresses in the format `{octet1}.{octet2}.{octet3}.{octet4}` or CIDR ranges in the format `{octet1}.{octet2}.{octet3}.{octet4}/{mask size}` which may mount the file share. Overlapping IP ranges are not allowed, both within and across NfsExportOptions. An error will be returned. The limit is 64 IP ranges/addresses for each FileShareConfig among all NfsExportOptions. |
| `network` | string | Optional. The source VPC network for ip_ranges. Required for instances using Private Service Connect, optional otherwise. If provided, must be the same network specified in the `NetworkConfig.network` field. |
| `securityFlavors` | `array<string enum>` | The security flavors allowed for mount operations. The default is AUTH_SYS. Values: `SECURITY_FLAVOR_UNSPECIFIED`, `AUTH_SYS`, `KRB5`, `KRB5I`, `KRB5P`. |
| `squashMode` | string enum | Either NO_ROOT_SQUASH, for allowing root access on the exported directory, or ROOT_SQUASH, for not allowing root access. The default is NO_ROOT_SQUASH. Values: `SQUASH_MODE_UNSPECIFIED`, `NO_ROOT_SQUASH`, `ROOT_SQUASH`. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `cancelRequested` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have been cancelled successfully have google.longrunning.Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `statusDetail` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `PerformanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `fixedIops` | FixedIOPS | Choose a fixed provisioned IOPS value for the instance, which will remain constant regardless of instance capacity. Value must be a multiple of 1000. If the chosen value is outside the supported range for the instance's capacity during instance creation, instance creation will fail with an `InvalidArgument` error. Similarly, if an instance capacity update would result in a value outside the supported range, the update will fail with an `InvalidArgument` error. |
| `iopsPerTb` | IOPSPerTB | Provision IOPS dynamically based on the capacity of the instance. Provisioned IOPS will be calculated by multiplying the capacity of the instance in TiB by the `iops_per_tb` value. For example, for a 2 TiB instance with an `iops_per_tb` value of 17000 the provisioned IOPS will be 34000. If the calculated value is outside the supported range for the instance's capacity during instance creation, instance creation will fail with an `InvalidArgument` error. Similarly, if an instance capacity update would result in a value outside the supported range, the update will fail with an `InvalidArgument` error. |

### `PerformanceLimits` fields

| Field | Type | Description |
|---|---|---|
| `maxIops` | string (int64) | Output only. The maximum IOPS. |
| `maxReadIops` | string (int64) | Output only. The maximum read IOPS. |
| `maxReadThroughputBps` | string (int64) | Output only. The maximum read throughput in bytes per second. |
| `maxWriteIops` | string (int64) | Output only. The maximum write IOPS. |
| `maxWriteThroughputBps` | string (int64) | Output only. The maximum write throughput in bytes per second. |

### `PromoteReplicaRequest` fields

| Field | Type | Description |
|---|---|---|
| `peerInstance` | string | Optional. The resource name of the peer instance to promote, in the format `projects/{project_id}/locations/{location_id}/instances/{instance_id}`. The peer instance is required if the operation is called on an active instance. |

### `PscConfig` fields

| Field | Type | Description |
|---|---|---|
| `endpointProject` | string | Optional. Consumer service project in which the Private Service Connect endpoint would be set up. This is optional, and only relevant in case the network is a shared VPC. If this is not specified, the endpoint would be setup in the VPC host project. |
| `requestedIpAddress` | string | Optional. Immutable. Optional: The desired IP address for the instance. If not specified, an IP will be automatically allocated. The IP must be from the subnetwork range configured in the Service Connection Policy. This effective ip address is set in the ip_addresses field. use 3 instead of 2 to avoid conflict with the reserved_ip_range field. |

### `ReleaseShareRequest` fields

| Field | Type | Description |
|---|---|---|
| `ipAddress` | string | Required. The IP address of the physical Filestore instance hosting the share. |
| `shareId` | string | Required. The specific share ID on the instance. |

### `ReplicaConfig` fields

| Field | Type | Description |
|---|---|---|
| `lastActiveSyncTime` | string (google-datetime) | Output only. The timestamp of the latest replication snapshot taken on the active instance and is already replicated safely. |
| `peerInstance` | string | Optional. The name of the source instance for the replica, in the format `projects/{project}/locations/{location}/instances/{instance}`. This field is required when creating a replica. |
| `state` | string enum | Output only. The replica state. Values: `STATE_UNSPECIFIED`, `CREATING`, `READY`, `REMOVING`, `FAILED`, `PROMOTING`, `PAUSING`, `PAUSED`, `RESUMING`. |
| `stateReasons` | `array<string enum>` | Output only. Additional information about the replication state, if available. Values: `STATE_REASON_UNSPECIFIED`, `PEER_INSTANCE_UNREACHABLE`, `REMOVE_FAILED`, `PAUSE_FAILED`, `RESUME_FAILED`. |
| `stateUpdateTime` | string (google-datetime) | Output only. The time when the replica state was updated. |

### `Replication` fields

| Field | Type | Description |
|---|---|---|
| `replicas` | `array<ReplicaConfig>` | Optional. Replication configuration for the replica instance associated with this instance. Only a single replica is supported. |
| `role` | string enum | Optional. The replication role. When creating a new replica, this field must be set to `STANDBY`. Values: `ROLE_UNSPECIFIED`, `ACTIVE`, `STANDBY`. |

### `RestoreConfig` fields

| Field | Type | Description |
|---|---|---|
| `pathPatterns` | `array<string>` | Optional. A collection of paths/patterns to restore from the backup. If empty, a full restore is performed. A valid path is relative to the file share's mount point and must not include a trailing slash. The path must start with a leading `/`. Example: If you want to restore `/mnt/share/dir1/file.txt`, the path pattern must be `/dir1/file.txt`. If you want to restore `/mnt/share/dir1/`, the path pattern must be `/dir1`. Currently only single path is supported, Glob patterns are not supported. |

### `RestoreInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `fileShare` | string | Required. Name of the file share in the Filestore instance that the backup is being restored to. |
| `sourceBackup` | string | The resource name of the backup, in the format `projects/{project_number}/locations/{location_id}/backups/{backup_id}`. |

### `RestoreInstanceRequest` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `fileShare` | string | Required. Name of the file share in the Filestore instance that the backup is being restored to. |
| `sourceBackup` | string | The resource name of the backup, in the format `projects/{project_id}/locations/{location_id}/backups/{backup_id}`. |
| `sourceSnapshot` | string | The resource name of the snapshot, in the format `projects/{project_id}/locations/{location_id}/snapshots/{snapshot_id}`. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `RevertInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `targetSnapshotId` | string | Required. The snapshot resource ID, in the format 'my-snapshot', where the specified ID is the {snapshot_id} of the fully qualified name like `projects/{project_id}/locations/{location_id}/instances/{instance_id}/snapshots/{snapshot_id}` |

### `Schedule` fields

| Field | Type | Description |
|---|---|---|
| `day` | string enum | Allows to define schedule that runs specified day of the week. Values: `DAY_OF_WEEK_UNSPECIFIED`, `MONDAY`, `TUESDAY`, `WEDNESDAY`, `THURSDAY`, `FRIDAY`, `SATURDAY`, `SUNDAY`. |
| `duration` | string (google-duration) | Output only. Duration of the time window, set by service producer. |
| `startTime` | TimeOfDay | Time within the window to start the operations. |

### `Share` fields

| Field | Type | Description |
|---|---|---|
| `backup` | string | Immutable. Full name of the Cloud Filestore Backup resource that this Share is restored from, in the format of projects/{project_id}/locations/{location_id}/backups/{backup_id}. Empty, if the Share is created from scratch and not restored from a backup. |
| `capacityGb` | string (int64) | Optional. File share capacity in gigabytes (GB). Filestore defines 1 GB as 1024^3 bytes. Must be greater than 0. Exactly one of capacity_gb or capacity_mb must be specified. |
| `capacityMb` | string (int64) | Optional. File share capacity in Megabytes (MB). Must be greater than 0. Exactly one of capacity_gb or capacity_mb must be specified. |
| `createTime` | string (google-datetime) | Output only. The time when the share was created. |
| `description` | string | A description of the share with 2048 characters or less. Requests with longer descriptions will be rejected. |
| `labels` | `map<string, string>` | Resource labels to represent user provided metadata. |
| `mountName` | string | The mount name of the share. Must be 63 characters or less and consist of uppercase or lowercase letters, numbers, and underscores. |
| `name` | string | Output only. The resource name of the share, in the format `projects/{project_id}/locations/{location_id}/instances/{instance_id}/shares/{share_id}`. |
| `nfsExportOptions` | `array<NfsExportOptions>` (definition for this version: [`NfsExportOptions` (v1beta1)](#nfsexportoptions-v1beta1)) | Nfs Export Options. There is a limit of 10 export options per file share. |
| `state` | string enum | Output only. The share state. Values: `STATE_UNSPECIFIED`, `CREATING`, `READY`, `DELETING`. |

### `Snapshot` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the snapshot was created. |
| `description` | string | A description of the snapshot with 2048 characters or less. Requests with longer descriptions will be rejected. |
| `filesystemUsedBytes` | string (int64) | Output only. The amount of bytes needed to allocate a full copy of the snapshot content |
| `labels` | `map<string, string>` | Resource labels to represent user provided metadata. |
| `name` | string | Output only. The resource name of the snapshot, in the format `projects/{project_id}/locations/{location_id}/instances/{instance_id}/snapshots/{snapshot_id}`. |
| `state` | string enum | Output only. The snapshot state. Values: `STATE_UNSPECIFIED`, `CREATING`, `READY`, `DELETING`. |
| `tags` | `map<string, string>` | Optional. Input only. Immutable. Tag key-value pairs bound to this resource. Each key must be a namespaced name and each value a short name. Example: "123456789012/environment" : "production", "123456789013/costCenter" : "marketing" See the documentation for more information: - Namespaced name: https://cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing#retrieving_tag_key - Short name: https://cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing#retrieving_tag_value |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `TimeOfDay` fields

| Field | Type | Description |
|---|---|---|
| `hours` | integer (int32) | Hours of a day in 24 hour format. Must be greater than or equal to 0 and typically must be less than or equal to 23. An API may choose to allow the value "24:00:00" for scenarios like business closing time. |
| `minutes` | integer (int32) | Minutes of an hour. Must be greater than or equal to 0 and less than or equal to 59. |
| `nanos` | integer (int32) | Fractions of seconds, in nanoseconds. Must be greater than or equal to 0 and less than or equal to 999,999,999. |
| `seconds` | integer (int32) | Seconds of a minute. Must be greater than or equal to 0 and typically must be less than or equal to 59. An API may allow the value 60 if it allows leap-seconds. |

### `UnfreezeVolumeRequest` fields

| Field | Type | Description |
|---|---|---|
| `ipAcls` | `array<NfsExportOptions>` (definitions by version: [`NfsExportOptions` (v1)](#nfsexportoptions), [`NfsExportOptions` (v1beta1)](#nfsexportoptions-v1beta1)) | Optional. IP ACLs defining permissions/ACLs to apply to the unfrozen volume |
| `quota` | string (int64) | Optional. The limit for how much data can be written to this volume, in MiB. |
| `requestId` | string | Optional. A unique ID used to identify the request, so retries are idempotent. Must be a valid UUID4; the zero UUID (`00000000-0000-0000-0000-000000000000`) is not supported. |

### `UpdatePolicy` fields

| Field | Type | Description |
|---|---|---|
| `channel` | string enum | Optional. Relative scheduling channel applied to resource. Values: `UPDATE_CHANNEL_UNSPECIFIED`, `EARLIER`, `LATER`, `WEEK1`, `WEEK2`, `WEEK5`. |
| `denyMaintenancePeriods` | `array<DenyMaintenancePeriod>` | Deny Maintenance Period that is applied to resource to indicate when maintenance is forbidden. The protocol supports zero-to-many such periods, but the current SLM Rollout implementation only supports zero-to-one. |
| `window` | MaintenanceWindow | Optional. Maintenance window that is applied to resources covered by this policy. |

### `Volume` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the volume was created. |
| `description` | string | Optional. A description of the volume with 2048 characters or less. Requests with longer descriptions will be rejected. |
| `ipAcls` | `array<NfsExportOptions>` (definitions by version: [`NfsExportOptions` (v1)](#nfsexportoptions), [`NfsExportOptions` (v1beta1)](#nfsexportoptions-v1beta1)) | Optional. User-defined permissions protecting mount points. |
| `labels` | `map<string, string>` | Optional. Resource labels to represent user provided metadata. |
| `mountPoint` | MountPoint | Output only. The mount point of the volume. |
| `name` | string | Identifier. The resource name of the volume, in the format `projects/{project}/locations/{location}/volumePools/{volume_pool}/volumes/{volume}`. |
| `quotaMib` | string (int64) | Optional. The maximum size of the volume in mebibytes (MiB). |
| `state` | string enum | Optional. The state of the volume. This field is caller-settable via `UpdateVolume` to transition a volume from `HOT` to `COLD` (freezing the volume). In `CreateVolume`, this field is output-only: the volume is created as `HOT` when `ip_acls` is non-empty. When `ip_acls` is empty, the volume may be created `WARM` with no `mount_point` until `ip_acls` are set with `UpdateVolume`. Values: `STATE_UNSPECIFIED`, `CREATING`, `HOT`, `WARM`, `COLD`. |

### `VolumePool` fields

| Field | Type | Description |
|---|---|---|
| `activeVolumeCount` | integer (int32) | Optional. The number of active volumes. Default: 100. |
| `activeVolumeIops` | integer (int32) | Optional. The number of IOPs provisioned per active volume. |
| `autoFreezeDelay` | string (google-duration) | Optional. How long a volume stays `WARM` after it is deactivated before it is automatically frozen (moved to `COLD`). Must be positive if set. Default: 7 days. |
| `createTime` | string (google-datetime) | Output only. The time when the volume pool was created. |
| `defaultVolumeQuotaMib` | integer (int32) | Optional. The default quota per volume in MiB. Must be between 100 MiB and 102400 MiB (100 GiB). Default: 1024 MiB. |
| `description` | string | Optional. A description of the volume pool with 2048 characters or less. |
| `labels` | `map<string, string>` | Optional. Resource labels to represent user provided metadata. |
| `name` | string | Identifier. The resource name of the volume pool, in the format `projects/{project}/locations/{location}/volumePools/{volume_pool}`. |
| `network` | string | Required. The VPC network to which the VolumePool should be attached. Only Private Service Connect (PSC) is supported. |
| `state` | string enum | Output only. The state of the volume pool. Values: `STATE_UNSPECIFIED`, `READY`, `DELETING`, `INVALID`. |
| `uid` | string | Output only. System-assigned unique identifier for the volume pool. |

### `WeeklyCycle` fields

| Field | Type | Description |
|---|---|---|
| `schedule` | `array<Schedule>` | User can specify multiple windows in a week. Minimum of 1 window. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `file` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/file.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261109) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/file.v1.json, v1beta1 (revision 20261029) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/file.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Incomplete in the official docs (the Discovery text above is verbatim): the `computer` description of `ManagedActiveDirectoryConfig` shows the mount command `$mount -o vers=4.1,sec=krb5 my-computer.filestore.: `, whose angle-bracket parts after `my-computer.filestore.` (the rest of the server name and the exported path) were dropped by Discovery; it is not a complete command, so take the mount target from the Filestore documentation for Managed Microsoft AD (Kerberos) instances.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `ManagedActiveDirectoryConfig.computer`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- Deprecated: `GoogleCloudSaasacceleratorManagementProvidersV1MaintenanceSchedule.canReschedule` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `RestoreInstanceRequest.sourceSnapshot` (v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://file.googleapis.com/$discovery/rest?version=v1, https://file.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

---
source:
  - https://sqladmin.googleapis.com/$discovery/rest?version=v1
  - https://sqladmin.googleapis.com/$discovery/rest?version=v1beta4
---

# Cloud SQL Admin API message schemas (sqladmin) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/sqladmin/`.

### `SqlInstancesGetDiskShrinkConfigResponse`

- Instance get disk shrink config response.
- Version: v1 (same fields in v1beta4)

### `SqlInstancesGetLatestRecoveryTimeResponse`

- Instance get latest recovery time response.
- Version: v1 (same fields in v1beta4)

### `SqlInstancesReleaseSsrsLeaseResponse`

- Response for the release SSRS lease request.
- Version: v1 (same fields in v1beta4)

### `SqlInstancesRescheduleMaintenanceRequestBody`

- Reschedule options for maintenance windows.
- Version: v1 (same fields in v1beta4)

### `SqlInstancesResetReplicaSizeRequest`

- Instance reset replica size request.
- Version: v1 (same fields in v1beta4)

### `SqlInstancesStartExternalSyncRequest`

- Instance start external sync request.
- Version: v1 (same fields in v1beta4)

### `SqlInstancesVerifyExternalSyncSettingsRequest`

- Instance verify external sync settings request.
- Version: v1 (same fields in v1beta4)

### `SqlInstancesVerifyExternalSyncSettingsResponse`

- Instance verify external sync settings response.
- Version: v1 (same fields in v1beta4)

### `SqlOutOfDiskReport`

- This message wraps up the information written by out-of-disk detection job.
- Version: v1 (same fields in v1beta4)

### `SqlScheduledMaintenance`

- Any scheduled maintenance for this instance.
- Version: v1 (same fields in v1beta4)

### `SqlServerAuditConfig`

- SQL Server specific audit configuration.
- Version: v1 (same fields in v1beta4)

### `SqlServerDatabaseDetails`

- Represents a Sql Server database on the Cloud SQL instance.
- Version: v1 (same fields in v1beta4)

### `SqlServerEntraIdConfig`

- SQL Server Entra ID configuration.
- Version: v1 (same fields in v1beta4)

### `SqlServerUserDetails`

- Represents a Sql Server user on the Cloud SQL instance.
- Version: v1 (same fields in v1beta4)

### `SqlSubOperationType`

- The sub operation type based on the operation type.
- Version: v1 (same fields in v1beta4)

### `SslCert`

- SslCerts Resource
- Version: v1 (same fields in v1beta4)

### `SslCertDetail`

- SslCertDetail.
- Version: v1 (same fields in v1beta4)

### `SslCertsCreateEphemeralRequest`

- SslCerts create ephemeral certificate request.
- Version: v1 (same fields in v1beta4)

### `SslCertsInsertRequest`

- SslCerts insert request.
- Version: v1 (same fields in v1beta4)

### `SslCertsInsertResponse`

- SslCert insert response.
- Version: v1 (same fields in v1beta4)

### `SslCertsListResponse`

- SslCerts list response.
- Version: v1 (same fields in v1beta4)

### `StartWorkloadCaptureContext`

- The context for the `StartWorkloadCapture` operation, which contains details to start recording the workload (SQL queries) on a Cloud SQL instance.
- Version: v1 (same fields in v1beta4)

### `StartWorkloadReplayContext`

- The context for the `StartWorkloadReplay` operation, which contains details about starting the execution of a captured workload (recorded read and write SQL queries) on a replay instance (the Cloud SQL instance where the recorded SQL queries are executed).
- Version: v1 (same fields in v1beta4)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta4)

### `StopWorkloadCaptureContext`

- The context for the `StopWorkloadCapture` operation, which contains details to stop recording the workload (SQL queries) on a Cloud SQL instance.
- Version: v1 (same fields in v1beta4)

### `StopWorkloadReplayContext`

- The context for the `StopWorkloadReplay` operation, which represents an operation that stops an active workload replay on a target Cloud SQL replay instance.
- Version: v1 (same fields in v1beta4)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `SwitchoverBlueGreenDeploymentRequest`

- Request message for switching over a `BlueGreenDeployment` resource.
- Version: v1 (same fields in v1beta4)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `SyncFlags`

- Initial sync flags for certain Cloud SQL APIs. Currently used for the MySQL external server initial dump.
- Version: v1 (same fields in v1beta4)

### `TargetConfig`

- Deprecated: Use RequestedConfig instead. Configuration specified by the user at creation time for the target (Green) instance.
- Version: v1beta4

### `TargetMetric`

- Target metric for read pool auto scaling.
- Version: v1 (same fields in v1beta4)

### `TargetRole`

- The target instance for the Blue-Green deployment.
- Version: v1 (same fields in v1beta4)

### `Tier`

- A Google Cloud SQL service tier resource.
- Version: v1 (same fields in v1beta4)

### `TiersListResponse`

- Tiers list response.
- Version: v1 (same fields in v1beta4)

### `TruncateLogContext`

- Database Instance truncate log context.
- Version: v1 (same fields in v1beta4)

### `User`

- A Cloud SQL user resource.
- Version: v1 (same fields in v1beta4)

### `UserPasswordValidationPolicy`

- User level password validation policy.
- Version: v1 (same fields in v1beta4)

### `UsersListResponse`

- User list response.
- Version: v1 (same fields in v1beta4)

### `Value`

- The cell value of the table.
- Version: v1 (same fields in v1beta4)

### `WorkloadCapture`

- Captured workload for an instance.
- Version: v1 (same fields in v1beta4)

### `WorkloadCapturesListResponse`

- Instance list captured workloads response.
- Version: v1 (same fields in v1beta4)

### `WorkloadCapturesStartReplayRequest`

- Request to start executing a captured workload on a replay instance (the Cloud SQL instance where the recorded SQL queries are executed).
- Version: v1 (same fields in v1beta4)

### `WorkloadCapturesStartRequest`

- Request to start recording traffic from the primary instance (captured workload).
- Version: v1 (same fields in v1beta4)

### `WorkloadCapturesStopReplayRequest`

- Request to stop an active workload replay on a target Cloud SQL replay instance.
- Version: v1 (same fields in v1beta4)

### `WorkloadCapturesStopRequest`

- Request to stop recording traffic from the primary instance.
- Version: v1 (same fields in v1beta4)

### Shape of `SqlInstancesGetDiskShrinkConfigResponse`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "kind": "string",
  "message": "string",
  "minimalTargetSizeGb": "string (int64)"
}
```

### Example `SqlInstancesGetDiskShrinkConfigResponse` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "kind": "",
  "message": "",
  "minimalTargetSizeGb": "0"
}
```

## Options / Props

### `SqlInstancesGetDiskShrinkConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `kind` | string | This is always `sql#getDiskShrinkConfig`. |
| `message` | string | Additional message to customers. |
| `minimalTargetSizeGb` | string (int64) | The minimum size to which a disk can be shrunk in GigaBytes. |

### `SqlInstancesGetLatestRecoveryTimeResponse` fields

| Field | Type | Description |
|---|---|---|
| `earliestRecoveryTime` | string (google-datetime) | Timestamp, identifies the earliest recovery time of the source instance. |
| `kind` | string | This is always `sql#getLatestRecoveryTime`. |
| `latestRecoveryTime` | string (google-datetime) | Timestamp, identifies the latest recovery time of the source instance. |

### `SqlInstancesReleaseSsrsLeaseResponse` fields

| Field | Type | Description |
|---|---|---|
| `operationId` | string | The unique identifier for this operation. |

### `SqlInstancesRescheduleMaintenanceRequestBody` fields

| Field | Type | Description |
|---|---|---|
| `reschedule` | Reschedule | Required. The type of the reschedule the user wants. |

### `SqlInstancesResetReplicaSizeRequest` fields

| Field | Type | Description |
|---|---|---|
| `location` | string | Optional. Region of the Cloud SQL instance. |

### `SqlInstancesStartExternalSyncRequest` fields

| Field | Type | Description |
|---|---|---|
| `location` | string | Optional. Region of the Cloud SQL instance. |
| `migrationType` | string enum | Optional. MigrationType configures the migration to use physical files or logical dump files. If not set, then the logical dump file configuration is used. Valid values are `LOGICAL` or `PHYSICAL`. Only applicable to MySQL. Values: `MIGRATION_TYPE_UNSPECIFIED`, `LOGICAL`, `PHYSICAL`. |
| `mysqlSyncConfig` | MySqlSyncConfig | MySQL-specific settings for start external sync. |
| `replicaOverwriteEnabled` | boolean | Optional. MySQL only. True if end-user has confirmed that this SES call will wipe replica databases overlapping with the proposed selected_objects. If this field is not set and there are both overlapping and additional databases proposed, an error will be returned. |
| `skipVerification` | boolean | Whether to skip the verification step (VESS). |
| `syncMode` | string enum | External sync mode. Values: `EXTERNAL_SYNC_MODE_UNSPECIFIED`, `ONLINE`, `OFFLINE`. |
| `syncParallelLevel` | string enum | Optional. Parallel level for initial data sync. Currently only applicable for MySQL. Values: `EXTERNAL_SYNC_PARALLEL_LEVEL_UNSPECIFIED`, `MIN`, `OPTIMAL`, `MAX`. |

### `SqlInstancesVerifyExternalSyncSettingsRequest` fields

| Field | Type | Description |
|---|---|---|
| `location` | string | Optional. Region of the Cloud SQL instance. |
| `migrationType` | string enum | Optional. MigrationType configures the migration to use physical files or logical dump files. If not set, then the logical dump file configuration is used. Valid values are `LOGICAL` or `PHYSICAL`. Only applicable to MySQL. Values: `MIGRATION_TYPE_UNSPECIFIED`, `LOGICAL`, `PHYSICAL`. |
| `mysqlSyncConfig` | MySqlSyncConfig | Optional. MySQL-specific settings for start external sync. |
| `selectedObjects` | `array<ExternalSyncSelectedObject>` | Optional. Migrate only the specified objects from the source instance. If this field is empty, then migrate all objects. |
| `syncMode` | string enum | External sync mode Values: `EXTERNAL_SYNC_MODE_UNSPECIFIED`, `ONLINE`, `OFFLINE`. |
| `syncParallelLevel` | string enum | Optional. Parallel level for initial data sync. Only applicable for PostgreSQL. Values: `EXTERNAL_SYNC_PARALLEL_LEVEL_UNSPECIFIED`, `MIN`, `OPTIMAL`, `MAX`. |
| `verifyConnectionOnly` | boolean | Flag to enable verifying connection only |
| `verifyReplicationOnly` | boolean | Optional. Flag to verify settings required by replication setup only |

### `SqlInstancesVerifyExternalSyncSettingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errors` | `array<SqlExternalSyncSettingError>` | List of migration violations. |
| `kind` | string | This is always `sql#migrationSettingErrorList`. |
| `warnings` | `array<SqlExternalSyncSettingError>` | List of migration warnings. |

### `SqlOutOfDiskReport` fields

| Field | Type | Description |
|---|---|---|
| `sqlMinRecommendedIncreaseSizeGb` | integer (int32) | The minimum recommended increase size in GigaBytes This field is consumed by the frontend \* Writers: \* the proactive database wellness job for OOD. \* Readers: |
| `sqlOutOfDiskState` | string enum | This field represents the state generated by the proactive database wellness job for OutOfDisk issues. \* Writers: \* the proactive database wellness job for OOD. \* Readers: \* the proactive database wellness job Values: `SQL_OUT_OF_DISK_STATE_UNSPECIFIED`, `NORMAL`, `SOFT_SHUTDOWN`. |

### `SqlScheduledMaintenance` fields

| Field | Type | Description |
|---|---|---|
| `canDefer` | boolean | — Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `canReschedule` | boolean | If the scheduled maintenance can be rescheduled. |
| `scheduleDeadlineTime` | string (google-datetime) | Maintenance cannot be rescheduled to start beyond this deadline. |
| `startTime` | string (google-datetime) | The start time of any upcoming scheduled maintenance for this instance. |

### `SqlServerAuditConfig` fields

| Field | Type | Description |
|---|---|---|
| `bucket` | string | The name of the destination bucket (e.g., gs://mybucket). |
| `kind` | string | This is always sql#sqlServerAuditConfig |
| `retentionInterval` | string (google-duration) | How long to keep generated audit files. |
| `uploadInterval` | string (google-duration) | How often to upload generated audit files. |

### `SqlServerDatabaseDetails` fields

| Field | Type | Description |
|---|---|---|
| `compatibilityLevel` | integer (int32) | The version of SQL Server with which the database is to be made compatible |
| `recoveryModel` | string | The recovery model of a SQL Server database |

### `SqlServerEntraIdConfig` fields

| Field | Type | Description |
|---|---|---|
| `applicationId` | string | Optional. The application ID for the Entra ID configuration. |
| `kind` | string | Output only. This is always sql#sqlServerEntraIdConfig |
| `tenantId` | string | Optional. The tenant ID for the Entra ID configuration. |

### `SqlServerUserDetails` fields

| Field | Type | Description |
|---|---|---|
| `disabled` | boolean | Indicates if the user has been disabled. |
| `serverRoles` | `array<string>` | Indicates the server roles for this user. |

### `SqlSubOperationType` fields

| Field | Type | Description |
|---|---|---|
| `maintenanceType` | string enum | The type of maintenance to be performed on the instance. Values: `SQL_MAINTENANCE_TYPE_UNSPECIFIED`, `INSTANCE_MAINTENANCE`, `REPLICA_INCLUDED_MAINTENANCE`, `INSTANCE_SELF_SERVICE_MAINTENANCE`, `REPLICA_INCLUDED_SELF_SERVICE_MAINTENANCE`. |

### `SslCert` fields

| Field | Type | Description |
|---|---|---|
| `cert` | string | PEM representation. |
| `certSerialNumber` | string | Serial number, as extracted from the certificate. |
| `commonName` | string | User supplied name. Constrained to \[a-zA-Z.-\_ \]+. |
| `createTime` | string (google-datetime) | The time when the certificate was created in RFC 3339 (https://tools.ietf.org/html/rfc3339) format, for example `2012-11-15T16:19:00.094Z` |
| `expirationTime` | string (google-datetime) | The time when the certificate expires in RFC 3339 (https://tools.ietf.org/html/rfc3339) format, for example `2012-11-15T16:19:00.094Z`. |
| `instance` | string | Name of the database instance. |
| `kind` | string | This is always `sql#sslCert`. |
| `selfLink` | string | The URI of this resource. |
| `sha1Fingerprint` | string | Sha1 Fingerprint. |

### `SslCertDetail` fields

| Field | Type | Description |
|---|---|---|
| `certInfo` | SslCert | The public information about the cert. |
| `certPrivateKey` | string | The private key for the client cert, in pem format. Keep private in order to protect your security. |

### `SslCertsCreateEphemeralRequest` fields

| Field | Type | Description |
|---|---|---|
| `access_token` | string | Access token to include in the signed certificate. |
| `public_key` | string | PEM encoded public key to include in the signed certificate. |

### `SslCertsInsertRequest` fields

| Field | Type | Description |
|---|---|---|
| `commonName` | string | User supplied name. Must be a distinct name from the other certificates for this instance. |

### `SslCertsInsertResponse` fields

| Field | Type | Description |
|---|---|---|
| `clientCert` | SslCertDetail | The new client certificate and private key. |
| `kind` | string | This is always `sql#sslCertsInsert`. |
| `operation` | Operation (definitions by version: [`Operation` (v1)](./sqladmin-1.md#operation), [`Operation` (v1beta4)](./sqladmin-1.md#operation-v1beta4)) | The operation to track the ssl certs insert request. |
| `serverCaCert` | SslCert | The server Certificate Authority's certificate. If this is missing you can force a new one to be generated by calling resetSslConfig method on instances resource. |

### `SslCertsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<SslCert>` | List of client certificates for the instance. |
| `kind` | string | This is always `sql#sslCertsList`. |

### `StartWorkloadCaptureContext` fields

| Field | Type | Description |
|---|---|---|
| `enableLiveReplay` | boolean | Optional. If true, the captured workload is simultaneously executed on a separate, ephemeral Cloud SQL instance. This "live replay" instance is automatically provisioned and is cloned from the source instance. If false (the default), the workload is only stored and no live replay occurs. It can be replayed later using a separate `StartWorkloadReplayRequest`. Note: The workload capture runs continuously until an explicit `StopWorkloadCaptureRequest` is issued. |
| `replayInstance` | string | Optional. Required if `enable_live_replay` is true. The name of the Cloud SQL instance where the captured workload (SQL queries) is being executed, excluding the project ID (for example, `my-replay-instance`). The instance name must start with a lowercase letter and contain only lowercase letters, numbers, and hyphens. The combined length of `project-ID:instance-name` must be 98 characters or less. |

### `StartWorkloadReplayContext` fields

| Field | Type | Description |
|---|---|---|
| `replayInstance` | string | Required. The name of the Cloud SQL instance where the captured workload (SQL queries) is being executed, excluding the project ID (for example, `my-replay-instance`). The instance name must start with a lowercase letter and contain only lowercase letters, numbers, and hyphens. The combined length of `project-ID:instance-name` must be 98 characters or less. |
| `workloadId` | string | Output only. The ID of the workload to start executing on the replay instance. Each workload capture generates a unique ID in the format `workload-` (for example, `workload-1786046400`). Use this ID to start executing the recorded SQL queries. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `StopWorkloadCaptureContext` fields

| Field | Type | Description |
|---|---|---|
| `abortLiveReplay` | boolean | Optional. If true, immediately aborts the concurrent live replay and discards any un-replayed traffic alongside stopping the capture. If false (the default), the capture stops recording new traffic, but the live replay will continue executing until the entire backlog of captured traffic has been replayed. |

### `SyncFlags` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The name of the flag. |
| `value` | string | The value of the flag. This field must be omitted if the flag doesn't take a value. |

### `TargetConfig` fields

| Field | Type | Description |
|---|---|---|
| `databaseVersion` | string | Optional. The target database major version for the upgrade. |

### `TargetMetric` fields

| Field | Type | Description |
|---|---|---|
| `metric` | string | The metric name to be used for auto scaling. |
| `targetValue` | number (float) | The target value for the metric. |

### `TargetRole` fields

| Field | Type | Description |
|---|---|---|
| `sourceId` | InstanceReference | Output only. The source instance paired with this target instance in a blue-green deployment. |

### `Tier` fields

| Field | Type | Description |
|---|---|---|
| `DiskQuota` | string (int64) | The maximum disk size of this tier in bytes. |
| `RAM` | string (int64) | The maximum RAM usage of this tier in bytes. |
| `kind` | string | This is always `sql#tier`. |
| `region` | `array<string>` | The applicable regions for this tier. |
| `tier` | string | An identifier for the machine type, for example, `db-custom-1-3840`. For related information, see Pricing. |

### `TiersListResponse` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<Tier>` | List of tiers. |
| `kind` | string | This is always `sql#tiersList`. |

### `TruncateLogContext` fields

| Field | Type | Description |
|---|---|---|
| `kind` | string | This is always `sql#truncateLogContext`. |
| `logType` | string | The type of log to truncate. Valid values are `MYSQL_GENERAL_TABLE` and `MYSQL_SLOW_TABLE`. |

### `User` fields

| Field | Type | Description |
|---|---|---|
| `databaseRoles` | `array<string>` | Optional. Role memberships of the user |
| `dualPasswordType` | string enum | Dual password status for the user. Values: `DUAL_PASSWORD_TYPE_UNSPECIFIED`, `NO_MODIFY_DUAL_PASSWORD`, `NO_DUAL_PASSWORD`, `DUAL_PASSWORD`. |
| `etag` | string | This field is deprecated and will be removed from a future version of the API. |
| `host` | string | Optional. The host from which the user can connect. For `insert` operations, host defaults to an empty string. For `update` operations, host is specified as part of the request URL. The host name cannot be updated after insertion. For a MySQL instance, it's required; for a PostgreSQL or SQL Server instance, it's optional. |
| `iamEmail` | string | Optional. The full email for an IAM user. For normal database users, this will not be filled. Only applicable to MySQL database users. |
| `iamStatus` | string enum | Indicates if a group is active or inactive for IAM database authentication. Values: `IAM_STATUS_UNSPECIFIED`, `INACTIVE`, `ACTIVE`. |
| `instance` | string | The name of the Cloud SQL instance. This does not include the project ID. Can be omitted for `update` because it is already specified on the URL. |
| `kind` | string | This is always `sql#user`. |
| `name` | string | The name of the user in the Cloud SQL instance. Can be omitted for `update` because it is already specified in the URL. |
| `password` | string | The password for the user. |
| `passwordPolicy` | UserPasswordValidationPolicy | User level password validation policy. |
| `project` | string | The project ID of the project containing the Cloud SQL database. The Google apps domain is prefixed if applicable. Can be omitted for `update` because it is already specified on the URL. |
| `serverRoles` | `array<string>` | Optional. The server roles for the SQL Server login. |
| `sqlserverUserDetails` | SqlServerUserDetails | — |
| `type` | string enum | The user type. It determines the method to authenticate the user during login. The default is the database's built-in user type. Values: `BUILT_IN`, `CLOUD_IAM_USER`, `CLOUD_IAM_SERVICE_ACCOUNT`, `CLOUD_IAM_GROUP`, `CLOUD_IAM_GROUP_USER`, `CLOUD_IAM_GROUP_SERVICE_ACCOUNT`, `CLOUD_IAM_WORKFORCE_IDENTITY`, `ENTRAID_USER`. |

### `UserPasswordValidationPolicy` fields

| Field | Type | Description |
|---|---|---|
| `allowedFailedAttempts` | integer (int32) | Number of failed login attempts allowed before user get locked. |
| `enableFailedAttemptsCheck` | boolean | If true, failed login attempts check will be enabled. |
| `enablePasswordVerification` | boolean | If true, the user must specify the current password before changing the password. This flag is supported only for MySQL. |
| `passwordExpirationDuration` | string (google-duration) | Expiration duration after password is updated. |
| `status` | PasswordStatus | Output only. Read-only password status. |

### `UsersListResponse` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<User>` | List of user resources in the instance. |
| `kind` | string | This is always `sql#usersList`. |
| `nextPageToken` | string | Unused. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `Value` fields

| Field | Type | Description |
|---|---|---|
| `nullValue` | boolean | If cell value is null, then this flag will be set to true. |
| `value` | string | The cell value in string format. |

### `WorkloadCapture` fields

| Field | Type | Description |
|---|---|---|
| `backupId` | string | Output only. The base backup ID associated with the workload capture. |
| `endTime` | string (google-datetime) | Output only. The end time of the workload capture. |
| `replayInstance` | string | Output only. The name of the replay instance, if live replay was enabled. |
| `retentionDays` | integer (int32) | Output only. The retention period in days for the captured workload. |
| `sourceInstance` | string | Output only. The name of the source instance. |
| `startTime` | string (google-datetime) | Output only. The start time of the workload capture. |
| `workloadCaptureState` | string enum | Output only. The state of the workload capture. Values: `STATE_UNSPECIFIED`, `RUNNING`, `COMPLETED`, `FAILED`, `TERMINATED`. |
| `workloadId` | string | Output only. The ID of the captured workload. |

### `WorkloadCapturesListResponse` fields

| Field | Type | Description |
|---|---|---|
| `kind` | string | This is always `sql#workloadCapturesList`. |
| `workloadCaptures` | `array<WorkloadCapture>` | List of captured workloads for the instance. |

### `WorkloadCapturesStartReplayRequest` fields

| Field | Type | Description |
|---|---|---|
| `startWorkloadReplayContext` | StartWorkloadReplayContext | Required. Contains details about the start workload replay operation. |

### `WorkloadCapturesStartRequest` fields

| Field | Type | Description |
|---|---|---|
| `startWorkloadCaptureContext` | StartWorkloadCaptureContext | Optional. Contains details about the start workload capture operation. |

### `WorkloadCapturesStopReplayRequest` fields

| Field | Type | Description |
|---|---|---|
| `stopWorkloadReplayContext` | StopWorkloadReplayContext | Optional. Contains details about the stop workload replay operation. If omitted, default values are used. |

### `WorkloadCapturesStopRequest` fields

| Field | Type | Description |
|---|---|---|
| `stopWorkloadCaptureContext` | StopWorkloadCaptureContext | Optional. Contains details about the stop workload capture operation. |

## Notes

- Generated from the Discovery document(s) v1, v1beta4 of `sqladmin` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/sqladmin.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261018) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/sqladmin.v1.json, v1beta4 (revision 20261018) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/sqladmin.v1beta4.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Deprecated: `SqlScheduledMaintenance.canDefer` (v1, v1beta4) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `TargetConfig` (v1beta4) (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use RequestedConfig instead."
- Deprecated: `User.etag` (v1, v1beta4) (its Discovery description). Replacement or status stated in the description: "This field is deprecated and will be removed from a future version of the API."
- Deprecated: `UsersListResponse.nextPageToken` (v1, v1beta4) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Unused."
- Source: https://sqladmin.googleapis.com/$discovery/rest?version=v1, https://sqladmin.googleapis.com/$discovery/rest?version=v1beta4 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

---
source:
  - https://metastore.googleapis.com/$discovery/rest?version=v1
  - https://metastore.googleapis.com/$discovery/rest?version=v1beta
  - https://metastore.googleapis.com/$discovery/rest?version=v1alpha
---

# Dataproc Metastore API message schemas (metastore)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/metastore/`.

### `AlterMetadataResourceLocationRequest`

- Request message for DataprocMetastore.AlterMetadataResourceLocation.
- Version: v1 (same fields in v1beta, v1alpha)

### `AlterMetadataResourceLocationResponse`

- Response message for DataprocMetastore.AlterMetadataResourceLocation.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AlterTablePropertiesRequest`

- Request message for DataprocMetastore.AlterTableProperties.
- Version: v1 (same fields in v1beta, v1alpha)

### `AuditConfig`

- Specifies the audit configuration for a service. The configuration determines which permission types are logged, and what identities, if any, are exempted from logging. An AuditConfig must have one or more AuditLogConfigs.If there are AuditConfigs for both allServices and a specific service, the union of the two AuditConfigs is used for that service: the log_types specified in each AuditConfig are enabled, and the exempted_members in each AuditLogConfig are exempted.The `Policy` example of this description is shown below with the REST JSON field names. For sampleservice, this policy enables DATA_READ, DATA_WRITE and ADMIN_READ logging. It also exempts jose@example.com from DATA_READ logging, and aliya@example.com from DATA_WRITE logging.
- Version: v1 (same fields in v1beta, v1alpha)

Adapted (not in the official docs): the `Policy` example of the Discovery `AuditConfig` description, with the proto field names `audit_configs`, `audit_log_configs`, `log_type` and `exempted_members` written as the REST JSON names `auditConfigs`, `auditLogConfigs`, `logType` and `exemptedMembers` (see Notes).

```json
{
  "auditConfigs": [
    {
      "service": "allServices",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ",
          "exemptedMembers": [
            "user:jose@example.com"
          ]
        },
        {
          "logType": "DATA_WRITE"
        },
        {
          "logType": "ADMIN_READ"
        }
      ]
    },
    {
      "service": "sampleservice.googleapis.com",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ"
        },
        {
          "logType": "DATA_WRITE",
          "exemptedMembers": [
            "user:aliya@example.com"
          ]
        }
      ]
    }
  ]
}
```

### `AuditLogConfig`

- Provides the configuration for logging a type of permissions. Example (two `AuditLogConfig` values, the elements of `auditLogConfigs` in an `AuditConfig`, with REST JSON field names; example corrected, see Notes): `{ "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }` and `{ "logType": "DATA_WRITE" }`. This enables 'DATA_READ' and 'DATA_WRITE' logging, while exempting jose@example.com from DATA_READ logging.
- Version: v1 (same fields in v1beta, v1alpha)

### `AutoscalingConfig`

- Represents the autoscaling configuration of a metastore service.
- Version: v1 (same fields in v1beta, v1alpha)

### `AuxiliaryVersionConfig`

- Configuration information for the auxiliary service versions.
- Version: v1 (same fields in v1beta, v1alpha)

### `BackendMetastore`

- Represents a backend metastore for the federation.
- Version: v1

### `BackendMetastore` (v1beta)

- Represents a backend metastore for the federation.
- Version: v1beta (same fields in v1alpha)

### `BackfillStatus`

- Backfill status for the migration execution.
- Version: v1 (same fields in v1beta, v1alpha)

### `Backup`

- The details of a backup resource.
- Version: v1 (same fields in v1beta, v1alpha)

### `BigLakeMetastoreMigrationConfig`

- Defines the configuration required to migrate metadata from a Dataproc Metastore service to BigLake Metastore.
- Version: v1

### `BigLakeMetastoreMigrationConfig` (v1beta)

- Defines the configuration required to migrate metadata from a Dataproc Metastore service to BigLake Metastore.
- Version: v1beta (same fields in v1alpha)

### `Binding`

- Associates members, or principals, with a role.
- Version: v1 (same fields in v1beta, v1alpha)

### `CancelMigrationRequest`

- Request message for DataprocMetastore.CancelMigration.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CancelMigrationResponse`

- Response message for DataprocMetastore.CancelMigration.
- Version: v1beta (same fields in v1alpha)

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CatalogReport`

- Aggregated report at the catalog level.
- Version: v1 (same fields in v1beta, v1alpha)

### `CatalogSummary`

- Summary of results for a specific destination catalog.
- Version: v1 (same fields in v1beta, v1alpha)

### `CompleteMigrationRequest`

- Request message for DataprocMetastore.CompleteMigration.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CompleteMigrationResponse`

- Response message for DataprocMetastore.CompleteMigration.
- Version: v1beta (same fields in v1alpha)

### `Consumer`

- Contains information of the customer's network configurations.
- Version: v1 (same fields in v1beta, v1alpha)

### `CustomRegionConfig`

- Deprecated: Use a single region service instead. Custom configuration used to specify regions that the metastore service runs in. Currently only supported in the us multi-region.
- Version: v1beta (same fields in v1alpha)

### `CustomRegionMetadata`

- Deprecated: Use a single region service instead. Metadata about a custom region. This is only populated if the region is a custom region. For single/multi regions, it will be empty.
- Version: v1 (same fields in v1beta, v1alpha)

### `DataCatalogConfig`

- Specifies how metastore metadata should be integrated with the Data Catalog service.
- Version: v1 (same fields in v1beta, v1alpha)

### `DatabaseDump`

- A specification of the location of and metadata about a database dump from a relational database management system.
- Version: v1 (same fields in v1beta, v1alpha)

### `DatabaseReport`

- Aggregated report at the database level.
- Version: v1 (same fields in v1beta, v1alpha)

### `DatabaseSummary`

- Summary of results for a specific database in a catalog.
- Version: v1 (same fields in v1beta, v1alpha)

### `DataplexConfig`

- Specifies how metastore metadata should be integrated with the Dataplex service.
- Version: v1beta (same fields in v1alpha)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EncryptionConfig`

- Encryption settings for the service.
- Version: v1

### `EncryptionConfig` (v1beta)

- Encryption settings for the service.
- Version: v1beta (same fields in v1alpha)

### `ErrorDetails`

- Error details in public error message for DataprocMetastore.QueryMetadata.
- Version: v1 (same fields in v1beta, v1alpha)

### `ExecutionPlan`

- Represents the migration plan for a specific resource (e.g. Database, Table).
- Version: v1 (same fields in v1beta, v1alpha)

### `ExecutionResult`

- Represents the actual migration result for a specific resource (e.g. Database, Table).
- Version: v1 (same fields in v1beta, v1alpha)

### `ExportMetadataRequest`

- Request message for DataprocMetastore.ExportMetadata.
- Version: v1 (same fields in v1beta, v1alpha)

### `Expr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec.Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1 (same fields in v1beta, v1alpha)

### `Federation`

- Represents a federation of multiple backend metastores.
- Version: v1 (same fields in v1beta, v1alpha)

### `HiveConfig`

- Configuration for migrating Hive metadata.
- Version: v1 (same fields in v1beta, v1alpha)

### `HiveMetastoreConfig`

- Specifies configuration information specific to running Hive metastore software as the metastore service.
- Version: v1 (same fields in v1beta, v1alpha)

### `HiveMetastoreVersion`

- A specification of a supported version of the Hive Metastore software.
- Version: v1 (same fields in v1beta, v1alpha)

### `IcebergConfig`

- Configuration for migrating Iceberg metadata.
- Version: v1 (same fields in v1beta, v1alpha)

### `KerberosConfig`

- Configuration information for a Kerberos principal.
- Version: v1 (same fields in v1beta, v1alpha)

### `Lake`

- Represents a Lake resource
- Version: v1beta (same fields in v1alpha)

### `LakehouseProxyConfig`

- Configuration for Dataproc Metastore to Lakehouse proxy routing.In a phased migration, namespaces are migrated from Dataproc Metastore to a Lakehouse Iceberg REST Catalog in batches. Between and after migration phases, the metastore service operates in PROXY state where requests for migrated namespaces are forwarded to the Lakehouse catalog while unmigrated namespaces continue to be served locally by DPMS.
- Version: v1 (same fields in v1beta, v1alpha)

### `LatestBackup`

- The details of the latest scheduled backup.
- Version: v1 (same fields in v1beta, v1alpha)

### `LimitConfig`

- Represents the autoscaling limit configuration of a metastore service.
- Version: v1 (same fields in v1beta, v1alpha)

### `ListBackupsResponse`

- Response message for DataprocMetastore.ListBackups.
- Version: v1 (same fields in v1beta, v1alpha)

### `ListFederationsResponse`

- Response message for ListFederations
- Version: v1 (same fields in v1beta, v1alpha)

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1 (same fields in v1beta, v1alpha)

### `ListMetadataImportsResponse`

- Response message for DataprocMetastore.ListMetadataImports.
- Version: v1 (same fields in v1beta, v1alpha)

### `ListMigrationExecutionsResponse`

- Response message for DataprocMetastore.ListMigrationExecutions.
- Version: v1 (same fields in v1beta, v1alpha)

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1beta, v1alpha)

### `ListServicesResponse`

- Response message for DataprocMetastore.ListServices.
- Version: v1 (same fields in v1beta, v1alpha)

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1beta, v1alpha)

### `LocationMetadata`

- Metadata about the service in a location.
- Version: v1 (same fields in v1beta, v1alpha)

### `MaintenanceWindow`

- Maintenance window. This specifies when Dataproc Metastore may perform system maintenance operation to the service.
- Version: v1 (same fields in v1beta, v1alpha)

### `MessageSet`

- This is proto2's version of MessageSet.DEPRECATED: DO NOT USE FOR NEW FIELDS.If you are using editions or proto2, please make your own extendable messages for your use case. If you are using proto3, please use Any instead.MessageSet was the implementation of extensions for proto1. When proto2 was introduced, extensions were implemented as a first-class feature. This schema for MessageSet was meant to be a "bridge" solution to migrate MessageSet-bearing messages from proto1 to proto2.This schema has been open-sourced only to facilitate the migration of Google products with MessageSet-bearing messages to open-source environments.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `MetadataExport`

- The details of a metadata export operation.
- Version: v1 (same fields in v1beta, v1alpha)

### `MetadataImport`

- A metastore resource that imports metadata.
- Version: v1 (same fields in v1beta, v1alpha)

### `MetadataIntegration`

- Specifies how metastore metadata should be integrated with external services.
- Version: v1

### `MetadataIntegration` (v1beta)

- Specifies how metastore metadata should be integrated with external services.
- Version: v1beta (same fields in v1alpha)

### `MetadataManagementActivity`

- The metadata management activities of the metastore service.
- Version: v1 (same fields in v1beta, v1alpha)

### `MigrationExecution`

- The details of a migration execution resource.
- Version: v1 (same fields in v1beta, v1alpha)

### `MigrationReport`

- Report containing the results of a migration run. This report is generated at the specified path in the BigLakeMetastoreMigrationConfig after the backfill is complete, or when a dry run is executed.
- Version: v1 (same fields in v1beta, v1alpha)

### `MigrationSummary`

- Summary of the migration results.
- Version: v1 (same fields in v1beta, v1alpha)

### `MoveTableToDatabaseRequest`

- Request message for DataprocMetastore.MoveTableToDatabase.
- Version: v1 (same fields in v1beta, v1alpha)

### `MoveTableToDatabaseResponse`

- Response message for DataprocMetastore.MoveTableToDatabase.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `MultiRegionConfig`

- Deprecated: Use a single region service instead. The multi-region config for the Dataproc Metastore service.
- Version: v1beta (same fields in v1alpha)

### `MultiRegionMetadata`

- Deprecated: Use a single region service instead. The metadata for the multi-region that includes the constituent regions. The metadata is only populated if the region is multi-region. For single region or custom dual region, it will be empty.
- Version: v1 (same fields in v1beta, v1alpha)

### `NetworkConfig`

- Network configuration for the Dataproc Metastore service.
- Version: v1

### `NetworkConfig` (v1beta)

- Network configuration for the Dataproc Metastore service.
- Version: v1beta (same fields in v1alpha)

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1beta, v1alpha)

### `OperationMetadata`

- Represents the metadata of a long-running operation.
- Version: v1 (same fields in v1beta, v1alpha)

### `PartitionReport`

- Partition migration report for a Hive table.
- Version: v1 (same fields in v1beta, v1alpha)

### `Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources.A Policy is a collection of bindings. A binding binds one or more members, or principals, to a single role. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A role is a named list of permissions; each role can be an IAM predefined role or a user-created custom role.For some types of Google Cloud resources, a binding can also specify a condition, which is a logical expression that allows access to a resource only if the expression evaluates to true. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies).JSON example: { "bindings": \[ { "role": "roles/resourcemanager.organizationAdmin", "members": \[ "user:mike@example.com", "group:admins@example.com", "domain:google.com", "serviceAccount:my-project-id@appspot.gserviceaccount.com" \] }, { "role": "roles/resourcemanager.organizationViewer", "members": \[ "user:eve@example.com" \], "condition": { "title": "expirable access", "description": "Does not grant access after Sep 2020", "expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } } \], "etag": "BwWWja0YfJA=", "version": 3 } YAML example: bindings: - members: - user:mike@example.com - group:admins@example.com - domain:google.com - serviceAccount:my-project-id@appspot.gserviceaccount.com role: roles/resourcemanager.organizationAdmin - members: - user:eve@example.com role: roles/resourcemanager.organizationViewer condition: title: expirable access description: Does not grant access after Sep 2020 expression: request.time < timestamp('2020-10-01T00:00:00.000Z') etag: BwWWja0YfJA= version: 3 For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1 (same fields in v1beta, v1alpha)

### `QueryMetadataRequest`

- Request message for DataprocMetastore.QueryMetadata.
- Version: v1 (same fields in v1beta, v1alpha)

### `QueryMetadataResponse`

- Response message for DataprocMetastore.QueryMetadata.
- Version: v1 (same fields in v1beta, v1alpha)

### `RemoveIamPolicyRequest`

- Request message for DataprocMetastore.RemoveIamPolicy.
- Version: v1beta (same fields in v1alpha)

### `RemoveIamPolicyResponse`

- Response message for DataprocMetastore.RemoveIamPolicy.
- Version: v1beta (same fields in v1alpha)

### `Restore`

- The details of a metadata restore operation.
- Version: v1 (same fields in v1beta, v1alpha)

### `RestoreServiceRequest`

- Request message for DataprocMetastore.RestoreService.
- Version: v1 (same fields in v1beta, v1alpha)

### `RootCACertificate`

- Deprecated: Use a single region service instead. A gRPC client must install all root CA certificates to connect to a multi-regional Dataproc Metastore service and achieve failover.
- Version: v1beta (same fields in v1alpha)

### `ScalingConfig`

- Represents the scaling configuration of a metastore service.
- Version: v1 (same fields in v1beta, v1alpha)

### `ScheduledBackup`

- This specifies the configuration of scheduled backup.
- Version: v1 (same fields in v1beta, v1alpha)

### `Secret`

- A securely stored value.
- Version: v1 (same fields in v1beta, v1alpha)

### `Service`

- A managed metastore service that serves metadata queries.
- Version: v1

### `Service` (v1beta)

- A managed metastore service that serves metadata queries.
- Version: v1beta (same fields in v1alpha)

### `SetIamPolicyRequest`

- Request message for SetIamPolicy method.
- Version: v1 (same fields in v1beta, v1alpha)

### `StartMigrationRequest`

- Request message for DataprocMetastore.StartMigration.
- Version: v1 (same fields in v1beta, v1alpha)

### `Status`

- The Status type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each Status message contains three pieces of data: error code, error message, and error details.You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta, v1alpha)

### `StatusProto`

- Wire-format for a Status object
- Version: v1 (same fields in v1beta, v1alpha)

### `TableReport`

- Aggregated report at the table level.
- Version: v1 (same fields in v1beta, v1alpha)

### `TableSummary`

- Aggregated summary of results for all tables in a database.
- Version: v1 (same fields in v1beta, v1alpha)

### `TelemetryConfig`

- Telemetry Configuration for the Dataproc Metastore service.
- Version: v1 (same fields in v1beta, v1alpha)

### `TestIamPermissionsRequest`

- Request message for TestIamPermissions method.
- Version: v1 (same fields in v1beta, v1alpha)

### `TestIamPermissionsResponse`

- Response message for TestIamPermissions method.
- Version: v1 (same fields in v1beta, v1alpha)

### `ValueDiff`

- A field-level metadata mismatch for a resource between the source and target.
- Version: v1 (same fields in v1beta, v1alpha)

### Shape of `AlterMetadataResourceLocationRequest`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "locationUri": "string",
  "resourceName": "string"
}
```

### Example `AlterMetadataResourceLocationRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `LOCATION_URI`; replace it with your value.

```json
{
  "locationUri": "LOCATION_URI",
  "resourceName": "RESOURCE_NAME"
}
```

## Options / Props

### `AlterMetadataResourceLocationRequest` fields

| Field | Type | Description |
|---|---|---|
| `locationUri` | string | Required. The new location URI for the metadata resource. |
| `resourceName` | string | Required. The relative metadata resource name in the following format.databases/{database_id} or databases/{database_id}/tables/{table_id} or databases/{database_id}/tables/{table_id}/partitions/{partition_id} |

### `AlterTablePropertiesRequest` fields

| Field | Type | Description |
|---|---|---|
| `properties` | `map<string, string>` | A map that describes the desired values to mutate. If update_mask is empty, the properties will not update. Otherwise, the properties only alters the value whose associated paths exist in the update mask |
| `tableName` | string | Required. The name of the table containing the properties you're altering in the following format.databases/{database_id}/tables/{table_id} |
| `updateMask` | string (google-fieldmask) | A field mask that specifies the metadata table properties that are overwritten by the update. Fields specified in the update_mask are relative to the resource (not to the full request). A field is overwritten if it is in the mask.For example, given the target properties: properties { a: 1 b: 2 } And an update properties: properties { a: 2 b: 3 c: 4 } then if the field mask is:paths: "properties.b", "properties.c"then the result will be: properties { a: 1 b: 3 c: 4 } |

### `AuditConfig` fields

| Field | Type | Description |
|---|---|---|
| `auditLogConfigs` | `array<AuditLogConfig>` | The configuration for logging of each type of permission. |
| `service` | string | Specifies a service that will be enabled for audit logging. For example, storage.googleapis.com, cloudsql.googleapis.com. allServices is a special value that covers all services. |

### `AuditLogConfig` fields

| Field | Type | Description |
|---|---|---|
| `exemptedMembers` | `array<string>` | Specifies the identities that do not cause logging for this type of permission. Follows the same format of Binding.members. |
| `logType` | string enum | The log type that this config enables. Values: `LOG_TYPE_UNSPECIFIED`, `ADMIN_READ`, `DATA_WRITE`, `DATA_READ`. |

### `AutoscalingConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingEnabled` | boolean | Optional. Whether or not autoscaling is enabled for this service. |
| `autoscalingFactor` | number (float) | Output only. The scaling factor of a service with autoscaling enabled. |
| `limitConfig` | LimitConfig | Optional. The LimitConfig of the service. |

### `AuxiliaryVersionConfig` fields

| Field | Type | Description |
|---|---|---|
| `configOverrides` | `map<string, string>` | Optional. A mapping of Hive metastore configuration key-value pairs to apply to the auxiliary Hive metastore (configured in hive-site.xml) in addition to the primary version's overrides. If keys are present in both the auxiliary version's overrides and the primary version's overrides, the value from the auxiliary version's overrides takes precedence. |
| `networkConfig` | NetworkConfig (definitions by version: [`NetworkConfig` (v1)](#networkconfig), [`NetworkConfig` (v1beta, v1alpha)](#networkconfig-v1beta)) | Output only. The network configuration contains the endpoint URI(s) of the auxiliary Hive metastore service. |
| `version` | string | Optional. The Hive metastore version of the auxiliary service. It must be less than the primary Hive metastore service's version. |

### `BackendMetastore` fields

| Field | Type | Description |
|---|---|---|
| `metastoreType` | string enum | The type of the backend metastore. Values: `METASTORE_TYPE_UNSPECIFIED`, `BIGQUERY`, `DATAPROC_METASTORE`. |
| `name` | string | The relative resource name of the metastore that is being federated. The formats of the relative resource names for the currently supported metastores are listed below: BigQuery projects/{project_id} Dataproc Metastore projects/{project_id}/locations/{location}/services/{service_id} |

### `BackendMetastore` (v1beta) fields

| Field | Type | Description |
|---|---|---|
| `metastoreType` | string enum | The type of the backend metastore. Values: `METASTORE_TYPE_UNSPECIFIED`, `DATAPLEX`, `BIGQUERY`, `DATAPROC_METASTORE`. |
| `name` | string | The relative resource name of the metastore that is being federated. The formats of the relative resource names for the currently supported metastores are listed below: BigQuery projects/{project_id} Dataproc Metastore projects/{project_id}/locations/{location}/services/{service_id} |

### `BackfillStatus` fields

| Field | Type | Description |
|---|---|---|
| `migrationSummary` | MigrationSummary | Output only. Summary of the migration results. This is populated after the backfill or dry run is finished. |
| `reportPath` | string | Output only. The Cloud Storage path where the backfill or dry run report is written. Format: "gs://path-to-report". |
| `state` | string enum | Output only. The current state of the backfill (or dry run). Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`. |

### `Backup` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the backup was started. |
| `description` | string | Optional. The description of the backup. |
| `endTime` | string (google-datetime) | Output only. The time when the backup finished creating. |
| `name` | string | Immutable. Identifier. The relative resource name of the backup, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}/backups/{backup_id} |
| `restoringServices` | `array<string>` | Output only. Services that are restoring from the backup. |
| `serviceRevision` | Service (definitions by version: [`Service` (v1)](#service), [`Service` (v1beta, v1alpha)](#service-v1beta)) | Output only. The revision of the service at the time of backup. |
| `state` | string enum | Output only. The current state of the backup. Values: `STATE_UNSPECIFIED`, `CREATING`, `DELETING`, `ACTIVE`, `FAILED`, `RESTORING`. |

### `BigLakeMetastoreMigrationConfig` fields

| Field | Type | Description |
|---|---|---|
| `backfillStatus` | BackfillStatus | Output only. |
| `conflictPolicy` | string enum | Optional. The policy to handle conflicts when migrating resources, defaults to SKIP if not specified. Values: `CONFLICT_POLICY_UNSPECIFIED`, `SKIP`, `OVERWRITE`. |
| `dryRun` | boolean | Optional. If true, performs discovery of requested resources and analysis against the target catalog to come up with a plan for each resource (e.g. Create, Update, Skip, etc.). No metadata is actually migrated. |
| `hiveConfig` | HiveConfig | Optional. At least one of hive_config or iceberg_config must be provided, otherwise, a validation error will be thrown. If only one is provided, the service only migrates tables of that specific type. If both are provided, both Hive and Iceberg tables will be migrated.Configuration for migrating Hive tables to a BigLake Hive catalog. |
| `icebergConfig` | IcebergConfig | Optional. Configuration for migrating Iceberg tables to a BigLake Iceberg REST catalog. |
| `mode` | string enum | Required. Defines the behavior of the migration execution. Values: `MIGRATION_MODE_UNSPECIFIED`, `BACKFILL`. |
| `reportPath` | string | Optional. The Cloud Storage path where the backfill / dry run report should be written. If not provided, the report will be generated in the service's artifacts bucket. Format: "gs://path/to/folder" |

### `BigLakeMetastoreMigrationConfig` (v1beta) fields

| Field | Type | Description |
|---|---|---|
| `backfillStatus` | BackfillStatus | Output only. |
| `conflictPolicy` | string enum | Optional. The policy to handle conflicts when migrating resources, defaults to SKIP if not specified. Values: `CONFLICT_POLICY_UNSPECIFIED`, `SKIP`, `OVERWRITE`. |
| `dryRun` | boolean | Optional. If true, performs discovery of requested resources and analysis against the target catalog to come up with a plan for each resource (e.g. Create, Update, Skip, etc.). No metadata is actually migrated. |
| `hiveConfig` | HiveConfig | Optional. At least one of hive_config or iceberg_config must be provided, otherwise, a validation error will be thrown. If only one is provided, the service only migrates tables of that specific type. If both are provided, both Hive and Iceberg tables will be migrated.Configuration for migrating Hive tables to a BigLake Hive catalog. |
| `icebergConfig` | IcebergConfig | Optional. Configuration for migrating Iceberg tables to a BigLake Iceberg REST catalog. |
| `mode` | string enum | Required. Defines the behavior of the migration execution. Values: `MIGRATION_MODE_UNSPECIFIED`, `BACKFILL`, `INCREMENTAL_SYNC`. |
| `reportPath` | string | Optional. The Cloud Storage path where the backfill / dry run report should be written. If not provided, the report will be generated in the service's artifacts bucket. Format: "gs://path/to/folder" |

### `Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | Expr | The condition that is associated with this binding.If the condition evaluates to true, then this binding applies to the current request.If the condition evaluates to false, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding.To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. members can have the following values: allUsers: A special identifier that represents anyone who is on the internet; with or without a Google account. allAuthenticatedUsers: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. user:{emailid}: An email address that represents a specific Google account. For example, alice@example.com . serviceAccount:{emailid}: An email address that represents a Google service account. For example, my-other-app@appspot.gserviceaccount.com. serviceAccount:{projectid}.svc.id.goog\[{namespace}/{kubernetes-sa}\]: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, my-project.svc.id.goog\[my-namespace/my-kubernetes-sa\]. group:{emailid}: An email address that represents a Google group. For example, admins@example.com. domain:{domain}: The G Suite domain (primary) that represents all the users of that domain. For example, google.com or example.com. principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}: A single identity in a workforce identity pool. principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}: All workforce identities in a group. principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}: All workforce identities with a specific attribute value. principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/\*: All identities in a workforce identity pool. principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}: A single identity in a workload identity pool. principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}: A workload identity pool group. principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}: All identities in a workload identity pool with a certain attribute. principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/\*: All identities in a workload identity pool. deleted:user:{emailid}?uid={uniqueid}: An email address (plus unique identifier) representing a user that has been recently deleted. For example, alice@example.com?uid=123456789012345678901. If the user is recovered, this value reverts to user:{emailid} and the recovered user retains the role in the binding. deleted:serviceAccount:{emailid}?uid={uniqueid}: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901. If the service account is undeleted, this value reverts to serviceAccount:{emailid} and the undeleted service account retains the role in the binding. deleted:group:{emailid}?uid={uniqueid}: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, admins@example.com?uid=123456789012345678901. If the group is recovered, this value reverts to group:{emailid} and the recovered group retains the role in the binding. deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}: Deleted single identity in a workforce identity pool. For example, deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value. |
| `role` | string | Role that is assigned to the list of members, or principals. For example, roles/viewer, roles/editor, or roles/owner.For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `CancelMigrationResponse` fields

| Field | Type | Description |
|---|---|---|
| `migrationExecution` | string | The relative resource name of the migration execution, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}/migrationExecutions/{migration_execution_id}. |

### `CatalogReport` fields

| Field | Type | Description |
|---|---|---|
| `catalog` | string | The name of the catalog (format: projects/\*/catalogs/\*). |
| `catalogType` | string enum | The type of catalog. Values: `CATALOG_TYPE_UNSPECIFIED`, `HIVE`, `ICEBERG`. |
| `databaseReports` | `map<string, DatabaseReport>` | A map of database names to their respective reports. |

### `CatalogSummary` fields

| Field | Type | Description |
|---|---|---|
| `catalog` | string | Output only. The catalog resource name (format: projects/\*/catalogs/\*). |
| `catalogType` | string enum | Output only. The type of the catalog. Values: `CATALOG_TYPE_UNSPECIFIED`, `HIVE`, `ICEBERG`. |
| `databaseSummaries` | `array<DatabaseSummary>` | Output only. Summary of results for each database in the catalog. |

### `CompleteMigrationResponse` fields

| Field | Type | Description |
|---|---|---|
| `migrationExecution` | string | The relative resource name of the migration execution, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}/migrationExecutions/{migration_execution_id}. |

### `Consumer` fields

| Field | Type | Description |
|---|---|---|
| `endpointLocation` | string | Output only. The location of the endpoint URI. Format: projects/{project}/locations/{location}. |
| `endpointUri` | string | Output only. The URI of the endpoint used to access the metastore service. |
| `subnetwork` | string | Immutable. The subnetwork of the customer project from which an IP address is reserved and used as the Dataproc Metastore service's endpoint. It is accessible to hosts in the subnet and to all hosts in a subnet in the same region and same network. There must be at least one IP address available in the subnet's primary range. The subnet is specified in the following form:projects/{project_number}/regions/{region_id}/subnetworks/{subnetwork_id} |

### `CustomRegionConfig` fields

| Field | Type | Description |
|---|---|---|
| `readOnlyRegions` | `array<string>` | Optional. The list of read-only regions where the metastore service runs in. These regions should be part (or subset) of the multi-region. |
| `readWriteRegions` | `array<string>` | Required. The list of read-write regions where the metastore service runs in. These regions should be part (or subset) of the multi-region. |

### `CustomRegionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `optionalReadOnlyRegions` | `array<string>` | The read-only regions for this custom region. |
| `requiredReadWriteRegions` | `array<string>` | The read-write regions for this custom region. |
| `witnessRegion` | string | The Spanner witness region for this custom region. |

### `DataCatalogConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Optional. Defines whether the metastore metadata should be synced to Data Catalog. The default value is to disable syncing metastore metadata to Data Catalog. |

### `DatabaseDump` fields

| Field | Type | Description |
|---|---|---|
| `databaseType` | string enum | The type of the database. Deprecated (`deprecated: true` in the Discovery document; see Notes). Values: `DATABASE_TYPE_UNSPECIFIED`, `MYSQL`. |
| `gcsUri` | string | Optional. A Cloud Storage object or folder URI that specifies the source from which to import metadata. It must begin with gs://. |
| `sourceDatabase` | string | Optional. The name of the source database. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `type` | string enum | Optional. The type of the database dump. If unspecified, defaults to MYSQL. Values: `TYPE_UNSPECIFIED`, `MYSQL`, `AVRO`. |

### `DatabaseReport` fields

| Field | Type | Description |
|---|---|---|
| `database` | string | The name of the database. |
| `executionPlan` | ExecutionPlan | The discovered intent for the database (what we found and what we planned). |
| `executionResult` | ExecutionResult | The actual outcome of the database migration. |
| `tableReports` | `map<string, TableReport>` | A map of table names to their respective reports. |

### `DatabaseSummary` fields

| Field | Type | Description |
|---|---|---|
| `database` | string | Output only. The name of the database. |
| `planAction` | string enum | Output only. The migration plan action for the database. Values: `ACTION_UNSPECIFIED`, `CREATE`, `UPDATE`, `SKIP`, `DEPENDENCY_FAILURE`, `ERROR`. |
| `resultStatus` | string enum | Output only. The migration result status for the database. This is only set if the migration is not a dry run. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`, `SKIPPED`. |
| `tableSummary` | TableSummary | Output only. Aggregated summary of results for all tables in the database. |

### `DataplexConfig` fields

| Field | Type | Description |
|---|---|---|
| `lakeResources` | `map<string, Lake>` | Optional. A reference to the Lake resources that this metastore service is attached to. The key is the lake resource name. Example: projects/{project_number}/locations/{location_id}/lakes/{lake_id}. |

### `EncryptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | Optional. The fully qualified customer provided Cloud KMS key name to use for customer data encryption, in the following format:projects/{project_number}/locations/{location_id}/keyRings/{key_ring_id}/cryptoKeys/{crypto_key_id}. |

### `EncryptionConfig` (v1beta) fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | Optional. The fully qualified customer provided Cloud KMS key name to use for customer data encryption, in the following format:projects/{project_number}/locations/{location_id}/keyRings/{key_ring_id}/cryptoKeys/{crypto_key_id}. |
| `kmsKeys` | `array<string>` | Optional. The list of fully qualified customer provided Cloud KMS key names for the multi-regional service. Each key must be in the following format:projects/{project_number}/locations/{location_id}/keyRings/{key_ring_id}/cryptoKeys/{crypto_key_id}. |

### `ErrorDetails` fields

| Field | Type | Description |
|---|---|---|
| `details` | `map<string, string>` | Additional structured details about this error.Keys define the failure items. Value describes the exception or details of the item. |

### `ExecutionPlan` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | The action that will be taken for a resource during migration. Values: `ACTION_UNSPECIFIED`, `CREATE`, `UPDATE`, `SKIP`, `DEPENDENCY_FAILURE`, `ERROR`. |
| `diffs` | `map<string, ValueDiff>` | A map of field names to their respective value diff. |
| `reason` | string | A human-readable string explaining why the action was chosen. |

### `ExecutionResult` fields

| Field | Type | Description |
|---|---|---|
| `errorMessage` | string | Description of the error if the state is FAILED. |
| `remediation` | string | Remediation steps for the error if the state is FAILED. |
| `state` | string enum | Output only. The state of the migration for a resource. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`, `SKIPPED`. |

### `ExportMetadataRequest` fields

| Field | Type | Description |
|---|---|---|
| `databaseDumpType` | string enum | Optional. The type of the database dump. If unspecified, defaults to MYSQL. Values: `TYPE_UNSPECIFIED`, `MYSQL`, `AVRO`. |
| `destinationGcsFolder` | string | A Cloud Storage URI of a folder, in the format gs:///. A sub-folder containing exported files will be created below it. |
| `requestId` | string | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format). A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |

### `Expr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `Federation` fields

| Field | Type | Description |
|---|---|---|
| `backendMetastores` | `map<string, BackendMetastore>` (definitions by version: [`BackendMetastore` (v1)](#backendmetastore), [`BackendMetastore` (v1beta, v1alpha)](#backendmetastore-v1beta)) | A map from BackendMetastore rank to BackendMetastores from which the federation service serves metadata at query time. The map key represents the order in which BackendMetastores should be evaluated to resolve database names at query time and should be greater than or equal to zero. A BackendMetastore with a lower number will be evaluated before a BackendMetastore with a higher number. |
| `createTime` | string (google-datetime) | Output only. The time when the metastore federation was created. |
| `endpointUri` | string | Output only. The federation endpoint. |
| `labels` | `map<string, string>` | User-defined labels for the metastore federation. |
| `name` | string | Immutable. The relative resource name of the federation, of the form: projects/{project_number}/locations/{location_id}/federations/{federation_id}\`. |
| `state` | string enum | Output only. The current state of the federation. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `UPDATING`, `DELETING`, `ERROR`. |
| `stateMessage` | string | Output only. Additional information about the current state of the metastore federation, if available. |
| `tags` | `map<string, string>` | Optional. Input only. Immutable. Tag keys/values directly bound to this resource. For example: "123/environment": "production", "123/costCenter": "marketing" |
| `uid` | string | Output only. The globally unique resource identifier of the metastore federation. |
| `updateTime` | string (google-datetime) | Output only. The time when the metastore federation was last updated. |
| `version` | string | Immutable. The Apache Hive metastore version of the federation. All backend metastore versions must be compatible with the federation version. |

### `HiveConfig` fields

| Field | Type | Description |
|---|---|---|
| `catalog` | string | Required. The target catalog for migrated databases and tables. Format: "projects/{project_id_or_number}/catalogs/{catalog_id}" |
| `databases` | `array<string>` | Required. The list of databases to migrate to the Hive catalog. Use "\*" to migrate all databases. Note: If Iceberg tables exist in these databases, they will only be migrated if iceberg_config is also specified. |

### `HiveMetastoreConfig` fields

| Field | Type | Description |
|---|---|---|
| `auxiliaryVersions` | `map<string, AuxiliaryVersionConfig>` | Optional. A mapping of Hive metastore version to the auxiliary version configuration. When specified, a secondary Hive metastore service is created along with the primary service. All auxiliary versions must be less than the service's primary version. The key is the auxiliary service name and it must match the regular expression \[a-z\](\[-a-z0-9\]\*\[a-z0-9\])? (restored from the source proto; see Notes). This means that the first character must be a lowercase letter, and all the following characters must be hyphens, lowercase letters, or digits, except the last character, which cannot be a hyphen. |
| `configOverrides` | `map<string, string>` | Optional. A mapping of Hive metastore configuration key-value pairs to apply to the Hive metastore (configured in hive-site.xml). The mappings override system defaults (some keys cannot be overridden). These overrides are also applied to auxiliary versions and can be further customized in the auxiliary version's AuxiliaryVersionConfig. |
| `endpointProtocol` | string enum | Optional. The protocol to use for the metastore service endpoint. If unspecified, defaults to THRIFT. Values: `ENDPOINT_PROTOCOL_UNSPECIFIED`, `THRIFT`, `GRPC`. |
| `kerberosConfig` | KerberosConfig | Optional. Information used to configure the Hive metastore service as a service principal in a Kerberos realm. To disable Kerberos, use the UpdateService method and specify this field's path (hive_metastore_config.kerberos_config) in the request's update_mask while omitting this field from the request's service. |
| `version` | string | Immutable. The Hive metastore schema version. |

### `HiveMetastoreVersion` fields

| Field | Type | Description |
|---|---|---|
| `isDefault` | boolean | Whether version will be chosen by the server if a metastore service is created with a HiveMetastoreConfig that omits the version. |
| `version` | string | The semantic version of the Hive Metastore software. |

### `IcebergConfig` fields

| Field | Type | Description |
|---|---|---|
| `catalog` | string | Required. The target catalog for migrated Iceberg metadata. Format: "projects/{project_id_or_number}/catalogs/{catalog_id}" |
| `namespaces` | `array<string>` | Required. The list of namespaces to migrate to the Iceberg REST catalog. Use "\*" to migrate all namespaces. Note: If Hive tables exist in these namespaces, they will only be migrated if hive_config is also specified. |

### `KerberosConfig` fields

| Field | Type | Description |
|---|---|---|
| `keytab` | Secret | Optional. A Kerberos keytab file that can be used to authenticate a service principal with a Kerberos Key Distribution Center (KDC). |
| `krb5ConfigGcsUri` | string | Optional. A Cloud Storage URI that specifies the path to a krb5.conf file. It is of the form gs://{bucket_name}/path/to/krb5.conf, although the file does not need to be named krb5.conf explicitly. |
| `principal` | string | Optional. A Kerberos principal that exists in the both the keytab the KDC to authenticate as. A typical principal is of the form primary/instance@REALM, but there is no exact format. |

### `Lake` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The Lake resource name. Example: projects/{project_number}/locations/{location_id}/lakes/{lake_id} |

### `LakehouseProxyConfig` fields

| Field | Type | Description |
|---|---|---|
| `catalog` | string | Output only. The Lakehouse Iceberg REST Catalog where requests are being proxied to. Format: projects/{project_id_or_number}/catalogs/{catalog_id}. |
| `namespaces` | `array<string>` | Output only. The list of namespaces currently proxied to the Lakehouse catalog. As each migration batch completes, newly migrated namespaces are added to this list. |

### `LatestBackup` fields

| Field | Type | Description |
|---|---|---|
| `backupId` | string | Output only. The ID of an in-progress scheduled backup. Empty if no backup is in progress. |
| `duration` | string (google-duration) | Output only. The duration of the backup completion. |
| `startTime` | string (google-datetime) | Output only. The time when the backup was started. |
| `state` | string enum | Output only. The current state of the backup. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `SUCCEEDED`, `FAILED`. |

### `LimitConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxScalingFactor` | number (float) | Optional. The highest scaling factor that the service should be autoscaled to. |
| `minScalingFactor` | number (float) | Optional. The lowest scaling factor that the service should be autoscaled to. |

### `ListBackupsResponse` fields

| Field | Type | Description |
|---|---|---|
| `backups` | `array<Backup>` | The backups of the specified service. |
| `nextPageToken` | string | A token that can be sent as page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListFederationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `federations` | `array<Federation>` | The services in the specified location. |
| `nextPageToken` | string | A token that can be sent as page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListMetadataImportsResponse` fields

| Field | Type | Description |
|---|---|---|
| `metadataImports` | `array<MetadataImport>` | The imports in the specified service. |
| `nextPageToken` | string | A token that can be sent as page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListMigrationExecutionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `migrationExecutions` | `array<MigrationExecution>` | The migration executions on the specified service. |
| `nextPageToken` | string | A token that can be sent as page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets ListOperationsRequest.return_partial_success and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `ListServicesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. |
| `services` | `array<Service>` (definitions by version: [`Service` (v1)](#service), [`Service` (v1beta, v1alpha)](#service-v1beta)) | The services in the specified location. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: "us-east1". |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: "projects/example-project/locations/us-east1" |

### `LocationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `customRegionMetadata` | `array<CustomRegionMetadata>` | Deprecated: Use a single region service instead. Possible configurations supported if the current region is a custom region. |
| `multiRegionMetadata` | MultiRegionMetadata | Deprecated: Use a single region service instead. The multi-region metadata if the current region is a multi-region. |
| `supportedHiveMetastoreVersions` | `array<HiveMetastoreVersion>` | The versions of Hive Metastore that can be used when creating a new metastore service in this location. The server guarantees that exactly one HiveMetastoreVersion in the list will set is_default. |

### `MaintenanceWindow` fields

| Field | Type | Description |
|---|---|---|
| `dayOfWeek` | string enum | Optional. The day of week, when the window starts. Values: `DAY_OF_WEEK_UNSPECIFIED`, `MONDAY`, `TUESDAY`, `WEDNESDAY`, `THURSDAY`, `FRIDAY`, `SATURDAY`, `SUNDAY`. |
| `hourOfDay` | integer (int32) | Optional. The hour of day (0-23) when the window starts. |

### `MetadataExport` fields

| Field | Type | Description |
|---|---|---|
| `databaseDumpType` | string enum | Output only. The type of the database dump. Values: `TYPE_UNSPECIFIED`, `MYSQL`, `AVRO`. |
| `destinationGcsUri` | string | Output only. A Cloud Storage URI of a folder that metadata are exported to, in the form of gs:////, where is automatically generated. |
| `endTime` | string (google-datetime) | Output only. The time when the export ended. |
| `startTime` | string (google-datetime) | Output only. The time when the export started. |
| `state` | string enum | Output only. The current state of the export. Values: `STATE_UNSPECIFIED`, `RUNNING`, `SUCCEEDED`, `FAILED`, `CANCELLED`. |

### `MetadataImport` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the metadata import was started. |
| `databaseDump` | DatabaseDump | Immutable. A database dump from a pre-existing metastore's database. |
| `description` | string | Optional. The description of the metadata import. |
| `endTime` | string (google-datetime) | Output only. The time when the metadata import finished. |
| `name` | string | Immutable. Identifier. The relative resource name of the metadata import, of the form:projects/{project_number}/locations/{location_id}/services/{service_id}/metadataImports/{metadata_import_id}. |
| `state` | string enum | Output only. The current state of the metadata import. Values: `STATE_UNSPECIFIED`, `RUNNING`, `SUCCEEDED`, `UPDATING`, `FAILED`. |
| `updateTime` | string (google-datetime) | Output only. The time when the metadata import was last updated. |

### `MetadataIntegration` fields

| Field | Type | Description |
|---|---|---|
| `dataCatalogConfig` | DataCatalogConfig | Optional. The integration config for the Data Catalog service. |

### `MetadataIntegration` (v1beta) fields

| Field | Type | Description |
|---|---|---|
| `dataCatalogConfig` | DataCatalogConfig | Optional. The integration config for the Data Catalog service. |
| `dataplexConfig` | DataplexConfig | Optional. The integration config for the Dataplex service. |

### `MetadataManagementActivity` fields

| Field | Type | Description |
|---|---|---|
| `metadataExports` | `array<MetadataExport>` | Output only. The latest metadata exports of the metastore service. |
| `restores` | `array<Restore>` | Output only. The latest restores of the metastore service. |

### `MigrationExecution` fields

| Field | Type | Description |
|---|---|---|
| `biglakeMetastoreMigrationConfig` | BigLakeMetastoreMigrationConfig (definitions by version: [`BigLakeMetastoreMigrationConfig` (v1)](#biglakemetastoremigrationconfig), [`BigLakeMetastoreMigrationConfig` (v1beta, v1alpha)](#biglakemetastoremigrationconfig-v1beta)) | Configuration information specific to migrating from Dataproc Metastore to BigLake Metastore. |
| `createTime` | string (google-datetime) | Output only. The time when the migration execution was started. |
| `endTime` | string (google-datetime) | Output only. The time when the migration execution finished. |
| `name` | string | Output only. The relative resource name of the migration execution, in the following form: projects/{project_number}/locations/{location_id}/services/{service_id}/migrationExecutions/{migration_execution_id} |
| `phase` | string enum | Output only. Deprecated: Phase was designed for incoming migrations to Dataproc Metastore, not applicable when migrating away from it. The current phase of the migration execution. Values: `PHASE_UNSPECIFIED`, `REPLICATION`, `CUTOVER`. |
| `state` | string enum | Output only. The current state of the migration execution. Values: `STATE_UNSPECIFIED`, `STARTING`, `RUNNING`, `CANCELLING`, `AWAITING_USER_ACTION`, `SUCCEEDED`, `FAILED`, `CANCELLED`, `DELETING`, `ROLLED_BACK`. |
| `stateMessage` | string | Output only. Additional information about the current state of the migration execution. |

### `MigrationReport` fields

| Field | Type | Description |
|---|---|---|
| `catalogReports` | `array<CatalogReport>` | Output only. Detailed results for each catalog involved in the migration. |
| `summary` | MigrationSummary | Output only. High-level summary of the migration results. |

### `MigrationSummary` fields

| Field | Type | Description |
|---|---|---|
| `catalogSummaries` | `array<CatalogSummary>` | Output only. Summary of results for each catalog involved in the migration. |
| `createTime` | string (google-datetime) | Output only. The UTC time when the source metadata read was initiated. |
| `dryRun` | boolean | Output only. Whether the migration was a dry run. |
| `endTime` | string (google-datetime) | Output only. The UTC time when the report was written. |
| `service` | string | Output only. The Dataproc Metastore service name (format: projects/\*/locations/\*/services/\*) on which the migration was executed. |

### `MoveTableToDatabaseRequest` fields

| Field | Type | Description |
|---|---|---|
| `dbName` | string | Required. The name of the database where the table resides. |
| `destinationDbName` | string | Required. The name of the database where the table should be moved. |
| `tableName` | string | Required. The name of the table to be moved. |

### `MultiRegionConfig` fields

| Field | Type | Description |
|---|---|---|
| `certificates` | `array<RootCACertificate>` | Output only. Deprecated: Use a single region service instead. The list of root CA certificates that a gRPC client uses to connect to a multi-regional Dataproc Metastore service. |
| `customRegionConfig` | CustomRegionConfig | Immutable. Deprecated: Use a single region service instead. |

### `MultiRegionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `constituentRegions` | `array<string>` | The regions constituting the multi-region. |
| `continent` | string | The continent for this multi-region. |
| `witnessRegion` | string | The Spanner witness region for this multi-region. |

### `NetworkConfig` fields

| Field | Type | Description |
|---|---|---|
| `consumers` | `array<Consumer>` | Immutable. The consumer-side network configuration for the Dataproc Metastore instance. |

### `NetworkConfig` (v1beta) fields

| Field | Type | Description |
|---|---|---|
| `consumers` | `array<Consumer>` | Immutable. The consumer-side network configuration for the Dataproc Metastore instance. |
| `customRoutesEnabled` | boolean | Optional. Enables custom routes to be imported and exported for the Dataproc Metastore service's peered VPC network. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is false, it means the operation is still in progress. If true, the operation is completed, and either error or response is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the name should be a resource name ending with operations/{unique_id}. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as Delete, the response is google.protobuf.Empty. If the original method is standard Get/Create/Update, the response should be the resource. For other methods, the response should have the type XxxResponse, where Xxx is the original method name. For example, if the original method name is TakeSnapshot(), the inferred response type is TakeSnapshotResponse. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the caller has requested cancellation of the operation. Operations that have successfully been cancelled have google.longrunning.Operation.error value with a google.rpc.Status.code of 1, corresponding to Code.CANCELLED. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `PartitionReport` fields

| Field | Type | Description |
|---|---|---|
| `partitionFailedCount` | string (int64) | The number of partitions that failed to migrate at the target. |
| `partitionSuccessCount` | string (int64) | The number of partitions successfully migrated at the target. |
| `state` | string enum | Output only. The state of the partition migration. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `PARTIALLY_SUCCEEDED`, `FAILED`. |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `auditConfigs` | `array<AuditConfig>` | Specifies cloud audit logging configuration for this policy. |
| `bindings` | `array<Binding>` | Associates a list of members, or principals, with a role. Optionally, may specify a condition that determines how and when the bindings are applied. Each of the bindings must contain at least one principal.The bindings in a Policy can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the bindings grant 50 different roles to user:alice@example.com, and not to any other principal, then you can add another 1,450 principals to the bindings in the Policy. |
| `etag` | string (byte) | etag is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the etag in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An etag is returned in the response to getIamPolicy, and systems are expected to put that etag in the request to setIamPolicy to ensure that their change will be applied to the same version of the policy.Important: If you use IAM Conditions, you must include the etag field whenever you call setIamPolicy. If you omit this field, then IAM allows you to overwrite a version 3 policy with a version 1 policy, and all of the conditions in the version 3 policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy.Valid values are 0, 1, and 3. Requests that specify an invalid value are rejected.Any operation that affects conditional role bindings must specify version 3. This requirement applies to the following operations: Getting a policy that includes a conditional role binding Adding a conditional role binding to a policy Changing a conditional role binding in a policy Removing any role binding, with or without a condition, from a policy that includes conditionsImportant: If you use IAM Conditions, you must include the etag field whenever you call setIamPolicy. If you omit this field, then IAM allows you to overwrite a version 3 policy with a version 1 policy, and all of the conditions in the version 3 policy are lost.If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset.To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `QueryMetadataRequest` fields

| Field | Type | Description |
|---|---|---|
| `query` | string | Required. A read-only SQL query to execute against the metadata database. The query cannot change or mutate the data. |

### `QueryMetadataResponse` fields

| Field | Type | Description |
|---|---|---|
| `resultManifestUri` | string | The manifest URI is link to a JSON instance in Cloud Storage. This instance manifests immediately along with QueryMetadataResponse. The content of the URI is not retriable until the long-running operation query against the metadata finishes. |

### `RemoveIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `asynchronous` | boolean | Optional. Removes IAM policy attached to database or table asynchronously when it is set. The default is false. |

### `RemoveIamPolicyResponse` fields

| Field | Type | Description |
|---|---|---|
| `success` | boolean | True if the policy is successfully removed. |

### `Restore` fields

| Field | Type | Description |
|---|---|---|
| `backup` | string | Output only. The relative resource name of the metastore service backup to restore from, in the following form:projects/{project_id}/locations/{location_id}/services/{service_id}/backups/{backup_id}. |
| `backupLocation` | string | Optional. A Cloud Storage URI specifying where the backup artifacts are stored, in the format gs:///. |
| `details` | string | Output only. The restore details containing the revision of the service to be restored to, in format of JSON. |
| `endTime` | string (google-datetime) | Output only. The time when the restore ended. |
| `startTime` | string (google-datetime) | Output only. The time when the restore started. |
| `state` | string enum | Output only. The current state of the restore. Values: `STATE_UNSPECIFIED`, `RUNNING`, `SUCCEEDED`, `FAILED`, `CANCELLED`. |
| `type` | string enum | Output only. The type of restore. Values: `RESTORE_TYPE_UNSPECIFIED`, `FULL`, `METADATA_ONLY`. |

### `RestoreServiceRequest` fields

| Field | Type | Description |
|---|---|---|
| `backup` | string | Optional. The relative resource name of the metastore service backup to restore from, in the following form:projects/{project_id}/locations/{location_id}/services/{service_id}/backups/{backup_id}. Mutually exclusive with backup_location, and exactly one of the two must be set. |
| `backupLocation` | string | Optional. A Cloud Storage URI specifying the location of the backup artifacts, namely - backup avro files under "avro/", backup_metastore.json and service.json, in the following form:gs://. Mutually exclusive with backup, and exactly one of the two must be set. |
| `requestId` | string | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format). A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |
| `restoreType` | string enum | Optional. The type of restore. If unspecified, defaults to METADATA_ONLY. Values: `RESTORE_TYPE_UNSPECIFIED`, `FULL`, `METADATA_ONLY`. |

### `RootCACertificate` fields

| Field | Type | Description |
|---|---|---|
| `certificate` | string | Deprecated: Use a single region service instead. The root CA certificate in PEM format. The maximum length is 65536 bytes. |
| `expirationTime` | string (google-datetime) | Deprecated: Use a single region service instead. The certificate expiration time in timestamp format. |

### `ScalingConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingConfig` | AutoscalingConfig | Optional. The autoscaling configuration. |
| `instanceSize` | string enum | An enum of readable instance sizes, with each instance size mapping to a float value (e.g. InstanceSize.EXTRA_SMALL = scaling_factor(0.1)) Values: `INSTANCE_SIZE_UNSPECIFIED`, `EXTRA_SMALL`, `SMALL`, `MEDIUM`, `LARGE`, `EXTRA_LARGE`. |
| `scalingFactor` | number (float) | Scaling factor, increments of 0.1 for values less than 1.0, and increments of 1.0 for values greater than 1.0. |

### `ScheduledBackup` fields

| Field | Type | Description |
|---|---|---|
| `backupLocation` | string | Optional. A Cloud Storage URI of a folder, in the format gs:///. A sub-folder containing backup files will be stored below it. |
| `cronSchedule` | string | Optional. The scheduled interval in Cron format, see https://en.wikipedia.org/wiki/Cron The default is empty: scheduled backup is not enabled. Must be specified to enable scheduled backups. |
| `enabled` | boolean | Optional. Defines whether the scheduled backup is enabled. The default value is false. |
| `latestBackup` | LatestBackup | Output only. The details of the latest scheduled backup. |
| `nextScheduledTime` | string (google-datetime) | Output only. The time when the next backups execution is scheduled to start. |
| `timeZone` | string | Optional. Specifies the time zone to be used when interpreting cron_schedule. Must be a time zone name from the time zone database (https://en.wikipedia.org/wiki/List_of_tz_database_time_zones), e.g. America/Los_Angeles or Africa/Abidjan. If left unspecified, the default is UTC. |

### `Secret` fields

| Field | Type | Description |
|---|---|---|
| `cloudSecret` | string | Optional. The relative resource name of a Secret Manager secret version, in the following form:projects/{project_number}/secrets/{secret_id}/versions/{version_id}. |

### `Service` fields

| Field | Type | Description |
|---|---|---|
| `artifactGcsUri` | string | Output only. A Cloud Storage URI (starting with gs://) that specifies where artifacts related to the metastore service are stored. |
| `createTime` | string (google-datetime) | Output only. The time when the metastore service was created. |
| `databaseType` | string enum | Immutable. The database type that the Metastore service stores its data. Values: `DATABASE_TYPE_UNSPECIFIED`, `MYSQL`, `SPANNER`. |
| `deletionProtection` | boolean | Optional. Indicates if the dataproc metastore should be protected against accidental deletions. |
| `encryptionConfig` | EncryptionConfig (definition for this version: [`EncryptionConfig` (v1)](#encryptionconfig)) | Immutable. Information used to configure the Dataproc Metastore service to encrypt customer data at rest. Cannot be updated. |
| `endpointUri` | string | Output only. The URI of the endpoint used to access the metastore service. |
| `hiveMetastoreConfig` | HiveMetastoreConfig | Configuration information specific to running Hive metastore software as the metastore service. |
| `labels` | `map<string, string>` | User-defined labels for the metastore service. |
| `lakehouseProxyConfig` | LakehouseProxyConfig | Output only. The Lakehouse proxy routing configuration for the metastore service. |
| `maintenanceWindow` | MaintenanceWindow | Optional. The one hour maintenance window of the metastore service. This specifies when the service can be restarted for maintenance purposes in UTC time. Maintenance window is not needed for services with the SPANNER database type. |
| `metadataIntegration` | MetadataIntegration (definition for this version: [`MetadataIntegration` (v1)](#metadataintegration)) | Optional. The setting that defines how metastore metadata should be integrated with external services and systems. |
| `metadataManagementActivity` | MetadataManagementActivity | Output only. The metadata management activities of the metastore service. |
| `name` | string | Immutable. Identifier. The relative resource name of the metastore service, in the following format:projects/{project_number}/locations/{location_id}/services/{service_id}. |
| `network` | string | Immutable. The relative resource name of the VPC network on which the instance can be accessed. It is specified in the following form:projects/{project_number}/global/networks/{network_id}. |
| `networkConfig` | NetworkConfig (definition for this version: [`NetworkConfig` (v1)](#networkconfig)) | Optional. The configuration specifying the network settings for the Dataproc Metastore service. |
| `port` | integer (int32) | Optional. The TCP port at which the metastore service is reached. Default: 9083. |
| `releaseChannel` | string enum | Immutable. The release channel of the service. If unspecified, defaults to STABLE. Values: `RELEASE_CHANNEL_UNSPECIFIED`, `CANARY`, `STABLE`. |
| `scalingConfig` | ScalingConfig | Optional. Scaling configuration of the metastore service. |
| `scheduledBackup` | ScheduledBackup | Optional. The configuration of scheduled backup for the metastore service. |
| `state` | string enum | Output only. The current state of the metastore service. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `SUSPENDING`, `SUSPENDED`, `UPDATING`, `DELETING`, `ERROR`, `AUTOSCALING`, `MIGRATING`, `PROXY`. |
| `stateMessage` | string | Output only. Additional information about the current state of the metastore service, if available. |
| `tags` | `map<string, string>` | Optional. Input only. Immutable. Tag keys/values directly bound to this resource. For example: "123/environment": "production", "123/costCenter": "marketing" |
| `telemetryConfig` | TelemetryConfig | Optional. The configuration specifying telemetry settings for the Dataproc Metastore service. If unspecified defaults to JSON. |
| `tier` | string enum | Optional. The tier of the service. Values: `TIER_UNSPECIFIED`, `DEVELOPER`, `ENTERPRISE`. |
| `uid` | string | Output only. The globally unique resource identifier of the metastore service. |
| `updateTime` | string (google-datetime) | Output only. The time when the metastore service was last updated. |

### `Service` (v1beta) fields

| Field | Type | Description |
|---|---|---|
| `artifactGcsUri` | string | Output only. A Cloud Storage URI (starting with gs://) that specifies where artifacts related to the metastore service are stored. |
| `createTime` | string (google-datetime) | Output only. The time when the metastore service was created. |
| `databaseType` | string enum | Immutable. The database type that the Metastore service stores its data. Values: `DATABASE_TYPE_UNSPECIFIED`, `MYSQL`, `SPANNER`. |
| `deletionProtection` | boolean | Optional. Indicates if the dataproc metastore should be protected against accidental deletions. |
| `encryptionConfig` | EncryptionConfig (definition for this version: [`EncryptionConfig` (v1beta, v1alpha)](#encryptionconfig-v1beta)) | Immutable. Information used to configure the Dataproc Metastore service to encrypt customer data at rest. Cannot be updated. |
| `endpointUri` | string | Output only. The URI of the endpoint used to access the metastore service. |
| `hiveMetastoreConfig` | HiveMetastoreConfig | Configuration information specific to running Hive metastore software as the metastore service. |
| `labels` | `map<string, string>` | User-defined labels for the metastore service. |
| `lakehouseProxyConfig` | LakehouseProxyConfig | Output only. The Lakehouse proxy routing configuration for the metastore service. |
| `maintenanceWindow` | MaintenanceWindow | Optional. The one hour maintenance window of the metastore service. This specifies when the service can be restarted for maintenance purposes in UTC time. Maintenance window is not needed for services with the SPANNER database type. |
| `metadataIntegration` | MetadataIntegration (definition for this version: [`MetadataIntegration` (v1beta, v1alpha)](#metadataintegration-v1beta)) | Optional. The setting that defines how metastore metadata should be integrated with external services and systems. |
| `metadataManagementActivity` | MetadataManagementActivity | Output only. The metadata management activities of the metastore service. |
| `multiRegionConfig` | MultiRegionConfig | Optional. Deprecated: Use a single region service instead. Specifies the multi-region configuration information for the Hive metastore service. |
| `name` | string | Immutable. Identifier. The relative resource name of the metastore service, in the following format:projects/{project_number}/locations/{location_id}/services/{service_id}. |
| `network` | string | Immutable. The relative resource name of the VPC network on which the instance can be accessed. It is specified in the following form:projects/{project_number}/global/networks/{network_id}. |
| `networkConfig` | NetworkConfig (definition for this version: [`NetworkConfig` (v1beta, v1alpha)](#networkconfig-v1beta)) | Optional. The configuration specifying the network settings for the Dataproc Metastore service. |
| `port` | integer (int32) | Optional. The TCP port at which the metastore service is reached. Default: 9083. |
| `releaseChannel` | string enum | Immutable. The release channel of the service. If unspecified, defaults to STABLE. Values: `RELEASE_CHANNEL_UNSPECIFIED`, `CANARY`, `STABLE`. |
| `scalingConfig` | ScalingConfig | Optional. Scaling configuration of the metastore service. |
| `scheduledBackup` | ScheduledBackup | Optional. The configuration of scheduled backup for the metastore service. |
| `state` | string enum | Output only. The current state of the metastore service. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `SUSPENDING`, `SUSPENDED`, `UPDATING`, `DELETING`, `ERROR`, `AUTOSCALING`, `MIGRATING`, `PROXY`. |
| `stateMessage` | string | Output only. Additional information about the current state of the metastore service, if available. |
| `tags` | `map<string, string>` | Optional. Input only. Immutable. Tag keys/values directly bound to this resource. For example: "123/environment": "production", "123/costCenter": "marketing" |
| `telemetryConfig` | TelemetryConfig | Optional. The configuration specifying telemetry settings for the Dataproc Metastore service. If unspecified defaults to JSON. |
| `tier` | string enum | Optional. The tier of the service. Values: `TIER_UNSPECIFIED`, `DEVELOPER`, `ENTERPRISE`. |
| `uid` | string | Output only. The globally unique resource identifier of the metastore service. |
| `updateTime` | string (google-datetime) | Output only. The time when the metastore service was last updated. |

### `SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | Policy | REQUIRED: The complete policy to be applied to the resource. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |
| `updateMask` | string (google-fieldmask) | OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used:paths: "bindings, etag" |

### `StartMigrationRequest` fields

| Field | Type | Description |
|---|---|---|
| `migrationExecution` | MigrationExecution | Required. The configuration details for the migration. |
| `migrationExecutionId` | string | Optional. The ID to use for the migration execution, which will become the final component of the migration execution's resource name. If not specified, a UUID will be generated.This value must be between 2 and 63 characters long inclusive, begin with a letter, end with a letter or number, and valid characters are a-z0-9-. |
| `requestId` | string | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format) A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `StatusProto` fields

| Field | Type | Description |
|---|---|---|
| `canonicalCode` | integer (int32) | copybara:strip_begin((internal link)) copybara:strip_end_and_replace optional int32 canonical_code = 6; |
| `code` | integer (int32) | Numeric code drawn from the space specified below. Often, this is the canonical error space, and code is drawn from (internal link) copybara:strip_begin((internal link)) copybara:strip_end_and_replace optional int32 code = 1; |
| `message` | string | Detail message copybara:strip_begin((internal link)) copybara:strip_end_and_replace optional string message = 3; |
| `messageSet` | MessageSet | message_set associates an arbitrary proto message with the status. copybara:strip_begin((internal link)) copybara:strip_end_and_replace optional proto2.bridge.MessageSet message_set = 5; |
| `space` | string | copybara:strip_begin((internal link)) Space to which this status belongs copybara:strip_end_and_replace optional string space = 2; // Space to which this status belongs |

### `TableReport` fields

| Field | Type | Description |
|---|---|---|
| `executionPlan` | ExecutionPlan | The discovered intent for the table (what we found and what we planned). |
| `executionResult` | ExecutionResult | The actual outcome of the table migration. |
| `partitionDiscoveredCount` | string (int64) | The total number of partitions identified at the source during discovery. This is only relevant for Hive Partitioned tables. |
| `partitionReport` | PartitionReport | Report containing the results of partition migration for this table. This is only relevant for Hive Partitioned tables. |
| `table` | string | The name of the table. |

### `TableSummary` fields

| Field | Type | Description |
|---|---|---|
| `partitionDiscoveredCount` | string (int64) | Output only. Partition migration summary across all Hive tables in the database.The total number of partitions discovered at the source. |
| `partitionFailedCount` | string (int64) | Output only. The total number of partitions that failed to migrate at the target. |
| `partitionSuccessCount` | string (int64) | Output only. The total number of partitions successfully migrated at the target. |
| `planCounts` | `map<string, string (int64)>` | Output only. Number of tables with a specific migration plan action. The key is the action name (e.g. CREATE, UPDATE, SKIP, etc.). |
| `resultCounts` | `map<string, string (int64)>` | Output only. Number of tables with a specific migration result status. The key is the status name (e.g. SUCCEEDED, FAILED, SKIPPED, etc.). This is only set if the migration is not a dry run. |

### `TelemetryConfig` fields

| Field | Type | Description |
|---|---|---|
| `logFormat` | string enum | Optional. The output format of the Dataproc Metastore service's logs. Values: `LOG_FORMAT_UNSPECIFIED`, `LEGACY`, `JSON`. |

### `TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the resource. Permissions with wildcards (such as \* or storage.\*) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of TestPermissionsRequest.permissions that the caller is allowed. |

### `ValueDiff` fields

| Field | Type | Description |
|---|---|---|
| `sourceValue` | string | The value of the field at the source. |
| `targetValue` | string | The value of the field at the target. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `metastore` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/metastore.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260916) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/metastore.v1.json, v1beta (revision 20260916) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/metastore.v1beta.json, v1alpha (revision 20260916) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/metastore.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Adapted from the Discovery document: the `AuditConfig` description embeds an "Example Policy with multiple AuditConfigs" in one line with the proto field names (`audit_configs`, `audit_log_configs`, `log_type`, `exempted_members`); this page shows it as a JSON block of a `Policy` with the REST JSON (camelCase) field names; the values are unchanged.
- Caution (the Discovery text above is verbatim): the `migrationExecutionId` description of `StartMigrationRequest` reads "valid characters are a-z0-9-.", which looks like a character class that lost its square brackets in the Discovery document (as in the other descriptions of this API that were checked against the proto); the field is not in the public metastore protos (`google/cloud/metastore/v1/metastore.proto` and `v1alpha/metastore.proto` at googleapis commit `97f6460`, and v1 at `2ebce05`), so the original is not known. The same sentence says the value "must be between 2 and 63 characters long inclusive, begin with a letter, end with a letter or number".
- Corrected from the Discovery document: the `AuditLogConfig` description gives the example `{ "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] }`, which is the `auditLogConfigs` array of the parent `AuditConfig` written with proto field names, not an `AuditLogConfig` value; the table shows the two array elements as `AuditLogConfig` values with the REST JSON (camelCase) field names `logType` and `exemptedMembers` (a whole `AuditConfig` with the same values in REST JSON: `{ "service": "allServices", "auditLogConfigs": [ { "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }, { "logType": "DATA_WRITE" } ] }`).
- Corrected from the source proto: the auxiliary service name regular expression of `HiveMetastoreConfig.auxiliaryVersions` lost its bracket expressions in the Discovery documents (shown as `a-z?`); the proto comments read "it must match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`" (backticks added) (`google/cloud/metastore/v1/metastore.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/metastore/v1/metastore.proto, and the v1alpha proto at the same path, commit `97f6460`, retrieved 2026-11-28; the v1beta Discovery document has the same text, and the v1beta proto was not checked).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `ExportMetadataRequest.destinationGcsFolder`, `MetadataExport.destinationGcsUri`, `Restore.backupLocation`, `ScheduledBackup.backupLocation`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `CustomRegionConfig` (v1beta, v1alpha) (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use a single region service instead."
- Deprecated: `CustomRegionMetadata` (v1, v1beta, v1alpha) (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use a single region service instead."
- Deprecated: `DatabaseDump.databaseType` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `DatabaseDump.sourceDatabase` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `LocationMetadata.customRegionMetadata` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use a single region service instead."
- Deprecated: `LocationMetadata.multiRegionMetadata` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use a single region service instead."
- Deprecated: `MigrationExecution.phase` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `MultiRegionConfig` (v1beta, v1alpha) (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use a single region service instead."
- Deprecated: `MultiRegionConfig.certificates` (v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use a single region service instead."
- Deprecated: `MultiRegionConfig.customRegionConfig` (v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use a single region service instead."
- Deprecated: `MultiRegionMetadata` (v1, v1beta, v1alpha) (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use a single region service instead."
- Deprecated: `RootCACertificate` (v1beta, v1alpha) (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use a single region service instead."
- Deprecated: `RootCACertificate.certificate` (v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use a single region service instead."
- Deprecated: `RootCACertificate.expirationTime` (v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use a single region service instead."
- Deprecated: `Service.multiRegionConfig` (v1beta, v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use a single region service instead."
- Source: https://metastore.googleapis.com/$discovery/rest?version=v1, https://metastore.googleapis.com/$discovery/rest?version=v1beta, https://metastore.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

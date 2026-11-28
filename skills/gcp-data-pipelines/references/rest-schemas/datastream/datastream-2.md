---
source:
  - https://datastream.googleapis.com/$discovery/rest?version=v1
  - https://datastream.googleapis.com/$discovery/rest?version=v1alpha1
---

# Datastream API message schemas (datastream) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/datastream/`.

### `ServiceNowProfile`

- Profile for connecting to a ServiceNow source.
- Version: v1

### `ServiceNowSourceConfig`

- Configuration for syncing data from a ServiceNow source.
- Version: v1

### `SingleTargetDataset`

- A single target dataset to which all data will be streamed.
- Version: v1

### `SourceCatalog`

- Source catalog.
- Version: v1

### `SourceConfig`

- The configuration of the stream source.
- Version: v1

### `SourceConfig` (v1alpha1)

- The configuration of the stream source.
- Version: v1alpha1

### `SourceHierarchyDatasets`

- Destination datasets are created so that hierarchy of the destination data objects matches the source hierarchy.
- Version: v1

### `SourceObject`

- Source object.
- Version: v1

### `SourceObjectIdentifier`

- Represents an identifier of an object in the data source.
- Version: v1

### `SourceObjectIdentifier` (v1alpha1)

- Represents an identifier of an object in the data source.
- Version: v1alpha1

### `SourceProperty`

- Source property.
- Version: v1

### `SpannerChangeStreamPosition`

- Represents a position in a Spanner change stream from which to start replicating.
- Version: v1

### `SpannerColumn`

- Spanner column.
- Version: v1

### `SpannerDatabase`

- Spanner database structure.
- Version: v1

### `SpannerObjectIdentifier`

- Spanner data source object identifier.
- Version: v1

### `SpannerProfile`

- Profile for connecting to a Spanner source.
- Version: v1

### `SpannerSchema`

- Spanner schema.
- Version: v1

### `SpannerSourceConfig`

- Configuration for syncing data from a Spanner source.
- Version: v1

### `SpannerTable`

- Spanner table.
- Version: v1

### `SpecificStartPosition`

- CDC strategy to start replicating from a specific position in the source.
- Version: v1

### `SqlServerChangeTables`

- Configuration to use Change Tables CDC read method.
- Version: v1

### `SqlServerColumn`

- SQLServer Column.
- Version: v1

### `SqlServerDdlConfig`

- DDL configuration for change tables.
- Version: v1

### `SqlServerLsnPosition`

- SQL Server LSN position
- Version: v1

### `SqlServerObjectIdentifier`

- SQLServer data source object identifier.
- Version: v1

### `SqlServerProfile`

- Profile for connecting to a SQLServer source.
- Version: v1

### `SqlServerRdbms`

- SQLServer database structure.
- Version: v1

### `SqlServerSchema`

- SQLServer schema.
- Version: v1

### `SqlServerSourceConfig`

- Configuration for syncing data from a SQLServer source.
- Version: v1

### `SqlServerSslConfig`

- SQL Server SSL configuration information.
- Version: v1

### `SqlServerTable`

- SQLServer table.
- Version: v1

### `SqlServerTransactionLogs`

- Configuration to use Transaction Logs CDC read method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `SrvConnectionFormat`

- Srv connection format.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `StandardConnectionFormat`

- Standard connection format.
- Version: v1

### `StartBackfillJobRequest`

- Request for manually initiating a backfill job for a specific stream object.
- Version: v1

### `StartBackfillJobResponse`

- Response for manually initiating a backfill job for a specific stream object.
- Version: v1 (same fields in v1alpha1)

### `StaticServiceIpConnectivity`

- Static IP address connectivity. Used when the source database is configured to allow incoming connections from the Datastream public IP addresses for the region specified in the connection profile.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1alpha1)

### `StopBackfillJobRequest`

- Request for manually stopping a running backfill job for a specific stream object.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `StopBackfillJobResponse`

- Response for manually stop a backfill job for a specific stream object.
- Version: v1 (same fields in v1alpha1)

### `Stream`

- A resource representing streaming data from a source to a destination.
- Version: v1

### `Stream` (v1alpha1)

- Version: v1alpha1

### `StreamLargeObjects`

- Configuration to stream large object values.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `StreamObject`

- A specific stream object (e.g a specific DB table).
- Version: v1

### `StreamObject` (v1alpha1)

- A specific stream object (e.g a specific DB table).
- Version: v1alpha1

### `TimeUnitPartition`

- Time unit column partitioning. see https://cloud.google.com/bigquery/docs/partitioned-tables#date_timestamp_partitioned_tables
- Version: v1

### `UserCredentials`

- Deprecated: Salesforce is retiring Username-Password authentication. Use `Oauth2ClientCredentials` instead.
- Version: v1

### `UserPasswordCredentials`

- User-password credentials.
- Version: v1

### `Validation`

- A validation to perform on a stream.
- Version: v1

### `Validation` (v1alpha1)

- Version: v1alpha1

### `ValidationMessage`

- Represent user-facing validation result message.
- Version: v1 (same fields in v1alpha1)

### `ValidationResult`

- Contains the current validation results.
- Version: v1 (same fields in v1alpha1)

### `VpcPeeringConfig`

- The VPC Peering configuration is used to create VPC peering between Datastream and the consumer's VPC.
- Version: v1

### `VpcPeeringConfig` (v1alpha1)

- The VPC Peering configuration is used to create VPC peering between Datastream and the consumer's VPC.
- Version: v1alpha1

### `WorkdayProfile`

- Profile for connecting to a Workday source.
- Version: v1

### `WorkdaySourceConfig`

- Configuration for syncing data from a Workday source.
- Version: v1

### Shape of `ServiceNowProfile`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "instance": "string",
  "oauthClientCredentials": "OauthClientCredentials",
  "userPasswordCredentials": "UserPasswordCredentials"
}
```

### Example `ServiceNowProfile` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `INSTANCE`; replace it with your value.

```json
{
  "instance": "INSTANCE",
  "oauthClientCredentials": {},
  "userPasswordCredentials": {}
}
```

## Options / Props

### `ServiceNowProfile` fields

| Field | Type | Description |
|---|---|---|
| `instance` | string | Required. The instance of the ServiceNow account. This is the \`\` part of the URL `https://.service-now.com`. |
| `oauthClientCredentials` | OauthClientCredentials | Credentials for authenticating with the ServiceNow API. |
| `userPasswordCredentials` | UserPasswordCredentials | User-password authentication. |

### `ServiceNowSourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `excludeObjects` | SourceCatalog | Optional. The objects to exclude from the stream. |
| `includeObjects` | SourceCatalog | Optional. The objects to retrieve from the source. |
| `pollingInterval` | string (google-duration) | Required. Incremental sync polling interval for all objects. If not set, a default value of `5 minutes` is used. The duration must be from `5 minutes` to `24 hours`, inclusive. |

### `SingleTargetDataset` fields

| Field | Type | Description |
|---|---|---|
| `datasetId` | string | The dataset ID of the target dataset. DatasetIds allowed characters: https://cloud.google.com/bigquery/docs/reference/rest/v2/datasets#datasetreference. |

### `SourceCatalog` fields

| Field | Type | Description |
|---|---|---|
| `objects` | `array<SourceObject>` | Optional. Source objects in the catalog. |

### `SourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataverseSourceConfig` | DataverseSourceConfig | Dataverse data source configuration. |
| `mongodbSourceConfig` | MongodbSourceConfig | MongoDB data source configuration. |
| `mysqlSourceConfig` | MysqlSourceConfig (definition for this version: [`MysqlSourceConfig` (v1)](./datastream-1.md#mysqlsourceconfig)) | MySQL data source configuration. |
| `oracleSourceConfig` | OracleSourceConfig (definition for this version: [`OracleSourceConfig` (v1)](./datastream-1.md#oraclesourceconfig)) | Oracle data source configuration. |
| `postgresqlSourceConfig` | PostgresqlSourceConfig | PostgreSQL data source configuration. |
| `salesforceMarketingCloudSourceConfig` | SalesforceMarketingCloudSourceConfig | Salesforce Marketing Cloud data source configuration. |
| `salesforceSourceConfig` | SalesforceSourceConfig | Salesforce data source configuration. |
| `serviceNowSourceConfig` | ServiceNowSourceConfig | ServiceNow data source configuration. |
| `sourceConnectionProfile` | string | Required. Source connection profile resource. Format: `projects/{project}/locations/{location}/connectionProfiles/{name}` |
| `spannerSourceConfig` | SpannerSourceConfig | Spanner data source configuration. |
| `sqlServerSourceConfig` | SqlServerSourceConfig | SQLServer data source configuration. |
| `workdaySourceConfig` | WorkdaySourceConfig | Optional. Workday data source configuration. |

### `SourceConfig` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `mysqlSourceConfig` | MysqlSourceConfig (definition for this version: [`MysqlSourceConfig` (v1alpha1)](./datastream-1.md#mysqlsourceconfig-v1alpha1)) | MySQL data source configuration |
| `oracleSourceConfig` | OracleSourceConfig (definition for this version: [`OracleSourceConfig` (v1alpha1)](./datastream-1.md#oraclesourceconfig-v1alpha1)) | Oracle data source configuration |
| `sourceConnectionProfileName` | string | Required. Source connection profile identifier. |

### `SourceHierarchyDatasets` fields

| Field | Type | Description |
|---|---|---|
| `datasetTemplate` | DatasetTemplate | The dataset template to use for dynamic dataset creation. |
| `projectId` | string | Optional. The project id of the BigQuery dataset. If not specified, the project will be inferred from the stream resource. |

### `SourceObject` fields

| Field | Type | Description |
|---|---|---|
| `objectName` | string | Required. The object name. |
| `properties` | `array<SourceProperty>` | Optional. Source properties. When unspecified as part of include objects, includes everything, when unspecified as part of exclude objects, excludes nothing. |

### `SourceObjectIdentifier` fields

| Field | Type | Description |
|---|---|---|
| `mongodbIdentifier` | MongodbObjectIdentifier | MongoDB data source object identifier. |
| `mysqlIdentifier` | MysqlObjectIdentifier | Mysql data source object identifier. |
| `oracleIdentifier` | OracleObjectIdentifier | Oracle data source object identifier. |
| `postgresqlIdentifier` | PostgresqlObjectIdentifier | PostgreSQL data source object identifier. |
| `salesforceIdentifier` | SalesforceObjectIdentifier | Salesforce data source object identifier. |
| `spannerIdentifier` | SpannerObjectIdentifier | Spanner data source object identifier. |
| `sqlServerIdentifier` | SqlServerObjectIdentifier | SQLServer data source object identifier. |

### `SourceObjectIdentifier` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `mysqlIdentifier` | MysqlObjectIdentifier | Mysql data source object identifier. |
| `oracleIdentifier` | OracleObjectIdentifier | Oracle data source object identifier. |

### `SourceProperty` fields

| Field | Type | Description |
|---|---|---|
| `primaryKey` | boolean | Optional. Whether or not the property is a primary key. |
| `properties` | `array<SourceProperty>` | Optional. Source properties. When specified, it means that the current property contains nested properties of its own. When unspecified as part of include objects, includes everything, when unspecified as part of exclude objects, excludes nothing. |
| `propertyName` | string | Required. The property name. |

### `SpannerChangeStreamPosition` fields

| Field | Type | Description |
|---|---|---|
| `startTime` | string (google-datetime) | Required. The timestamp to start change stream queries from. The timestamp must be a positive value. |

### `SpannerColumn` fields

| Field | Type | Description |
|---|---|---|
| `column` | string | Required. The column name. |
| `dataType` | string | Optional. Spanner data type. |
| `isPrimaryKey` | boolean | Optional. Whether or not the column is a primary key. |
| `ordinalPosition` | string (int64) | Optional. The ordinal position of the column in the table. |

### `SpannerDatabase` fields

| Field | Type | Description |
|---|---|---|
| `schemas` | `array<SpannerSchema>` | Optional. Spanner schemas in the database. |

### `SpannerObjectIdentifier` fields

| Field | Type | Description |
|---|---|---|
| `schema` | string | Optional. The schema name. |
| `table` | string | Required. The table name. |

### `SpannerProfile` fields

| Field | Type | Description |
|---|---|---|
| `database` | string | Required. Immutable. Cloud Spanner database resource. This field is immutable. Must be in the format: projects/{project}/instances/{instance}/databases/{database_id}. |
| `host` | string | Optional. The Spanner endpoint to connect to. Defaults to the global endpoint (https://spanner.googleapis.com). Must be in the format: https://spanner.{region}.rep.googleapis.com. |

### `SpannerSchema` fields

| Field | Type | Description |
|---|---|---|
| `schema` | string | Required. The schema name. |
| `tables` | `array<SpannerTable>` | Optional. Spanner tables in the schema. |

### `SpannerSourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `backfillDataBoostEnabled` | boolean | Optional. Whether to use Data Boost for Spanner backfills. Defaults to false if not set. |
| `changeStreamName` | string | Required. Immutable. The change stream name to use for the stream. |
| `excludeObjects` | SpannerDatabase | Optional. The Spanner objects to avoid retrieving. If some objects are both included and excluded, an error will be thrown. |
| `fgacRole` | string | Optional. The FGAC role to use for the stream. |
| `includeObjects` | SpannerDatabase | Optional. The Spanner objects to retrieve from the data source. If some objects are both included and excluded, an error will be thrown. |
| `maxConcurrentBackfillTasks` | integer (int32) | Optional. Maximum number of concurrent backfill tasks. |
| `maxConcurrentCdcTasks` | integer (int32) | Optional. Maximum number of concurrent CDC tasks. |
| `spannerRpcPriority` | string enum | Optional. The RPC priority to use for the stream. Values: `SPANNER_RPC_PRIORITY_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`. |

### `SpannerTable` fields

| Field | Type | Description |
|---|---|---|
| `columns` | `array<SpannerColumn>` | Optional. Spanner columns in the table. |
| `table` | string | Required. The table name. |

### `SpecificStartPosition` fields

| Field | Type | Description |
|---|---|---|
| `mongodbChangeStreamPosition` | MongodbChangeStreamPosition | MongoDB change stream position to start replicating from. |
| `mysqlGtidPosition` | MysqlGtidPosition | MySQL GTID set to start replicating from. |
| `mysqlLogPosition` | MysqlLogPosition | MySQL specific log position to start replicating from. |
| `oracleScnPosition` | OracleScnPosition | Oracle SCN to start replicating from. |
| `spannerChangeStreamPosition` | SpannerChangeStreamPosition | Optional. Spanner change stream position to start replicating from. |
| `sqlServerLsnPosition` | SqlServerLsnPosition | SqlServer LSN to start replicating from. |

### `SqlServerChangeTables` fields

| Field | Type | Description |
|---|---|---|
| `ddlConfig` | SqlServerDdlConfig | Optional. DDL configuration for change tables. |

### `SqlServerColumn` fields

| Field | Type | Description |
|---|---|---|
| `column` | string | The column name. |
| `dataType` | string | The SQLServer data type. |
| `length` | integer (int32) | Column length. |
| `nullable` | boolean | Whether or not the column can accept a null value. |
| `ordinalPosition` | integer (int32) | The ordinal position of the column in the table. |
| `precision` | integer (int32) | Column precision. |
| `primaryKey` | boolean | Whether or not the column represents a primary key. |
| `scale` | integer (int32) | Column scale. |

### `SqlServerDdlConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoCreateNewCaptureInstanceOnDdl` | boolean | Optional. If set to true, Datastream will automatically create a new capture instance when DDL is detected on a table.The customer will be responsible for deleting it so that the next set of DDLs can be handled. The default is false and it means that DDL's will not be handled . |
| `autoDeleteOldCaptureInstance` | boolean | Optional. If set to true, Datastream will automatically delete the old capture instance after creating a new one to support a DDL change. The default is false and means that the customer has to delete the old capture instance manually. |

### `SqlServerLsnPosition` fields

| Field | Type | Description |
|---|---|---|
| `lsn` | string | Required. Log sequence number (LSN) from where Logs will be read |

### `SqlServerObjectIdentifier` fields

| Field | Type | Description |
|---|---|---|
| `schema` | string | Required. The schema name. |
| `table` | string | Required. The table name. |

### `SqlServerProfile` fields

| Field | Type | Description |
|---|---|---|
| `database` | string | Required. Database for the SQLServer connection. |
| `hostname` | string | Required. Hostname for the SQLServer connection. |
| `password` | string | Optional. Password for the SQLServer connection. Mutually exclusive with the `secret_manager_stored_password` field. |
| `port` | integer (int32) | Port for the SQLServer connection, default value is 1433. |
| `secretManagerStoredPassword` | string | Optional. A reference to a Secret Manager resource name storing the SQLServer connection password. Mutually exclusive with the `password` field. |
| `sslConfig` | SqlServerSslConfig | Optional. SSL configuration for the SQLServer connection. |
| `username` | string | Required. Username for the SQLServer connection. |

### `SqlServerRdbms` fields

| Field | Type | Description |
|---|---|---|
| `schemas` | `array<SqlServerSchema>` | SQLServer schemas in the database server. |

### `SqlServerSchema` fields

| Field | Type | Description |
|---|---|---|
| `schema` | string | The schema name. |
| `tables` | `array<SqlServerTable>` | Tables in the schema. |

### `SqlServerSourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `changeTables` | SqlServerChangeTables | CDC reader reads from change tables. |
| `excludeObjects` | SqlServerRdbms | The SQLServer objects to exclude from the stream. |
| `includeObjects` | SqlServerRdbms | The SQLServer objects to include in the stream. |
| `maxConcurrentBackfillTasks` | integer (int32) | Max concurrent backfill tasks. |
| `maxConcurrentCdcTasks` | integer (int32) | Max concurrent CDC tasks. |
| `transactionLogs` | SqlServerTransactionLogs | CDC reader reads from transaction logs. |

### `SqlServerSslConfig` fields

| Field | Type | Description |
|---|---|---|
| `basicEncryption` | BasicEncryption | If set, Datastream will enforce encryption without authenticating server identity. Server certificates will be trusted by default. |
| `encryptionAndServerValidation` | EncryptionAndServerValidation | If set, Datastream will enforce encryption and authenticate server identity. |
| `encryptionNotEnforced` | EncryptionNotEnforced | If set, Datastream will not enforce encryption. If the DB server mandates encryption, then connection will be encrypted but server identity will not be authenticated. |

### `SqlServerTable` fields

| Field | Type | Description |
|---|---|---|
| `columns` | `array<SqlServerColumn>` | SQLServer columns in the schema. When unspecified as part of include/exclude objects, includes/excludes everything. |
| `table` | string | The table name. |

### `StandardConnectionFormat` fields

| Field | Type | Description |
|---|---|---|
| `directConnection` | boolean | Optional. Deprecated: Use the `additional_options` map to specify the `directConnection` parameter instead. For example: `additional_options = {"directConnection": "true"}`. Specifies whether the client connects directly to the host\[:port\] in the connection URI. |

### `StartBackfillJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `eventFilter` | EventFilter | Optional. Optional event filter. If not set, or empty, the backfill will be performed on the entire object. This is currently used for partial backfill and only supported for SQL sources. |

### `StartBackfillJobResponse` fields

| Field | Type | Description |
|---|---|---|
| `object` | StreamObject (definitions by version: [`StreamObject` (v1)](#streamobject), [`StreamObject` (v1alpha1)](#streamobject-v1alpha1)) | The stream object resource a backfill job was started for. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `StopBackfillJobResponse` fields

| Field | Type | Description |
|---|---|---|
| `object` | StreamObject (definitions by version: [`StreamObject` (v1)](#streamobject), [`StreamObject` (v1alpha1)](#streamobject-v1alpha1)) | The stream object resource the backfill job was stopped for. |

### `Stream` fields

| Field | Type | Description |
|---|---|---|
| `backfillAll` | BackfillAllStrategy (definition for this version: [`BackfillAllStrategy` (v1)](./datastream-1.md#backfillallstrategy)) | Automatically backfill objects included in the stream source configuration. Specific objects can be excluded. |
| `backfillNone` | BackfillNoneStrategy | Do not automatically backfill any objects. |
| `createTime` | string (google-datetime) | Output only. The creation time of the stream. |
| `customerManagedEncryptionKey` | string | Immutable. A reference to a KMS encryption key. If provided, it will be used to encrypt the data. If left blank, data will be encrypted using an internal Stream-specific encryption key provisioned through KMS. |
| `destinationConfig` | DestinationConfig (definition for this version: [`DestinationConfig` (v1)](./datastream-1.md#destinationconfig)) | Required. Destination connection profile configuration. |
| `displayName` | string | Required. Display name. |
| `errors` | `array<Error>` | Output only. Errors on the Stream. |
| `labels` | `map<string, string>` | Labels. |
| `lastRecoveryTime` | string (google-datetime) | Output only. If the stream was recovered, the time of the last recovery. Note: This field is currently experimental. |
| `name` | string | Output only. Identifier. The stream's name. |
| `ruleSets` | `array<RuleSet>` | Optional. Rule sets to apply to the stream. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `sourceConfig` | SourceConfig (definition for this version: [`SourceConfig` (v1)](#sourceconfig)) | Required. Source connection profile configuration. |
| `state` | string enum | The state of the stream. Values: `STATE_UNSPECIFIED`, `NOT_STARTED`, `RUNNING`, `PAUSED`, `MAINTENANCE`, `FAILED`, `FAILED_PERMANENTLY`, `STARTING`, `DRAINING`. |
| `updateTime` | string (google-datetime) | Output only. The last update time of the stream. |

### `Stream` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `backfillAll` | BackfillAllStrategy (definition for this version: [`BackfillAllStrategy` (v1alpha1)](./datastream-1.md#backfillallstrategy-v1alpha1)) | Automatically backfill objects included in the stream source configuration. Specific objects can be excluded. |
| `backfillNone` | BackfillNoneStrategy | Do not automatically backfill any objects. |
| `createTime` | string (google-datetime) | Output only. The creation time of the stream. |
| `customerManagedEncryptionKey` | string | Immutable. A reference to a KMS encryption key. If provided, it will be used to encrypt the data. If left blank, data will be encrypted using an internal Stream-specific encryption key provisioned through KMS. |
| `destinationConfig` | DestinationConfig (definition for this version: [`DestinationConfig` (v1alpha1)](./datastream-1.md#destinationconfig-v1alpha1)) | Required. Destination connection profile configuration. |
| `displayName` | string | Required. Display name. |
| `errors` | `array<Error>` | Output only. Errors on the Stream. |
| `labels` | `map<string, string>` | Labels. |
| `name` | string | Output only. The stream's name. |
| `sourceConfig` | SourceConfig (definition for this version: [`SourceConfig` (v1alpha1)](#sourceconfig-v1alpha1)) | Required. Source connection profile configuration. |
| `state` | string enum | The state of the stream. Values: `STATE_UNSPECIFIED`, `CREATED`, `RUNNING`, `PAUSED`, `MAINTENANCE`, `FAILED`, `FAILED_PERMANENTLY`, `STARTING`, `DRAINING`. |
| `updateTime` | string (google-datetime) | Output only. The last update time of the stream. |

### `StreamObject` fields

| Field | Type | Description |
|---|---|---|
| `backfillJob` | BackfillJob (definition for this version: [`BackfillJob` (v1)](./datastream-1.md#backfilljob)) | The latest backfill job that was initiated for the stream object. |
| `createTime` | string (google-datetime) | Output only. The creation time of the object. |
| `customizationRules` | `array<CustomizationRule>` | Output only. The customization rules for the object. These rules are derived from the parent Stream's `rule_sets` and represent the intended configuration for the object. |
| `displayName` | string | Required. Display name. |
| `errors` | `array<Error>` | Output only. Active errors on the object. |
| `name` | string | Output only. Identifier. The object resource's name. |
| `sourceObject` | SourceObjectIdentifier (definition for this version: [`SourceObjectIdentifier` (v1)](#sourceobjectidentifier)) | The object identifier in the data source. |
| `updateTime` | string (google-datetime) | Output only. The last update time of the object. |

### `StreamObject` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `backfillJob` | BackfillJob (definition for this version: [`BackfillJob` (v1alpha1)](./datastream-1.md#backfilljob-v1alpha1)) | The latest backfill job that was initiated for the stream object. |
| `createTime` | string (google-datetime) | Output only. The creation time of the object. |
| `displayName` | string | Required. Display name. |
| `errors` | `array<Error>` | Output only. Active errors on the object. |
| `name` | string | Output only. The object's name. |
| `sourceObject` | SourceObjectIdentifier (definition for this version: [`SourceObjectIdentifier` (v1alpha1)](#sourceobjectidentifier-v1alpha1)) | The object identifier in the data source. |
| `updateTime` | string (google-datetime) | Output only. The last update time of the object. |

### `TimeUnitPartition` fields

| Field | Type | Description |
|---|---|---|
| `column` | string | Required. The partitioning column. |
| `partitioningTimeGranularity` | string enum | Optional. Partition granularity. Values: `PARTITIONING_TIME_GRANULARITY_UNSPECIFIED`, `PARTITIONING_TIME_GRANULARITY_HOUR`, `PARTITIONING_TIME_GRANULARITY_DAY`, `PARTITIONING_TIME_GRANULARITY_MONTH`, `PARTITIONING_TIME_GRANULARITY_YEAR`. |

### `UserCredentials` fields

| Field | Type | Description |
|---|---|---|
| `password` | string | Optional. Password for the Salesforce connection. Mutually exclusive with the `secret_manager_stored_password` field. |
| `secretManagerStoredPassword` | string | Optional. A reference to a Secret Manager resource name storing the Salesforce connection's password. Mutually exclusive with the `password` field. |
| `secretManagerStoredSecurityToken` | string | Optional. A reference to a Secret Manager resource name storing the Salesforce connection's security token. Mutually exclusive with the `security_token` field. |
| `securityToken` | string | Optional. Security token for the Salesforce connection. Mutually exclusive with the `secret_manager_stored_security_token` field. |
| `username` | string | Required. Username for the Salesforce connection. |

### `UserPasswordCredentials` fields

| Field | Type | Description |
|---|---|---|
| `password` | Secret | Required. Password for the connection. |
| `username` | string | Required. Username for the connection. |

### `Validation` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | A custom code identifying this validation. |
| `description` | string | A short description of the validation. |
| `message` | `array<ValidationMessage>` | Messages reflecting the validation results. |
| `state` | string enum | Output only. Validation execution status. Values: `STATE_UNSPECIFIED`, `NOT_EXECUTED`, `FAILED`, `PASSED`, `WARNING`. |

### `Validation` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `code` | string | A custom code identifying this validation. |
| `description` | string | A short description of the validation. |
| `message` | `array<ValidationMessage>` | Messages reflecting the validation results. |
| `status` | string enum | Validation execution status. Values: `STATUS_UNSPECIFIED`, `NOT_EXECUTED`, `FAILED`, `PASSED`. |

### `ValidationMessage` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | A custom code identifying this specific message. |
| `level` | string enum | Message severity level (warning or error). Values: `LEVEL_UNSPECIFIED`, `WARNING`, `ERROR`. |
| `message` | string | The result of the validation. |
| `metadata` | `map<string, string>` | Additional metadata related to the result. |

### `ValidationResult` fields

| Field | Type | Description |
|---|---|---|
| `validations` | `array<Validation>` (definitions by version: [`Validation` (v1)](#validation), [`Validation` (v1alpha1)](#validation-v1alpha1)) | A list of validations (includes both executed as well as not executed validations). |

### `VpcPeeringConfig` fields

| Field | Type | Description |
|---|---|---|
| `subnet` | string | Required. A free subnet for peering. (CIDR of /29) |
| `vpc` | string | Required. Fully qualified name of the VPC that Datastream will peer to. Format: `projects/{project}/global/{networks}/{name}` |

### `VpcPeeringConfig` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `subnet` | string | Required. A free subnet for peering. (CIDR of /29) |
| `vpcName` | string | Required. fully qualified name of the VPC Datastream will peer to. |

### `WorkdayProfile` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Required. Host for the Workday connection. Must be a valid hostname (e.g., `wd3-impl-services1.workday.com`). |
| `oauthRefreshTokenCredentials` | OauthRefreshTokenCredentials | Required. Credentials for authenticating with the Workday API. OAuth Refresh Token credentials for authenticating with the Workday API. |
| `tenant` | string | Required. Tenant for the Workday connection (e.g., `google12`). |

### `WorkdaySourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `excludeObjects` | SourceCatalog | Optional. The objects to exclude from the stream. |
| `includeObjects` | SourceCatalog | Optional. The objects to retrieve from the source. |
| `pollingInterval` | string (google-duration) | Required. Incremental sync polling interval for all objects. If not set, a default value of `5 minutes` is used. The duration must be from `5 minutes` to `24 hours`, inclusive. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha1 of `datastream` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/datastream.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260923) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/datastream.v1.json, v1alpha1 (revision 20260719) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/datastream.v1alpha1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated version (the `v1alpha1` Discovery document only; `v1` is generally available): the Datastream documentation says "The v1 version of the Datastream API is now generally available. If you're using the v1alpha1 version of this API, then we strongly recommend migrating to the v1 version. The v1alpha1 version will be deprecated by the end of 2022." (https://docs.cloud.google.com/datastream/docs/use-the-datastream-api (retrieved 2026-11-28)); it gives no shutdown date. The `v1alpha1` methods and types are listed because the pinned Discovery document is still published; use `v1`.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `ServiceNowProfile.instance`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- Deprecated: `StandardConnectionFormat.directConnection` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use the `additional_options` map to specify the `directConnection` parameter instead."
- Deprecated: `UserCredentials` (v1) (the schema; its Discovery description). Replacement or status stated in the description: "Use `Oauth2ClientCredentials` instead."
- Source: https://datastream.googleapis.com/$discovery/rest?version=v1, https://datastream.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

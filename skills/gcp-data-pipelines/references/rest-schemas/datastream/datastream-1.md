---
source:
  - https://datastream.googleapis.com/$discovery/rest?version=v1
  - https://datastream.googleapis.com/$discovery/rest?version=v1alpha1
---

# Datastream API message schemas (datastream) (part 1/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/datastream/`.

### `AppendOnly`

- AppendOnly mode defines that all changes to a table will be written to the destination table.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AvroFileFormat`

- AVRO file format configuration.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `BackfillAllStrategy`

- Backfill strategy to automatically backfill the Stream's objects. Specific objects can be excluded.
- Version: v1

### `BackfillAllStrategy` (v1alpha1)

- Backfill strategy to automatically backfill the Stream's objects. Specific objects can be excluded.
- Version: v1alpha1

### `BackfillJob`

- Represents a backfill job on a specific stream object.
- Version: v1

### `BackfillJob` (v1alpha1)

- Represents a backfill job on a specific stream object.
- Version: v1alpha1

### `BackfillNoneStrategy`

- Backfill strategy to disable automatic backfill for the Stream's objects.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `BadRequest`

- Describes violations in a client request. This error type focuses on the syntactic aspects of the request.
- Version: v1 (same fields in v1alpha1)

### `BasicEncryption`

- Message to represent the option where Datastream will enforce encryption without authenticating server identity. Server certificates will be trusted by default.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `BigQueryClustering`

- BigQuery clustering configuration.
- Version: v1

### `BigQueryDestinationConfig`

- BigQuery destination configuration
- Version: v1

### `BigQueryPartitioning`

- BigQuery partitioning configuration.
- Version: v1

### `BigQueryProfile`

- Profile for connecting to a BigQuery destination.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `BinaryLogParser`

- Configuration to use Binary Log Parser CDC technique.
- Version: v1

### `BinaryLogPosition`

- Use Binary log position based replication.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `BlmtConfig`

- The configuration for BLMT.
- Version: v1

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CdcStrategy`

- The strategy that the stream uses for CDC replication.
- Version: v1

### `ConnectionProfile`

- A set of reusable connection configurations to be used as a source or destination for a stream.
- Version: v1

### `ConnectionProfile` (v1alpha1)

- Version: v1alpha1

### `CustomizationRule`

- A customization rule to apply to a set of objects.
- Version: v1

### `DatasetTemplate`

- Dataset template used for dynamic dataset creation.
- Version: v1

### `DataverseProfile`

- Profile for connecting to a Dataverse source.
- Version: v1

### `DataverseSourceConfig`

- Configuration for syncing data from a Dataverse source.
- Version: v1

### `DebugInfo`

- Describes additional debugging info.
- Version: v1 (same fields in v1alpha1)

### `DestinationConfig`

- The configuration of the stream destination.
- Version: v1

### `DestinationConfig` (v1alpha1)

- The configuration of the stream destination.
- Version: v1alpha1

### `DiscoverConnectionProfileRequest`

- Request message for 'discover' ConnectionProfile request.
- Version: v1

### `DiscoverConnectionProfileRequest` (v1alpha1)

- Request message for 'discover' ConnectionProfile request.
- Version: v1alpha1

### `DiscoverConnectionProfileResponse`

- Response from a discover request.
- Version: v1

### `DiscoverConnectionProfileResponse` (v1alpha1)

- Version: v1alpha1

### `DropLargeObjects`

- Configuration to drop large object values.
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1alpha1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EncryptionAndServerValidation`

- Message to represent the option where Datastream will enforce encryption and authenticate server identity. ca_certificate must be set if user selects this option.
- Version: v1

### `EncryptionNotEnforced`

- Message to represent the option where encryption is not enforced. An empty message right now to allow future extensibility.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Error`

- Represent a user-facing Error.
- Version: v1 (same fields in v1alpha1)

### `ErrorInfo`

- Describes the cause of the error with structured details. Example of an error when contacting the "pubsub.googleapis.com" API when it is not enabled: { "reason": "API_DISABLED" "domain": "googleapis.com" "metadata": { "resource": "projects/123", "service": "pubsub.googleapis.com" } } This response indicates that the pubsub.googleapis.com API is not enabled. Example of an error that is returned when attempting to create a Spanner instance in a region that is out of stock: { "reason": "STOCKOUT" "domain": "spanner.googleapis.com", "metadata": { "availableRegions": "us-central1,us-east2" } }
- Version: v1 (same fields in v1alpha1)

### `EventFilter`

- Represents a filter for included data on a stream object.
- Version: v1

### `FetchErrorsRequest`

- Request message for 'FetchErrors' request.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `FetchErrorsResponse`

- Response message for a 'FetchErrors' response.
- Version: v1alpha1

### `FetchStaticIpsResponse`

- Response message for a 'FetchStaticIps' response.
- Version: v1 (same fields in v1alpha1)

### `FieldViolation`

- A message type used to describe a single bad request field.
- Version: v1 (same fields in v1alpha1)

### `ForwardSshTunnelConnectivity`

- Forward SSH Tunnel connectivity.
- Version: v1 (same fields in v1alpha1)

### `GcsDestinationConfig`

- Google Cloud Storage destination configuration
- Version: v1

### `GcsDestinationConfig` (v1alpha1)

- Google Cloud Storage destination configuration
- Version: v1alpha1

### `GcsProfile`

- Profile for connecting to a Cloud Storage destination.
- Version: v1

### `GcsProfile` (v1alpha1)

- Cloud Storage bucket profile.
- Version: v1alpha1

### `Gtid`

- Use GTID based replication.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Help`

- Provides links to documentation or for performing an out of band action. For example, if a quota check failed with an error indicating the calling project hasn't enabled the accessed service, this can contain a URL pointing directly to the right place in the developer console to flip the bit.
- Version: v1 (same fields in v1alpha1)

### `HostAddress`

- A HostAddress represents a transport end point, which is the combination of an IP address or hostname and a port number.
- Version: v1

### `IngestionTimePartition`

- Ingestion time partitioning. see https://cloud.google.com/bigquery/docs/partitioned-tables#ingestion_time
- Version: v1

### `IntegerRangePartition`

- Integer range partitioning. see https://cloud.google.com/bigquery/docs/partitioned-tables#integer_range
- Version: v1

### `JsonFileFormat`

- JSON file format configuration.
- Version: v1 (same fields in v1alpha1)

### `Link`

- Describes a URL link.
- Version: v1 (same fields in v1alpha1)

### `ListConnectionProfilesResponse`

- Response message for listing connection profiles.
- Version: v1 (same fields in v1alpha1)

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1 (same fields in v1alpha1)

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1alpha1)

### `ListPrivateConnectionsResponse`

- Response containing a list of private connection configurations.
- Version: v1 (same fields in v1alpha1)

### `ListRoutesResponse`

- Route list response.
- Version: v1 (same fields in v1alpha1)

### `ListStreamObjectsResponse`

- Response containing the objects for a stream.
- Version: v1 (same fields in v1alpha1)

### `ListStreamsResponse`

- Response message for listing streams.
- Version: v1 (same fields in v1alpha1)

### `LocalizedMessage`

- Provides a localized error message that is safe to return to the user which can be attached to an RPC error.
- Version: v1 (same fields in v1alpha1)

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1alpha1)

### `LogFileDirectories`

- Configuration to specify the Oracle directories to access the log files.
- Version: v1

### `LogMiner`

- Configuration to use LogMiner CDC method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `LookupStreamObjectRequest`

- Request for looking up a specific stream object by its source object identifier.
- Version: v1

### `Merge`

- Merge mode defines that all changes to a table will be merged at the destination table.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `MongodbChangeStreamPosition`

- MongoDB change stream position
- Version: v1

### `MongodbCluster`

- MongoDB Cluster structure.
- Version: v1

### `MongodbCollection`

- MongoDB Collection.
- Version: v1

### `MongodbDatabase`

- MongoDB Database.
- Version: v1

### `MongodbField`

- MongoDB Field.
- Version: v1

### `MongodbObjectIdentifier`

- MongoDB data source object identifier.
- Version: v1

### `MongodbProfile`

- Profile for connecting to a MongoDB source.
- Version: v1

### `MongodbSourceConfig`

- Configuration for syncing data from a MongoDB source.
- Version: v1

### `MongodbSslConfig`

- MongoDB SSL configuration information.
- Version: v1

### `MostRecentStartPosition`

- CDC strategy to start replicating from the most recent position in the source.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `MysqlColumn`

- MySQL Column.
- Version: v1

### `MysqlColumn` (v1alpha1)

- MySQL Column.
- Version: v1alpha1

### `MysqlDatabase`

- MySQL database.
- Version: v1

### `MysqlDatabase` (v1alpha1)

- MySQL database.
- Version: v1alpha1

### `MysqlGtidPosition`

- MySQL GTID position
- Version: v1

### `MysqlLogPosition`

- MySQL log position
- Version: v1

### `MysqlObjectIdentifier`

- Mysql data source object identifier.
- Version: v1 (same fields in v1alpha1)

### `MysqlProfile`

- Profile for connecting to a MySQL source.
- Version: v1

### `MysqlProfile` (v1alpha1)

- MySQL database profile.
- Version: v1alpha1

### `MysqlRdbms`

- MySQL database structure
- Version: v1 (same fields in v1alpha1)

### `MysqlSourceConfig`

- Configuration for syncing data from a MySQL source.
- Version: v1

### `MysqlSourceConfig` (v1alpha1)

- MySQL source configuration
- Version: v1alpha1

### `MysqlSslConfig`

- MySQL SSL configuration information.
- Version: v1 (same fields in v1alpha1)

### `MysqlTable`

- MySQL table.
- Version: v1

### `MysqlTable` (v1alpha1)

- MySQL table.
- Version: v1alpha1

### `NextAvailableStartPosition`

- CDC strategy to resume replication from the next available position in the source.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `NoConnectivitySettings`

- No connectivity settings.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Oauth2ClientCredentials`

- OAuth2 Client Credentials.
- Version: v1

### `OauthClientCredentials`

- OAuth Client Credentials.
- Version: v1

### `OauthRefreshTokenCredentials`

- OAuth Refresh Token Credentials.
- Version: v1

### `ObjectFilter`

- Object filter to apply the rules to.
- Version: v1

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1alpha1)

### `OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha1)

### `OracleAsmConfig`

- Configuration for Oracle Automatic Storage Management (ASM) connection.
- Version: v1

### `OracleAsmLogFileAccess`

- Configuration to use Oracle ASM to access the log files.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `OracleColumn`

- Oracle Column.
- Version: v1

### `OracleColumn` (v1alpha1)

- Oracle Column.
- Version: v1alpha1

### `OracleObjectIdentifier`

- Oracle data source object identifier.
- Version: v1 (same fields in v1alpha1)

### `OracleProfile`

- Profile for connecting to an Oracle source.
- Version: v1

### `OracleProfile` (v1alpha1)

- Oracle database profile.
- Version: v1alpha1

### `OracleRdbms`

- Oracle database structure.
- Version: v1 (same fields in v1alpha1)

### `OracleSchema`

- Oracle schema.
- Version: v1

### `OracleSchema` (v1alpha1)

- Oracle schema.
- Version: v1alpha1

### `OracleScnPosition`

- Oracle SCN position
- Version: v1

### `OracleSourceConfig`

- Configuration for syncing data from an Oracle source.
- Version: v1

### `OracleSourceConfig` (v1alpha1)

- Oracle data source configuration
- Version: v1alpha1

### `OracleSslConfig`

- Oracle SSL configuration information.
- Version: v1

### `OracleTable`

- Oracle table.
- Version: v1

### `OracleTable` (v1alpha1)

- Oracle table.
- Version: v1alpha1

### `PostgresqlColumn`

- PostgreSQL Column.
- Version: v1

### `PostgresqlObjectIdentifier`

- PostgreSQL data source object identifier.
- Version: v1

### `PostgresqlProfile`

- Profile for connecting to a PostgreSQL source or destination.
- Version: v1

### `PostgresqlRdbms`

- PostgreSQL database structure.
- Version: v1

### `PostgresqlSchema`

- PostgreSQL schema.
- Version: v1

### `PostgresqlSourceConfig`

- Configuration for syncing data from a PostgreSQL source.
- Version: v1

### `PostgresqlSslConfig`

- PostgreSQL SSL configuration information.
- Version: v1

### `PostgresqlTable`

- PostgreSQL table.
- Version: v1

### `PreconditionFailure`

- Describes what preconditions have failed. For example, if an RPC failed because it required the Terms of Service to be acknowledged, it could list the terms of service violation in the PreconditionFailure message.
- Version: v1 (same fields in v1alpha1)

### `PreconditionFailureViolation`

- A message type used to describe a single precondition failure.
- Version: v1 (same fields in v1alpha1)

### `PrivateConnection`

- The PrivateConnection resource is used to establish private connectivity between Datastream and a customer's network.
- Version: v1

### `PrivateConnection` (v1alpha1)

- The PrivateConnection resource is used to establish private connectivity between Datastream and a customer's network.
- Version: v1alpha1

### `PrivateConnectivity`

- Private Connectivity
- Version: v1

### `PrivateConnectivity` (v1alpha1)

- Private Connectivity
- Version: v1alpha1

### `PscInterfaceConfig`

- The PSC Interface configuration is used to create PSC Interface between Datastream and the consumer's PSC.
- Version: v1

### `QuotaFailure`

- Describes how a quota check failed. For example if a daily limit was exceeded for the calling project, a service could respond with a QuotaFailure detail containing the project id and the description of the quota limit that was exceeded. If the calling project hasn't enabled the service in the developer console, then a service could respond with the project id and set `service_disabled` to true. Also see RetryInfo and Help types for other details about handling a quota failure.
- Version: v1 (same fields in v1alpha1)

### `QuotaFailureViolation`

- A message type used to describe a single quota violation. For example, a daily quota or a custom quota that was exceeded.
- Version: v1 (same fields in v1alpha1)

### `RequestInfo`

- Contains metadata about the request that clients can attach when filing a bug or providing other forms of feedback.
- Version: v1 (same fields in v1alpha1)

### `ResourceInfo`

- Describes the resource that is being accessed.
- Version: v1 (same fields in v1alpha1)

### `RetryInfo`

- Describes when the clients can retry a failed request. Clients could ignore the recommendation here or retry when this information is missing from error responses. It's always recommended that clients should use exponential backoff when retrying. Clients should wait until `retry_delay` amount of time has passed since receiving the error response before retrying. If retrying requests also fail, clients should use an exponential backoff scheme to gradually increase the delay between retries based on `retry_delay`, until either a maximum number of retries have been reached or a maximum retry delay cap has been reached.
- Version: v1 (same fields in v1alpha1)

### `Route`

- The route resource is the child of the private connection resource, used for defining a route for a private connection.
- Version: v1 (same fields in v1alpha1)

### `RuleSet`

- A set of rules to apply to a set of objects.
- Version: v1

### `RunStreamRequest`

- Request message for running a stream.
- Version: v1

### `SalesforceField`

- Salesforce field.
- Version: v1

### `SalesforceMarketingCloudProfile`

- Profile for connecting to a Salesforce Marketing Cloud source.
- Version: v1

### `SalesforceMarketingCloudSourceConfig`

- Configuration for syncing data from a Salesforce Marketing Cloud source.
- Version: v1

### `SalesforceObject`

- Salesforce object.
- Version: v1

### `SalesforceObjectIdentifier`

- Salesforce data source object identifier.
- Version: v1

### `SalesforceOrg`

- Salesforce organization structure.
- Version: v1

### `SalesforceProfile`

- Profile for connecting to a Salesforce source.
- Version: v1

### `SalesforceSourceConfig`

- Configuration for syncing data from a Salesforce source.
- Version: v1

### `Secret`

- A confidential piece of information where the actual value is either directly specified in the message as a raw string or stored in GCP secret manager.
- Version: v1

### `ServerAndClientVerification`

- Message represents the option where Datastream will enforce the encryption and authenticate the server identity as well as the client identity. ca_certificate, client_certificate and client_key must be set if user selects this option.
- Version: v1

### `ServerVerification`

- Message represents the option where Datastream will enforce the encryption and authenticate the server identity. ca_certificate must be set if user selects this option.
- Version: v1

### Shape of `BackfillAllStrategy`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "mongodbExcludedObjects": "MongodbCluster",
  "mysqlExcludedObjects": "MysqlRdbms",
  "oracleExcludedObjects": "OracleRdbms",
  "postgresqlExcludedObjects": "PostgresqlRdbms",
  "saasExcludedObjects": "SourceCatalog",
  "salesforceExcludedObjects": "SalesforceOrg",
  "spannerExcludedObjects": "SpannerDatabase",
  "sqlServerExcludedObjects": "SqlServerRdbms"
}
```

### Example `BackfillAllStrategy` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "mongodbExcludedObjects": {},
  "mysqlExcludedObjects": {},
  "oracleExcludedObjects": {},
  "postgresqlExcludedObjects": {},
  "saasExcludedObjects": {},
  "salesforceExcludedObjects": {},
  "spannerExcludedObjects": {},
  "sqlServerExcludedObjects": {}
}
```

## Options / Props

### `BackfillAllStrategy` fields

| Field | Type | Description |
|---|---|---|
| `mongodbExcludedObjects` | MongodbCluster | MongoDB data source objects to avoid backfilling |
| `mysqlExcludedObjects` | MysqlRdbms | MySQL data source objects to avoid backfilling. |
| `oracleExcludedObjects` | OracleRdbms | Oracle data source objects to avoid backfilling. |
| `postgresqlExcludedObjects` | PostgresqlRdbms | PostgreSQL data source objects to avoid backfilling. |
| `saasExcludedObjects` | SourceCatalog | Source catalog data source objects to avoid backfilling. This is mainly used to represent SaaS applications objects. |
| `salesforceExcludedObjects` | SalesforceOrg | Salesforce data source objects to avoid backfilling |
| `spannerExcludedObjects` | SpannerDatabase | Spanner data source objects to avoid backfilling. |
| `sqlServerExcludedObjects` | SqlServerRdbms | SQLServer data source objects to avoid backfilling |

### `BackfillAllStrategy` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `mysqlExcludedObjects` | MysqlRdbms | MySQL data source objects to avoid backfilling. |
| `oracleExcludedObjects` | OracleRdbms | Oracle data source objects to avoid backfilling. |

### `BackfillJob` fields

| Field | Type | Description |
|---|---|---|
| `errors` | `array<Error>` | Output only. Errors which caused the backfill job to fail. |
| `eventFilter` | EventFilter | Output only. The filter for performing a partial backfill. |
| `lastEndTime` | string (google-datetime) | Output only. Backfill job's end time. |
| `lastStartTime` | string (google-datetime) | Output only. Backfill job's start time. |
| `state` | string enum | Output only. Backfill job state. Values: `STATE_UNSPECIFIED`, `NOT_STARTED`, `PENDING`, `ACTIVE`, `STOPPED`, `FAILED`, `COMPLETED`, `UNSUPPORTED`. |
| `trigger` | string enum | Backfill job's triggering reason. Values: `TRIGGER_UNSPECIFIED`, `AUTOMATIC`, `MANUAL`. |

### `BackfillJob` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `errors` | `array<Error>` | Output only. Errors which caused the backfill job to fail. |
| `lastEndTime` | string (google-datetime) | Output only. Backfill job's end time. |
| `lastStartTime` | string (google-datetime) | Output only. Backfill job's start time. |
| `state` | string enum | Backfill job state. Values: `STATE_UNSPECIFIED`, `NOT_STARTED`, `PENDING`, `ACTIVE`, `STOPPED`, `FAILED`, `COMPLETED`, `UNSUPPORTED`. |
| `trigger` | string enum | Backfill job's triggering reason. Values: `TRIGGER_UNSPECIFIED`, `AUTOMATIC`, `MANUAL`. |

### `BadRequest` fields

| Field | Type | Description |
|---|---|---|
| `fieldViolations` | `array<FieldViolation>` | Describes all violations in a client request. |

### `BigQueryClustering` fields

| Field | Type | Description |
|---|---|---|
| `columns` | `array<string>` | Required. Column names to set as clustering columns. |

### `BigQueryDestinationConfig` fields

| Field | Type | Description |
|---|---|---|
| `appendOnly` | AppendOnly | Append only mode |
| `blmtConfig` | BlmtConfig | Optional. Big Lake Managed Tables (BLMT) configuration. |
| `dataFreshness` | string (google-duration) | The guaranteed data freshness (in seconds) when querying tables created by the stream. Editing this field will only affect new tables created in the future, but existing tables will not be impacted. Lower values mean that queries will return fresher data, but may result in higher cost. |
| `merge` | Merge | The standard mode |
| `singleTargetDataset` | SingleTargetDataset | Single destination dataset. |
| `sourceHierarchyDatasets` | SourceHierarchyDatasets | Source hierarchy datasets. |

### `BigQueryPartitioning` fields

| Field | Type | Description |
|---|---|---|
| `ingestionTimePartition` | IngestionTimePartition | Ingestion time partitioning. |
| `integerRangePartition` | IntegerRangePartition | Integer range partitioning. |
| `requirePartitionFilter` | boolean | Optional. If true, queries over the table require a partition filter. |
| `timeUnitPartition` | TimeUnitPartition | Time unit column partitioning. |

### `BinaryLogParser` fields

| Field | Type | Description |
|---|---|---|
| `logFileDirectories` | LogFileDirectories | Use Oracle directories. |
| `oracleAsmLogFileAccess` | OracleAsmLogFileAccess | Use Oracle ASM. |

### `BlmtConfig` fields

| Field | Type | Description |
|---|---|---|
| `bucket` | string | Required. The Cloud Storage bucket name. |
| `connectionName` | string | Required. The bigquery connection. Format: `{project}.{location}.{name}` |
| `fileFormat` | string enum | Required. The file format. Values: `FILE_FORMAT_UNSPECIFIED`, `PARQUET`. |
| `rootPath` | string | The root path inside the Cloud Storage bucket. |
| `tableFormat` | string enum | Required. The table format. Values: `TABLE_FORMAT_UNSPECIFIED`, `ICEBERG`. |

### `CdcStrategy` fields

| Field | Type | Description |
|---|---|---|
| `mostRecentStartPosition` | MostRecentStartPosition | Optional. Start replicating from the most recent position in the source. |
| `nextAvailableStartPosition` | NextAvailableStartPosition | Optional. Resume replication from the next available position in the source. |
| `specificStartPosition` | SpecificStartPosition | Optional. Start replicating from a specific position in the source. |

### `ConnectionProfile` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryProfile` | BigQueryProfile | Profile for connecting to a BigQuery destination. |
| `createTime` | string (google-datetime) | Output only. The create time of the resource. |
| `dataverseProfile` | DataverseProfile | Profile for connecting to a Dataverse source. |
| `displayName` | string | Required. Display name. |
| `forwardSshConnectivity` | ForwardSshTunnelConnectivity | Forward SSH tunnel connectivity. |
| `gcsProfile` | GcsProfile (definition for this version: [`GcsProfile` (v1)](#gcsprofile)) | Profile for connecting to a Cloud Storage destination. |
| `labels` | `map<string, string>` | Labels. |
| `mongodbProfile` | MongodbProfile | Profile for connecting to a MongoDB source. |
| `mysqlProfile` | MysqlProfile (definition for this version: [`MysqlProfile` (v1)](#mysqlprofile)) | Profile for connecting to a MySQL source. |
| `name` | string | Output only. Identifier. The resource's name. |
| `oracleProfile` | OracleProfile (definition for this version: [`OracleProfile` (v1)](#oracleprofile)) | Profile for connecting to an Oracle source. |
| `postgresqlProfile` | PostgresqlProfile | Profile for connecting to a PostgreSQL source or destination. |
| `privateConnectivity` | PrivateConnectivity (definition for this version: [`PrivateConnectivity` (v1)](#privateconnectivity)) | Private connectivity. |
| `salesforceMarketingCloudProfile` | SalesforceMarketingCloudProfile | Profile for connecting to a Salesforce Marketing Cloud source. |
| `salesforceProfile` | SalesforceProfile | Profile for connecting to a Salesforce source. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `serviceNowProfile` | ServiceNowProfile | Profile for connecting to a ServiceNow source. |
| `spannerProfile` | SpannerProfile | Profile for connecting to a Spanner source. |
| `sqlServerProfile` | SqlServerProfile | Profile for connecting to a SQLServer source. |
| `staticServiceIpConnectivity` | StaticServiceIpConnectivity | Static Service IP connectivity. |
| `updateTime` | string (google-datetime) | Output only. The update time of the resource. |
| `workdayProfile` | WorkdayProfile | Optional. Profile for connecting to a Workday source. |

### `ConnectionProfile` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The create time of the resource. |
| `displayName` | string | Required. Display name. |
| `forwardSshConnectivity` | ForwardSshTunnelConnectivity | Forward SSH tunnel connectivity. |
| `gcsProfile` | GcsProfile (definition for this version: [`GcsProfile` (v1alpha1)](#gcsprofile-v1alpha1)) | Cloud Storage ConnectionProfile configuration. |
| `labels` | `map<string, string>` | Labels. |
| `mysqlProfile` | MysqlProfile (definition for this version: [`MysqlProfile` (v1alpha1)](#mysqlprofile-v1alpha1)) | MySQL ConnectionProfile configuration. |
| `name` | string | Output only. The resource's name. |
| `noConnectivity` | NoConnectivitySettings | No connectivity option chosen. |
| `oracleProfile` | OracleProfile (definition for this version: [`OracleProfile` (v1alpha1)](#oracleprofile-v1alpha1)) | Oracle ConnectionProfile configuration. |
| `privateConnectivity` | PrivateConnectivity (definition for this version: [`PrivateConnectivity` (v1alpha1)](#privateconnectivity-v1alpha1)) | Private connectivity. |
| `staticServiceIpConnectivity` | StaticServiceIpConnectivity | Static Service IP connectivity. |
| `updateTime` | string (google-datetime) | Output only. The update time of the resource. |

### `CustomizationRule` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryClustering` | BigQueryClustering | BigQuery clustering rule. |
| `bigqueryPartitioning` | BigQueryPartitioning | BigQuery partitioning rule. |

### `DatasetTemplate` fields

| Field | Type | Description |
|---|---|---|
| `datasetIdPrefix` | string | If supplied, every created dataset will have its name prefixed by the provided value. The prefix and name will be separated by an underscore. i.e. \_. |
| `kmsKeyName` | string | Describes the Cloud KMS encryption key that will be used to protect destination BigQuery table. The BigQuery Service Account associated with your project requires access to this encryption key. i.e. projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{cryptoKey}. See https://cloud.google.com/bigquery/docs/customer-managed-encryption for more information. |
| `location` | string | Required. The geographic location where the dataset should reside. See https://cloud.google.com/bigquery/docs/locations for supported locations. |

### `DataverseProfile` fields

| Field | Type | Description |
|---|---|---|
| `environmentUrl` | string | Required. Environment URL of the Microsoft Dataverse instance. Example: `.crm.dynamics.com` |
| `oauthClientCredentials` | OauthClientCredentials | Required. Credentials for authenticating with the Dataverse API. |
| `tenantId` | string | Required. Tenant id of the Microsoft Dataverse instance. |

### `DataverseSourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `excludeObjects` | SourceCatalog | Optional. The objects to exclude from the stream. |
| `includeObjects` | SourceCatalog | Optional. The objects to retrieve from the source. |
| `pollingInterval` | string (google-duration) | Required. Incremental sync polling interval for all objects. If not set, a default value of `5 minutes` is used. The duration must be from `5 minutes` to `24 hours`, inclusive. |

### `DebugInfo` fields

| Field | Type | Description |
|---|---|---|
| `detail` | string | Additional debugging information provided by the server. |
| `stackEntries` | `array<string>` | The stack trace entries indicating where the error occurred. |

### `DestinationConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestinationConfig` | BigQueryDestinationConfig | BigQuery destination configuration. |
| `destinationConnectionProfile` | string | Required. Destination connection profile resource. Format: `projects/{project}/locations/{location}/connectionProfiles/{name}` |
| `gcsDestinationConfig` | GcsDestinationConfig (definition for this version: [`GcsDestinationConfig` (v1)](#gcsdestinationconfig)) | A configuration for how data should be loaded to Cloud Storage. |

### `DestinationConfig` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `destinationConnectionProfileName` | string | Required. Destination connection profile identifier. |
| `gcsDestinationConfig` | GcsDestinationConfig (definition for this version: [`GcsDestinationConfig` (v1alpha1)](#gcsdestinationconfig-v1alpha1)) | GCS destination configuration. |

### `DiscoverConnectionProfileRequest` fields

| Field | Type | Description |
|---|---|---|
| `connectionProfile` | ConnectionProfile (definition for this version: [`ConnectionProfile` (v1)](#connectionprofile)) | Optional. An ad-hoc connection profile configuration. |
| `connectionProfileName` | string | Optional. A reference to an existing connection profile. |
| `fullHierarchy` | boolean | Optional. Whether to retrieve the full hierarchy of data objects (TRUE) or only the current level (FALSE). |
| `hierarchyDepth` | integer (int32) | Optional. The number of hierarchy levels below the current level to be retrieved. |
| `mongodbCluster` | MongodbCluster | Optional. MongoDB cluster to enrich with child data objects and metadata. |
| `mysqlRdbms` | MysqlRdbms | Optional. MySQL RDBMS to enrich with child data objects and metadata. |
| `oracleRdbms` | OracleRdbms | Optional. Oracle RDBMS to enrich with child data objects and metadata. |
| `postgresqlRdbms` | PostgresqlRdbms | Optional. PostgreSQL RDBMS to enrich with child data objects and metadata. |
| `salesforceOrg` | SalesforceOrg | Optional. Salesforce organization to enrich with child data objects and metadata. |
| `sourceCatalog` | SourceCatalog | Optional. Source catalog to enrich with child data objects and metadata. This is mainly used to represent SaaS sources databases. |
| `spannerDatabase` | SpannerDatabase | Optional. Spanner database to enrich with child data objects and metadata. |
| `sqlServerRdbms` | SqlServerRdbms | Optional. SQLServer RDBMS to enrich with child data objects and metadata. |

### `DiscoverConnectionProfileRequest` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `connectionProfile` | ConnectionProfile (definition for this version: [`ConnectionProfile` (v1alpha1)](#connectionprofile-v1alpha1)) | An ad-hoc ConnectionProfile configuration. |
| `connectionProfileName` | string | A reference to an existing ConnectionProfile. |
| `mysqlRdbms` | MysqlRdbms | MySQL RDBMS to enrich with child data objects and metadata. |
| `oracleRdbms` | OracleRdbms | Oracle RDBMS to enrich with child data objects and metadata. |
| `recursionDepth` | integer (int32) | The number of hierarchy levels below the current level to be retrieved. |
| `recursive` | boolean | Whether to retrieve the full hierarchy of data objects (TRUE) or only the current level (FALSE). |

### `DiscoverConnectionProfileResponse` fields

| Field | Type | Description |
|---|---|---|
| `mongodbCluster` | MongodbCluster | Enriched MongoDB cluster. |
| `mysqlRdbms` | MysqlRdbms | Enriched MySQL RDBMS object. |
| `oracleRdbms` | OracleRdbms | Enriched Oracle RDBMS object. |
| `postgresqlRdbms` | PostgresqlRdbms | Enriched PostgreSQL RDBMS object. |
| `salesforceOrg` | SalesforceOrg | Enriched Salesforce organization. |
| `sourceCatalog` | SourceCatalog | Enriched source catalog. This is mainly used to represent SaaS sources databases. |
| `spannerDatabase` | SpannerDatabase | Enriched Spanner database. |
| `sqlServerRdbms` | SqlServerRdbms | Enriched SQLServer RDBMS object. |

### `DiscoverConnectionProfileResponse` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `mysqlRdbms` | MysqlRdbms | Enriched MySQL RDBMS object. |
| `oracleRdbms` | OracleRdbms | Enriched Oracle RDBMS object. |

### `EncryptionAndServerValidation` fields

| Field | Type | Description |
|---|---|---|
| `caCertificate` | string | Optional. Input only. PEM-encoded certificate of the CA that signed the source database server's certificate. |
| `serverCertificateHostname` | string | Optional. The hostname mentioned in the Subject or SAN extension of the server certificate. This field is used for bypassing the hostname validation while verifying server certificate. This is required for scenarios where the host name that datastream connects to is different from the certificate's subject. This specifically happens for private connectivity. It could also happen when the customer provides a public IP in connection profile but the same is not present in the server certificate. |

### `Error` fields

| Field | Type | Description |
|---|---|---|
| `details` | `map<string, string>` | Additional information about the error. |
| `errorTime` | string (google-datetime) | The time when the error occurred. |
| `errorUuid` | string | A unique identifier for this specific error, allowing it to be traced throughout the system in logs and API responses. |
| `message` | string | A message containing more information about the error that occurred. |
| `reason` | string | A title that explains the reason for the error. |

### `ErrorInfo` fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | The logical grouping to which the "reason" belongs. The error domain is typically the registered service name of the tool or product that generates the error. Example: "pubsub.googleapis.com". If the error is generated by some common infrastructure, the error domain must be a globally unique value that identifies the infrastructure. For Google API infrastructure, the error domain is "googleapis.com". |
| `metadata` | `map<string, string>` | Additional structured details about this error. Keys must match a regular expression of `[a-z][a-zA-Z0-9-_]+` (restored from the source proto; see Notes) but should ideally be lowerCamelCase. Also, they must be limited to 64 characters in length. When identifying the current value of an exceeded limit, the units should be contained in the key, not the value. For example, rather than `{"instanceLimit": "100/request"}`, should be returned as, `{"instanceLimitPerRequest": "100"}`, if the client exceeds the number of instances that can be created in a single (batch) request. |
| `reason` | string | The reason for the error. This is a constant value that identifies the proximate cause of the error. Error reasons are unique within a particular domain of errors. This should be at most 63 characters and match a regular expression of `[A-Z][A-Z0-9_]+[A-Z0-9]` (restored from the source proto; see Notes), which represents UPPER_SNAKE_CASE. |

### `EventFilter` fields

| Field | Type | Description |
|---|---|---|
| `sqlWhereClause` | string | An SQL-query Where clause selecting which data should be included, not including the "WHERE" keyword. e.g., `t.key1 = 'value1' AND t.key2 = 'value2'` |

### `FetchErrorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errors` | `array<Error>` | The list of errors on the Stream. |

### `FetchStaticIpsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `staticIps` | `array<string>` | list of static ips by account |

### `FieldViolation` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | A description of why the request element is bad. |
| `field` | string | A path that leads to a field in the request body. The value will be a sequence of dot-separated identifiers that identify a protocol buffer field. Consider the following: message CreateContactRequest { message EmailAddress { enum Type { TYPE_UNSPECIFIED = 0; HOME = 1; WORK = 2; } optional string email = 1; repeated EmailType type = 2; } string full_name = 1; repeated EmailAddress email_addresses = 2; } In this example, in proto `field` could take one of the following values: \* `full_name` for a violation in the `full_name` value \* `email_addresses[0].email` for a violation in the `email` field of the first `email_addresses` message \* `email_addresses[2].type[1]` for a violation in the second `type` value in the third `email_addresses` message. In JSON, the same values are represented as: \* `fullName` for a violation in the `fullName` value \* `emailAddresses[0].email` for a violation in the `email` field of the first `emailAddresses` message \* `emailAddresses[2].type[1]` for a violation in the second `type` value in the third `emailAddresses` message. |
| `localizedMessage` | LocalizedMessage | Provides a localized error message for field-level errors that is safe to return to the API consumer. |
| `reason` | string | The reason for the field-level error. This is a constant value that identifies the proximate cause of the field-level error. It should uniquely identify the type of the FieldViolation within the scope of the google.rpc.ErrorInfo.domain. This should be at most 63 characters and match a regular expression of `[A-Z][A-Z0-9_]+[A-Z0-9]` (restored from the source proto; see Notes), which represents UPPER_SNAKE_CASE. |

### `ForwardSshTunnelConnectivity` fields

| Field | Type | Description |
|---|---|---|
| `hostname` | string | Required. Hostname for the SSH tunnel. |
| `password` | string | Input only. SSH password. |
| `port` | integer (int32) | Port for the SSH tunnel, default value is 22. |
| `privateKey` | string | Input only. SSH private key. |
| `username` | string | Required. Username for the SSH tunnel. |

### `GcsDestinationConfig` fields

| Field | Type | Description |
|---|---|---|
| `avroFileFormat` | AvroFileFormat | AVRO file format configuration. |
| `fileRotationInterval` | string (google-duration) | The maximum duration for which new events are added before a file is closed and a new file is created. Values within the range of 15-60 seconds are allowed. |
| `fileRotationMb` | integer (int32) | The maximum file size to be saved in the bucket. |
| `jsonFileFormat` | JsonFileFormat | JSON file format configuration. |
| `path` | string | Path inside the Cloud Storage bucket to write data to. |

### `GcsDestinationConfig` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `avroFileFormat` | AvroFileFormat | AVRO file format configuration. |
| `fileRotationInterval` | string (google-duration) | The maximum duration for which new events are added before a file is closed and a new file is created. |
| `fileRotationMb` | integer (int32) | The maximum file size to be saved in the bucket. |
| `gcsFileFormat` | string enum | File format that data should be written in. Deprecated field ((internal link)) - use file_format instead. Values: `GCS_FILE_FORMAT_UNSPECIFIED`, `AVRO`. |
| `jsonFileFormat` | JsonFileFormat | JSON file format configuration. |
| `path` | string | Path inside the Cloud Storage bucket to write data to. |

### `GcsProfile` fields

| Field | Type | Description |
|---|---|---|
| `bucket` | string | Required. The Cloud Storage bucket name. |
| `rootPath` | string | Optional. The root path inside the Cloud Storage bucket. |

### `GcsProfile` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `bucketName` | string | Required. The full project and resource path for Cloud Storage bucket including the name. |
| `rootPath` | string | The root path inside the Cloud Storage bucket. |

### `Help` fields

| Field | Type | Description |
|---|---|---|
| `links` | `array<Link>` | URL(s) pointing to additional information on handling the current error. |

### `HostAddress` fields

| Field | Type | Description |
|---|---|---|
| `hostname` | string | Required. Hostname for the connection. |
| `port` | integer (int32) | Optional. Port for the connection. |

### `IngestionTimePartition` fields

| Field | Type | Description |
|---|---|---|
| `partitioningTimeGranularity` | string enum | Optional. Partition granularity Values: `PARTITIONING_TIME_GRANULARITY_UNSPECIFIED`, `PARTITIONING_TIME_GRANULARITY_HOUR`, `PARTITIONING_TIME_GRANULARITY_DAY`, `PARTITIONING_TIME_GRANULARITY_MONTH`, `PARTITIONING_TIME_GRANULARITY_YEAR`. |

### `IntegerRangePartition` fields

| Field | Type | Description |
|---|---|---|
| `column` | string | Required. The partitioning column. |
| `end` | string (int64) | Required. The ending value for range partitioning (exclusive). |
| `interval` | string (int64) | Required. The interval of each range within the partition. |
| `start` | string (int64) | Required. The starting value for range partitioning (inclusive). |

### `JsonFileFormat` fields

| Field | Type | Description |
|---|---|---|
| `compression` | string enum | Compression of the loaded JSON file. Values: `JSON_COMPRESSION_UNSPECIFIED`, `NO_COMPRESSION`, `GZIP`. |
| `schemaFileFormat` | string enum | The schema file format along JSON data files. Values: `SCHEMA_FILE_FORMAT_UNSPECIFIED`, `NO_SCHEMA_FILE`, `AVRO_SCHEMA_FILE`. |

### `Link` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Describes what the link offers. |
| `url` | string | The URL of the link. |

### `ListConnectionProfilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `connectionProfiles` | `array<ConnectionProfile>` (definitions by version: [`ConnectionProfile` (v1)](#connectionprofile), [`ConnectionProfile` (v1alpha1)](#connectionprofile-v1alpha1)) | List of connection profiles. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Locations that could not be reached. |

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

### `ListPrivateConnectionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `privateConnections` | `array<PrivateConnection>` (definitions by version: [`PrivateConnection` (v1)](#privateconnection), [`PrivateConnection` (v1alpha1)](#privateconnection-v1alpha1)) | List of private connectivity configurations. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListRoutesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `routes` | `array<Route>` | List of Routes. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListStreamObjectsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `streamObjects` | `array<StreamObject>` (definitions by version: [`StreamObject` (v1)](./datastream-2.md#streamobject), [`StreamObject` (v1alpha1)](./datastream-2.md#streamobject-v1alpha1)) | List of stream objects. |

### `ListStreamsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `streams` | `array<Stream>` (definitions by version: [`Stream` (v1)](./datastream-2.md#stream), [`Stream` (v1alpha1)](./datastream-2.md#stream-v1alpha1)) | List of streams |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `LocalizedMessage` fields

| Field | Type | Description |
|---|---|---|
| `locale` | string | The locale used following the specification defined at https://www.rfc-editor.org/rfc/bcp/bcp47.txt. Examples are: "en-US", "fr-CH", "es-MX" |
| `message` | string | The localized error message in the above locale. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `LogFileDirectories` fields

| Field | Type | Description |
|---|---|---|
| `archivedLogDirectory` | string | Required. Oracle directory for archived logs. |
| `onlineLogDirectory` | string | Required. Oracle directory for online logs. |

### `LookupStreamObjectRequest` fields

| Field | Type | Description |
|---|---|---|
| `sourceObjectIdentifier` | SourceObjectIdentifier (definition for this version: [`SourceObjectIdentifier` (v1)](./datastream-2.md#sourceobjectidentifier)) | Required. The source object identifier which maps to the stream object. |

### `MongodbChangeStreamPosition` fields

| Field | Type | Description |
|---|---|---|
| `startTime` | string (google-datetime) | Required. The timestamp to start change stream from. |

### `MongodbCluster` fields

| Field | Type | Description |
|---|---|---|
| `databases` | `array<MongodbDatabase>` | MongoDB databases in the cluster. |

### `MongodbCollection` fields

| Field | Type | Description |
|---|---|---|
| `collection` | string | The collection name. |
| `fields` | `array<MongodbField>` | Fields in the collection. |

### `MongodbDatabase` fields

| Field | Type | Description |
|---|---|---|
| `collections` | `array<MongodbCollection>` | Collections in the database. |
| `database` | string | The database name. |

### `MongodbField` fields

| Field | Type | Description |
|---|---|---|
| `field` | string | The field name. |

### `MongodbObjectIdentifier` fields

| Field | Type | Description |
|---|---|---|
| `collection` | string | Required. The collection name. |
| `database` | string | Required. The database name. |

### `MongodbProfile` fields

| Field | Type | Description |
|---|---|---|
| `additionalOptions` | `map<string, string>` | Optional. Specifies additional options for the MongoDB connection. The options should be sent as key-value pairs, for example: `additional_options = {"serverSelectionTimeoutMS": "10000", "directConnection": "true"}`. Keys are case-sensitive and should match the official MongoDB connection string options: https://www.mongodb.com/docs/manual/reference/connection-string-options/ The server will not modify the values provided by the user. |
| `hostAddresses` | `array<HostAddress>` | Required. List of host addresses for a MongoDB cluster. For SRV connection format, this list must contain exactly one DNS host without a port. For Standard connection format, this list must contain all the required hosts in the cluster with their respective ports. |
| `password` | string | Optional. Password for the MongoDB connection. Mutually exclusive with the `secret_manager_stored_password` field. |
| `replicaSet` | string | Optional. Name of the replica set. Only needed for self hosted replica set type MongoDB cluster. For SRV connection format, this field must be empty. For Standard connection format, this field must be specified. |
| `secretManagerStoredPassword` | string | Optional. A reference to a Secret Manager resource name storing the SQLServer connection password. Mutually exclusive with the `password` field. |
| `srvConnectionFormat` | SrvConnectionFormat | Srv connection format. |
| `sslConfig` | MongodbSslConfig | Optional. SSL configuration for the MongoDB connection. |
| `standardConnectionFormat` | StandardConnectionFormat | Standard connection format. |
| `username` | string | Required. Username for the MongoDB connection. |

### `MongodbSourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `excludeObjects` | MongodbCluster | The MongoDB collections to exclude from the stream. |
| `includeObjects` | MongodbCluster | The MongoDB collections to include in the stream. |
| `jsonMode` | string enum | Optional. MongoDB JSON mode to use for the stream. Values: `MONGODB_JSON_MODE_UNSPECIFIED`, `STRICT`, `CANONICAL`. |
| `maxConcurrentBackfillTasks` | integer (int32) | Optional. Maximum number of concurrent backfill tasks. The number should be non-negative and less than or equal to 50. If not set (or set to 0), the system's default value is used |

### `MongodbSslConfig` fields

| Field | Type | Description |
|---|---|---|
| `caCertificate` | string | Optional. Input only. PEM-encoded certificate of the CA that signed the source database server's certificate. |
| `caCertificateSet` | boolean | Output only. Indicates whether the ca_certificate field is set. |
| `clientCertificate` | string | Optional. Input only. PEM-encoded certificate that will be used by the replica to authenticate against the source database server. If this field is used then the 'client_key' and the 'ca_certificate' fields are mandatory. |
| `clientCertificateSet` | boolean | Output only. Indicates whether the client_certificate field is set. |
| `clientKey` | string | Optional. Input only. PEM-encoded private key associated with the Client Certificate. If this field is used then the 'client_certificate' and the 'ca_certificate' fields are mandatory. |
| `clientKeySet` | boolean | Output only. Indicates whether the client_key field is set. |
| `secretManagerStoredClientKey` | string | Optional. Input only. A reference to a Secret Manager resource name storing the PEM-encoded private key associated with the Client Certificate. If this field is used then the 'client_certificate' and the 'ca_certificate' fields are mandatory. Mutually exclusive with the `client_key` field. |

### `MysqlColumn` fields

| Field | Type | Description |
|---|---|---|
| `collation` | string | Column collation. |
| `column` | string | The column name. |
| `dataType` | string | The MySQL data type. Full data types list can be found here: https://dev.mysql.com/doc/refman/8.0/en/data-types.html |
| `length` | integer (int32) | Column length. |
| `nullable` | boolean | Whether or not the column can accept a null value. |
| `ordinalPosition` | integer (int32) | The ordinal position of the column in the table. |
| `precision` | integer (int32) | Column precision. |
| `primaryKey` | boolean | Whether or not the column represents a primary key. |
| `scale` | integer (int32) | Column scale. |

### `MysqlColumn` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `collation` | string | Column collation. |
| `columnName` | string | Column name. |
| `dataType` | string | The MySQL data type. Full data types list can be found here: https://dev.mysql.com/doc/refman/8.0/en/data-types.html |
| `length` | integer (int32) | Column length. |
| `nullable` | boolean | Whether or not the column can accept a null value. |
| `ordinalPosition` | integer (int32) | The ordinal position of the column in the table. |
| `primaryKey` | boolean | Whether or not the column represents a primary key. |

### `MysqlDatabase` fields

| Field | Type | Description |
|---|---|---|
| `database` | string | The database name. |
| `mysqlTables` | `array<MysqlTable>` (definition for this version: [`MysqlTable` (v1)](#mysqltable)) | Tables in the database. |

### `MysqlDatabase` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `databaseName` | string | Database name. |
| `mysqlTables` | `array<MysqlTable>` (definition for this version: [`MysqlTable` (v1alpha1)](#mysqltable-v1alpha1)) | Tables in the database. |

### `MysqlGtidPosition` fields

| Field | Type | Description |
|---|---|---|
| `gtidSet` | string | Required. The gtid set to start replication from. |

### `MysqlLogPosition` fields

| Field | Type | Description |
|---|---|---|
| `logFile` | string | Required. The binary log file name. |
| `logPosition` | integer (int32) | Optional. The position within the binary log file. Default is head of file. |

### `MysqlObjectIdentifier` fields

| Field | Type | Description |
|---|---|---|
| `database` | string | Required. The database name. |
| `table` | string | Required. The table name. |

### `MysqlProfile` fields

| Field | Type | Description |
|---|---|---|
| `hostname` | string | Required. Hostname for the MySQL connection. |
| `password` | string | Optional. Input only. Password for the MySQL connection. Mutually exclusive with the `secret_manager_stored_password` field. |
| `port` | integer (int32) | Port for the MySQL connection, default value is 3306. |
| `secretManagerStoredPassword` | string | Optional. A reference to a Secret Manager resource name storing the MySQL connection password. Mutually exclusive with the `password` field. |
| `sslConfig` | MysqlSslConfig | SSL configuration for the MySQL connection. |
| `username` | string | Required. Username for the MySQL connection. |

### `MysqlProfile` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `hostname` | string | Required. Hostname for the MySQL connection. |
| `password` | string | Required. Input only. Password for the MySQL connection. |
| `port` | integer (int32) | Port for the MySQL connection, default value is 3306. |
| `sslConfig` | MysqlSslConfig | SSL configuration for the MySQL connection. |
| `username` | string | Required. Username for the MySQL connection. |

### `MysqlRdbms` fields

| Field | Type | Description |
|---|---|---|
| `mysqlDatabases` | `array<MysqlDatabase>` (definitions by version: [`MysqlDatabase` (v1)](#mysqldatabase), [`MysqlDatabase` (v1alpha1)](#mysqldatabase-v1alpha1)) | Mysql databases on the server |

### `MysqlSourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `binaryLogPosition` | BinaryLogPosition | Use Binary log position based replication. |
| `excludeObjects` | MysqlRdbms | The MySQL objects to exclude from the stream. |
| `gtid` | Gtid | Use GTID based replication. |
| `includeObjects` | MysqlRdbms | The MySQL objects to retrieve from the source. |
| `maxConcurrentBackfillTasks` | integer (int32) | Maximum number of concurrent backfill tasks. The number should be non negative. If not set (or set to 0), the system's default value will be used. |
| `maxConcurrentCdcTasks` | integer (int32) | Maximum number of concurrent CDC tasks. The number should be non negative. If not set (or set to 0), the system's default value will be used. |

### `MysqlSourceConfig` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `allowlist` | MysqlRdbms | MySQL objects to retrieve from the source. |
| `rejectlist` | MysqlRdbms | MySQL objects to exclude from the stream. |

### `MysqlSslConfig` fields

| Field | Type | Description |
|---|---|---|
| `caCertificate` | string | Input only. PEM-encoded certificate of the CA that signed the source database server's certificate. |
| `caCertificateSet` | boolean | Output only. Indicates whether the ca_certificate field is set. |
| `clientCertificate` | string | Optional. Input only. PEM-encoded certificate that will be used by the replica to authenticate against the source database server. If this field is used then the 'client_key' and the 'ca_certificate' fields are mandatory. |
| `clientCertificateSet` | boolean | Output only. Indicates whether the client_certificate field is set. |
| `clientKey` | string | Optional. Input only. PEM-encoded private key associated with the Client Certificate. If this field is used then the 'client_certificate' and the 'ca_certificate' fields are mandatory. |
| `clientKeySet` | boolean | Output only. Indicates whether the client_key field is set. |

### `MysqlTable` fields

| Field | Type | Description |
|---|---|---|
| `mysqlColumns` | `array<MysqlColumn>` (definition for this version: [`MysqlColumn` (v1)](#mysqlcolumn)) | MySQL columns in the database. When unspecified as part of include/exclude objects, includes/excludes everything. |
| `table` | string | The table name. |

### `MysqlTable` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `mysqlColumns` | `array<MysqlColumn>` (definition for this version: [`MysqlColumn` (v1alpha1)](#mysqlcolumn-v1alpha1)) | MySQL columns in the database. When unspecified as part of include/exclude lists, includes/excludes everything. |
| `tableName` | string | Table name. |

### `Oauth2ClientCredentials` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | Required. Client ID for Salesforce OAuth2 Client Credentials. |
| `clientSecret` | string | Optional. Client secret for Salesforce OAuth2 Client Credentials. Mutually exclusive with the `secret_manager_stored_client_secret` field. |
| `secretManagerStoredClientSecret` | string | Optional. A reference to a Secret Manager resource name storing the Salesforce OAuth2 client_secret. Mutually exclusive with the `client_secret` field. |

### `OauthClientCredentials` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | Required. Client ID for OAuth Client Credentials. |
| `clientSecret` | Secret | Required. Client secret for OAuth Client Credentials. |

### `OauthRefreshTokenCredentials` fields

| Field | Type | Description |
|---|---|---|
| `oauthClientCredentials` | OauthClientCredentials | Required. Specifies the OAuth Client Credentials. |
| `refreshToken` | Secret | Required. Specifies the OAuth Refresh Token. |

### `ObjectFilter` fields

| Field | Type | Description |
|---|---|---|
| `sourceObjectIdentifier` | SourceObjectIdentifier (definition for this version: [`SourceObjectIdentifier` (v1)](./datastream-2.md#sourceobjectidentifier)) | Specific source object identifier. |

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
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have google.longrunning.Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `validationResult` | ValidationResult | Output only. Results of executed validations if there are any. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `OracleAsmConfig` fields

| Field | Type | Description |
|---|---|---|
| `asmService` | string | Required. ASM service name for the Oracle ASM connection. |
| `connectionAttributes` | `map<string, string>` | Optional. Connection string attributes |
| `hostname` | string | Required. Hostname for the Oracle ASM connection. |
| `oracleSslConfig` | OracleSslConfig | Optional. SSL configuration for the Oracle connection. |
| `password` | string | Optional. Password for the Oracle ASM connection. Mutually exclusive with the `secret_manager_stored_password` field. |
| `port` | integer (int32) | Required. Port for the Oracle ASM connection. |
| `secretManagerStoredPassword` | string | Optional. A reference to a Secret Manager resource name storing the Oracle ASM connection password. Mutually exclusive with the `password` field. |
| `username` | string | Required. Username for the Oracle ASM connection. |

### `OracleColumn` fields

| Field | Type | Description |
|---|---|---|
| `column` | string | The column name. |
| `dataType` | string | The Oracle data type. |
| `encoding` | string | Column encoding. |
| `length` | integer (int32) | Column length. |
| `nullable` | boolean | Whether or not the column can accept a null value. |
| `ordinalPosition` | integer (int32) | The ordinal position of the column in the table. |
| `precision` | integer (int32) | Column precision. |
| `primaryKey` | boolean | Whether or not the column represents a primary key. |
| `scale` | integer (int32) | Column scale. |

### `OracleColumn` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | Column name. |
| `dataType` | string | The Oracle data type. |
| `encoding` | string | Column encoding. |
| `length` | integer (int32) | Column length. |
| `nullable` | boolean | Whether or not the column can accept a null value. |
| `ordinalPosition` | integer (int32) | The ordinal position of the column in the table. |
| `precision` | integer (int32) | Column precision. |
| `primaryKey` | boolean | Whether or not the column represents a primary key. |
| `scale` | integer (int32) | Column scale. |

### `OracleObjectIdentifier` fields

| Field | Type | Description |
|---|---|---|
| `schema` | string | Required. The schema name. |
| `table` | string | Required. The table name. |

### `OracleProfile` fields

| Field | Type | Description |
|---|---|---|
| `connectionAttributes` | `map<string, string>` | Connection string attributes |
| `databaseService` | string | Required. Database for the Oracle connection. |
| `hostname` | string | Required. Hostname for the Oracle connection. |
| `oracleAsmConfig` | OracleAsmConfig | Optional. Configuration for Oracle ASM connection. |
| `oracleSslConfig` | OracleSslConfig | Optional. SSL configuration for the Oracle connection. |
| `password` | string | Optional. Password for the Oracle connection. Mutually exclusive with the `secret_manager_stored_password` field. |
| `port` | integer (int32) | Port for the Oracle connection, default value is 1521. |
| `secretManagerStoredPassword` | string | Optional. A reference to a Secret Manager resource name storing the Oracle connection password. Mutually exclusive with the `password` field. |
| `username` | string | Required. Username for the Oracle connection. |

### `OracleProfile` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `connectionAttributes` | `map<string, string>` | Connection string attributes |
| `databaseService` | string | Required. Database for the Oracle connection. |
| `hostname` | string | Required. Hostname for the Oracle connection. |
| `password` | string | Required. Password for the Oracle connection. |
| `port` | integer (int32) | Port for the Oracle connection, default value is 1521. |
| `username` | string | Required. Username for the Oracle connection. |

### `OracleRdbms` fields

| Field | Type | Description |
|---|---|---|
| `oracleSchemas` | `array<OracleSchema>` (definitions by version: [`OracleSchema` (v1)](#oracleschema), [`OracleSchema` (v1alpha1)](#oracleschema-v1alpha1)) | Oracle schemas/databases in the database server. |

### `OracleSchema` fields

| Field | Type | Description |
|---|---|---|
| `oracleTables` | `array<OracleTable>` (definition for this version: [`OracleTable` (v1)](#oracletable)) | Tables in the schema. |
| `schema` | string | The schema name. |

### `OracleSchema` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `oracleTables` | `array<OracleTable>` (definition for this version: [`OracleTable` (v1alpha1)](#oracletable-v1alpha1)) | Tables in the schema. |
| `schemaName` | string | Schema name. |

### `OracleScnPosition` fields

| Field | Type | Description |
|---|---|---|
| `scn` | string (int64) | Required. SCN number from where Logs will be read |

### `OracleSourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `binaryLogParser` | BinaryLogParser | Use Binary Log Parser. |
| `dropLargeObjects` | DropLargeObjects | Drop large object values. |
| `excludeObjects` | OracleRdbms | The Oracle objects to exclude from the stream. |
| `includeObjects` | OracleRdbms | The Oracle objects to include in the stream. |
| `logMiner` | LogMiner | Use LogMiner. |
| `maxConcurrentBackfillTasks` | integer (int32) | Maximum number of concurrent backfill tasks. The number should be non-negative. If not set (or set to 0), the system's default value is used. |
| `maxConcurrentCdcTasks` | integer (int32) | Maximum number of concurrent CDC tasks. The number should be non-negative. If not set (or set to 0), the system's default value is used. |
| `streamLargeObjects` | StreamLargeObjects | Stream large object values. |

### `OracleSourceConfig` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `allowlist` | OracleRdbms | Oracle objects to include in the stream. |
| `dropLargeObjects` | DropLargeObjects | Drop large object values. |
| `rejectlist` | OracleRdbms | Oracle objects to exclude from the stream. |

### `OracleSslConfig` fields

| Field | Type | Description |
|---|---|---|
| `caCertificate` | string | Input only. PEM-encoded certificate of the CA that signed the source database server's certificate. |
| `caCertificateSet` | boolean | Output only. Indicates whether the ca_certificate field has been set for this Connection-Profile. |
| `serverCertificateDistinguishedName` | string | Optional. The distinguished name (DN) mentioned in the server certificate. This corresponds to SSL_SERVER_CERT_DN sqlnet parameter. Refer https://docs.oracle.com/en/database/oracle/oracle-database/19/netrf/local-naming-parameters-in-tns-ora-file.html#GUID-70AB0695-A9AA-4A94-B141-4C605236EEB7 If this field is not provided, the DN matching is not enforced. |

### `OracleTable` fields

| Field | Type | Description |
|---|---|---|
| `oracleColumns` | `array<OracleColumn>` (definition for this version: [`OracleColumn` (v1)](#oraclecolumn)) | Oracle columns in the schema. When unspecified as part of include/exclude objects, includes/excludes everything. |
| `table` | string | The table name. |

### `OracleTable` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `oracleColumns` | `array<OracleColumn>` (definition for this version: [`OracleColumn` (v1alpha1)](#oraclecolumn-v1alpha1)) | Oracle columns in the schema. When unspecified as part of inclue/exclude lists, includes/excludes everything. |
| `tableName` | string | Table name. |

### `PostgresqlColumn` fields

| Field | Type | Description |
|---|---|---|
| `column` | string | The column name. |
| `dataType` | string | The PostgreSQL data type. |
| `length` | integer (int32) | Column length. |
| `nullable` | boolean | Whether or not the column can accept a null value. |
| `ordinalPosition` | integer (int32) | The ordinal position of the column in the table. |
| `precision` | integer (int32) | Column precision. |
| `primaryKey` | boolean | Whether or not the column represents a primary key. |
| `scale` | integer (int32) | Column scale. |

### `PostgresqlObjectIdentifier` fields

| Field | Type | Description |
|---|---|---|
| `schema` | string | Required. The schema name. |
| `table` | string | Required. The table name. |

### `PostgresqlProfile` fields

| Field | Type | Description |
|---|---|---|
| `database` | string | Required. Database for the PostgreSQL connection. |
| `hostname` | string | Required. Hostname for the PostgreSQL connection. |
| `password` | string | Optional. Password for the PostgreSQL connection. Mutually exclusive with the `secret_manager_stored_password` field. |
| `port` | integer (int32) | Port for the PostgreSQL connection, default value is 5432. |
| `secretManagerStoredPassword` | string | Optional. A reference to a Secret Manager resource name storing the PostgreSQL connection password. Mutually exclusive with the `password` field. |
| `sslConfig` | PostgresqlSslConfig | Optional. SSL configuration for the PostgreSQL connection. In case PostgresqlSslConfig is not set, the connection will use the default SSL mode, which is `prefer` (i.e. this mode will only use encryption if enabled from database side, otherwise will use unencrypted communication) |
| `username` | string | Required. Username for the PostgreSQL connection. |

### `PostgresqlRdbms` fields

| Field | Type | Description |
|---|---|---|
| `postgresqlSchemas` | `array<PostgresqlSchema>` | PostgreSQL schemas in the database server. |

### `PostgresqlSchema` fields

| Field | Type | Description |
|---|---|---|
| `postgresqlTables` | `array<PostgresqlTable>` | Tables in the schema. |
| `schema` | string | The schema name. |

### `PostgresqlSourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `excludeObjects` | PostgresqlRdbms | The PostgreSQL objects to exclude from the stream. |
| `includeObjects` | PostgresqlRdbms | The PostgreSQL objects to include in the stream. |
| `maxConcurrentBackfillTasks` | integer (int32) | Maximum number of concurrent backfill tasks. The number should be non negative. If not set (or set to 0), the system's default value will be used. |
| `publication` | string | Required. The name of the publication that includes the set of all tables that are defined in the stream's include_objects. |
| `replicationSlot` | string | Required. Immutable. The name of the logical replication slot that's configured with the pgoutput plugin. |

### `PostgresqlSslConfig` fields

| Field | Type | Description |
|---|---|---|
| `serverAndClientVerification` | ServerAndClientVerification | If this field is set, the communication will be encrypted with TLS encryption and both the server identity and the client identity will be authenticated. |
| `serverVerification` | ServerVerification | If this field is set, the communication will be encrypted with TLS encryption and the server identity will be authenticated. |

### `PostgresqlTable` fields

| Field | Type | Description |
|---|---|---|
| `postgresqlColumns` | `array<PostgresqlColumn>` | PostgreSQL columns in the schema. When unspecified as part of include/exclude objects, includes/excludes everything. |
| `table` | string | The table name. |

### `PreconditionFailure` fields

| Field | Type | Description |
|---|---|---|
| `violations` | `array<PreconditionFailureViolation>` | Describes all precondition violations. |

### `PreconditionFailureViolation` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | A description of how the precondition failed. Developers can use this description to understand how to fix the failure. For example: "Terms of service not accepted". |
| `subject` | string | The subject, relative to the type, that failed. For example, "google.com/cloud" relative to the "TOS" type would indicate which terms of service is being referenced. |
| `type` | string | The type of PreconditionFailure. We recommend using a service-specific enum type to define the supported precondition violation subjects. For example, "TOS" for "Terms of Service violation". |

### `PrivateConnection` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The create time of the resource. |
| `displayName` | string | Required. Display name. |
| `error` | Error | Output only. In case of error, the details of the error in a user-friendly format. |
| `labels` | `map<string, string>` | Labels. |
| `name` | string | Output only. Identifier. The resource's name. |
| `pscInterfaceConfig` | PscInterfaceConfig | PSC Interface Config. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. The state of the Private Connection. Values: `STATE_UNSPECIFIED`, `CREATING`, `CREATED`, `FAILED`, `DELETING`, `FAILED_TO_DELETE`. |
| `updateTime` | string (google-datetime) | Output only. The update time of the resource. |
| `vpcPeeringConfig` | VpcPeeringConfig (definition for this version: [`VpcPeeringConfig` (v1)](./datastream-2.md#vpcpeeringconfig)) | VPC Peering Config. |

### `PrivateConnection` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The create time of the resource. |
| `displayName` | string | Required. Display name. |
| `error` | Error | Output only. In case of error, the details of the error in a user-friendly format. |
| `labels` | `map<string, string>` | Labels. |
| `name` | string | Output only. The resource's name. |
| `state` | string enum | Output only. The state of the Private Connection. Values: `STATE_UNSPECIFIED`, `CREATING`, `CREATED`, `FAILED`, `DELETING`, `FAILED_TO_DELETE`. |
| `updateTime` | string (google-datetime) | Output only. The update time of the resource. |
| `vpcPeeringConfig` | VpcPeeringConfig (definition for this version: [`VpcPeeringConfig` (v1alpha1)](./datastream-2.md#vpcpeeringconfig-v1alpha1)) | VPC Peering Config |

### `PrivateConnectivity` fields

| Field | Type | Description |
|---|---|---|
| `privateConnection` | string | Required. A reference to a private connection resource. Format: `projects/{project}/locations/{location}/privateConnections/{name}` |

### `PrivateConnectivity` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `privateConnectionName` | string | — |

### `PscInterfaceConfig` fields

| Field | Type | Description |
|---|---|---|
| `networkAttachment` | string | Required. Fully qualified name of the Network Attachment that Datastream will connect to. Format: `projects/{project}/regions/{region}/networkAttachments/{name}` |

### `QuotaFailure` fields

| Field | Type | Description |
|---|---|---|
| `violations` | `array<QuotaFailureViolation>` | Describes all quota violations. |

### `QuotaFailureViolation` fields

| Field | Type | Description |
|---|---|---|
| `apiService` | string | The API Service from which the `QuotaFailure.Violation` originates. In some cases, Quota issues originate from an API Service other than the one that was called. In other words, a dependency of the called API Service could be the cause of the `QuotaFailure`, and this field would have the dependency API service name. For example, if the called API is Kubernetes Engine API (container.googleapis.com), and a quota violation occurs in the Kubernetes Engine API itself, this field would be "container.googleapis.com". On the other hand, if the quota violation occurs when the Kubernetes Engine API creates VMs in the Compute Engine API (compute.googleapis.com), this field would be "compute.googleapis.com". |
| `description` | string | A description of how the quota check failed. Clients can use this description to find more about the quota configuration in the service's public documentation, or find the relevant quota limit to adjust through developer console. For example: "Service disabled" or "Daily Limit for read operations exceeded". |
| `futureQuotaValue` | string (int64) | The new quota value being rolled out at the time of the violation. At the completion of the rollout, this value will be enforced in place of quota_value. If no rollout is in progress at the time of the violation, this field is not set. For example, if at the time of the violation a rollout is in progress changing the number of CPUs quota from 10 to 20, 20 would be the value of this field. |
| `quotaDimensions` | `map<string, string>` | The dimensions of the violated quota. Every non-global quota is enforced on a set of dimensions. While quota metric defines what to count, the dimensions specify for what aspects the counter should be increased. For example, the quota "CPUs per region per VM family" enforces a limit on the metric "compute.googleapis.com/cpus_per_vm_family" on dimensions "region" and "vm_family". And if the violation occurred in region "us-central1" and for VM family "n1", the quota_dimensions would be, { "region": "us-central1", "vm_family": "n1", } When a quota is enforced globally, the quota_dimensions would always be empty. |
| `quotaId` | string | The id of the violated quota. Also know as "limit name", this is the unique identifier of a quota in the context of an API service. For example, "CPUS-PER-VM-FAMILY-per-project-region". |
| `quotaMetric` | string | The metric of the violated quota. A quota metric is a named counter to measure usage, such as API requests or CPUs. When an activity occurs in a service, such as Virtual Machine allocation, one or more quota metrics may be affected. For example, "compute.googleapis.com/cpus_per_vm_family", "storage.googleapis.com/internet_egress_bandwidth". |
| `quotaValue` | string (int64) | The enforced quota value at the time of the `QuotaFailure`. For example, if the enforced quota value at the time of the `QuotaFailure` on the number of CPUs is "10", then the value of this field would reflect this quantity. |
| `subject` | string | The subject on which the quota check failed. For example, "clientip:" or "project:". |

### `RequestInfo` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | An opaque string that should only be interpreted by the service generating it. For example, it can be used to identify requests in the service's logs. |
| `servingData` | string | Any data that was used to serve this request. For example, an encrypted stack trace that can be sent back to the service provider for debugging. |

### `ResourceInfo` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Describes what error is encountered when accessing this resource. For example, updating a cloud project may require the `writer` permission on the developer console project. |
| `owner` | string | The owner of the resource (optional). For example, "user:" or "project:". |
| `resourceName` | string | The name of the resource being accessed. For example, a shared calendar name: "example.com_4fghdhgsrgh@group.calendar.google.com", if the current error is google.rpc.Code.PERMISSION_DENIED. |
| `resourceType` | string | A name for the type of resource being accessed, e.g. "sql table", "cloud storage bucket", "file", "Google calendar"; or the type URL of the resource: e.g. "type.googleapis.com/google.pubsub.v1.Topic". |

### `RetryInfo` fields

| Field | Type | Description |
|---|---|---|
| `retryDelay` | string (google-duration) | Clients should wait at least this long between retrying the same request. |

### `Route` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The create time of the resource. |
| `destinationAddress` | string | Required. Destination address for connection |
| `destinationPort` | integer (int32) | Destination port for connection |
| `displayName` | string | Required. Display name. |
| `labels` | `map<string, string>` | Labels. |
| `name` | string | Output only. Identifier. The resource's name. |
| `updateTime` | string (google-datetime) | Output only. The update time of the resource. |

### `RuleSet` fields

| Field | Type | Description |
|---|---|---|
| `customizationRules` | `array<CustomizationRule>` | Required. List of customization rules to apply. |
| `objectFilter` | ObjectFilter | Required. Object filter to apply the customization rules to. |

### `RunStreamRequest` fields

| Field | Type | Description |
|---|---|---|
| `cdcStrategy` | CdcStrategy | Optional. The CDC strategy of the stream. If not set, the system's default value will be used. |
| `force` | boolean | Optional. Update the stream without validating it. |

### `SalesforceField` fields

| Field | Type | Description |
|---|---|---|
| `dataType` | string | The data type. |
| `name` | string | The field name. |
| `nillable` | boolean | Indicates whether the field can accept nil values. |

### `SalesforceMarketingCloudProfile` fields

| Field | Type | Description |
|---|---|---|
| `oauthClientCredentials` | OauthClientCredentials | Required. Input only. Credentials for authenticating with the Salesforce Marketing Cloud API. |
| `subdomain` | string | Required. Subdomain for the Salesforce Marketing Cloud connection. Example: if your specific endpoint is `https://{your-specific-subdomain}.rest.marketingcloudapis.com/`, the subdomain is `{your-specific-subdomain}`. Must be 1-63 characters, start and end with an alphanumeric character, and contain only lowercase letters, numbers, and hyphens (-). |

### `SalesforceMarketingCloudSourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `excludeObjects` | SourceCatalog | Optional. The objects to exclude from the stream. |
| `fullRefreshPollingInterval` | string (google-duration) | Required. Specifies the polling interval for a full refresh of objects that do not support incremental sync. If not set, a default value of 24 hours is used. The duration must be between 1 and 24 hours, inclusive. |
| `includeObjects` | SourceCatalog | Optional. The objects to retrieve from the source. |
| `pollingInterval` | string (google-duration) | Required. Incremental sync polling interval for all objects. If not set, a default value of `5 minutes` is used. The duration must be from `5 minutes` to `24 hours`, inclusive. |

### `SalesforceObject` fields

| Field | Type | Description |
|---|---|---|
| `fields` | `array<SalesforceField>` | Salesforce fields. When unspecified as part of include objects, includes everything, when unspecified as part of exclude objects, excludes nothing. |
| `objectName` | string | The object name. |

### `SalesforceObjectIdentifier` fields

| Field | Type | Description |
|---|---|---|
| `objectName` | string | Required. The object name. |

### `SalesforceOrg` fields

| Field | Type | Description |
|---|---|---|
| `objects` | `array<SalesforceObject>` | Salesforce objects in the database server. |

### `SalesforceProfile` fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | Required. Domain endpoint for the Salesforce connection. |
| `oauth2ClientCredentials` | Oauth2ClientCredentials | Connected app authentication. |
| `userCredentials` | UserCredentials | Deprecated: Salesforce is retiring Username-Password authentication. Use `oauth2_client_credentials` instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `oauth2ClientCredentials` (`oauth2_client_credentials` in the description). |

### `SalesforceSourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `excludeObjects` | SalesforceOrg | The Salesforce objects to exclude from the stream. |
| `includeObjects` | SalesforceOrg | The Salesforce objects to retrieve from the source. |
| `pollingInterval` | string (google-duration) | Required. Salesforce objects polling interval. The interval at which new changes will be polled for each object. The duration must be from `5 minutes` to `24 hours`, inclusive. |

### `Secret` fields

| Field | Type | Description |
|---|---|---|
| `rawValue` | string | Optional. Input only. The actual raw value of the secret as plain text. |
| `secretVersion` | string | Optional. A Secret Manager resource name storing the actual value of the secret. Supported formats: \* projects/{project}/locations/{location}/secrets/{secret}/versions/{version} \* projects/{project}/secrets/{secret}/versions/{version} |

### `ServerAndClientVerification` fields

| Field | Type | Description |
|---|---|---|
| `caCertificate` | string | Required. Input only. PEM-encoded server root CA certificate. |
| `clientCertificate` | string | Required. Input only. PEM-encoded certificate used by the source database to authenticate the client identity (i.e., the Datastream's identity). This certificate is signed by either a root certificate trusted by the server or one or more intermediate certificates (which is stored with the leaf certificate) to link the this certificate to the trusted root certificate. |
| `clientKey` | string | Optional. Input only. PEM-encoded private key associated with the client certificate. This value will be used during the SSL/TLS handshake, allowing the PostgreSQL server to authenticate the client's identity, i.e. identity of the Datastream. |
| `serverCertificateHostname` | string | Optional. The hostname mentioned in the Subject or SAN extension of the server certificate. If this field is not provided, the hostname in the server certificate is not validated. |

### `ServerVerification` fields

| Field | Type | Description |
|---|---|---|
| `caCertificate` | string | Required. Input only. PEM-encoded server root CA certificate. |
| `serverCertificateHostname` | string | Optional. The hostname mentioned in the Subject or SAN extension of the server certificate. If this field is not provided, the hostname in the server certificate is not validated. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha1 of `datastream` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/datastream.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261105) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/datastream.v1.json, v1alpha1 (revision 20260719) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/datastream.v1alpha1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated version (the `v1alpha1` Discovery document only; `v1` is generally available): the Datastream documentation says "The v1 version of the Datastream API is now generally available. If you're using the v1alpha1 version of this API, then we strongly recommend migrating to the v1 version. The v1alpha1 version will be deprecated by the end of 2022." (https://docs.cloud.google.com/datastream/docs/use-the-datastream-api (retrieved 2026-11-28)); it gives no shutdown date. The `v1alpha1` methods and types are listed because the pinned Discovery document is still published; use `v1`.
- Corrected from the source proto: Discovery dropped the bracket expressions from the `ErrorInfo` `metadata` key regular expression (shown as `a-z+`); in google/rpc/error_details.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/rpc/error_details.proto) it is `[a-z][a-zA-Z0-9-_]+`.
- Corrected from the source proto: Discovery dropped the bracket expressions from the `ErrorInfo` / `FieldViolation` `reason` regular expression (shown as `A-Z+[A-Z0-9]`); in google/rpc/error_details.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/rpc/error_details.proto) it is `[A-Z][A-Z0-9_]+[A-Z0-9]` (UPPER_SNAKE_CASE).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Deprecated: `GcsDestinationConfig.gcsFileFormat` (v1alpha1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Deprecated field ((internal link)) - use file_format instead."
- Deprecated: `SalesforceProfile.userCredentials` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use `oauth2_client_credentials` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `oauth2ClientCredentials` (`oauth2_client_credentials` in the description).
- Source: https://datastream.googleapis.com/$discovery/rest?version=v1, https://datastream.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

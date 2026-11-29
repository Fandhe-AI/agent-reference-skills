---
source: https://dlp.googleapis.com/$discovery/rest?version=v2
---

# Sensitive Data Protection (DLP) message schemas (dlp) (part 3/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/dlp/`.

### `GooglePrivacyDlpV2Schedule`

- Schedule for inspect job triggers.
- Version: v2

### `GooglePrivacyDlpV2SchemaModifiedCadence`

- How frequently to modify the profile when the table's schema is modified.
- Version: v2

### `GooglePrivacyDlpV2SearchConnectionsResponse`

- Response message for SearchConnections.
- Version: v2

### `GooglePrivacyDlpV2SecretManagerCredential`

- A credential consisting of a username and password, where the password is stored in a Secret Manager resource. Note: Secret Manager charges apply (https://cloud.google.com/secret-manager/pricing).
- Version: v2

### `GooglePrivacyDlpV2SecretsDiscoveryTarget`

- Discovery target for credentials and secrets in cloud resource metadata. This target does not include any filtering or frequency controls. Cloud DLP will scan cloud resource metadata for secrets daily. No inspect template should be included in the discovery config for a security benchmarks scan. Instead, the built-in list of secrets and credentials infoTypes will be used (see https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference#credentials_and_secrets). Credentials and secrets discovered will be reported as vulnerabilities to Security Command Center.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2SelectedInfoTypes`

- Apply transformation to the selected info_types.
- Version: v2

### `GooglePrivacyDlpV2SensitivityLabel`

- Sensitivity labels published by Microsoft.
- Version: v2

### `GooglePrivacyDlpV2SensitivityLabelMetadata`

- Sensitivity labels published by Microsoft.
- Version: v2

### `GooglePrivacyDlpV2SensitivityScore`

- Score is calculated from of all elements in the data profile. A higher level means the data is more sensitive.
- Version: v2

### `GooglePrivacyDlpV2StatisticalTable`

- An auxiliary table containing statistical information on the relative frequency of different quasi-identifiers values. It has one or several quasi-identifiers columns, and one column that indicates the relative frequency of each quasi-identifier tuple. If a tuple is present in the data but not in the auxiliary table, the corresponding relative frequency is assumed to be zero (and thus, the tuple is highly reidentifiable).
- Version: v2

### `GooglePrivacyDlpV2StorageConfig`

- Shared message indicating Cloud storage type.
- Version: v2

### `GooglePrivacyDlpV2StorageMetadataLabel`

- Storage metadata label to indicate which metadata entry contains findings.
- Version: v2

### `GooglePrivacyDlpV2StoredInfoType`

- StoredInfoType resource message that contains information about the current version and any pending updates.
- Version: v2

### `GooglePrivacyDlpV2StoredInfoTypeConfig`

- Configuration for stored infoTypes. All fields and subfield are provided by the user. For more information, see https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes.
- Version: v2

### `GooglePrivacyDlpV2StoredInfoTypeStats`

- Statistics for a StoredInfoType.
- Version: v2

### `GooglePrivacyDlpV2StoredInfoTypeVersion`

- Version of a StoredInfoType, including the configuration used to build it, create timestamp, and current state.
- Version: v2

### `GooglePrivacyDlpV2StoredType`

- A reference to a StoredInfoType to use with scanning.
- Version: v2

### `GooglePrivacyDlpV2StringValueBatch`

- Represents a batch of string values to inspect or redact.
- Version: v2

### `GooglePrivacyDlpV2SummaryResult`

- A collection that informs the user the number of times a particular `TransformationResultCode` and error details occurred.
- Version: v2

### `GooglePrivacyDlpV2SurrogateType`

- Message for detecting output from deidentification transformations such as `CryptoReplaceFfxFpeConfig` (https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.deidentifyTemplates#cryptoreplaceffxfpeconfig). These types of transformations are those that perform pseudonymization, thereby producing a "surrogate" as output. This should be used in conjunction with a field on the transformation such as `surrogate_info_type`. This CustomInfoType does not support the use of `detection_rules`.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2Table`

- Structured content to inspect. Up to 50,000 `Value`s per request allowed. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-structured-text#inspecting_a_table to learn more.
- Version: v2

### `GooglePrivacyDlpV2TableDataProfile`

- The profile for a scanned table.
- Version: v2

### `GooglePrivacyDlpV2TableLocation`

- Location of a finding within a table.
- Version: v2

### `GooglePrivacyDlpV2TableOptions`

- Instructions regarding the table content being inspected.
- Version: v2

### `GooglePrivacyDlpV2TableReference`

- Message defining the location of a BigQuery table with the projectId inferred from the parent project.
- Version: v2

### `GooglePrivacyDlpV2Tag`

- A tag associated with a resource.
- Version: v2

### `GooglePrivacyDlpV2TagCondition`

- The tag to attach to profiles matching the condition. At most one `TagCondition` can be specified per sensitivity level.
- Version: v2

### `GooglePrivacyDlpV2TagFilter`

- A single tag to filter against.
- Version: v2

### `GooglePrivacyDlpV2TagFilters`

- Tags to match against for filtering.
- Version: v2

### `GooglePrivacyDlpV2TagResources`

- If set, attaches the tags (https://docs.cloud.google.com/resource-manager/docs/tags/tags-overview) provided to profiled resources. Tags support access control (https://docs.cloud.google.com/iam/docs/tags-access-control). You can conditionally grant or deny access to a resource based on whether the resource has a specific tag.
- Version: v2

### `GooglePrivacyDlpV2TagValue`

- A value of a tag.
- Version: v2

### `GooglePrivacyDlpV2TaggedField`

- A column with a semantic tag attached.
- Version: v2

### `GooglePrivacyDlpV2ThrowError`

- Throw an error and fail the request when a transformation error occurs.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2TimePartConfig`

- For use with `Date`, `Timestamp`, and `TimeOfDay`, extract or preserve a portion of the value.
- Version: v2

### `GooglePrivacyDlpV2TimeZone`

- Time zone of the date time object.
- Version: v2

### `GooglePrivacyDlpV2TimespanConfig`

- Configuration of the timespan of the items to include in scanning. Currently only supported when inspecting Cloud Storage and BigQuery.
- Version: v2

### `GooglePrivacyDlpV2TransformationConfig`

- User specified templates and configs for how to deidentify structured, unstructures, and image files. User must provide either a unstructured deidentify template or at least one redact image config.
- Version: v2

### `GooglePrivacyDlpV2TransformationDescription`

- A flattened description of a `PrimitiveTransformation` or `RecordSuppression`.
- Version: v2

### `GooglePrivacyDlpV2TransformationDetails`

- Details about a single transformation. This object contains a description of the transformation, information about whether the transformation was successfully applied, and the precise location where the transformation occurred. These details are stored in a user-specified BigQuery table.
- Version: v2

### `GooglePrivacyDlpV2TransformationDetailsStorageConfig`

- Config for storing transformation details.
- Version: v2

### `GooglePrivacyDlpV2TransformationErrorHandling`

- How to handle transformation errors during de-identification. A transformation error occurs when the requested transformation is incompatible with the data. For example, trying to de-identify an IP address using a `DateShift` transformation would result in a transformation error, since date info cannot be extracted from an IP address. Information about any incompatible transformations, and how they were handled, is returned in the response as part of the `TransformationOverviews`.
- Version: v2

### `GooglePrivacyDlpV2TransformationLocation`

- Specifies the location of a transformation.
- Version: v2

### `GooglePrivacyDlpV2TransformationOverview`

- Overview of the modifications that occurred.
- Version: v2

### `GooglePrivacyDlpV2TransformationResultStatus`

- The outcome of a transformation.
- Version: v2

### `GooglePrivacyDlpV2TransformationSummary`

- Summary of a single transformation. Only one of 'transformation', 'field_transformation', or 'record_suppress' will be set.
- Version: v2

### `GooglePrivacyDlpV2TransientCryptoKey`

- Use this to have a random data crypto key generated. It will be discarded after the request finishes.
- Version: v2

### `GooglePrivacyDlpV2Trigger`

- What event needs to occur for a new job to be started.
- Version: v2

### `GooglePrivacyDlpV2UnwrappedCryptoKey`

- Using raw keys is prone to security risks due to accidentally leaking the key. Choose another type of key if possible.
- Version: v2

### `GooglePrivacyDlpV2UpdateConnectionRequest`

- Request message for UpdateConnection.
- Version: v2

### `GooglePrivacyDlpV2UpdateContentPolicyRequest`

- Request message for UpdateContentPolicy.
- Version: v2

### `GooglePrivacyDlpV2UpdateDeidentifyTemplateRequest`

- Request message for UpdateDeidentifyTemplate.
- Version: v2

### `GooglePrivacyDlpV2UpdateDiscoveryConfigRequest`

- Request message for UpdateDiscoveryConfig.
- Version: v2

### `GooglePrivacyDlpV2UpdateInspectTemplateRequest`

- Request message for UpdateInspectTemplate.
- Version: v2

### `GooglePrivacyDlpV2UpdateJobTriggerRequest`

- Request message for UpdateJobTrigger.
- Version: v2

### `GooglePrivacyDlpV2UpdateStoredInfoTypeRequest`

- Request message for UpdateStoredInfoType.
- Version: v2

### `GooglePrivacyDlpV2Value`

- Set of primitive values supported by the system. Note that for the purposes of inspection or transformation, the number of bytes considered to comprise a 'Value' is based on its representation as a UTF-8 encoded string. For example, if 'integer_value' is set to 123456789, the number of bytes would be counted as 9, even though an int64 only holds up to 8 bytes of data.
- Version: v2

### `GooglePrivacyDlpV2ValueFrequency`

- A value of a field, including its frequency.
- Version: v2

### `GooglePrivacyDlpV2VersionDescription`

- Details about each available version for an infotype.
- Version: v2

### `GooglePrivacyDlpV2VertexDatasetCollection`

- Match dataset resources using regex filters.
- Version: v2

### `GooglePrivacyDlpV2VertexDatasetDiscoveryTarget`

- Target used to match against for discovery with Vertex AI datasets.
- Version: v2

### `GooglePrivacyDlpV2VertexDatasetRegex`

- A pattern to match against one or more dataset resources.
- Version: v2

### `GooglePrivacyDlpV2VertexDatasetRegexes`

- A collection of regular expressions to determine what datasets to match against.
- Version: v2

### `GooglePrivacyDlpV2VertexDatasetResourceReference`

- Identifies a single Vertex AI resource. Only datasets are supported.
- Version: v2

### `GooglePrivacyDlpV2WordList`

- Message defining a list of words or phrases to search for in the data.
- Version: v2

### `GoogleProtobufEmpty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v2

### `GoogleTypeDate`

- Represents a whole or partial calendar date, such as a birthday. The time of day and time zone are either specified elsewhere or are insignificant. The date is relative to the Gregorian Calendar. This can represent one of the following: \* A full date, with non-zero year, month, and day values. \* A month and day, with a zero year (for example, an anniversary). \* A year on its own, with a zero month and a zero day. \* A year and month, with a zero day (for example, a credit card expiration date). Related types: \* google.type.TimeOfDay \* google.type.DateTime \* google.protobuf.Timestamp
- Version: v2

### `GoogleTypeTimeOfDay`

- Represents a time of day. The date and time zone are either not significant or are specified elsewhere. An API may choose to allow leap seconds. Related types are google.type.Date and `google.protobuf.Timestamp`.
- Version: v2

### `Proto2BridgeMessageSet`

- This is proto2's version of MessageSet. DEPRECATED: DO NOT USE FOR NEW FIELDS. If you are using editions or proto2, please make your own extendable messages for your use case. If you are using proto3, please use `Any` instead. MessageSet was the implementation of extensions for proto1. When proto2 was introduced, extensions were implemented as a first-class feature. This schema for MessageSet was meant to be a "bridge" solution to migrate MessageSet-bearing messages from proto1 to proto2. This schema has been open-sourced only to facilitate the migration of Google products with MessageSet-bearing messages to open-source environments.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `UtilStatusProto`

- Wire-format for a Status object
- Version: v2

### Shape of `GooglePrivacyDlpV2Schedule`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "recurrencePeriodDuration": "string (google-duration)"
}
```

### Example `GooglePrivacyDlpV2Schedule` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "recurrencePeriodDuration": "0s"
}
```

## Options / Props

### `GooglePrivacyDlpV2Schedule` fields

| Field | Type | Description |
|---|---|---|
| `recurrencePeriodDuration` | string (google-duration) | With this option a job is started on a regular periodic basis. For example: every day (86400 seconds). A scheduled start time will be skipped if the previous execution has not ended when its scheduled time occurs. This value must be set to a time duration greater than or equal to 1 day and can be no longer than 60 days. |

### `GooglePrivacyDlpV2SchemaModifiedCadence` fields

| Field | Type | Description |
|---|---|---|
| `frequency` | string enum | Frequency to regenerate data profiles when the schema is modified. Defaults to monthly. Values: `UPDATE_FREQUENCY_UNSPECIFIED`, `UPDATE_FREQUENCY_NEVER`, `UPDATE_FREQUENCY_DAILY`, `UPDATE_FREQUENCY_MONTHLY`. |
| `types` | `array<string enum>` | The types of schema modifications to consider. Defaults to NEW_COLUMNS. Values: `SQL_SCHEMA_MODIFICATION_UNSPECIFIED`, `NEW_COLUMNS`, `REMOVED_COLUMNS`. |

### `GooglePrivacyDlpV2SearchConnectionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `connections` | `array<GooglePrivacyDlpV2Connection>` | List of connections that match the search query. Note that only a subset of the fields will be populated, and only "name" is guaranteed to be set. For full details of a Connection, call GetConnection with the name. |
| `nextPageToken` | string | Token to retrieve the next page of results. An empty value means there are no more results. |

### `GooglePrivacyDlpV2SecretManagerCredential` fields

| Field | Type | Description |
|---|---|---|
| `passwordSecretVersionName` | string | Required. The name of the Secret Manager resource that stores the password, in the form `projects/project-id/secrets/secret-name/versions/version`. |
| `username` | string | Required. The username. |

### `GooglePrivacyDlpV2SelectedInfoTypes` fields

| Field | Type | Description |
|---|---|---|
| `infoTypes` | `array<GooglePrivacyDlpV2InfoType>` | Required. InfoTypes to apply the transformation to. Required. Provided InfoType must be unique within the ImageTransformations message. |

### `GooglePrivacyDlpV2SensitivityLabel` fields

| Field | Type | Description |
|---|---|---|
| `guid` | string | The GUID of the sensitivity label. |

### `GooglePrivacyDlpV2SensitivityLabelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `guid` | string | Required. The GUID of the sensitivity label. |

### `GooglePrivacyDlpV2SensitivityScore` fields

| Field | Type | Description |
|---|---|---|
| `score` | string enum | The sensitivity score applied to the resource. Values: `SENSITIVITY_SCORE_UNSPECIFIED`, `SENSITIVITY_LOW`, `SENSITIVITY_UNKNOWN`, `SENSITIVITY_MODERATE`, `SENSITIVITY_HIGH`. |

### `GooglePrivacyDlpV2StatisticalTable` fields

| Field | Type | Description |
|---|---|---|
| `quasiIds` | `array<GooglePrivacyDlpV2QuasiIdentifierField>` | Required. Quasi-identifier columns. |
| `relativeFrequency` | GooglePrivacyDlpV2FieldId | Required. The relative frequency column must contain a floating-point number between 0 and 1 (inclusive). Null values are assumed to be zero. |
| `table` | GooglePrivacyDlpV2BigQueryTable | Required. Auxiliary table location. |

### `GooglePrivacyDlpV2StorageConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigQueryOptions` | GooglePrivacyDlpV2BigQueryOptions | BigQuery options. |
| `cloudStorageOptions` | GooglePrivacyDlpV2CloudStorageOptions | Cloud Storage options. |
| `datastoreOptions` | GooglePrivacyDlpV2DatastoreOptions | Google Cloud Datastore options. |
| `hybridOptions` | GooglePrivacyDlpV2HybridOptions | Hybrid inspection options. |
| `timespanConfig` | GooglePrivacyDlpV2TimespanConfig | Configuration of the timespan of the items to include in scanning. |

### `GooglePrivacyDlpV2StorageMetadataLabel` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Label name. |

### `GooglePrivacyDlpV2StoredInfoType` fields

| Field | Type | Description |
|---|---|---|
| `currentVersion` | GooglePrivacyDlpV2StoredInfoTypeVersion | Current version of the stored info type. |
| `name` | string | Output only. Resource name. |
| `pendingVersions` | `array<GooglePrivacyDlpV2StoredInfoTypeVersion>` | Pending versions of the stored info type. Empty if no versions are pending. |

### `GooglePrivacyDlpV2StoredInfoTypeConfig` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of the StoredInfoType (max 256 characters). |
| `dictionary` | GooglePrivacyDlpV2Dictionary | Store dictionary-based CustomInfoType. |
| `displayName` | string | Display name of the StoredInfoType (max 256 characters). |
| `largeCustomDictionary` | GooglePrivacyDlpV2LargeCustomDictionaryConfig | StoredInfoType where findings are defined by a dictionary of phrases. |
| `regex` | GooglePrivacyDlpV2Regex | Store regular expression-based StoredInfoType. |

### `GooglePrivacyDlpV2StoredInfoTypeStats` fields

| Field | Type | Description |
|---|---|---|
| `largeCustomDictionary` | GooglePrivacyDlpV2LargeCustomDictionaryStats | StoredInfoType where findings are defined by a dictionary of phrases. |

### `GooglePrivacyDlpV2StoredInfoTypeVersion` fields

| Field | Type | Description |
|---|---|---|
| `config` | GooglePrivacyDlpV2StoredInfoTypeConfig | StoredInfoType configuration. |
| `createTime` | string (google-datetime) | Output only. Create timestamp of the version. Read-only, determined by the system when the version is created. |
| `errors` | `array<GooglePrivacyDlpV2Error>` | Output only. Errors that occurred when creating this storedInfoType version, or anomalies detected in the storedInfoType data that render it unusable. Only the five most recent errors will be displayed, with the most recent error appearing first. For example, some of the data for stored custom dictionaries is put in the user's Cloud Storage bucket, and if this data is modified or deleted by the user or another system, the dictionary becomes invalid. If any errors occur, fix the problem indicated by the error message and use the UpdateStoredInfoType API method to create another version of the storedInfoType to continue using it, reusing the same `config` if it was not the source of the error. |
| `state` | string enum | Output only. Stored info type version state. Read-only, updated by the system during dictionary creation. Values: `STORED_INFO_TYPE_STATE_UNSPECIFIED`, `PENDING`, `READY`, `FAILED`, `INVALID`. |
| `stats` | GooglePrivacyDlpV2StoredInfoTypeStats | Output only. Statistics about this storedInfoType version. |

### `GooglePrivacyDlpV2StoredType` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Timestamp indicating when the version of the `StoredInfoType` used for inspection was created. Output-only field, populated by the system. |
| `name` | string | Resource name of the requested `StoredInfoType`, for example `organizations/433245324/storedInfoTypes/432452342` or `projects/project-id/storedInfoTypes/432452342`. |

### `GooglePrivacyDlpV2StringValueBatch` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | Optional. Represents string data to inspect or redact. |

### `GooglePrivacyDlpV2SummaryResult` fields

| Field | Type | Description |
|---|---|---|
| `code` | string enum | Outcome of the transformation. Values: `TRANSFORMATION_RESULT_CODE_UNSPECIFIED`, `SUCCESS`, `ERROR`. |
| `count` | string (int64) | Number of transformations counted by this result. |
| `details` | string | A place for warnings or errors to show up if a transformation didn't work as expected. |

### `GooglePrivacyDlpV2Table` fields

| Field | Type | Description |
|---|---|---|
| `headers` | `array<GooglePrivacyDlpV2FieldId>` | Headers of the table. |
| `rows` | `array<GooglePrivacyDlpV2Row>` | Rows of the table. |

### `GooglePrivacyDlpV2TableDataProfile` fields

| Field | Type | Description |
|---|---|---|
| `configSnapshot` | GooglePrivacyDlpV2DataProfileConfigSnapshot | The snapshot of the configurations used to generate the profile. |
| `createTime` | string (google-datetime) | The time at which the table was created. |
| `dataRiskLevel` | GooglePrivacyDlpV2DataRiskLevel | The data risk level of this table. |
| `dataSourceType` | GooglePrivacyDlpV2DataSourceType | The resource type that was profiled. |
| `datasetId` | string | If the resource is BigQuery, the dataset ID. |
| `datasetLocation` | string | If supported, the location where the dataset's data is stored. See https://docs.cloud.google.com/bigquery/docs/locations for supported locations. |
| `datasetProjectId` | string | The Google Cloud project ID that owns the resource. |
| `domains` | `array<GooglePrivacyDlpV2Domain>` | Domains associated with the profile. |
| `encryptionStatus` | string enum | How the table is encrypted. Values: `ENCRYPTION_STATUS_UNSPECIFIED`, `ENCRYPTION_GOOGLE_MANAGED`, `ENCRYPTION_CUSTOMER_MANAGED`. |
| `expirationTime` | string (google-datetime) | Optional. The time when this table expires. |
| `failedColumnCount` | string (int64) | The number of columns skipped in the table because of an error. |
| `fullResource` | string | The Cloud Asset Inventory resource that was profiled in order to generate this TableDataProfile. https://cloud.google.com/apis/design/resource_names#full_resource_name |
| `lastModifiedTime` | string (google-datetime) | The time when this table was last modified |
| `name` | string | The name of the profile. |
| `otherInfoTypes` | `array<GooglePrivacyDlpV2OtherInfoTypeSummary>` | Other infoTypes found in this table's data. |
| `predictedInfoTypes` | `array<GooglePrivacyDlpV2InfoTypeSummary>` | The infoTypes predicted from this table's data. |
| `profileLastGenerated` | string (google-datetime) | The last time the profile was generated. |
| `profileStatus` | GooglePrivacyDlpV2ProfileStatus | Success or error status from the most recent profile generation attempt. May be empty if the profile is still being generated. |
| `projectDataProfile` | string | The resource name of the project data profile for this table. |
| `relatedResources` | `array<GooglePrivacyDlpV2RelatedResource>` | Resources related to this profile. |
| `resourceLabels` | `map<string, string>` | The labels applied to the resource at the time the profile was generated. |
| `resourceVisibility` | string enum | How broadly a resource has been shared. Values: `RESOURCE_VISIBILITY_UNSPECIFIED`, `RESOURCE_VISIBILITY_PUBLIC`, `RESOURCE_VISIBILITY_INCONCLUSIVE`, `RESOURCE_VISIBILITY_RESTRICTED`. |
| `rowCount` | string (int64) | Number of rows in the table when the profile was generated. This will not be populated for BigLake tables. |
| `sampleFindingsTable` | GooglePrivacyDlpV2BigQueryTable | The BigQuery table to which the sample findings are written. |
| `scannedColumnCount` | string (int64) | The number of columns profiled in the table. |
| `sensitivityScore` | GooglePrivacyDlpV2SensitivityScore | The sensitivity score of this table. |
| `state` | string enum | State of a profile. This will always be set to DONE when the table data profile is written to another service like BigQuery or Pub/Sub. Values: `STATE_UNSPECIFIED`, `RUNNING`, `DONE`. |
| `tableId` | string | The table ID. |
| `tableSizeBytes` | string (int64) | The size of the table when the profile was generated. |
| `tags` | `array<GooglePrivacyDlpV2Tag>` | The tags attached to the table, including any tags attached during profiling. Because tags are attached to Cloud SQL instances rather than Cloud SQL tables, this field is empty for Cloud SQL table profiles. |

### `GooglePrivacyDlpV2TableLocation` fields

| Field | Type | Description |
|---|---|---|
| `rowIndex` | string (int64) | The zero-based index of the row where the finding is located. Only populated for resources that have a natural ordering, not BigQuery. In BigQuery, to identify the row a finding came from, populate BigQueryOptions.identifying_fields with your primary key column names and when you store the findings the value of those columns will be stored inside of Finding. |

### `GooglePrivacyDlpV2TableOptions` fields

| Field | Type | Description |
|---|---|---|
| `identifyingFields` | `array<GooglePrivacyDlpV2FieldId>` | The columns that are the primary keys for table objects included in ContentItem. A copy of this cell's value will stored alongside alongside each finding so that the finding can be traced to the specific row it came from. No more than 3 may be provided. |

### `GooglePrivacyDlpV2TableReference` fields

| Field | Type | Description |
|---|---|---|
| `datasetId` | string | Dataset ID of the table. |
| `projectId` | string | The Google Cloud project ID of the project containing the table. If omitted, the project ID is inferred from the parent project. This field is required if the parent resource is an organization. |
| `tableId` | string | Name of the table. |

### `GooglePrivacyDlpV2Tag` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | The key of a tag key-value pair. For Google Cloud resources, this is the resource name of the key, for example, "tagKeys/123456". |
| `namespacedTagValue` | string | The namespaced name for the tag value to attach to Google Cloud resources. Must be in the format `{parent_id}/{tag_key_short_name}/{short_name}`, for example, "123456/environment/prod" for an organization parent, or "my-project/environment/prod" for a project parent. This is only set for Google Cloud resources. |
| `value` | string | The value of a tag key-value pair. For Google Cloud resources, this is the resource name of the value, for example, "tagValues/123456". |

### `GooglePrivacyDlpV2TagCondition` fields

| Field | Type | Description |
|---|---|---|
| `sensitivityScore` | GooglePrivacyDlpV2SensitivityScore | Conditions attaching the tag to a resource on its profile having this sensitivity score. |
| `tag` | GooglePrivacyDlpV2TagValue | The tag value to attach to resources. |

### `GooglePrivacyDlpV2TagFilter` fields

| Field | Type | Description |
|---|---|---|
| `namespacedTagKey` | string | The namespaced name for the tag key. Must be in the format `{parent_id}/{tag_key_short_name}`, for example, "123456/sensitive" for an organization parent, or "my-project/sensitive" for a project parent. |
| `namespacedTagValue` | string | The namespaced name for the tag value. Must be in the format `{parent_id}/{tag_key_short_name}/{short_name}`, for example, "123456/environment/prod" for an organization parent, or "my-project/environment/prod" for a project parent. |

### `GooglePrivacyDlpV2TagFilters` fields

| Field | Type | Description |
|---|---|---|
| `tagFilters` | `array<GooglePrivacyDlpV2TagFilter>` | Required. A resource must match ALL of the specified tag filters to be included in the collection. |

### `GooglePrivacyDlpV2TagResources` fields

| Field | Type | Description |
|---|---|---|
| `lowerDataRiskToLow` | boolean | Whether applying a tag to a resource should lower the risk of the profile for that resource. For example, in conjunction with an IAM deny policy (https://docs.cloud.google.com/iam/docs/deny-overview), you can deny all principals a permission if a tag value is present, mitigating the risk of the resource. This also lowers the data risk of resources at the lower levels of the resource hierarchy. For example, reducing the data risk of a table data profile also reduces the data risk of the constituent column data profiles. |
| `profileGenerationsToTag` | `array<string enum>` | The profile generations for which the tag should be attached to resources. If you attach a tag to only new profiles, then if the sensitivity score of a profile subsequently changes, its tag doesn't change. By default, this field includes only new profiles. To include both new and updated profiles for tagging, this field should explicitly include both `PROFILE_GENERATION_NEW` and `PROFILE_GENERATION_UPDATE`. Values: `PROFILE_GENERATION_UNSPECIFIED`, `PROFILE_GENERATION_NEW`, `PROFILE_GENERATION_UPDATE`. |
| `tagConditions` | `array<GooglePrivacyDlpV2TagCondition>` | The tags to associate with different conditions. |

### `GooglePrivacyDlpV2TagValue` fields

| Field | Type | Description |
|---|---|---|
| `namespacedValue` | string | The namespaced name for the tag value to attach to resources. Must be in the format `{parent_id}/{tag_key_short_name}/{short_name}`, for example, "123456/environment/prod" for an organization parent, or "my-project/environment/prod" for a project parent. |

### `GooglePrivacyDlpV2TaggedField` fields

| Field | Type | Description |
|---|---|---|
| `customTag` | string | A column can be tagged with a custom tag. In this case, the user must indicate an auxiliary table that contains statistical information on the possible values of this column. |
| `field` | GooglePrivacyDlpV2FieldId | Required. Identifies the column. |
| `inferred` | GoogleProtobufEmpty | If no semantic tag is indicated, we infer the statistical model from the distribution of values in the input data |
| `infoType` | GooglePrivacyDlpV2InfoType | A column can be tagged with a InfoType to use the relevant public dataset as a statistical model of population, if available. We currently support US ZIP codes, region codes, ages and genders. To programmatically obtain the list of supported InfoTypes, use ListInfoTypes with the supported_by=RISK_ANALYSIS filter. |

### `GooglePrivacyDlpV2TimePartConfig` fields

| Field | Type | Description |
|---|---|---|
| `partToExtract` | string enum | The part of the time to keep. Values: `TIME_PART_UNSPECIFIED`, `YEAR`, `MONTH`, `DAY_OF_MONTH`, `DAY_OF_WEEK`, `WEEK_OF_YEAR`, `HOUR_OF_DAY`. |

### `GooglePrivacyDlpV2TimeZone` fields

| Field | Type | Description |
|---|---|---|
| `offsetMinutes` | integer (int32) | Set only if the offset can be determined. Positive for time ahead of UTC. E.g. For "UTC-9", this value is -540. |

### `GooglePrivacyDlpV2TimespanConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableAutoPopulationOfTimespanConfig` | boolean | When the job is started by a JobTrigger we will automatically figure out a valid start_time to avoid scanning files that have not been modified since the last time the JobTrigger executed. This will be based on the time of the execution of the last run of the JobTrigger or the timespan end_time used in the last run of the JobTrigger. \*\*For BigQuery\*\* Inspect jobs triggered by automatic population will scan data that is at least three hours old when the job starts. This is because streaming buffer rows are not read during inspection and reading up to the current timestamp will result in skipped rows. See the known issue (https://docs.cloud.google.com/sensitive-data-protection/docs/known-issues#recently-streamed-data) related to this operation. |
| `endTime` | string (google-datetime) | Exclude files, tables, or rows newer than this value. If not set, no upper time limit is applied. |
| `startTime` | string (google-datetime) | Exclude files, tables, or rows older than this value. If not set, no lower time limit is applied. |
| `timestampField` | GooglePrivacyDlpV2FieldId | Specification of the field containing the timestamp of scanned items. Used for data sources like Datastore and BigQuery. \*\*For BigQuery\*\* If this value is not specified and the table was modified between the given start and end times, the entire table will be scanned. If this value is specified, then rows are filtered based on the given start and end times. Rows with a `NULL` value in the provided BigQuery column are skipped. Valid data types of the provided BigQuery column are: `INTEGER`, `DATE`, `TIMESTAMP`, and `DATETIME`. If your BigQuery table is partitioned at ingestion time (https://docs.cloud.google.com/bigquery/docs/partitioned-tables#ingestion_time), you can use any of the following pseudo-columns as your timestamp field. When used with Cloud DLP, these pseudo-column names are case sensitive. - `_PARTITIONTIME` - `_PARTITIONDATE` - `_PARTITION_LOAD_TIME` \*\*For Datastore\*\* If this value is specified, then entities are filtered based on the given start and end times. If an entity does not contain the provided timestamp property or contains empty or invalid values, then it is included. Valid data types of the provided timestamp property are: `TIMESTAMP`. See the known issue (https://docs.cloud.google.com/sensitive-data-protection/docs/known-issues#bq-timespan) related to this operation. |

### `GooglePrivacyDlpV2TransformationConfig` fields

| Field | Type | Description |
|---|---|---|
| `deidentifyTemplate` | string | De-identify template. If this template is specified, it will serve as the default de-identify template. This template cannot contain `record_transformations` since it can be used for unstructured content such as free-form text files. If this template is not set, a default `ReplaceWithInfoTypeConfig` will be used to de-identify unstructured content. |
| `imageRedactTemplate` | string | Image redact template. If this template is specified, it will serve as the de-identify template for images. If this template is not set, all findings in the image will be redacted with a black box. |
| `structuredDeidentifyTemplate` | string | Structured de-identify template. If this template is specified, it will serve as the de-identify template for structured content such as delimited files and tables. If this template is not set but the `deidentify_template` is set, then `deidentify_template` will also apply to the structured content. If neither template is set, a default `ReplaceWithInfoTypeConfig` will be used to de-identify structured content. |

### `GooglePrivacyDlpV2TransformationDescription` fields

| Field | Type | Description |
|---|---|---|
| `condition` | string | A human-readable string representation of the `RecordCondition` corresponding to this transformation. Set if a `RecordCondition` was used to determine whether or not to apply this transformation. Examples: \* (age_field > 85) \* (age_field <= 18) \* (zip_field exists) \* (zip_field == 01234) && (city_field != "Springville") \* (zip_field == 01234) && (age_field <= 18) && (city_field exists) |
| `description` | string | A description of the transformation. This is empty for a RECORD_SUPPRESSION, or is the output of calling toString() on the `PrimitiveTransformation` protocol buffer message for any other type of transformation. |
| `infoType` | GooglePrivacyDlpV2InfoType | Set if the transformation was limited to a specific `InfoType`. |
| `type` | string enum | The transformation type. Values: `TRANSFORMATION_TYPE_UNSPECIFIED`, `RECORD_SUPPRESSION`, `REPLACE_VALUE`, `REPLACE_DICTIONARY`, `REDACT`, `CHARACTER_MASK`, `CRYPTO_REPLACE_FFX_FPE`, `FIXED_SIZE_BUCKETING`, `BUCKETING`, `REPLACE_WITH_INFO_TYPE`, `TIME_PART`, `CRYPTO_HASH`, `DATE_SHIFT`, `CRYPTO_DETERMINISTIC_CONFIG`, `REDACT_IMAGE`. |

### `GooglePrivacyDlpV2TransformationDetails` fields

| Field | Type | Description |
|---|---|---|
| `containerName` | string | The top level name of the container where the transformation is located (this will be the source file name or table name). |
| `resourceName` | string | The name of the job that completed the transformation. |
| `statusDetails` | GooglePrivacyDlpV2TransformationResultStatus | Status of the transformation, if transformation was not successful, this will specify what caused it to fail, otherwise it will show that the transformation was successful. |
| `transformation` | `array<GooglePrivacyDlpV2TransformationDescription>` | Description of transformation. This would only contain more than one element if there were multiple matching transformations and which one to apply was ambiguous. Not set for states that contain no transformation, currently only state that contains no transformation is TransformationResultStateType.METADATA_UNRETRIEVABLE. |
| `transformationLocation` | GooglePrivacyDlpV2TransformationLocation | The precise location of the transformed content in the original container. |
| `transformedBytes` | string (int64) | The number of bytes that were transformed. If transformation was unsuccessful or did not take place because there was no content to transform, this will be zero. |

### `GooglePrivacyDlpV2TransformationDetailsStorageConfig` fields

| Field | Type | Description |
|---|---|---|
| `table` | GooglePrivacyDlpV2BigQueryTable | The BigQuery table in which to store the output. This may be an existing table or in a new table in an existing dataset. If table_id is not set a new one will be generated for you with the following format: dlp_googleapis_transformation_details_yyyy_mm_dd\_\[dlp_job_id\]. Pacific time zone will be used for generating the date details. |

### `GooglePrivacyDlpV2TransformationErrorHandling` fields

| Field | Type | Description |
|---|---|---|
| `leaveUntransformed` | GooglePrivacyDlpV2LeaveUntransformed | Ignore errors |
| `throwError` | GooglePrivacyDlpV2ThrowError | Throw an error |

### `GooglePrivacyDlpV2TransformationLocation` fields

| Field | Type | Description |
|---|---|---|
| `containerType` | string enum | Information about the functionality of the container where this finding occurred, if available. Values: `TRANSFORM_UNKNOWN_CONTAINER`, `TRANSFORM_BODY`, `TRANSFORM_METADATA`, `TRANSFORM_TABLE`. |
| `findingId` | string | For infotype transformations, link to the corresponding findings ID so that location information does not need to be duplicated. Each findings ID correlates to an entry in the findings output table, this table only gets created when users specify to save findings (add the save findings action to the request). |
| `recordTransformation` | GooglePrivacyDlpV2RecordTransformation | For record transformations, provide a field and container information. |

### `GooglePrivacyDlpV2TransformationOverview` fields

| Field | Type | Description |
|---|---|---|
| `transformationSummaries` | `array<GooglePrivacyDlpV2TransformationSummary>` | Transformations applied to the dataset. |
| `transformedBytes` | string (int64) | Total size in bytes that were transformed in some way. |

### `GooglePrivacyDlpV2TransformationResultStatus` fields

| Field | Type | Description |
|---|---|---|
| `details` | GoogleRpcStatus | Detailed error codes and messages |
| `resultStatusType` | string enum | Transformation result status type, this will be either SUCCESS, or it will be the reason for why the transformation was not completely successful. Values: `STATE_TYPE_UNSPECIFIED`, `INVALID_TRANSFORM`, `BIGQUERY_MAX_ROW_SIZE_EXCEEDED`, `METADATA_UNRETRIEVABLE`, `SUCCESS`. |

### `GooglePrivacyDlpV2TransformationSummary` fields

| Field | Type | Description |
|---|---|---|
| `field` | GooglePrivacyDlpV2FieldId | Set if the transformation was limited to a specific FieldId. |
| `fieldTransformations` | `array<GooglePrivacyDlpV2FieldTransformation>` | The field transformation that was applied. If multiple field transformations are requested for a single field, this list will contain all of them; otherwise, only one is supplied. |
| `infoType` | GooglePrivacyDlpV2InfoType | Set if the transformation was limited to a specific InfoType. |
| `recordSuppress` | GooglePrivacyDlpV2RecordSuppression | The specific suppression option these stats apply to. |
| `results` | `array<GooglePrivacyDlpV2SummaryResult>` | Collection of all transformations that took place or had an error. |
| `transformation` | GooglePrivacyDlpV2PrimitiveTransformation | The specific transformation these stats apply to. |
| `transformedBytes` | string (int64) | Total size in bytes that were transformed in some way. |

### `GooglePrivacyDlpV2TransientCryptoKey` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Name of the key. This is an arbitrary string used to differentiate different keys. A unique key is generated per name: two separate `TransientCryptoKey` protos share the same generated key if their names are the same. When the data crypto key is generated, this name is not used in any way (repeating the api call will result in a different key being generated). |

### `GooglePrivacyDlpV2Trigger` fields

| Field | Type | Description |
|---|---|---|
| `manual` | GooglePrivacyDlpV2Manual | For use with hybrid jobs. Jobs must be manually created and finished. |
| `schedule` | GooglePrivacyDlpV2Schedule | Create a job on a repeating basis based on the elapse of time. |

### `GooglePrivacyDlpV2UnwrappedCryptoKey` fields

| Field | Type | Description |
|---|---|---|
| `key` | string (byte) | Required. A 128/192/256 bit key. |

### `GooglePrivacyDlpV2UpdateConnectionRequest` fields

| Field | Type | Description |
|---|---|---|
| `connection` | GooglePrivacyDlpV2Connection | Required. The connection with new values for the relevant fields. |
| `updateMask` | string (google-fieldmask) | Optional. Mask to control which fields get updated. |

### `GooglePrivacyDlpV2UpdateContentPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `contentPolicy` | GooglePrivacyDlpV2ContentPolicy | Required. The content_policy with new values for the relevant fields. |
| `updateMask` | string (google-fieldmask) | Optional. Mask to control which fields get updated. |

### `GooglePrivacyDlpV2UpdateDeidentifyTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `deidentifyTemplate` | GooglePrivacyDlpV2DeidentifyTemplate | New DeidentifyTemplate value. |
| `updateMask` | string (google-fieldmask) | Mask to control which fields get updated. |

### `GooglePrivacyDlpV2UpdateDiscoveryConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `discoveryConfig` | GooglePrivacyDlpV2DiscoveryConfig | Required. New DiscoveryConfig value. |
| `updateMask` | string (google-fieldmask) | Mask to control which fields get updated. |

### `GooglePrivacyDlpV2UpdateInspectTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `inspectTemplate` | GooglePrivacyDlpV2InspectTemplate | New InspectTemplate value. |
| `updateMask` | string (google-fieldmask) | Mask to control which fields get updated. |

### `GooglePrivacyDlpV2UpdateJobTriggerRequest` fields

| Field | Type | Description |
|---|---|---|
| `jobTrigger` | GooglePrivacyDlpV2JobTrigger | New JobTrigger value. |
| `updateMask` | string (google-fieldmask) | Mask to control which fields get updated. |

### `GooglePrivacyDlpV2UpdateStoredInfoTypeRequest` fields

| Field | Type | Description |
|---|---|---|
| `config` | GooglePrivacyDlpV2StoredInfoTypeConfig | Updated configuration for the storedInfoType. If not provided, a new version of the storedInfoType will be created with the existing configuration. |
| `updateMask` | string (google-fieldmask) | Mask to control which fields get updated. |

### `GooglePrivacyDlpV2Value` fields

| Field | Type | Description |
|---|---|---|
| `booleanValue` | boolean | boolean |
| `dateValue` | GoogleTypeDate | date |
| `dayOfWeekValue` | string enum | day of week Values: `DAY_OF_WEEK_UNSPECIFIED`, `MONDAY`, `TUESDAY`, `WEDNESDAY`, `THURSDAY`, `FRIDAY`, `SATURDAY`, `SUNDAY`. |
| `floatValue` | number (double) | float |
| `integerValue` | string (int64) | integer |
| `stringValue` | string | string |
| `timeValue` | GoogleTypeTimeOfDay | time of day |
| `timestampValue` | string (google-datetime) | timestamp |

### `GooglePrivacyDlpV2ValueFrequency` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | How many times the value is contained in the field. |
| `value` | GooglePrivacyDlpV2Value | A value contained in the field in question. |

### `GooglePrivacyDlpV2VersionDescription` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of the version. |
| `version` | string | Name of the version |

### `GooglePrivacyDlpV2VertexDatasetCollection` fields

| Field | Type | Description |
|---|---|---|
| `vertexDatasetRegexes` | GooglePrivacyDlpV2VertexDatasetRegexes | The regex used to filter dataset resources. |

### `GooglePrivacyDlpV2VertexDatasetDiscoveryTarget` fields

| Field | Type | Description |
|---|---|---|
| `conditions` | GooglePrivacyDlpV2DiscoveryVertexDatasetConditions | In addition to matching the filter, these conditions must be true before a profile is generated. |
| `disabled` | GooglePrivacyDlpV2Disabled | Disable profiling for datasets that match this filter. |
| `filter` | GooglePrivacyDlpV2DiscoveryVertexDatasetFilter | Required. The datasets the discovery cadence applies to. The first target with a matching filter will be the one to apply to a dataset. |
| `generationCadence` | GooglePrivacyDlpV2DiscoveryVertexDatasetGenerationCadence | How often and when to update profiles. New datasets that match both the filter and conditions are scanned as quickly as possible depending on system capacity. |

### `GooglePrivacyDlpV2VertexDatasetRegex` fields

| Field | Type | Description |
|---|---|---|
| `projectIdRegex` | string | For organizations, if unset, will match all projects. Has no effect for configurations created within a project. |

### `GooglePrivacyDlpV2VertexDatasetRegexes` fields

| Field | Type | Description |
|---|---|---|
| `patterns` | `array<GooglePrivacyDlpV2VertexDatasetRegex>` | Required. The group of regular expression patterns to match against one or more datasets. Maximum of 100 entries. The sum of the lengths of all regular expressions can't exceed 10 KiB. |

### `GooglePrivacyDlpV2VertexDatasetResourceReference` fields

| Field | Type | Description |
|---|---|---|
| `datasetResourceName` | string | Required. The name of the Vertex AI resource. If set within a project-level configuration, the specified resource must be within the project. Examples: \* `projects/{project}/locations/{location}/datasets/{dataset}` |

### `GooglePrivacyDlpV2WordList` fields

| Field | Type | Description |
|---|---|---|
| `words` | `array<string>` | Words or phrases defining the dictionary. The dictionary must contain at least one phrase and every phrase must contain at least 2 characters that are letters or digits. \[required\] |

### `GoogleRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `GoogleTypeDate` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `month` | integer (int32) | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `year` | integer (int32) | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |

### `GoogleTypeTimeOfDay` fields

| Field | Type | Description |
|---|---|---|
| `hours` | integer (int32) | Hours of a day in 24 hour format. Must be greater than or equal to 0 and typically must be less than or equal to 23. An API may choose to allow the value "24:00:00" for scenarios like business closing time. |
| `minutes` | integer (int32) | Minutes of an hour. Must be greater than or equal to 0 and less than or equal to 59. |
| `nanos` | integer (int32) | Fractions of seconds, in nanoseconds. Must be greater than or equal to 0 and less than or equal to 999,999,999. |
| `seconds` | integer (int32) | Seconds of a minute. Must be greater than or equal to 0 and typically must be less than or equal to 59. An API may allow the value 60 if it allows leap-seconds. |

### `UtilStatusProto` fields

| Field | Type | Description |
|---|---|---|
| `canonicalCode` | integer (int32) | copybara:strip_begin((internal link)) copybara:strip_end_and_replace optional int32 canonical_code = 6; |
| `code` | integer (int32) | Numeric code drawn from the space specified below. Often, this is the canonical error space, and code is drawn from (internal link) copybara:strip_begin((internal link)) copybara:strip_end_and_replace optional int32 code = 1; |
| `message` | string | Detail message copybara:strip_begin((internal link)) copybara:strip_end_and_replace optional string message = 3; |
| `messageSet` | Proto2BridgeMessageSet | message_set associates an arbitrary proto message with the status. copybara:strip_begin((internal link)) copybara:strip_end_and_replace optional proto2.bridge.MessageSet message_set = 5; |
| `space` | string | copybara:strip_begin((internal link)) Space to which this status belongs copybara:strip_end_and_replace optional string space = 2; // Space to which this status belongs |

## Notes

- Generated from the Discovery document(s) v2 of `dlp` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/dlp.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261031) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dlp.v2.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `Proto2BridgeMessageSet` (the schema; its Discovery description). Replacement or status stated in the description: "DEPRECATED: DO NOT USE FOR NEW FIELDS." "If you are using editions or proto2, please make your own extendable messages for your use case." "If you are using proto3, please use `Any` instead."
- Source: https://dlp.googleapis.com/$discovery/rest?version=v2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

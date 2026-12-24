---
source: https://observability.googleapis.com/$discovery/rest?version=v1
---

# Observability API message schemas (observability)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/observability/`.

### `Bucket`

- Bucket configuration for storing observability data.
- Version: v1

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CmekSettings`

- Settings for configuring CMEK for a bucket.
- Version: v1

### `Dataset`

- A dataset is a collection of data that has a specific configuration. A dataset can be backed by multiple tables. One bucket can have multiple datasets.
- Version: v1

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Link`

- A link lets a dataset be accessible to BigQuery via usage of linked datasets.
- Version: v1

### `ListBucketsResponse`

- Response for listing buckets.
- Version: v1

### `ListDatasetsResponse`

- Response for listing datasets.
- Version: v1

### `ListLinksResponse`

- Response for listing links.
- Version: v1

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1

### `ListReportsResponse`

- Response for listing Reports.
- Version: v1

### `ListTraceScopesResponse`

- Response for listing TraceScopes.
- Version: v1

### `ListViewsResponse`

- Response for listing views.
- Version: v1

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1

### `OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1

### `RenderingOptions`

- Rendering options for the report.
- Version: v1

### `Report`

- A Cloud Observability report configuration.
- Version: v1

### `ReprovisionBucketRequest`

- Request for reprovisioning a bucket, replaces configuration with that of the configured Observability settings.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Scope`

- Message describing Scope object
- Version: v1

### `SendReportRequest`

- Request for sending a Report via email.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Settings`

- Describes the settings associated with a project, organization, or folder.
- Version: v1

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### `TraceScope`

- A trace scope is a collection of resources whose traces are queried together.
- Version: v1

### `View`

- A view corresponds to a read-only representation of a subset of the data in a dataset.
- Version: v1

### Shape of `Bucket`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "cmekSettings": "CmekSettings",
  "createTime": "string (google-datetime)",
  "deleteTime": "string (google-datetime)",
  "description": "string",
  "displayName": "string",
  "name": "string",
  "purgeTime": "string (google-datetime)",
  "updateTime": "string (google-datetime)"
}
```

### Example `Bucket` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "cmekSettings": {},
  "createTime": "2026-01-01T00:00:00Z",
  "deleteTime": "2026-01-01T00:00:00Z",
  "description": "",
  "displayName": "",
  "name": "",
  "purgeTime": "2026-01-01T00:00:00Z",
  "updateTime": "2026-01-01T00:00:00Z"
}
```

## Options / Props

### `Bucket` fields

| Field | Type | Description |
|---|---|---|
| `cmekSettings` | CmekSettings | Optional. Settings for configuring CMEK on a bucket. |
| `createTime` | string (google-datetime) | Output only. Create timestamp. |
| `deleteTime` | string (google-datetime) | Output only. Delete timestamp. |
| `description` | string | Optional. Description of the bucket. |
| `displayName` | string | Optional. User friendly display name. |
| `name` | string | Identifier. Name of the bucket. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\] |
| `purgeTime` | string (google-datetime) | Output only. Timestamp when the bucket in soft-deleted state is purged. |
| `updateTime` | string (google-datetime) | Output only. Update timestamp. |

### `CmekSettings` fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | Optional. The resource name for the configured Cloud KMS key. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/keyRings/\[KEYRING\]/cryptoKeys/\[KEY\] For example: projects/my-project/locations/us-central1/keyRings/my-ring/cryptoKeys/my-key |
| `kmsKeyVersion` | string | Output only. The CryptoKeyVersion resource name for the configured Cloud KMS key. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/keyRings/\[KEYRING\]/cryptoKeys/\[KEY\]/cryptoKeyVersions/\[VERSION\] For example: projects/my-project/locations/us-central1/keyRings/my-ring/cryptoKeys/my-key/cryptoKeyVersions/1 This read-only field is used to convey the specific configured CryptoKeyVersion of the `kms_key` that has been configured. It is populated when the CMEK settings are bound to a single key version. |
| `serviceAccountId` | string | Output only. The service account used to access the key. |

### `Dataset` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create timestamp. |
| `deleteTime` | string (google-datetime) | Output only. Delete timestamp. |
| `description` | string | Optional. Description of the dataset. |
| `displayName` | string | Optional. User friendly display name. |
| `name` | string | Identifier. Name of the dataset. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\]/datasets/\[DATASET_ID\] |
| `purgeTime` | string (google-datetime) | Output only. Timestamp when the dataset in soft-deleted state is purged. |

### `Link` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create timestamp. |
| `description` | string | Optional. Description of the link. |
| `displayName` | string | Optional. A user friendly display name. |
| `name` | string | Identifier. Name of the link. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\]/datasets/\[DATASET_ID\]/links/\[LINK_ID\] |

### `ListBucketsResponse` fields

| Field | Type | Description |
|---|---|---|
| `buckets` | `array<Bucket>` | Optional. The list of buckets. |
| `nextPageToken` | string | Optional. A token that can be sent as `page_token` to retrieve the next page. When this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListDatasetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `datasets` | `array<Dataset>` | The list of datasets. |
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. When this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListLinksResponse` fields

| Field | Type | Description |
|---|---|---|
| `links` | `array<Link>` | The list of links. |
| `nextPageToken` | string | Optional. A token that can be sent as `page_token` to retrieve the next page. When this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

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

### `ListReportsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `reports` | `array<Report>` | The list of reports. |

### `ListTraceScopesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Optional. If there might be more results than appear in this response, then `next_page_token` is included. To get the next set of results, call the same method again using the value of `next_page_token` as `page_token`. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `traceScopes` | `array<TraceScope>` | Optional. A list of trace scopes. |

### `ListViewsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Optional. A token that can be sent as `page_token` to retrieve the next page. When this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `views` | `array<View>` | The list of views. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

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
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have been cancelled successfully have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `RenderingOptions` fields

| Field | Type | Description |
|---|---|---|
| `collapsibleGroupsExpanded` | boolean | Optional. Whether widgets within a collapsible group are expanded by default. |
| `legendsIncluded` | boolean | Optional. Whether legends are included on widgets. |

### `Report` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. When the report was created. |
| `creatorUsername` | string | Output only. The username of the user who created the report. This may be an email or a formatted subject and identity pool identifier. The following are examples: alice.smith@example.com alice.smith@example.com (global/workforcePools/example-com-us-employees) my-workload (projects/1234/locations/global/workloadIdentityPools/example-workload-pool) This value may be empty if the creating user was deleted, or if the username is otherwise unavailable. |
| `dashboard` | string | Required. The dashboard to render in the report. Note that dashboards are snapshotted on report creation, so changes to the dashboard after report creation will not be reflected in the report. For example: //monitoring.googleapis.com/projects/my-project/dashboards/my-dashboard |
| `description` | string | Optional. A description of the report. Useful for documenting how the report is intended to be used. |
| `displayName` | string | Optional. The human readable name of the report. The maximum length is 63 characters. |
| `etag` | string | Optional. This checksum is computed by the server based on the value of other fields, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `latestRunTime` | string (google-datetime) | Output only. When the report was last successfully run. |
| `name` | string | Identifier. The resource name of the report. Format: projects/{project}/locations/{location}/reports/{report} |
| `recipientEmails` | `array<string>` | Optional. The list of email addresses to receive the report. |
| `renderingOptions` | RenderingOptions | Optional. Rendering options for the report. |
| `reportType` | string enum | Optional. The type of the report. Values: `REPORT_TYPE_UNSPECIFIED`, `PNG`, `PDF`, `HTML`. |
| `schedulingJob` | string | Optional. The associated cloud scheduling job, if this is a scheduled report. For example: cloudscheduler.googleapis.com/projects/my-project/locations/global/jobs/my-job |
| `timeWindow` | string (google-duration) | Optional. The time window of the report data, ending at the time the report is generated. If not specified, defaults to the last 7 days. |
| `updateTime` | string (google-datetime) | Output only. When the report was last updated. |
| `updaterUsername` | string | Output only. The username of the user who updated the report. This may be an email or a formatted subject and identity pool identifier. The following are examples: alice.smith@example.com alice.smith@example.com (global/workforcePools/example-com-us-employees) my-workload (projects/1234/locations/global/workloadIdentityPools/example-workload-pool) This value may be empty if the updating user was deleted, or if the username is otherwise unavailable. |

### `Scope` fields

| Field | Type | Description |
|---|---|---|
| `logScope` | string | Required. The full resource name of the `logging.googleapis.com/LogScope`. For example: //logging.googleapis.com/projects/myproject/locations/global/logScopes/my-log-scope |
| `name` | string | Identifier. Name of the resource. The format is: projects/{project}/locations/{location}/scopes/{scope} The `{location}` field must be set to `global`. The `{scope}` field must be set to `_Default`. |
| `traceScope` | string | Required. The unqualified resource name of the `cloudtrace.googleapis.com/TraceScope`. For example: projects/myproject/locations/global/traceScopes/my-trace-scope |
| `updateTime` | string (google-datetime) | Output only. Update timestamp. Note: The Update timestamp for the default scope is initially unset. |

### `Settings` fields

| Field | Type | Description |
|---|---|---|
| `defaultStorageLocation` | string | Optional. The location which should be used when any regional resources are provisioned by Google Cloud. |
| `kmsKeyName` | string | Optional. The resource name for the configured Cloud KMS key. KMS key name format: "projects/\[PROJECT_ID\]/locations/\[LOCATION\]/keyRings/\[KEYRING\]/cryptoKeys/\[KEY\]" For example: `"projects/my-project/locations/us-central1/keyRings/my-ring/cryptoKeys/my-key"` |
| `name` | string | Identifier. The resource name of the settings. |
| `serviceAccountId` | string | Output only. The service account for the given resource container, such as project or folder. This will be used by Cloud Observability to perform actions in the container's project like access KMS keys or create Links. Always the same service account per resource container regardless of region. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `TraceScope` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The creation timestamp of the trace scope. |
| `description` | string | Optional. Describes this trace scope. The maximum length of the description is 8000 characters. |
| `name` | string | Identifier. The resource name of the trace scope. For example: projects/my-project/locations/global/traceScopes/my-trace-scope |
| `resourceNames` | `array<string>` | Required. Names of the projects that are included in this trace scope. \* `projects/[PROJECT_ID]` A trace scope can include a maximum of 20 projects. |
| `updateTime` | string (google-datetime) | Output only. The last update timestamp of the trace scope. |

### `View` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create timestamp. |
| `description` | string | Optional. Description of the view. |
| `displayName` | string | Optional. User friendly display name. |
| `name` | string | Identifier. Name of the view. The format is: projects/\[PROJECT_ID\]/locations/\[LOCATION\]/buckets/\[BUCKET_ID\]/datasets/\[DATASET_ID\]/views/\[VIEW_ID\] |
| `updateTime` | string (google-datetime) | Output only. Update timestamp. |

## Notes

- Generated from the Discovery document(s) v1 of `observability` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/observability.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261112) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/observability.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of `ListBucketsResponse`, `ListDatasetsResponse`, `ListLinksResponse`, `ListReportsResponse`, `ListTraceScopesResponse` and `ListViewsResponse` end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Source: https://observability.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

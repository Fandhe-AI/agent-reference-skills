---
source: https://apihub.googleapis.com/$discovery/rest?version=v1
---

# API hub API message schemas (apihub) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/apihub/`.

### `GoogleCloudApihubV1ToolAnnotations`

- Annotations for a Tool.
- Version: v1

### `GoogleCloudApihubV1UserPasswordConfig`

- Parameters to support Username and Password Authentication.
- Version: v1

### `GoogleCloudApihubV1Version`

- Represents a version of the API resource in API hub. This is also referred to as the API version.
- Version: v1

### `GoogleCloudApihubV1VersionMetadata`

- The metadata associated with a version of the API resource.
- Version: v1

### `GoogleCloudCommonOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1

### `GoogleCloudLocationListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1

### `GoogleCloudLocationLocation`

- A resource that represents a Google Cloud location.
- Version: v1

### `GoogleLongrunningCancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleLongrunningListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1

### `GoogleLongrunningOperation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### `GoogleTypeInterval`

- Represents a time interval, encoded as a Timestamp start (inclusive) and a Timestamp end (exclusive). The start must be less than or equal to the end. When the start equals the end, the interval is empty (matches no time). When both start and end are unspecified, the interval matches any time.
- Version: v1

### Shape of `GoogleCloudApihubV1ToolAnnotations`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "additionalHints": "map<string, string>",
  "destructiveHint": "boolean",
  "idempotentHint": "boolean",
  "openWorldHint": "boolean",
  "readOnlyHint": "boolean",
  "title": "string"
}
```

### Example `GoogleCloudApihubV1ToolAnnotations` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "additionalHints": {},
  "destructiveHint": false,
  "idempotentHint": false,
  "openWorldHint": false,
  "readOnlyHint": false,
  "title": ""
}
```

## Options / Props

### `GoogleCloudApihubV1ToolAnnotations` fields

| Field | Type | Description |
|---|---|---|
| `additionalHints` | `map<string, string>` | Optional. Additional hints which may help tools and not covered in defaults. |
| `destructiveHint` | boolean | Optional. Hint indicating if the tool may have destructive side effects. |
| `idempotentHint` | boolean | Optional. Hint indicating if the tool is idempotent. |
| `openWorldHint` | boolean | Optional. Hint indicating if the tool interacts with the open world (e.g., internet). |
| `readOnlyHint` | boolean | Optional. Hint indicating if the tool is read-only. |
| `title` | string | Optional. A human-readable title for the tool (if different from Tool.title). |

### `GoogleCloudApihubV1UserPasswordConfig` fields

| Field | Type | Description |
|---|---|---|
| `password` | GoogleCloudApihubV1Secret | Required. Secret version reference containing the password. The `secretmanager.versions.access` permission should be granted to the service account accessing the secret. |
| `username` | string | Required. Username. |

### `GoogleCloudApihubV1Version` fields

| Field | Type | Description |
|---|---|---|
| `accreditation` | GoogleCloudApihubV1AttributeValues | Optional. The accreditations associated with the API version. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-accreditation` attribute. The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. All values should be from the list of allowed values defined for the attribute. |
| `apiOperations` | `array<string>` | Output only. The operations contained in the API version. These operations will be added to the version when a new spec is added or when an existing spec is updated. Format is `projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}` |
| `attributes` | `map<string, GoogleCloudApihubV1AttributeValues>` | Optional. The list of user defined attributes associated with the Version resource. The key is the attribute name. It will be of the format: `projects/{project}/locations/{location}/attributes/{attribute}`. The value is the attribute values associated with the resource. |
| `compliance` | GoogleCloudApihubV1AttributeValues | Optional. The compliance associated with the API version. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-compliance` attribute. The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. All values should be from the list of allowed values defined for the attribute. |
| `createTime` | string (google-datetime) | Output only. The time at which the version was created. |
| `definitions` | `array<string>` | Output only. The definitions contained in the API version. These definitions will be added to the version when a new spec is added or when an existing spec is updated. Format is `projects/{project}/locations/{location}/apis/{api}/versions/{version}/definitions/{definition}` |
| `deployments` | `array<string>` | Optional. The deployments linked directly to this API version. Only directly-linked deployments are returned; deployments linked to this version's specs or operations are not included. Note: A particular API version could be deployed to multiple deployments (for dev deployment, UAT deployment, etc) Format is `projects/{project}/locations/{location}/deployments/{deployment}` |
| `description` | string | Optional. The description of the version. |
| `displayName` | string | Required. The display name of the version. |
| `documentation` | GoogleCloudApihubV1Documentation | Optional. The documentation of the version. |
| `lifecycle` | GoogleCloudApihubV1AttributeValues | Optional. The lifecycle of the API version. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-lifecycle` attribute. The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. All values should be from the list of allowed values defined for the attribute. |
| `name` | string | Identifier. The name of the version. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}` |
| `selectedDeployment` | string | Optional. The selected deployment for a Version resource. This can be used when special handling is needed on client side for a particular deployment linked to the version. Format is `projects/{project}/locations/{location}/deployments/{deployment}` |
| `sourceMetadata` | `array<GoogleCloudApihubV1SourceMetadata>` | Output only. The list of sources and metadata from the sources of the version. |
| `specs` | `array<string>` | Output only. The specs associated with this version. Note that an API version can be associated with multiple specs. Format is `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}` |
| `updateTime` | string (google-datetime) | Output only. The time at which the version was last updated. |

### `GoogleCloudApihubV1VersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `deployments` | `array<GoogleCloudApihubV1DeploymentMetadata>` | Optional. The deployments linked to this API version. Note: A particular API version could be deployed to multiple deployments (for dev deployment, UAT deployment, etc.) |
| `originalCreateTime` | string (google-datetime) | Optional. Timestamp indicating when the version was created at the source. |
| `originalId` | string | Optional. The unique identifier of the version in the system where it was originally created. |
| `originalUpdateTime` | string (google-datetime) | Required. Timestamp indicating when the version was last updated at the source. |
| `specs` | `array<GoogleCloudApihubV1SpecMetadata>` | Optional. The specs associated with this version. Note that an API version can be associated with multiple specs. |
| `version` | GoogleCloudApihubV1Version | Required. Represents a version of the API resource in API hub. The ID of the version will be generated by Hub. |

### `GoogleCloudCommonOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `cancelRequested` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have been cancelled successfully have google.longrunning.Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `statusDetail` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudLocationListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<GoogleCloudLocationLocation>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `GoogleCloudLocationLocation` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `GoogleLongrunningListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<GoogleLongrunningOperation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `GoogleLongrunningOperation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | GoogleRpcStatus | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `GoogleTypeInterval` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `startTime` | string (google-datetime) | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |

## Notes

- Generated from the Discovery document(s) v1 of `apihub` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/apihub.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/apihub.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Source: https://apihub.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

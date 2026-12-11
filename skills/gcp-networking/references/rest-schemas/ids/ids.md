---
source: https://ids.googleapis.com/$discovery/rest?version=v1
---

# Cloud IDS API message schemas (ids)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/ids/`.

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Endpoint`

- Endpoint describes a single IDS endpoint. It defines a forwarding rule to which packets can be sent for IDS inspection.
- Version: v1

### `ListEndpointsResponse`

- Version: v1

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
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

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### Shape of `Endpoint`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "createTime": "string (google-datetime)",
  "description": "string",
  "endpointForwardingRule": "string",
  "endpointIp": "string",
  "labels": "map<string, string>",
  "name": "string",
  "network": "string",
  "satisfiesPzi": "boolean",
  "satisfiesPzs": "boolean",
  "severity": "string enum",
  "state": "string enum",
  "threatExceptions": "array<string>",
  "trafficLogs": "boolean",
  "updateTime": "string (google-datetime)"
}
```

### Example `Endpoint` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `NETWORK`; replace it with your value.

```json
{
  "createTime": "",
  "description": "",
  "endpointForwardingRule": "",
  "endpointIp": "",
  "labels": {},
  "name": "",
  "network": "NETWORK",
  "satisfiesPzi": false,
  "satisfiesPzs": false,
  "severity": "SEVERITY_UNSPECIFIED",
  "state": "STATE_UNSPECIFIED",
  "threatExceptions": [],
  "trafficLogs": false,
  "updateTime": ""
}
```

## Options / Props

### `Endpoint` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The create time timestamp. |
| `description` | string | User-provided description of the endpoint |
| `endpointForwardingRule` | string | Output only. The fully qualified URL of the endpoint's ILB Forwarding Rule. |
| `endpointIp` | string | Output only. The IP address of the IDS Endpoint's ILB. |
| `labels` | `map<string, string>` | The labels of the endpoint. |
| `name` | string | Output only. The name of the endpoint. |
| `network` | string | Required. The fully qualified URL of the network to which the IDS Endpoint is attached. |
| `satisfiesPzi` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `severity` | string enum | Required. Lowest threat severity that this endpoint will alert on. Values: `SEVERITY_UNSPECIFIED`, `INFORMATIONAL`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`. |
| `state` | string enum | Output only. Current state of the endpoint. Values: `STATE_UNSPECIFIED`, `CREATING`, `READY`, `DELETING`, `UPDATING`. |
| `threatExceptions` | `array<string>` | List of threat IDs to be excepted from generating alerts. |
| `trafficLogs` | boolean | Whether the endpoint should report traffic logs in addition to threat logs. |
| `updateTime` | string (google-datetime) | Output only. The update time timestamp. |

### `ListEndpointsResponse` fields

| Field | Type | Description |
|---|---|---|
| `endpoints` | `array<Endpoint>` | The list of endpoints response. |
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
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have google.longrunning.Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

## Notes

- Generated from the Discovery document(s) v1 of `ids` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/ids.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260427) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/ids.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Added to the Discovery description: the `ListEndpointsResponse.nextPageToken` row ends with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery description stops after "If this field is omitted, there are no subsequent pages." and uses the proto name `page_token`.
- Source: https://ids.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

---
source:
  - https://beyondcorp.googleapis.com/$discovery/rest?version=v1
  - https://beyondcorp.googleapis.com/$discovery/rest?version=v1alpha
---

# BeyondCorp API message schemas (beyondcorp) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/beyondcorp/`.

### `GoogleLongrunningListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1alpha)

### `GoogleLongrunningOperation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1alpha)

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1alpha)

### `GoogleTypeExpr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1 (same fields in v1alpha)

### `ImageConfig`

- ImageConfig defines the control plane images to run.
- Version: v1alpha

### `ListAppGatewaysResponse`

- Response message for BeyondCorp.ListAppGateways.
- Version: v1 (same fields in v1alpha)

### `ListConnectionsResponse`

- Response message for BeyondCorp.ListConnections.
- Version: v1alpha

### `ListConnectorsResponse`

- Response message for BeyondCorp.ListConnectors.
- Version: v1alpha

### `NotificationConfig`

- NotificationConfig defines the mechanisms to notify instance agent.
- Version: v1alpha

### `PrincipalInfo`

- PrincipalInfo represents an Identity oneof.
- Version: v1alpha

### `RemoteAgentDetails`

- RemoteAgentDetails reflects the details of a remote agent.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ResolveConnectionsResponse`

- Response message for BeyondCorp.ResolveConnections.
- Version: v1alpha

### `ResolveInstanceConfigResponse`

- Response message for BeyondCorp.ResolveInstanceConfig.
- Version: v1alpha

### `ResourceInfo`

- ResourceInfo represents the information/status of the associated resource.
- Version: v1alpha

### `ServiceAccount`

- ServiceAccount represents a GCP service account.
- Version: v1alpha

### `Tunnelv1ProtoTunnelerError`

- TunnelerError is an error proto for errors returned by the connection manager.
- Version: v1 (same fields in v1alpha)

### `Tunnelv1ProtoTunnelerInfo`

- TunnelerInfo contains metadata about tunneler launched by connection manager.
- Version: v1 (same fields in v1alpha)

### Shape of `GoogleLongrunningListOperationsResponse`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "nextPageToken": "string",
  "operations": "array<GoogleLongrunningOperation>",
  "unreachable": "array<string>"
}
```

### Example `GoogleLongrunningListOperationsResponse` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "nextPageToken": "",
  "operations": [],
  "unreachable": []
}
```

## Options / Props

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

### `GoogleTypeExpr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `ImageConfig` fields

| Field | Type | Description |
|---|---|---|
| `stableImage` | string | The stable image that the remote agent will fallback to if the target image fails. |
| `targetImage` | string | The initial image the remote agent will attempt to run for the control plane. |

### `ListAppGatewaysResponse` fields

| Field | Type | Description |
|---|---|---|
| `appGateways` | `array<AppGateway>` | A list of BeyondCorp AppGateways in the project. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `ListConnectionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `connections` | `array<Connection>` | A list of BeyondCorp Connections in the project. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `ListConnectorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `connectors` | `array<Connector>` | A list of BeyondCorp Connectors in the project. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `NotificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `pubsubNotification` | CloudPubSubNotificationConfig | Pub/Sub topic for Connector to subscribe and receive notifications from `projects/{project}/topics/{pubsub_topic}` |

### `PrincipalInfo` fields

| Field | Type | Description |
|---|---|---|
| `serviceAccount` | ServiceAccount | A GCP service account. |

### `ResolveConnectionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `connectionDetails` | `array<ConnectionDetails>` | A list of BeyondCorp Connections with details in the project. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `ResolveInstanceConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `instanceConfig` | ConnectorInstanceConfig | ConnectorInstanceConfig. |

### `ResourceInfo` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Required. Unique Id for the resource. |
| `resource` | `map<string, any>` | Specific details for the resource. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `status` | string enum | Overall health status. Overall status is derived based on the status of each sub level resources. Values: `HEALTH_STATUS_UNSPECIFIED`, `HEALTHY`, `UNHEALTHY`, `UNRESPONSIVE`, `DEGRADED`. |
| `sub` | `array<ResourceInfo>` | List of Info for the sub level resources. |
| `time` | string (google-datetime) | The timestamp to collect the info. It is suggested to be set by the topmost level resource only. |

### `ServiceAccount` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Email address of the service account. |

### `Tunnelv1ProtoTunnelerError` fields

| Field | Type | Description |
|---|---|---|
| `err` | string | Original raw error |
| `retryable` | boolean | retryable isn't used for now, but we may want to reuse it in the future. |

### `Tunnelv1ProtoTunnelerInfo` fields

| Field | Type | Description |
|---|---|---|
| `backoffRetryCount` | integer (uint32) | backoff_retry_count stores the number of times the tunneler has been retried by tunManager for current backoff sequence. Gets reset to 0 if time difference between 2 consecutive retries exceeds backoffRetryResetTime. |
| `id` | string | id is the unique id of a tunneler. |
| `latestErr` | Tunnelv1ProtoTunnelerError | latest_err stores the Error for the latest tunneler failure. Gets reset everytime the tunneler is retried by tunManager. |
| `latestRetryTime` | string (google-datetime) | latest_retry_time stores the time when the tunneler was last restarted. |
| `totalRetryCount` | integer (uint32) | total_retry_count stores the total number of times the tunneler has been retried by tunManager. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha of `beyondcorp` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/beyondcorp.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261014) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/beyondcorp.v1.json, v1alpha (revision 20261014) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/beyondcorp.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Source: https://beyondcorp.googleapis.com/$discovery/rest?version=v1, https://beyondcorp.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

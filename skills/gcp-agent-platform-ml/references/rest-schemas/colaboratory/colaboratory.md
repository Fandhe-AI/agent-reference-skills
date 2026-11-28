---
source:
  - https://colaboratory.googleapis.com/$discovery/rest?version=v1
  - https://colaboratory.googleapis.com/$discovery/rest?version=v1beta
---

# Colab API message schemas (colaboratory)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/colaboratory/`.

### `ConnectionInfo`

- Connection info used to authenticate to the runtime.
- Version: v1beta

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ErrorInfo`

- Describes the cause of the error with structured details. Example of an error when contacting the "pubsub.googleapis.com" API when it is not enabled: { "reason": "API_DISABLED" "domain": "googleapis.com" "metadata": { "resource": "projects/123", "service": "pubsub.googleapis.com" } } This response indicates that the pubsub.googleapis.com API is not enabled. Example of an error that is returned when attempting to create a Spanner instance in a region that is out of stock: { "reason": "STOCKOUT" "domain": "spanner.googleapis.com", "metadata": { "availableRegions": "us-central1,us-east2" } }
- Version: v1 (same fields in v1beta)

### `Key`

- Key fields that uniquely identify a runtime spec.
- Version: v1beta

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1

### `ListRuntimeSpecsResponse`

- Response message for `ListRuntimeSpecs`.
- Version: v1beta

### `ListRuntimesResponse`

- Response message for `ListRuntimes`.
- Version: v1beta

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1beta)

### `Runtime`

- A Colab managed runtime. This is essentially a Jupyter server that runs on Google infrastructure. Clients should use the connection_info provided to connect to the runtime, and leverage the standard Jupyter REST API (https://jupyter-server.readthedocs.io/en/stable/developers/rest-api.html) and/or client library (https://jupyter-client.readthedocs.io/en/stable/api/jupyter_client.html) to interact with the runtime.
- Version: v1beta

### `RuntimeSpec`

- A specification of a runtime.
- Version: v1beta

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta)

### `Subscription`

- Colab user subscription information.
- Version: v1beta

### Shape of `ConnectionInfo`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "expireTime": "string (google-datetime)",
  "token": "string",
  "url": "string"
}
```

### Example `ConnectionInfo` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `TOKEN`; replace it with your value.

```json
{
  "expireTime": "2026-01-01T00:00:00Z",
  "token": "TOKEN",
  "url": "URL"
}
```

## Options / Props

### `ConnectionInfo` fields

| Field | Type | Description |
|---|---|---|
| `expireTime` | string (google-datetime) | Required. Output only. The expiration time of the runtime proxy token. |
| `token` | string | Required. Output only. The runtime proxy token. This is a short-lived credential used to authenticate to the runtime. Clients should set this token as the value of the `X-Colab-Runtime-Proxy-Token` HTTP header when connecting to the runtime, and call the GetRuntime API to refresh this token when approaching `expire_time`. |
| `url` | string | Required. Output only. The authenticated URL that can be used to connect to the runtime. |

### `ErrorInfo` fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | The logical grouping to which the "reason" belongs. The error domain is typically the registered service name of the tool or product that generates the error. Example: "pubsub.googleapis.com". If the error is generated by some common infrastructure, the error domain must be a globally unique value that identifies the infrastructure. For Google API infrastructure, the error domain is "googleapis.com". |
| `metadata` | `map<string, string>` | Additional structured details about this error. Keys must match a regular expression of `a-z+` but should ideally be lowerCamelCase. Also, they must be limited to 64 characters in length. When identifying the current value of an exceeded limit, the units should be contained in the key, not the value. For example, rather than `{"instanceLimit": "100/request"}`, should be returned as, `{"instanceLimitPerRequest": "100"}`, if the client exceeds the number of instances that can be created in a single (batch) request. |
| `reason` | string | The reason for the error. This is a constant value that identifies the proximate cause of the error. Error reasons are unique within a particular domain of errors. This should be at most 63 characters and match a regular expression of `A-Z+[A-Z0-9]`, which represents UPPER_SNAKE_CASE. |

### `Key` fields

| Field | Type | Description |
|---|---|---|
| `accelerator` | string | Required. Runtime accelerator model name (e.g., "T4", "L4", "A100"). For CPU runtime specs, this field will be "NONE". |
| `shape` | string enum | Required. Runtime shape. Values: `SHAPE_UNSPECIFIED`, `SHAPE_STANDARD`, `SHAPE_HIGHMEM`. |
| `variant` | string enum | Required. Runtime variant. Values: `VARIANT_UNSPECIFIED`, `VARIANT_CPU`, `VARIANT_GPU`, `VARIANT_TPU`. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |

### `ListRuntimeSpecsResponse` fields

| Field | Type | Description |
|---|---|---|
| `runtimeSpecs` | `array<RuntimeSpec>` | The list of runtime specs available to the requesting user. |

### `ListRuntimesResponse` fields

| Field | Type | Description |
|---|---|---|
| `runtimes` | `array<Runtime>` | The list of runtimes assigned to the requesting user. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `Runtime` fields

| Field | Type | Description |
|---|---|---|
| `connectionInfo` | ConnectionInfo | Output only. The connection info used to authenticate to the runtime. |
| `name` | string | Identifier. The name of the runtime in the format `runtimes/{runtime_id}`, where `runtime_id` is either the value supplied via CreateRuntimeRequest.runtime_id or, if none was supplied, a random ID generated by the backend. |
| `runtimeSpec` | Key | Required. The specification of the runtime. When calling `CreateRuntime`, this field should be set to an eligible runtime spec obtained from the ListRuntimeSpecsResponse. |
| `version` | string | Optional. The version of the runtime image. See Colab Runtime Version FAQ (https://research.google.com/colaboratory/runtime-version-faq.html) for supported runtime versions. If omitted (empty), the latest runtime image is used. |

### `RuntimeSpec` fields

| Field | Type | Description |
|---|---|---|
| `eligible` | boolean | Output only. Whether the requesting user is eligible for the runtime spec. |
| `key` | Key | Required. The key of the runtime spec. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `Subscription` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Identifier. Name of the subscription. This will always be "subscription". |
| `tier` | string enum | Required. User's Colab subscription tier. Values: `SUBSCRIPTION_TIER_UNSPECIFIED`, `SUBSCRIPTION_TIER_FREE`, `SUBSCRIPTION_TIER_PRO`, `SUBSCRIPTION_TIER_PRO_PLUS`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta of `colaboratory` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/colaboratory.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261102) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/colaboratory.v1.json, v1beta (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/colaboratory.v1beta.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the official docs (the Discovery text above is verbatim): Discovery dropped the bracket expressions from the `ErrorInfo` `metadata` key regular expression; in google/rpc/error_details.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/rpc/error_details.proto) it is `[a-z][a-zA-Z0-9-_]+` (shown above as `a-z+`).
- Corrected from the official docs (the Discovery text above is verbatim): Discovery dropped the bracket expressions from the `ErrorInfo` / `FieldViolation` `reason` regular expression; in google/rpc/error_details.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/rpc/error_details.proto) it is `[A-Z][A-Z0-9_]+[A-Z0-9]` (UPPER_SNAKE_CASE; shown above as `A-Z+[A-Z0-9]`).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Source: https://colaboratory.googleapis.com/$discovery/rest?version=v1, https://colaboratory.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

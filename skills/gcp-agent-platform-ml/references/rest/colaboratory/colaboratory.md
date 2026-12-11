---
source:
  - https://colaboratory.googleapis.com/$discovery/rest?version=v1
  - https://colaboratory.googleapis.com/$discovery/rest?version=v1beta
---

# Colab API REST API (colaboratory)

## Signature / Usage

Base URL: `https://colaboratory.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `colaboratory.operations.get`

- Versions: v1
- `GET https://colaboratory.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/colaboratory`, `https://www.googleapis.com/auth/colaboratory.readonly`
- Request: —; Response: `Operation`

### `colaboratory.operations.list`

- Versions: v1
- `GET https://colaboratory.googleapis.com/v1/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/colaboratory`, `https://www.googleapis.com/auth/colaboratory.readonly`
- Request: —; Response: `ListOperationsResponse`

### `colaboratory.operations.wait`

- Versions: v1
- `GET https://colaboratory.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/colaboratory`, `https://www.googleapis.com/auth/colaboratory.readonly`
- Request: —; Response: `Operation`

### `colaboratory.runtimes.create`

- Versions: v1beta
- `POST https://colaboratory.googleapis.com/v1beta/runtimes`
- Creates a Colab runtime assignment. When runtime creation is refused with a `FAILED_PRECONDITION` (code: 9) (https://github.com/googleapis/googleapis/blob/437254f595a380cd9323111700ce0fcf9d6d2c21/google/rpc/code.proto#L128) error, a more specific error reason will be returned in the details of the Operation error wrapped in google.rpc.ErrorInfo. A requests-per-minute-per-project and a requests-per-minute-per-user quota are enforced on this API. To see the exact limit your project is subject to, after you enable the Colab API, view it in your project's Quotas & System Limits (https://console.cloud.google.com/apis/api/colaboratory.googleapis.com/quotas) page. Note that there is no usage reporting on the per-user limit and it is not overridable at the individual user level.
- Scopes: `https://www.googleapis.com/auth/colaboratory`
- Request: `Runtime`; Response: `Operation`

### `colaboratory.runtimes.delete`

- Versions: v1beta
- `DELETE https://colaboratory.googleapis.com/v1beta/{+name}`
- Deletes a Colab runtime assignment. \*\*Best Practices:\*\* - Avoid deleting runtimes unless necessary. Reuse runtimes for efficiency. - Open a new Jupyter session on an existing runtime for state isolation.
- Scopes: `https://www.googleapis.com/auth/colaboratory`
- Request: —; Response: `Empty`

### `colaboratory.runtimes.get`

- Versions: v1beta
- `GET https://colaboratory.googleapis.com/v1beta/{+name}`
- Gets a Colab runtime assigned to the requesting user.
- Scopes: `https://www.googleapis.com/auth/colaboratory`, `https://www.googleapis.com/auth/colaboratory.readonly`
- Request: —; Response: `Runtime`

### `colaboratory.runtimes.list`

- Versions: v1beta
- `GET https://colaboratory.googleapis.com/v1beta/runtimes`
- Lists Colab runtimes assigned to the requesting user.
- Scopes: `https://www.googleapis.com/auth/colaboratory`, `https://www.googleapis.com/auth/colaboratory.readonly`
- Request: —; Response: `ListRuntimesResponse`

### `colaboratory.runtimespecs.list`

- Versions: v1beta
- `GET https://colaboratory.googleapis.com/v1beta/runtimespecs`
- Lists available Colab runtime specs and their eligibility to the requesting user.
- Scopes: `https://www.googleapis.com/auth/colaboratory`, `https://www.googleapis.com/auth/colaboratory.readonly`
- Request: —; Response: `ListRuntimeSpecsResponse`

### `colaboratory.getSubscription`

- Versions: v1beta
- `GET https://colaboratory.googleapis.com/v1beta/{+name}`
- Gets the subscription of the requesting user.
- Scopes: `https://www.googleapis.com/auth/colaboratory`, `https://www.googleapis.com/auth/colaboratory.readonly`
- Request: —; Response: `Subscription`

### Example request

Generated from the Discovery entry of `colaboratory.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/operations/OPERATION HTTP/1.1
Host: colaboratory.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `colaboratory.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `colaboratory.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |

### `colaboratory.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `colaboratory.runtimes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `requestId` | query | string | no | Optional. A unique identifier for this request. This request is only idempotent if a `request_id` is provided. See AIP-155 (https://google.aip.dev/155) for more details. If provided, the request ID must be in UUID4 format per https://linter.aip.dev/155/request-id-format. |
| `runtimeId` | query | string | no | Optional. A unique identifier for the runtime. If not supplied, a random ID will be generated. If a runtime with the given ID owned by the requesting user already exists, a completed Operation with an `ALREADY_EXISTS` (code: 6) (https://github.com/googleapis/googleapis/blob/437254f595a380cd9323111700ce0fcf9d6d2c21/google/rpc/code.proto#L84) error will be returned. See AIP-133 (https://google.aip.dev/133#user-specified-ids) for more details. The ID must conform to RFC-1034 (https://datatracker.ietf.org/doc/html/rfc1034), specifically: - 1 to 63 characters - Lower-case letters, digits, and hyphens - Start with a letter - End with a letter or digit |

### `colaboratory.runtimes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the runtime to unassign. Format: `runtimes/{runtime_id}`. |
| `allowMissing` | query | boolean | no | Optional. If set to `true`, and the runtime is not found, the request will succeed but no action will be taken on the server. |

### `colaboratory.runtimes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the runtime to retrieve. Format: `runtimes/{runtime_id}`. Format for this method (from its `flatPath`): `runtimes/{runtimesId}`. |

### `colaboratory.getSubscription` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the subscription to retrieve. The only valid value is "subscription". |

## Notes

- Generated from the Discovery document(s) v1, v1beta of `colaboratory` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/colaboratory.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261102) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/colaboratory.v1.json, v1beta (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/colaboratory.v1beta.json). Resources on this page: operations, runtimes, runtimespecs, v1beta.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/colaboratory/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Source: https://colaboratory.googleapis.com/$discovery/rest?version=v1, https://colaboratory.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

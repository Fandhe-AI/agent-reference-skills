---
source:
  - https://videointelligence.googleapis.com/$discovery/rest?version=v1
  - https://videointelligence.googleapis.com/$discovery/rest?version=v1p3beta1
  - https://videointelligence.googleapis.com/$discovery/rest?version=v1p2beta1
  - https://videointelligence.googleapis.com/$discovery/rest?version=v1p1beta1
  - https://videointelligence.googleapis.com/$discovery/rest?version=v1beta2
---

# Cloud Video Intelligence API REST API (videointelligence)

## Signature / Usage

Base URL: `https://videointelligence.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `videointelligence.operations.projects.locations.operations.cancel`

- Versions: v1
- `POST https://videointelligence.googleapis.com/v1/operations/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobuf_Empty`

### `videointelligence.operations.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://videointelligence.googleapis.com/v1/operations/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobuf_Empty`

### `videointelligence.operations.projects.locations.operations.get`

- Versions: v1
- `GET https://videointelligence.googleapis.com/v1/operations/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunning_Operation`

### `videointelligence.projects.locations.operations.cancel`

- Versions: v1
- `POST https://videointelligence.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleLongrunning_CancelOperationRequest`; Response: `GoogleProtobuf_Empty`

### `videointelligence.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://videointelligence.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobuf_Empty`

### `videointelligence.projects.locations.operations.get`

- Versions: v1
- `GET https://videointelligence.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunning_Operation`

### `videointelligence.projects.locations.operations.list`

- Versions: v1
- `GET https://videointelligence.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunning_ListOperationsResponse`

### `videointelligence.videos.annotate`

- Versions: v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2
- `POST https://videointelligence.googleapis.com/v1/videos:annotate`
- Performs asynchronous video annotation. Progress and results can be retrieved through the `google.longrunning.Operations` interface. `Operation.metadata` contains `AnnotateVideoProgress` (progress). `Operation.response` contains `AnnotateVideoResponse` (results).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudVideointelligenceV1_AnnotateVideoRequest` (v1)](../../rest-schemas/videointelligence/videointelligence-1.md#googlecloudvideointelligencev1_annotatevideorequest), [`GoogleCloudVideointelligenceV1p3beta1_AnnotateVideoRequest` (v1p3beta1)](../../rest-schemas/videointelligence/videointelligence-2.md#googlecloudvideointelligencev1p3beta1_annotatevideorequest), [`GoogleCloudVideointelligenceV1p2beta1_AnnotateVideoRequest` (v1p2beta1)](../../rest-schemas/videointelligence/videointelligence-1.md#googlecloudvideointelligencev1p2beta1_annotatevideorequest), [`GoogleCloudVideointelligenceV1p1beta1_AnnotateVideoRequest` (v1p1beta1)](../../rest-schemas/videointelligence/videointelligence-1.md#googlecloudvideointelligencev1p1beta1_annotatevideorequest), [`GoogleCloudVideointelligenceV1beta2_AnnotateVideoRequest` (v1beta2)](../../rest-schemas/videointelligence/videointelligence-1.md#googlecloudvideointelligencev1beta2_annotatevideorequest); Response: `GoogleLongrunning_Operation`

### Example request

Generated from the Discovery entry of `videointelligence.operations.projects.locations.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/operations/projects/PROJECT/locations/LOCATION/operations/OPERATION HTTP/1.1
Host: videointelligence.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `videointelligence.operations.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `videointelligence.operations.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `videointelligence.operations.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `videointelligence.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `videointelligence.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `videointelligence.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `videointelligence.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunning_ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

## Notes

- Generated from the Discovery document(s) v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2 of `videointelligence` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/videointelligence.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260304) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/videointelligence.v1.json, v1p3beta1 (revision 20260304) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/videointelligence.v1p3beta1.json, v1p2beta1 (revision 20260304) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/videointelligence.v1p2beta1.json, v1p1beta1 (revision 20260304) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/videointelligence.v1p1beta1.json, v1beta2 (revision 20260304) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/videointelligence.v1beta2.json). Resources on this page: operations, projects, videos.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/videointelligence/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://videointelligence.googleapis.com/$discovery/rest?version=v1, https://videointelligence.googleapis.com/$discovery/rest?version=v1p3beta1, https://videointelligence.googleapis.com/$discovery/rest?version=v1p2beta1, https://videointelligence.googleapis.com/$discovery/rest?version=v1p1beta1, https://videointelligence.googleapis.com/$discovery/rest?version=v1beta2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

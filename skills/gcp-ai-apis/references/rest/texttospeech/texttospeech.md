---
source:
  - https://texttospeech.googleapis.com/$discovery/rest?version=v1
  - https://texttospeech.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Text-to-Speech API REST API (texttospeech)

## Signature / Usage

Base URL: `https://texttospeech.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `texttospeech.operations.cancel`

- Versions: v1
- `POST https://texttospeech.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `texttospeech.operations.delete`

- Versions: v1
- `DELETE https://texttospeech.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `texttospeech.projects.locations.operations.get`

- Versions: v1, v1beta1
- `GET https://texttospeech.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `texttospeech.projects.locations.operations.list`

- Versions: v1, v1beta1
- `GET https://texttospeech.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `texttospeech.projects.locations.synthesizeLongAudio`

- Versions: v1, v1beta1
- `POST https://texttospeech.googleapis.com/v1/{+parent}:synthesizeLongAudio`
- Synthesizes long form text asynchronously.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`SynthesizeLongAudioRequest`](../../rest-schemas/texttospeech/texttospeech.md#synthesizelongaudiorequest) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `texttospeech.text.synthesize`

- Versions: v1, v1beta1
- `POST https://texttospeech.googleapis.com/v1/text:synthesize`
- Synthesizes speech synchronously: receive results after all text input has been processed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`SynthesizeSpeechRequest` (v1)](../../rest-schemas/texttospeech/texttospeech.md#synthesizespeechrequest), [`SynthesizeSpeechRequest` (v1beta1)](../../rest-schemas/texttospeech/texttospeech.md#synthesizespeechrequest-v1beta1); Response: [`SynthesizeSpeechResponse` (v1)](../../rest-schemas/texttospeech/texttospeech.md#synthesizespeechresponse), [`SynthesizeSpeechResponse` (v1beta1)](../../rest-schemas/texttospeech/texttospeech.md#synthesizespeechresponse-v1beta1)
- Request body fields that not every version has (Discovery documents): `enableTimePointing` (v1beta1 only). Send only the fields of the version you call.

### `texttospeech.voices.list`

- Versions: v1, v1beta1
- `GET https://texttospeech.googleapis.com/v1/voices`
- Returns a list of Voice supported for synthesis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListVoicesResponse`

### Example request

Generated from the Discovery entry of `texttospeech.projects.locations.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/operations/OPERATION HTTP/1.1
Host: texttospeech.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `texttospeech.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `texttospeech.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `texttospeech.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `texttospeech.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `texttospeech.projects.locations.synthesizeLongAudio` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The resource states of the request in the form of `projects/*/locations/*`. |

### `texttospeech.voices.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `languageCode` | query | string | no | Optional. Recommended. BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag. If not specified, the API will return all supported voices. If specified, the ListVoices call will only return voices that can be used to synthesize this language_code. For example, if you specify `"en-NZ"`, all `"en-NZ"` voices will be returned. If you specify `"no"`, both `"no-\*"` (Norwegian) and `"nb-\*"` (Norwegian Bokmal) voices will be returned. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `texttospeech` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/texttospeech.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260320) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/texttospeech.v1.json, v1beta1 (revision 20260320) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/texttospeech.v1beta1.json). Resources on this page: operations, projects, text, voices.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/texttospeech/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://texttospeech.googleapis.com/$discovery/rest?version=v1, https://texttospeech.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

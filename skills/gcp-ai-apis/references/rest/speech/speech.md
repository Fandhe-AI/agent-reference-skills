---
source:
  - https://speech.googleapis.com/$discovery/rest?version=v1
  - https://speech.googleapis.com/$discovery/rest?version=v1p1beta1
---

# Cloud Speech-to-Text API REST API (speech)

## Signature / Usage

Base URL: `https://speech.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `speech.operations.get`

- Versions: v1, v1p1beta1
- `GET https://speech.googleapis.com/v1/operations/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `speech.operations.list`

- Versions: v1, v1p1beta1
- `GET https://speech.googleapis.com/v1/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `speech.projects.locations.customClasses.create`

- Versions: v1, v1p1beta1
- `POST https://speech.googleapis.com/v1/{+parent}/customClasses`
- Create a custom class.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CreateCustomClassRequest`; Response: `CustomClass`

### `speech.projects.locations.customClasses.delete`

- Versions: v1, v1p1beta1
- `DELETE https://speech.googleapis.com/v1/{+name}`
- Delete a custom class.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `speech.projects.locations.customClasses.get`

- Versions: v1, v1p1beta1
- `GET https://speech.googleapis.com/v1/{+name}`
- Get a custom class.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `CustomClass`

### `speech.projects.locations.customClasses.list`

- Versions: v1, v1p1beta1
- `GET https://speech.googleapis.com/v1/{+parent}/customClasses`
- List custom classes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListCustomClassesResponse`

### `speech.projects.locations.customClasses.patch`

- Versions: v1, v1p1beta1
- `PATCH https://speech.googleapis.com/v1/{+name}`
- Update a custom class.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CustomClass`; Response: `CustomClass`

### `speech.projects.locations.phraseSets.create`

- Versions: v1, v1p1beta1
- `POST https://speech.googleapis.com/v1/{+parent}/phraseSets`
- Create a set of phrase hints. Each item in the set can be a single word or a multi-word phrase. The items in the PhraseSet are favored by the recognition model when you send a call that includes the PhraseSet.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CreatePhraseSetRequest`; Response: `PhraseSet`

### `speech.projects.locations.phraseSets.delete`

- Versions: v1, v1p1beta1
- `DELETE https://speech.googleapis.com/v1/{+name}`
- Delete a phrase set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `speech.projects.locations.phraseSets.get`

- Versions: v1, v1p1beta1
- `GET https://speech.googleapis.com/v1/{+name}`
- Get a phrase set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `PhraseSet`

### `speech.projects.locations.phraseSets.list`

- Versions: v1, v1p1beta1
- `GET https://speech.googleapis.com/v1/{+parent}/phraseSets`
- List phrase sets.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPhraseSetResponse`

### `speech.projects.locations.phraseSets.patch`

- Versions: v1, v1p1beta1
- `PATCH https://speech.googleapis.com/v1/{+name}`
- Update a phrase set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PhraseSet`; Response: `PhraseSet`

### `speech.speech.longrunningrecognize`

- Versions: v1, v1p1beta1
- `POST https://speech.googleapis.com/v1/speech:longrunningrecognize`
- Performs asynchronous speech recognition: receive results via the google.longrunning.Operations interface. Returns either an `Operation.error` or an `Operation.response` which contains a `LongRunningRecognizeResponse` message. For more information on asynchronous speech recognition, see the how-to (https://cloud.google.com/speech-to-text/docs/async-recognize).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`LongRunningRecognizeRequest`](../../rest-schemas/speech/speech.md#longrunningrecognizerequest) (same fields in v1, v1p1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `speech.speech.recognize`

- Versions: v1, v1p1beta1
- `POST https://speech.googleapis.com/v1/speech:recognize`
- Performs synchronous speech recognition: receive results after all audio has been sent and processed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`RecognizeRequest`](../../rest-schemas/speech/speech.md#recognizerequest) (same fields in v1, v1p1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `RecognizeResponse`

### Example request

Generated from the Discovery entry of `speech.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/operations/OPERATION HTTP/1.1
Host: speech.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `speech.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. |

### `speech.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | The standard list filter. |
| `name` | query | string | no | The name of the operation's parent resource. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. |

### `speech.projects.locations.customClasses.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this custom class will be created. Format: `projects/{project}/locations/{location}/customClasses` Speech-to-Text supports three locations: `global`, `us` (US North America), and `eu` (Europe). If you are calling the `speech.googleapis.com` endpoint, use the `global` location. To specify a region, use a regional endpoint (https://cloud.google.com/speech-to-text/docs/endpoints) with matching `us` or `eu` location value. |

### `speech.projects.locations.customClasses.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the custom class to delete. Format: `projects/{project}/locations/{location}/customClasses/{custom_class}` Speech-to-Text supports three locations: `global`, `us` (US North America), and `eu` (Europe). If you are calling the `speech.googleapis.com` endpoint, use the `global` location. To specify a region, use a regional endpoint (https://cloud.google.com/speech-to-text/docs/endpoints) with matching `us` or `eu` location value. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customClasses/{customClassesId}`. |

### `speech.projects.locations.customClasses.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the custom class to retrieve. Format: `projects/{project}/locations/{location}/customClasses/{custom_class}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customClasses/{customClassesId}`. |

### `speech.projects.locations.customClasses.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of custom classes. Format: `projects/{project}/locations/{location}/customClasses` Speech-to-Text supports three locations: `global`, `us` (US North America), and `eu` (Europe). If you are calling the `speech.googleapis.com` endpoint, use the `global` location. To specify a region, use a regional endpoint (https://cloud.google.com/speech-to-text/docs/endpoints) with matching `us` or `eu` location value. |
| `pageSize` | query | integer (int32) | no | The maximum number of custom classes to return. The service may return fewer than this value. If unspecified, at most 50 custom classes will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListCustomClass` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListCustomClass` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListCustomClassesResponse`); pass its value as `pageToken`. |

### `speech.projects.locations.customClasses.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the custom class. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customClasses/{customClassesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |

### `speech.projects.locations.phraseSets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this phrase set will be created. Format: `projects/{project}/locations/{location}` Speech-to-Text supports three locations: `global`, `us` (US North America), and `eu` (Europe). If you are calling the `speech.googleapis.com` endpoint, use the `global` location. To specify a region, use a regional endpoint (https://cloud.google.com/speech-to-text/docs/endpoints) with matching `us` or `eu` location value. |

### `speech.projects.locations.phraseSets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the phrase set to delete. Format: `projects/{project}/locations/{location}/phraseSets/{phrase_set}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/phraseSets/{phraseSetsId}`. |

### `speech.projects.locations.phraseSets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the phrase set to retrieve. Format: `projects/{project}/locations/{location}/phraseSets/{phrase_set}` Speech-to-Text supports three locations: `global`, `us` (US North America), and `eu` (Europe). If you are calling the `speech.googleapis.com` endpoint, use the `global` location. To specify a region, use a regional endpoint (https://cloud.google.com/speech-to-text/docs/endpoints) with matching `us` or `eu` location value. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/phraseSets/{phraseSetsId}`. |

### `speech.projects.locations.phraseSets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of phrase set. Format: `projects/{project}/locations/{location}` Speech-to-Text supports three locations: `global`, `us` (US North America), and `eu` (Europe). If you are calling the `speech.googleapis.com` endpoint, use the `global` location. To specify a region, use a regional endpoint (https://cloud.google.com/speech-to-text/docs/endpoints) with matching `us` or `eu` location value. |
| `pageSize` | query | integer (int32) | no | The maximum number of phrase sets to return. The service may return fewer than this value. If unspecified, at most 50 phrase sets will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListPhraseSet` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListPhraseSet` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListPhraseSetResponse`); pass its value as `pageToken`. |

### `speech.projects.locations.phraseSets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the phrase set. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/phraseSets/{phraseSetsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |

## Notes

- Generated from the Discovery document(s) v1, v1p1beta1 of `speech` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/speech.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20251201) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/speech.v1.json, v1p1beta1 (revision 20251201) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/speech.v1p1beta1.json). Resources on this page: operations, projects, speech.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/speech/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `parent` in `speech.projects.locations.customClasses.create` gives the resource name format `projects/{project}/locations/{location}/customClasses`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `speech.projects.locations.customClasses.list` gives the resource name format `projects/{project}/locations/{location}/customClasses`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`speech` v1 revision 20251201, v1p1beta1 revision 20251201) each list 7 endpoints of the form `https://speech.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4`, `me-west1`, `us-central1`, `us-west1`. The method URLs above use the global host `https://speech.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://speech.us-central1.rep.googleapis.com/`) and keep the path.
- Source: https://speech.googleapis.com/$discovery/rest?version=v1, https://speech.googleapis.com/$discovery/rest?version=v1p1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

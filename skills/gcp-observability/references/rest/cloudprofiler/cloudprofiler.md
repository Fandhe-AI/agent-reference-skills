---
source: https://cloudprofiler.googleapis.com/$discovery/rest?version=v2
---

# Cloud Profiler API REST API (cloudprofiler)

## Signature / Usage

Base URL: `https://cloudprofiler.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `cloudprofiler.projects.profiles.create`

- Versions: v2
- `POST https://cloudprofiler.googleapis.com/v2/{+parent}/profiles`
- CreateProfile creates a new profile resource in the online mode. \_Direct use of this API is discouraged, please use a supported profiler agent (https://cloud.google.com/profiler/docs/about-profiler#profiling_agent) instead for profile collection.\_ The server ensures that the new profiles are created at a constant rate per deployment, so the creation request may hang for some time until the next profile session is available. The request may fail with ABORTED error if the creation is not available within ~1m, the response will indicate the duration of the backoff the client should take before attempting creating a profile again. The backoff duration is returned in google.rpc.RetryInfo extension on the response status. To a gRPC client, the extension will be return as a binary-serialized proto in the trailing metadata item named "google.rpc.retryinfo-bin".
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/monitoring`, `https://www.googleapis.com/auth/monitoring.write`
- Request: `CreateProfileRequest`; Response: `Profile`

### `cloudprofiler.projects.profiles.createOffline`

- Versions: v2
- `POST https://cloudprofiler.googleapis.com/v2/{+parent}/profiles:createOffline`
- CreateOfflineProfile creates a new profile resource in the offline mode. The client provides the profile to create along with the profile bytes, the server records it. \_Direct use of this API is discouraged, please use a supported profiler agent (https://cloud.google.com/profiler/docs/about-profiler#profiling_agent) instead for profile collection.\_
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/monitoring`, `https://www.googleapis.com/auth/monitoring.write`
- Request: `Profile`; Response: `Profile`

### `cloudprofiler.projects.profiles.list`

- Versions: v2
- `GET https://cloudprofiler.googleapis.com/v2/{+parent}/profiles`
- Lists profiles which have been collected so far and for which the caller has permission to view.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/monitoring`, `https://www.googleapis.com/auth/monitoring.write`
- Request: —; Response: `ListProfilesResponse`

### `cloudprofiler.projects.profiles.patch`

- Versions: v2
- `PATCH https://cloudprofiler.googleapis.com/v2/{+name}`
- UpdateProfile updates the profile bytes and labels on the profile resource created in the online mode. Updating the bytes for profiles created in the offline mode is currently not supported: the profile content must be provided at the time of the profile creation. \_Direct use of this API is discouraged, please use a supported profiler agent (https://cloud.google.com/profiler/docs/about-profiler#profiling_agent) instead for profile collection.\_
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/monitoring`, `https://www.googleapis.com/auth/monitoring.write`
- Request: `Profile`; Response: `Profile`

### Example request

Generated from the Discovery entry of `cloudprofiler.projects.profiles.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v2/projects/PROJECT/profiles HTTP/1.1
Host: cloudprofiler.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `cloudprofiler.projects.profiles.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent project to create the profile in. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudprofiler.projects.profiles.createOffline` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent project to create the profile in. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudprofiler.projects.profiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of profiles. Format: projects/{user_project_id} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. Default page_size is 1000. Max limit is 1000. |
| `pageToken` | query | string | no | Optional. The token to continue pagination and get profiles from a particular page. When paginating, all other parameters provided to `ListProfiles` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListProfilesResponse`); pass its value as `pageToken`. |

### `cloudprofiler.projects.profiles.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Opaque, server-assigned, unique ID for this profile. Format for this method (from its `flatPath`): `projects/{projectsId}/profiles/{profilesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Field mask used to specify the fields to be overwritten. Currently only profile_bytes and labels fields are supported by UpdateProfile, so only those fields can be specified in the mask. When no mask is provided, all fields are overwritten. In the REST URL, send each path in lowerCamelCase: `profileBytes`. |

## Notes

- Generated from the Discovery document(s) v2 of `cloudprofiler` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/cloudprofiler.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20240624) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudprofiler.v2.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/cloudprofiler/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `cloudprofiler.projects.profiles.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://cloudprofiler.googleapis.com/$discovery/rest?version=v2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

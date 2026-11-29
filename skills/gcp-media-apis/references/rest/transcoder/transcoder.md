---
source: https://transcoder.googleapis.com/$discovery/rest?version=v1
---

# Transcoder API REST API (transcoder)

## Signature / Usage

Base URL: `https://transcoder.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `transcoder.projects.locations.jobTemplates.create`

- Versions: v1
- `POST https://transcoder.googleapis.com/v1/{+parent}/jobTemplates`
- Creates a job template in the specified region.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `JobTemplate`; Response: `JobTemplate`

### `transcoder.projects.locations.jobTemplates.delete`

- Versions: v1
- `DELETE https://transcoder.googleapis.com/v1/{+name}`
- Deletes a job template.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `transcoder.projects.locations.jobTemplates.get`

- Versions: v1
- `GET https://transcoder.googleapis.com/v1/{+name}`
- Returns the job template data.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `JobTemplate`

### `transcoder.projects.locations.jobTemplates.list`

- Versions: v1
- `GET https://transcoder.googleapis.com/v1/{+parent}/jobTemplates`
- Lists job templates in the specified region.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListJobTemplatesResponse`

### `transcoder.projects.locations.jobs.create`

- Versions: v1
- `POST https://transcoder.googleapis.com/v1/{+parent}/jobs`
- Creates a job in the specified region.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Job`; Response: `Job`

### `transcoder.projects.locations.jobs.delete`

- Versions: v1
- `DELETE https://transcoder.googleapis.com/v1/{+name}`
- Deletes a job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `transcoder.projects.locations.jobs.get`

- Versions: v1
- `GET https://transcoder.googleapis.com/v1/{+name}`
- Returns the job data.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Job`

### `transcoder.projects.locations.jobs.list`

- Versions: v1
- `GET https://transcoder.googleapis.com/v1/{+parent}/jobs`
- Lists jobs in the specified region.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListJobsResponse`

### Example request

Generated from the Discovery entry of `transcoder.projects.locations.jobTemplates.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/jobTemplates/JOB_TEMPLATE HTTP/1.1
Host: transcoder.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `transcoder.projects.locations.jobTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location to create this job template. Format: `projects/{project}/locations/{location}` |
| `jobTemplateId` | query | string | yes | Required. The ID to use for the job template, which will become the final component of the job template's resource name. This value should be 4-63 characters, and valid characters must match the regular expression `a-zA-Z*`. |

### `transcoder.projects.locations.jobTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the job template to delete. `projects/{project}/locations/{location}/jobTemplates/{job_template}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobTemplates/{jobTemplatesId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the job template is not found, the request will succeed but no action will be taken on the server. |

### `transcoder.projects.locations.jobTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the job template to retrieve. Format: `projects/{project}/locations/{location}/jobTemplates/{job_template}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobTemplates/{jobTemplatesId}`. |

### `transcoder.projects.locations.jobTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location from which to retrieve the collection of job templates. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | The filter expression, following the syntax outlined in https://google.aip.dev/160. |
| `orderBy` | query | string | no | One or more fields to compare and use to sort the output. See https://google.aip.dev/132#ordering. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The `next_page_token` value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListJobTemplatesResponse`); pass its value as `pageToken`. |

### `transcoder.projects.locations.jobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location to create and process this job. Format: `projects/{project}/locations/{location}` |

### `transcoder.projects.locations.jobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the job to delete. Format: `projects/{project}/locations/{location}/jobs/{job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobs/{jobsId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the job is not found, the request will succeed but no action will be taken on the server. |

### `transcoder.projects.locations.jobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the job to retrieve. Format: `projects/{project}/locations/{location}/jobs/{job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/jobs/{jobsId}`. |

### `transcoder.projects.locations.jobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | The filter expression, following the syntax outlined in https://google.aip.dev/160. |
| `orderBy` | query | string | no | One or more fields to compare and use to sort the output. See https://google.aip.dev/132#ordering. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The `next_page_token` value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListJobsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1 of `transcoder` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/transcoder.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261028) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/transcoder.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/transcoder/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Source: https://transcoder.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

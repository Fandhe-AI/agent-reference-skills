---
source:
  - https://websecurityscanner.googleapis.com/$discovery/rest?version=v1
  - https://websecurityscanner.googleapis.com/$discovery/rest?version=v1beta
  - https://websecurityscanner.googleapis.com/$discovery/rest?version=v1alpha
---

# Web Security Scanner API REST API (websecurityscanner)

## Signature / Usage

Base URL: `https://websecurityscanner.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `websecurityscanner.projects.scanConfigs.create`

- Versions: v1, v1beta, v1alpha
- `POST https://websecurityscanner.googleapis.com/v1/{+parent}/scanConfigs`
- Creates a new ScanConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ScanConfig` (v1, v1beta)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanconfig), [`ScanConfig` (v1alpha)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanconfig-v1alpha); Response: [`ScanConfig` (v1, v1beta)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanconfig), [`ScanConfig` (v1alpha)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanconfig-v1alpha)
- Request body fields that not every version has (Discovery documents): `exportToSecurityCommandCenter`, `ignoreHttpStatusErrors`, `riskLevel`, `staticIpScan` (v1, v1beta only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `managedScan` (v1, v1beta only; described as "output only" in the v1, v1beta schema, so do not send it in a request body).

### `websecurityscanner.projects.scanConfigs.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://websecurityscanner.googleapis.com/v1/{+name}`
- Deletes an existing ScanConfig and its child resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `websecurityscanner.projects.scanConfigs.get`

- Versions: v1, v1beta, v1alpha
- `GET https://websecurityscanner.googleapis.com/v1/{+name}`
- Gets a ScanConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ScanConfig` (v1, v1beta)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanconfig), [`ScanConfig` (v1alpha)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanconfig-v1alpha)

### `websecurityscanner.projects.scanConfigs.list`

- Versions: v1, v1beta, v1alpha
- `GET https://websecurityscanner.googleapis.com/v1/{+parent}/scanConfigs`
- Lists ScanConfigs under a given project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListScanConfigsResponse`](../../rest-schemas/websecurityscanner/websecurityscanner.md#listscanconfigsresponse) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `websecurityscanner.projects.scanConfigs.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://websecurityscanner.googleapis.com/v1/{+name}`
- Updates a ScanConfig. This method supports partial update of a ScanConfig. Authorization requires the following IAM (https://cloud.google.com/iam/docs/) permission on the specified resource `scan_config.name`: - `cloudsecurityscanner.scans.update`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ScanConfig` (v1, v1beta)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanconfig), [`ScanConfig` (v1alpha)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanconfig-v1alpha); Response: [`ScanConfig` (v1, v1beta)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanconfig), [`ScanConfig` (v1alpha)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanconfig-v1alpha)
- Request body fields that not every version has (Discovery documents): `exportToSecurityCommandCenter`, `ignoreHttpStatusErrors`, `riskLevel`, `staticIpScan` (v1, v1beta only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `managedScan` (v1, v1beta only; described as "output only" in the v1, v1beta schema, so do not send it in a request body).

### `websecurityscanner.projects.scanConfigs.scanRuns.crawledUrls.list`

- Versions: v1, v1beta, v1alpha
- `GET https://websecurityscanner.googleapis.com/v1/{+parent}/crawledUrls`
- List CrawledUrls under a given ScanRun.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListCrawledUrlsResponse`

### `websecurityscanner.projects.scanConfigs.scanRuns.findingTypeStats.list`

- Versions: v1, v1beta, v1alpha
- `GET https://websecurityscanner.googleapis.com/v1/{+parent}/findingTypeStats`
- List all FindingTypeStats under a given ScanRun.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListFindingTypeStatsResponse`](../../rest-schemas/websecurityscanner/websecurityscanner.md#listfindingtypestatsresponse) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `websecurityscanner.projects.scanConfigs.scanRuns.findings.get`

- Versions: v1, v1beta, v1alpha
- `GET https://websecurityscanner.googleapis.com/v1/{+name}`
- Gets a Finding.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Finding`](../../rest-schemas/websecurityscanner/websecurityscanner.md#finding) (same fields in v1, v1beta; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)), [`Finding` (v1alpha)](../../rest-schemas/websecurityscanner/websecurityscanner.md#finding-v1alpha)

### `websecurityscanner.projects.scanConfigs.scanRuns.findings.list`

- Versions: v1, v1beta, v1alpha
- `GET https://websecurityscanner.googleapis.com/v1/{+parent}/findings`
- List Findings under a given ScanRun.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListFindingsResponse`](../../rest-schemas/websecurityscanner/websecurityscanner.md#listfindingsresponse) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `websecurityscanner.projects.scanConfigs.scanRuns.get`

- Versions: v1, v1beta, v1alpha
- `GET https://websecurityscanner.googleapis.com/v1/{+name}`
- Gets a ScanRun.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ScanRun` (v1, v1beta)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanrun), [`ScanRun` (v1alpha)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanrun-v1alpha)

### `websecurityscanner.projects.scanConfigs.scanRuns.list`

- Versions: v1, v1beta, v1alpha
- `GET https://websecurityscanner.googleapis.com/v1/{+parent}/scanRuns`
- Lists ScanRuns under a given ScanConfig, in descending order of ScanRun stop time.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListScanRunsResponse`](../../rest-schemas/websecurityscanner/websecurityscanner.md#listscanrunsresponse) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `websecurityscanner.projects.scanConfigs.scanRuns.stop`

- Versions: v1, v1beta, v1alpha
- `POST https://websecurityscanner.googleapis.com/v1/{+name}:stop`
- Stops a ScanRun. The stopped ScanRun is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `StopScanRunRequest`; Response: [`ScanRun` (v1, v1beta)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanrun), [`ScanRun` (v1alpha)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanrun-v1alpha)

### `websecurityscanner.projects.scanConfigs.start`

- Versions: v1, v1beta, v1alpha
- `POST https://websecurityscanner.googleapis.com/v1/{+name}:start`
- Start a ScanRun according to the given ScanConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `StartScanRunRequest`; Response: [`ScanRun` (v1, v1beta)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanrun), [`ScanRun` (v1alpha)](../../rest-schemas/websecurityscanner/websecurityscanner.md#scanrun-v1alpha)

### Example request

Generated from the Discovery entry of `websecurityscanner.projects.scanConfigs.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/scanConfigs/SCAN_CONFIG HTTP/1.1
Host: websecurityscanner.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `websecurityscanner.projects.scanConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name where the scan is created, which should be a project resource name in the format 'projects/{projectId}'. |

### `websecurityscanner.projects.scanConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ScanConfig to be deleted. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}'. |

### `websecurityscanner.projects.scanConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ScanConfig to be returned. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}'. Format for this method (from its `flatPath`): `projects/{projectsId}/scanConfigs/{scanConfigsId}`. |

### `websecurityscanner.projects.scanConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, which should be a project resource name in the format 'projects/{projectId}'. |
| `pageSize` | query | integer (int32) | no | The maximum number of ScanConfigs to return, can be limited by server. If not specified or not positive, the implementation will select a reasonable value. |
| `pageToken` | query | string | no | A token identifying a page of results to be returned. This should be a `next_page_token` value returned from a previous List request. If unspecified, the first page of results is returned. In the REST JSON response the field is `nextPageToken` (`ListScanConfigsResponse`); pass its value as `pageToken`. |

### `websecurityscanner.projects.scanConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the ScanConfig. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}'. The ScanConfig IDs are generated by the system. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The update mask applies to the resource. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `websecurityscanner.projects.scanConfigs.scanRuns.crawledUrls.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, which should be a scan run resource name in the format 'projects/{projectId}/scanConfigs/{scanConfigId}/scanRuns/{scanRunId}'. |
| `pageSize` | query | integer (int32) | no | The maximum number of CrawledUrls to return, can be limited by server. If not specified or not positive, the implementation will select a reasonable value. |
| `pageToken` | query | string | no | A token identifying a page of results to be returned. This should be a `next_page_token` value returned from a previous List request. If unspecified, the first page of results is returned. In the REST JSON response the field is `nextPageToken` (`ListCrawledUrlsResponse`); pass its value as `pageToken`. |

### `websecurityscanner.projects.scanConfigs.scanRuns.findingTypeStats.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, which should be a scan run resource name in the format 'projects/{projectId}/scanConfigs/{scanConfigId}/scanRuns/{scanRunId}'. |

### `websecurityscanner.projects.scanConfigs.scanRuns.findings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Finding to be returned. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}/scanRuns/{scanRunId}/findings/{findingId}'. Format for this method (from its `flatPath`): `projects/{projectsId}/scanConfigs/{scanConfigsId}/scanRuns/{scanRunsId}/findings/{findingsId}`. |

### `websecurityscanner.projects.scanConfigs.scanRuns.findings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, which should be a scan run resource name in the format 'projects/{projectId}/scanConfigs/{scanConfigId}/scanRuns/{scanRunId}'. |
| `filter` | query | string | no | The filter expression. The expression must be in the format: . Supported field: 'finding_type'. Supported operator: '='. |
| `pageSize` | query | integer (int32) | no | The maximum number of Findings to return, can be limited by server. If not specified or not positive, the implementation will select a reasonable value. |
| `pageToken` | query | string | no | A token identifying a page of results to be returned. This should be a `next_page_token` value returned from a previous List request. If unspecified, the first page of results is returned. In the REST JSON response the field is `nextPageToken` (`ListFindingsResponse`); pass its value as `pageToken`. |

### `websecurityscanner.projects.scanConfigs.scanRuns.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ScanRun to be returned. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}/scanRuns/{scanRunId}'. Format for this method (from its `flatPath`): `projects/{projectsId}/scanConfigs/{scanConfigsId}/scanRuns/{scanRunsId}`. |

### `websecurityscanner.projects.scanConfigs.scanRuns.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, which should be a scan resource name in the format 'projects/{projectId}/scanConfigs/{scanConfigId}'. |
| `pageSize` | query | integer (int32) | no | The maximum number of ScanRuns to return, can be limited by server. If not specified or not positive, the implementation will select a reasonable value. |
| `pageToken` | query | string | no | A token identifying a page of results to be returned. This should be a `next_page_token` value returned from a previous List request. If unspecified, the first page of results is returned. In the REST JSON response the field is `nextPageToken` (`ListScanRunsResponse`); pass its value as `pageToken`. |

### `websecurityscanner.projects.scanConfigs.scanRuns.stop` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ScanRun to be stopped. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}/scanRuns/{scanRunId}'. |

### `websecurityscanner.projects.scanConfigs.start` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ScanConfig to be used. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}'. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `websecurityscanner` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/websecurityscanner.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/websecurityscanner.v1.json, v1beta (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/websecurityscanner.v1beta.json, v1alpha (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/websecurityscanner.v1alpha.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/websecurityscanner/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Source: https://websecurityscanner.googleapis.com/$discovery/rest?version=v1, https://websecurityscanner.googleapis.com/$discovery/rest?version=v1beta, https://websecurityscanner.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
